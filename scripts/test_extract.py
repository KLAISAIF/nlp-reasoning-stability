"""Unit tests for the upgraded answer extractor + correctness checker."""
from __future__ import annotations
import sys
from pathlib import Path

# Force UTF-8 stdout so test output (which includes Unicode chars) prints on Windows.
try:
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
except Exception:
    pass

# Make the local extract.py importable
sys.path.insert(0, str(Path(__file__).resolve().parent))

from extract import (  # type: ignore
    extract_answer,
    extract_last_boxed,
    is_correct,
    is_truncated,
)


# (gold, response, dataset, should_match, description)
CASES = [
    # ----- nested LaTeX boxed -----
    ("\\frac{1}{2}", "Therefore, the answer is \\boxed{\\frac{1}{2}}.", "math",  True,
     "nested-brace boxed (was broken)"),
    ("\\frac{1}{3}", "We get \\boxed{\\frac{1}{3}}", "math", True,
     "another nested boxed"),
    ("\\sqrt{3}", "So \\boxed{\\sqrt{3}}.", "math", True,
     "sqrt in boxed"),
    ("\\frac{\\sqrt{3}}{3}", "\\boxed{\\frac{\\sqrt{3}}{3}}", "math", True,
     "nested fraction with sqrt"),

    # ----- fraction <-> decimal -----
    ("1/2", "0.5", "gsm8k", True, "1/2 == 0.5"),
    ("0.5", "1/2", "gsm8k", True, "0.5 == 1/2 (reverse)"),
    ("1/4", "0.25", "math", True, "1/4 == 0.25"),
    ("\\frac{1}{2}", "0.5", "math", True, "LaTeX frac vs decimal (math_equiv)"),

    # ----- whitespace / formatting -----
    ("(1,2)", "The point is (1, 2).", "math", True, "tuple with space"),
    ("18", "The answer is $18.00", "gsm8k", True, "trailing zero decimal"),
    ("5", "+5", "math", True, "leading plus sign"),
    ("-2", "The result is \\boxed{-2}", "math", True, "negative in boxed"),
    ("-2", "−2", "math", True, "Unicode minus"),

    # ----- markers -----
    ("100", "Final Answer: 100", "gsm8k", True, "Final Answer: marker"),
    ("5",   "#### 5", "gsm8k", True, "GSM8K #### marker"),
    ("42",  "Step 1...\nStep 2...\nThe answer is 42.", "gsm8k", True, "answer-is marker"),

    # ----- self-correction (last answer should win) -----
    ("24", "I think 18 is right. Wait, actually 24 is right.", "gsm8k", True,
     "self-correction picks last number"),
    ("64", "Initially I got \\boxed{32}, but rechecking: \\boxed{64}.", "math", True,
     "last \\boxed wins on self-correction"),

    # ----- should NOT match -----
    ("18", "I think the answer is 24.", "gsm8k", False, "wrong number"),
    ("\\frac{1}{2}", "\\frac{1}{3}", "math", False, "wrong fraction"),
    ("Yes", "No", "math", False, "wrong qualitative answer"),
]


def run_cases() -> tuple[int, int, list[str]]:
    passed = 0
    failed = 0
    failures: list[str] = []

    for gold, response, dataset, expected, desc in CASES:
        extracted, strategy = extract_answer(response)
        correct, match_type = is_correct(gold, extracted, dataset=dataset)
        outcome = correct == expected
        status = "PASS" if outcome else "FAIL"
        if outcome:
            passed += 1
        else:
            failed += 1
            failures.append(
                f"  [{desc}]\n"
                f"    gold={gold!r}  response={response!r}\n"
                f"    extracted={extracted!r}  strategy={strategy}  match_type={match_type}\n"
                f"    expected_match={expected} got_match={correct}"
            )
        print(f"{status}  {desc:<45}  gold={gold!r:<25} ext={extracted!r:<25} via={strategy}/{match_type}")

    return passed, failed, failures


def truncation_cases() -> None:
    print("\n--- Truncation detection ---")
    cases = [
        ({"choices": [{"finish_reason": "length"}]}, True,  "OpenAI length"),
        ({"choices": [{"finish_reason": "stop"}]},   False, "OpenAI stop"),
        ({"stop_reason": "max_tokens"},              True,  "Anthropic max_tokens"),
        ({"stop_reason": "end_turn"},                False, "Anthropic end_turn"),
        ({"candidates": [{"finishReason": "MAX_TOKENS"}]}, True,  "Gemini MAX_TOKENS"),
        ({"candidates": [{"finishReason": "STOP"}]},        False, "Gemini STOP"),
        ({},                                         False, "empty dict"),
        (None,                                       False, "None"),
    ]
    for raw, expected, desc in cases:
        got = is_truncated(raw)
        status = "PASS" if got == expected else "FAIL"
        print(f"  {status}  {desc:<35}  expected={expected} got={got}")


if __name__ == "__main__":
    print("=" * 80)
    print(f"Running {len(CASES)} answer-extraction test cases")
    print("=" * 80)
    p, f, failures = run_cases()
    truncation_cases()
    print("=" * 80)
    print(f"Result: {p} passed, {f} failed")
    if failures:
        print("\nFailures:")
        for fail in failures:
            print(fail)
        sys.exit(1)
    print("All extraction tests passed.")
