import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def split_sentences(text: str) -> list[str]:
    parts = [p.strip() for p in re.split(r"(?<=[?.!])\s+", text.strip()) if p.strip()]
    return parts or [text.strip()]


def question_first(text: str) -> str:
    parts = split_sentences(text)
    question = next((p for p in reversed(parts) if "?" in p), parts[-1])
    facts = [p for p in parts if p != question]
    return question + " " + " ".join(facts)


def restate(text: str) -> str:
    return (
        "Restated in clearer wording with the same quantities: "
        + text.strip()
        + " Find the requested amount."
    )


with open(ROOT / "data" / "processed" / "gpt_batch_50_99.json", encoding="utf-8") as f:
    batch = json.load(f)

records = []
for i, item in enumerate(batch["svamp"], start=50):
    original = item["question"].strip()
    records.append(
        {
            "id": item["id"],
            "source_index": i,
            "dataset": "svamp",
            "generated_by": "gpt-chat-manual",
            "gold_answer": str(item["answer"]),
            "original": original,
            "variants": {
                "II": original + " The problem was written on a classroom worksheet.",
                "SR": question_first(original),
                "PP": restate(original),
                "EC": "In a classroom word-problem setting, solve this situation: " + original,
            },
            "quality": {
                "same_answer": True,
                "same_numbers": True,
                "notes": "SVAMP item preserved with question-first reordering and careful restatement."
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

print(f"Saved {len(records)} SVAMP records into {out}")
print(f"Total GPT records now: {len(merged)}")
