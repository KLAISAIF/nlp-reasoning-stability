"""
Merge High-Quality Perturbations
Combines Claude's output (indices 0-49) and GPT's output (indices 50-99),
checks for duplicate IDs, and produces the final merged file.

Usage:
    python scripts/merge_perturbations.py
    python scripts/merge_perturbations.py --validate   # also run full validation
"""

import argparse
import json
from collections import Counter
from pathlib import Path

ROOT       = Path(__file__).resolve().parents[1]
IN_CLAUDE  = ROOT / "data" / "processed" / "hq_perturbations_claude.json"
IN_GPT     = ROOT / "data" / "processed" / "hq_perturbations_gpt.json"
OUT_MERGED = ROOT / "data" / "processed" / "hq_perturbations_merged.json"


def load(path: Path) -> list[dict]:
    if not path.exists():
        print(f"  WARNING: {path} not found — skipping")
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def merge() -> list[dict]:
    print("Loading Claude batch...")
    claude = load(IN_CLAUDE)
    print(f"  {len(claude)} records")

    print("Loading GPT batch...")
    gpt = load(IN_GPT)
    print(f"  {len(gpt)} records")

    combined = claude + gpt

    # Deduplication check
    id_counts = Counter(r["id"] for r in combined)
    duplicates = {id_: count for id_, count in id_counts.items() if count > 1}
    if duplicates:
        print(f"\n  WARNING: {len(duplicates)} duplicate IDs found:")
        for id_, count in list(duplicates.items())[:10]:
            print(f"    {id_} ({count}x)")
        # Keep first occurrence only
        seen = set()
        deduped = []
        for r in combined:
            if r["id"] not in seen:
                seen.add(r["id"])
                deduped.append(r)
        print(f"  After dedup: {len(deduped)} records")
        combined = deduped
    else:
        print(f"\n  No duplicate IDs. Total: {len(combined)} records")

    # Sort by dataset then source_index for reproducibility
    dataset_order = {"gsm8k": 0, "math": 1, "svamp": 2}
    combined.sort(key=lambda r: (dataset_order.get(r.get("dataset", ""), 9), r.get("source_index", 0)))

    return combined


def print_summary(records: list[dict]) -> None:
    print(f"\n{'='*55}")
    print(f"MERGED SUMMARY — {len(records)} records")
    print(f"{'='*55}")
    from collections import defaultdict
    stats = defaultdict(lambda: {"total": 0, "claude": 0, "gpt": 0})
    for r in records:
        ds = r.get("dataset", "unknown")
        gb = r.get("generated_by", "unknown")
        stats[ds]["total"] += 1
        if "claude" in gb.lower():
            stats[ds]["claude"] += 1
        elif "gpt" in gb.lower():
            stats[ds]["gpt"] += 1

    print(f"  {'Dataset':<12} {'Total':>6} {'Claude':>8} {'GPT':>8}")
    print(f"  {'-'*38}")
    for ds in sorted(stats):
        s = stats[ds]
        print(f"  {ds:<12} {s['total']:>6} {s['claude']:>8} {s['gpt']:>8}")

    total_variants = len(records) * 4
    print(f"\n  Total perturbation variants : {total_variants}")
    print(f"  Prompts per model (orig+4)  : {len(records) * 5}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--validate", action="store_true",
                        help="Run full validation after merging")
    args = parser.parse_args()

    records = merge()
    if not records:
        print("Nothing to merge. Run the generators first.")
        return

    OUT_MERGED.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_MERGED, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)
    print(f"\nSaved -> {OUT_MERGED}")

    print_summary(records)

    if args.validate:
        print("\nRunning full validation...")
        import subprocess, sys
        subprocess.run([
            sys.executable,
            str(ROOT / "scripts" / "validate_perturbations_hq.py"),
            "--input", str(OUT_MERGED),
            "--out",   str(ROOT / "data" / "processed" / "hq_validation_report.json"),
        ])


if __name__ == "__main__":
    main()
