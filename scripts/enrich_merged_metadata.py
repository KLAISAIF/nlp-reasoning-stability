"""
Enrich hq_perturbations_merged.json with category, level, and solution
from the two batch input files (claude_batch_0_49.json, gpt_batch_50_99.json).

Adds to each record:
  - category  : e.g. "Algebra", "Addition", "grade_school_math"
  - level     : e.g. "Level 3" (MATH only, else null)
  - solution  : full step-by-step solution string

Output: data/processed/hq_perturbations_merged_enriched.json
"""
import json
from pathlib import Path

ROOT      = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"

MERGED  = PROCESSED / "hq_perturbations_merged.json"
BATCH_C = PROCESSED / "claude_batch_0_49.json"
BATCH_G = PROCESSED / "gpt_batch_50_99.json"
OUT     = PROCESSED / "hq_perturbations_merged_enriched.json"


def load_batch(path: Path) -> dict:
    """Load a batch file and return id -> {category, level, solution} lookup."""
    with open(path, encoding="utf-8") as f:
        raw = json.load(f)
    lookup = {}
    for dataset_records in raw.values():
        for rec in dataset_records:
            lookup[rec["id"]] = {
                "category": rec.get("category") or None,
                "level":    rec.get("level") or None,
                "solution": rec.get("solution") or None,
            }
    return lookup


def main() -> None:
    print("Loading merged dataset...")
    with open(MERGED, encoding="utf-8") as f:
        records = json.load(f)
    print(f"  {len(records)} records")

    print("Loading metadata from batch files...")
    meta = {}
    meta.update(load_batch(BATCH_C))
    meta.update(load_batch(BATCH_G))
    print(f"  {len(meta)} metadata entries")

    enriched = 0
    missing  = []
    for rec in records:
        m = meta.get(rec["id"])
        if m:
            rec["category"] = m["category"]
            rec["level"]    = m["level"] if m["level"] not in (None, "None") else None
            rec["solution"] = m["solution"]
            enriched += 1
        else:
            rec["category"] = None
            rec["level"]    = None
            rec["solution"] = None
            missing.append(rec["id"])

    print(f"  Enriched: {enriched}/{len(records)}")
    if missing:
        print(f"  WARNING: no metadata for {len(missing)} records:")
        for mid in missing[:5]:
            print(f"    {mid}")

    # Summary stats
    from collections import Counter
    print("\nCategory distribution:")
    cats = Counter(r["category"] for r in records)
    for cat, n in cats.most_common():
        print(f"  {cat or 'None':<35} {n:>4}")

    print("\nMATH level distribution:")
    math_recs = [r for r in records if r["dataset"] == "math"]
    levels = Counter(r["level"] for r in math_recs)
    for lv, n in sorted(levels.items(), key=lambda x: (x[0] is None, x[0])):
        print(f"  {lv or 'None':<15} {n:>4}")

    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)
    print(f"\nSaved -> {OUT}")


if __name__ == "__main__":
    main()
