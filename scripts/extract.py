"""
Answer extraction and correctness checking for math benchmark evaluations.

Designed to replace the inline logic in evaluate.py with:
  - Proper nested-brace \\boxed{} parsing
  - Last-stated-answer preference (handles model self-correction)
  - Fraction <-> decimal equivalence
  - Tuple/interval whitespace tolerance
  - Hendrycks MATH equivalence for MATH records (uses math-main/modeling/math_equivalence.py)
  - Provider-aware truncation detection
"""
from __future__ import annotations

import re
import sys
from decimal import Decimal, InvalidOperation
from fractions import Fraction
from pathlib import Path
from typing import Optional, Tuple

# Wire in the Hendrycks MATH equivalence checker that ships in this repo.
_MATH_EQUIV_DIR = Path(__file__).resolve().parents[1] / "math-main" / "modeling"
if str(_MATH_EQUIV_DIR) not in sys.path:
    sys.path.append(str(_MATH_EQUIV_DIR))
try:
    from math_equivalence import is_equiv as _hendrycks_is_equiv  # type: ignore
except Exception:
    _hendrycks_is_equiv = None


# ---------------------------------------------------------------------------
# 1. Truncation detection (provider-specific)
# ---------------------------------------------------------------------------

def is_truncated(raw_response) -> bool:
    """
    Did the response hit max_tokens? Checks provider stop signals.
      - OpenAI:    choices[0].finish_reason == 'length'
      - Anthropic: stop_reason == 'max_tokens'
      - Gemini:    candidates[0].finishReason in {'MAX_TOKENS','LENGTH'}
    """
    if not isinstance(raw_response, dict):
        return False

    # OpenAI
    choices = raw_response.get("choices")
    if choices and isinstance(choices, list) and choices:
        if choices[0].get("finish_reason") == "length":
            return True

    # Anthropic
    if raw_response.get("stop_reason") == "max_tokens":
        return True

    # Gemini
    candidates = raw_response.get("candidates")
    if candidates and isinstance(candidates, list) and candidates:
        fr = candidates[0].get("finishReason")
        if fr in ("MAX_TOKENS", "LENGTH"):
            return True

    return False


# ---------------------------------------------------------------------------
# 2. Boxed extraction with proper brace-depth tracking
# ---------------------------------------------------------------------------

def extract_boxed_all(text: str) -> list[str]:
    """All \\boxed{...} contents, respecting nested braces. Empty list if none."""
    out: list[str] = []
    i = 0
    n = len(text)
    needle = "\\boxed{"
    while i < n:
        idx = text.find(needle, i)
        if idx == -1:
            break
        start = idx + len(needle)
        depth = 1
        j = start
        while j < n and depth > 0:
            ch = text[j]
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
            j += 1
        if depth == 0:
            out.append(text[start:j - 1])
            i = j
        else:
            # Unclosed brace — give up on this occurrence
            break
    return out


def extract_last_boxed(text: str) -> Optional[str]:
    """Last \\boxed{...} content, or None."""
    matches = extract_boxed_all(text)
    return matches[-1] if matches else None


# ---------------------------------------------------------------------------
# 3. Marker-based extraction ("Final answer:", "####", etc.)
# ---------------------------------------------------------------------------

_MARKER_PATTERNS = [
    # GSM8K canonical
    r"####\s*(.+?)(?:\n|$)",
    # "The final answer is X", "Final answer: X", "Answer is: X"
    r"(?:the\s+)?final\s+answer\s*(?:is|:|=)\s*(.+?)(?:\n|$|\.\s|$)",
    r"(?:the\s+)?answer\s*(?:is|:|=)\s*(.+?)(?:\n|$|\.\s|$)",
    # "= 18" at end of a line (often used in MATH)
    r"^\s*=\s*(.+?)\s*$",
]


def extract_last_marker(text: str) -> Optional[str]:
    """Find any marker patterns; return the LAST one's payload (handles self-correction)."""
    hits: list[str] = []
    for pat in _MARKER_PATTERNS:
        for m in re.finditer(pat, text, flags=re.IGNORECASE | re.MULTILINE):
            payload = m.group(1).strip()
            # Trim a trailing period that often follows the answer
            payload = payload.rstrip(".")
            if payload:
                hits.append(payload)
    return hits[-1] if hits else None


# ---------------------------------------------------------------------------
# 4. Numeric / tuple fallbacks
# ---------------------------------------------------------------------------

_TUPLE_RE = re.compile(
    r"[\[\(]\s*-?\d+(?:\.\d+)?\s*,\s*-?\d+(?:\.\d+)?\s*[\]\)]"
)
_NUM_RE = re.compile(r"-?\d+(?:,\d{3})*(?:\.\d+)?")
# Bare fraction a/b not preceded by a digit (so we don't grab "16/7" from "2016/7" wrongly)
_BARE_FRAC_RE = re.compile(r"(?<![\d.])(-?\d+/-?\d+)(?![\d.])")
# Bare LaTeX fraction \frac{a}{b} or \frac12
_LATEX_FRAC_RE = re.compile(r"\\d?frac\{-?\d+\}\{-?\d+\}|\\d?frac-?\d-?\d")


def extract_last_tuple(text: str) -> Optional[str]:
    matches = _TUPLE_RE.findall(text)
    return matches[-1] if matches else None


def extract_last_bare_fraction(text: str) -> Optional[str]:
    """Find a stand-alone fraction like '1/2' or '\\frac{1}{2}' in text."""
    latex = _LATEX_FRAC_RE.findall(text)
    if latex:
        return latex[-1]
    bare = _BARE_FRAC_RE.findall(text)
    if bare:
        return bare[-1]
    return None


def extract_last_number(text: str) -> Optional[str]:
    matches = _NUM_RE.findall(text)
    return matches[-1] if matches else None


def _normalize_unicode(text: str) -> str:
    """Replace Unicode look-alikes that break ASCII-only regexes."""
    if not text:
        return text
    return (text
            .replace("−", "-")   # Unicode minus
            .replace("–", "-")   # en dash sometimes used as minus
            .replace("—", "-")   # em dash
            .replace("×", "*")   # multiplication sign
            .replace("÷", "/"))  # division sign


# ---------------------------------------------------------------------------
# 5. Main extractor — runs strategies in priority order
# ---------------------------------------------------------------------------

def extract_answer(response: str) -> Tuple[str, str]:
    """
    Returns (extracted_answer, strategy_name).
    strategy_name in {'boxed','marker','tuple','fraction','number','last_line','empty'}
    """
    if not response:
        return "", "empty"

    text = _normalize_unicode(str(response).strip())

    boxed = extract_last_boxed(text)
    if boxed is not None and boxed.strip():
        return boxed.strip(), "boxed"

    marker = extract_last_marker(text)
    if marker is not None and marker.strip():
        return marker.strip(), "marker"

    tup = extract_last_tuple(text)
    if tup is not None:
        return tup.strip(), "tuple"

    # Bare fraction must be checked before falling through to last-number,
    # otherwise "1/2" is split into "1" and "2" and we return "2".
    frac = extract_last_bare_fraction(text)
    if frac is not None:
        return frac, "fraction"

    num = extract_last_number(text)
    if num is not None:
        return num, "number"

    lines = [l.strip() for l in text.splitlines() if l.strip()]
    return (lines[-1] if lines else text), "last_line"


# ---------------------------------------------------------------------------
# 6. Normalization for direct string comparison
# ---------------------------------------------------------------------------

_LATEX_SPACER_RE = re.compile(r"\\[,;:!]")
_LEADING_PLUS_RE = re.compile(r"^\+")


def normalize_for_comparison(text: str) -> str:
    """Light normalization: strip wrapping \\boxed{}, currency, whitespace, lowercase, etc."""
    s = str(text).strip()

    # Strip wrapping \boxed{}
    inner = extract_last_boxed(s)
    if inner is not None:
        s = inner.strip()

    s = s.replace("−", "-")          # Unicode minus -> ASCII
    s = s.replace("$", "")                # currency
    s = _LATEX_SPACER_RE.sub("", s)       # \, \; \! \:
    s = re.sub(r"\\(?:left|right)", "", s)
    s = re.sub(r"\\!", "", s)
    s = s.replace(",", "")                # thousands separators AND tuple commas
    s = re.sub(r"\s+", "", s)             # all whitespace
    s = _LEADING_PLUS_RE.sub("", s)
    s = s.rstrip(".")
    s = s.lower()
    return s


# ---------------------------------------------------------------------------
# 7. Number/fraction conversion (catches 1/2 == 0.5 == \frac{1}{2})
# ---------------------------------------------------------------------------

_FRAC_TEX_RE = re.compile(r"^\\d?frac\{(-?\d+)\}\{(-?\d+)\}$")
_FRAC_TEX_NOBRACE_RE = re.compile(r"^\\d?frac(-?\d)(-?\d)$")
_FRAC_SLASH_RE = re.compile(r"^(-?\d+)/(-?\d+)$")


def to_fraction(text: str) -> Optional[Fraction]:
    """
    Try to interpret text as a rational number.
    Accepts: 5, -5, 0.5, 1/2, -1/2, \\frac{1}{2}, \\dfrac{1}{2}, \\frac12.
    """
    if not text:
        return None
    s = text.strip()

    m = _FRAC_TEX_RE.match(s)
    if m:
        try:
            return Fraction(int(m.group(1)), int(m.group(2)))
        except (ValueError, ZeroDivisionError):
            return None

    m = _FRAC_TEX_NOBRACE_RE.match(s)
    if m:
        try:
            return Fraction(int(m.group(1)), int(m.group(2)))
        except (ValueError, ZeroDivisionError):
            return None

    m = _FRAC_SLASH_RE.match(s)
    if m:
        try:
            return Fraction(int(m.group(1)), int(m.group(2)))
        except (ValueError, ZeroDivisionError):
            return None

    try:
        return Fraction(Decimal(s))
    except (InvalidOperation, ValueError):
        return None


# ---------------------------------------------------------------------------
# 8. Top-level correctness check
# ---------------------------------------------------------------------------

NUMERIC_TOLERANCE = Decimal("1e-6")


_LEADING_NUM_RE = re.compile(r"^-?\d+(?:[,.]\d+)*")


def _strip_units(text: str) -> Optional[str]:
    """If text starts with a number followed by units/words, return just the number.
    Examples: '3 bolts' -> '3'   '20 cups' -> '20'   '$18.00 dollars' -> '18.00'
    Returns None if no leading number found."""
    s = normalize_for_comparison(text)  # already removes whitespace, $, etc.
    m = _LEADING_NUM_RE.match(s)
    return m.group(0).replace(",", "") if m else None


def is_correct(gold: str, prediction: str, dataset: str = "") -> Tuple[bool, str]:
    """
    Returns (correct, match_type) where match_type in:
      'exact', 'normalized', 'fraction', 'numeric_tol', 'math_equiv',
      'units_stripped', 'incorrect'
    """
    g = str(gold).strip()
    p = str(prediction).strip()

    if g == p:
        return True, "exact"

    gn = normalize_for_comparison(g)
    pn = normalize_for_comparison(p)
    if gn and gn == pn:
        return True, "normalized"

    gf = to_fraction(gn)
    pf = to_fraction(pn)
    if gf is not None and pf is not None and gf == pf:
        return True, "fraction"

    # Decimal tolerance check (covers 0.333 vs 0.33333)
    try:
        if abs(Decimal(gn) - Decimal(pn)) < NUMERIC_TOLERANCE:
            return True, "numeric_tol"
    except (InvalidOperation, ValueError):
        pass

    # Fallback: prediction has trailing units ("3 bolts", "20 cups", "$18 dollars")
    # If we can strip them down to a leading number and that matches gold, accept.
    p_num = _strip_units(p)
    if p_num is not None:
        g_num = _strip_units(g) or gn
        if p_num == g_num:
            return True, "units_stripped"
        # Also try fraction/numeric on the stripped value
        try:
            if abs(Decimal(g_num) - Decimal(p_num)) < NUMERIC_TOLERANCE:
                return True, "units_stripped"
        except (InvalidOperation, ValueError):
            pass

    # Hendrycks MATH equivalence (LaTeX-aware) — gate to MATH records to avoid
    # spurious matches on simple integer datasets.
    if dataset == "math" and _hendrycks_is_equiv is not None:
        try:
            if _hendrycks_is_equiv(g, p):
                return True, "math_equiv"
            # Try on extracted/normalized variants too
            if _hendrycks_is_equiv(gn, pn):
                return True, "math_equiv"
        except Exception:
            pass

    return False, "incorrect"
