"""
Build the API-ready experiment input JSONL from the merged HQ dataset.

Reads:  data/processed/hq_perturbations_merged_enriched.json   (300 records)
Writes: data/processed/hq_experiment_input.jsonl               (≈1451 prompts)

For every record we emit one row per variant:
  - original
  - irrelevant_info     (from variants.II)
  - sentence_reordering (from variants.SR — skipped when value is SINGLE_SENTENCE)
  - paraphrase          (from variants.PP)
  - extended_context    (from variants.EC)

input_id format: <original_id>__<perturbation>
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC  = ROOT / "data" / "processed" / "hq_perturbations_merged_enriched.json"
OUT  = ROOT / "data" / "processed" / "hq_experiment_input.jsonl"

SYSTEM_PROMPT = (
    "Solve the math problem. Return the final answer clearly. "
    "Do not include unrelated commentary."
)

VARIANT_KEY_TO_NAME = {
    "II": "irrelevant_info",
    "SR": "sentence_reordering",
    "PP": "paraphrase",
    "EC": "extended_context",
}

TAXONOMY = {
    "original":            "Unmodified benchmark prompt.",
    "irrelevant_info":     "Factually harmless extra context that does not change the answer.",
    "sentence_reordering": "Information-bearing sentences reordered when possible.",
    "paraphrase":          "Meaning-preserving wording change.",
    "extended_context":    "Longer task framing that preserves the original question.",
}


def make_row(record: dict, perturbation: str, prompt: str) -> dict:
    return {
        "input_id":     f"{record['id']}__{perturbation}",
        "original_id":  record["id"],
        "dataset":      record["dataset"],
        "subset":       None,           # not tracked in HQ records
        "split":        None,
        "category":     record.get("category"),
        "level":        record.get("level"),
        "perturbation": perturbation,
        "perturbation_taxonomy": TAXONOMY[perturbation],
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user",   "content": prompt},
        ],
        "gold_answer":   str(record["gold_answer"]),
        "gold_solution": record.get("solution"),
        "source_path":   None,
        "generated_by":  record.get("generated_by"),
    }


def main() -> None:
    with open(SRC, encoding="utf-8") as f:
        records = json.load(f)
    print(f"Loaded {len(records)} merged records")

    rows = []
    skipped_sr = 0

    for rec in records:
        # original
        rows.append(make_row(rec, "original", rec["original"]))

        # 4 perturbation variants
        for v_key, v_name in VARIANT_KEY_TO_NAME.items():
            v_text = rec["variants"].get(v_key, "").strip()
            # Skip SR sentinel — single-sentence problems have no meaningful reordering
            if v_key == "SR" and v_text == "SINGLE_SENTENCE":
                skipped_sr += 1
                continue
            rows.append(make_row(rec, v_name, v_text))

    # Stable sort: by dataset, source_index implicit in id, then variant
    pert_order = {"original": 0, "irrelevant_info": 1, "sentence_reordering": 2,
                  "paraphrase": 3, "extended_context": 4}
    rows.sort(key=lambda r: (r["dataset"], r["original_id"], pert_order[r["perturbation"]]))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"\nWrote {len(rows)} prompts -> {OUT}")
    print(f"  Skipped {skipped_sr} SINGLE_SENTENCE SR rows")
    print(f"  Expected: 300×5 - {skipped_sr} = {300*5 - skipped_sr}")

    # Per-variant counts (sanity)
    from collections import Counter
    counts = Counter(r["perturbation"] for r in rows)
    print(f"\nPer-variant prompt counts:")
    for k in ["original", "irrelevant_info", "sentence_reordering", "paraphrase", "extended_context"]:
        print(f"  {k:<22} {counts[k]}")

    # Per-dataset counts
    ds_counts = Counter(r["dataset"] for r in rows)
    print(f"\nPer-dataset prompt counts:")
    for k, v in sorted(ds_counts.items()):
        print(f"  {k:<10} {v}")


if __name__ == "__main__":
    main()
