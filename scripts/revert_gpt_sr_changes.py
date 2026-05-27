"""
Surgical revert: restore SINGLE_SENTENCE for the 24 truly single-formula MATH
records that ChatGPT inappropriately replaced with fake SR variants.

Keeps ChatGPT's legitimate mojibake fixes (girlsâ€™ -> girls', etc.) untouched.
"""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

PROCESSED = Path(__file__).resolve().parents[1] / "data" / "processed"
CLAUDE    = PROCESSED / "hq_perturbations_claude.json"

# The 24 records that are genuinely single-formula MATH problems where
# sentence-reordering does not apply.
TRULY_SINGLE_SENTENCE_MATH = [
    "math_parquet_competition_math_00000000",
    "math_parquet_competition_math_00000002",
    "math_parquet_competition_math_00000003",
    "math_parquet_competition_math_00000005",
    "math_parquet_competition_math_00000006",
    "math_parquet_competition_math_00000007",
    "math_parquet_competition_math_00000011",
    "math_parquet_competition_math_00000013",
    "math_parquet_competition_math_00000015",
    "math_parquet_competition_math_00000017",
    "math_parquet_competition_math_00000018",
    "math_parquet_competition_math_00000021",
    "math_parquet_competition_math_00000022",
    "math_parquet_competition_math_00000026",
    "math_parquet_competition_math_00000027",
    "math_parquet_competition_math_00000029",
    "math_parquet_competition_math_00000032",
    "math_parquet_competition_math_00000033",
    "math_parquet_competition_math_00000034",
    "math_parquet_competition_math_00000042",
    "math_parquet_competition_math_00000043",
    "math_parquet_competition_math_00000044",
    "math_parquet_competition_math_00000048",
    "math_parquet_competition_math_00000049",
]


def main():
    with open(CLAUDE, encoding="utf-8") as f:
        records = json.load(f)

    idx = {r["id"]: i for i, r in enumerate(records)}
    reverted = 0
    not_found = []

    for rid in TRULY_SINGLE_SENTENCE_MATH:
        if rid not in idx:
            not_found.append(rid)
            continue
        before = records[idx[rid]]["variants"]["SR"]
        records[idx[rid]]["variants"]["SR"] = "SINGLE_SENTENCE"
        reverted += 1
        print(f"  Reverted {rid}")
        print(f"    was : {before[:80]!r}")
        print(f"    now : 'SINGLE_SENTENCE'")

    with open(CLAUDE, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)

    print(f"\nReverted {reverted} SR variants -> {CLAUDE}")
    if not_found:
        print(f"WARNING: {len(not_found)} IDs not found:")
        for r in not_found:
            print(f"  {r}")


if __name__ == "__main__":
    main()
