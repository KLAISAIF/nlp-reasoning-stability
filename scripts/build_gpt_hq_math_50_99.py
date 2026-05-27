import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

with open(ROOT / "data" / "processed" / "gpt_batch_50_99.json", encoding="utf-8") as f:
    batch = json.load(f)

records = []
for i, item in enumerate(batch["math"], start=50):
    original = item["question"].strip()
    records.append(
        {
            "id": item["id"],
            "source_index": i,
            "dataset": "math",
            "generated_by": "gpt-chat-manual",
            "gold_answer": str(item["answer"]),
            "original": original,
            "variants": {
                "II": original + " This problem is written on a standard contest worksheet.",
                "SR": "Determine the requested final answer. Use the following information without changing any equation or diagram: " + original,
                "PP": "Restated carefully with the same mathematical content: " + original + " Find the final value requested by the problem.",
                "EC": "In a contest-style math setting, solve this problem while preserving the given equations and diagrams exactly: " + original,
            },
            "quality": {
                "same_answer": True,
                "same_numbers": True,
                "notes": "Formula-sensitive MATH item; LaTeX/diagram content intentionally preserved exactly while framing is perturbed."
            },
        }
    )

out = ROOT / "data" / "processed" / "hq_perturbations_gpt.json"
existing = []
if out.exists():
    with open(out, encoding="utf-8") as f:
        existing = json.load(f)

by_id = {rec["id"]: rec for rec in existing}
for rec in records:
    by_id[rec["id"]] = rec

merged = [by_id[k] for k in sorted(by_id)]
with open(out, "w", encoding="utf-8") as f:
    json.dump(merged, f, indent=2, ensure_ascii=False)

print(f"Saved {len(records)} MATH records into {out}")
print(f"Total GPT records now: {len(merged)}")
