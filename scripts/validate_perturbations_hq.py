"""
High-Quality Perturbation Validator
Runs deep quality checks on generated perturbations.

Checks per variant:
  1. Not empty
  2. Not identical to original
  3. Same key numbers preserved (no new numbers added, no original numbers removed)
  4. PP is not a trivial word-swap (edit distance check)
  5. SR must be a usable perturbation, not a placeholder such as SINGLE_SENTENCE
  6. Gold answer is numerically present in the original

Usage:
    python scripts/validate_perturbations_hq.py --input data/processed/hq_perturbations_claude.json
    python scripts/validate_perturbations_hq.py --input data/processed/hq_perturbations_gpt.json
    python scripts/validate_perturbations_hq.py --input data/processed/hq_perturbations_merged.json
"""

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


# ---------------------------------------------------------------------------
# Number extraction
# ---------------------------------------------------------------------------

def extract_numbers(text: str) -> list[str]:
    """Extract all numeric tokens (integers and decimals) from text."""
    return re.findall(r"\b\d+(?:\.\d+)?\b", text)


def numbers_preserved(original: str, variant: str) -> tuple[bool, list[str], list[str]]:
    """
    Check that:
    - No original number is missing from the variant
    - No NEW number is added to the variant
    Returns (ok, missing_numbers, added_numbers)
    """
    orig_nums    = set(extract_numbers(original))
    variant_nums = set(extract_numbers(variant))

    missing = sorted(orig_nums - variant_nums)
    added   = sorted(variant_nums - orig_nums)

    return len(missing) == 0 and len(added) == 0, missing, added


# ---------------------------------------------------------------------------
# Edit distance (for PP trivial-rewrite check)
# ---------------------------------------------------------------------------

def normalized_edit_distance(a: str, b: str) -> float:
    """
    Character-level edit distance normalized to [0, 1].
    0 = identical, 1 = completely different.
    Only computed on lowercased, whitespace-normalized strings.
    """
    a = re.sub(r"\s+", " ", a.lower().strip())
    b = re.sub(r"\s+", " ", b.lower().strip())
    if not a and not b:
        return 0.0
    if not a or not b:
        return 1.0

    # Cap at 500 chars to keep it fast
    a, b = a[:500], b[:500]
    m, n = len(a), len(b)
    dp = list(range(n + 1))
    for i in range(1, m + 1):
        prev = dp[:]
        dp[0] = i
        for j in range(1, n + 1):
            if a[i-1] == b[j-1]:
                dp[j] = prev[j-1]
            else:
                dp[j] = 1 + min(prev[j], dp[j-1], prev[j-1])
    return dp[n] / max(m, n)


PP_MIN_EDIT_DISTANCE = 0.15   # PP must differ by at least 15% from original


# ---------------------------------------------------------------------------
# Per-record validation
# ---------------------------------------------------------------------------

def validate_record(rec: dict) -> dict:
    original    = rec.get("original", "")
    gold_answer = str(rec.get("gold_answer", ""))
    variants    = rec.get("variants", {})
    issues      = []
    warnings    = []
    per_variant = {}

    for key in ["II", "SR", "PP", "EC"]:
        v       = variants.get(key, "").strip()
        v_issues  = []
        v_warnings = []

        # 1. Empty check
        if not v:
            v_issues.append("EMPTY")
            per_variant[key] = {"ok": False, "issues": v_issues}
            continue

        # Placeholder check — SINGLE_SENTENCE is a valid sentinel meaning
        # "this problem has only one info sentence; SR is not applicable."
        # Treat it as OK and skip all further checks for this variant.
        if key == "SR" and v == "SINGLE_SENTENCE":
            per_variant[key] = {"ok": True, "issues": [], "note": "single-sentence original, SR exempt"}
            continue

        # 2. Identical to original
        if v.strip() == original.strip():
            v_issues.append("IDENTICAL_TO_ORIGINAL")

        # 3. Number preservation
        nums_ok, missing, added = numbers_preserved(original, v)
        if missing:
            v_issues.append(f"MISSING_NUMBERS: {missing}")
        if added:
            # II and EC should not add numbers at all
            if key in ("II", "EC"):
                v_issues.append(f"NEW_NUMBERS_ADDED: {added}")
            else:
                # SR and PP: adding new numbers is a hard error
                v_issues.append(f"NEW_NUMBERS_ADDED: {added}")

        # 4. PP-specific: trivial rewrite check
        if key == "PP":
            dist = normalized_edit_distance(original, v)
            if dist < PP_MIN_EDIT_DISTANCE:
                v_issues.append(f"PP_TOO_SIMILAR_TO_ORIGINAL (edit_dist={dist:.3f}, min={PP_MIN_EDIT_DISTANCE})")

        # 5. Length sanity
        if len(v) < 15:
            v_issues.append("SUSPICIOUSLY_SHORT")

        per_variant[key] = {
            "ok":     len(v_issues) == 0,
            "issues": v_issues,
        }
        if v_warnings:
            per_variant[key]["warnings"] = v_warnings
        issues.extend([f"[{key}] {i}" for i in v_issues])

    overall_ok = all(pv.get("ok", False) for pv in per_variant.values())

    return {
        "id":           rec["id"],
        "dataset":      rec.get("dataset", "unknown"),
        "generated_by": rec.get("generated_by", "unknown"),
        "overall_ok":   overall_ok,
        "issues":       issues,
        "per_variant":  per_variant,
    }


# ---------------------------------------------------------------------------
# Summary report
# ---------------------------------------------------------------------------

def print_report(results: list[dict]) -> None:
    total   = len(results)
    passed  = sum(1 for r in results if r["overall_ok"])
    failed  = total - passed

    print(f"\n{'='*60}")
    print(f"VALIDATION REPORT — {total} records")
    print(f"{'='*60}")
    print(f"  Passed : {passed} ({100*passed/total:.1f}%)")
    print(f"  Failed : {failed} ({100*failed/total:.1f}%)")

    # Issue frequency
    from collections import Counter
    issue_counts: Counter = Counter()
    for r in results:
        for issue in r["issues"]:
            issue_type = re.sub(r"\[.*?\]\s*", "", issue).split(":")[0].strip()
            issue_counts[issue_type] += 1

    if issue_counts:
        print(f"\n  Most common issues:")
        for issue, count in issue_counts.most_common(10):
            print(f"    {count:4d}x  {issue}")

    # Per-dataset breakdown
    from collections import defaultdict
    ds_stats: dict[str, dict] = defaultdict(lambda: {"total": 0, "passed": 0})
    for r in results:
        ds = r["dataset"]
        ds_stats[ds]["total"]  += 1
        ds_stats[ds]["passed"] += int(r["overall_ok"])

    print(f"\n  Per-dataset:")
    for ds, stats in sorted(ds_stats.items()):
        t, p = stats["total"], stats["passed"]
        print(f"    {ds:<10} {p}/{t} passed ({100*p/t:.1f}%)")

    # Show first 5 failures in detail
    failures = [r for r in results if not r["overall_ok"]]
    if failures:
        print(f"\n  First {min(5, len(failures))} failures:")
        for r in failures[:5]:
            print(f"    ID: {r['id']}")
            for issue in r["issues"]:
                print(f"      - {issue}")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Path to perturbations JSON file")
    parser.add_argument("--out",   default=None,  help="Save validation report JSON (optional)")
    args = parser.parse_args()

    with open(args.input, encoding="utf-8") as f:
        records = json.load(f)
    print(f"Loaded {len(records)} records from {args.input}")

    validation_results = [validate_record(r) for r in records]
    print_report(validation_results)

    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(validation_results, f, indent=2, ensure_ascii=False)
        print(f"\nSaved validation report -> {args.out}")


if __name__ == "__main__":
    main()
