import argparse
import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = PROJECT_ROOT / "data" / "processed" / "perturbations.jsonl"
DEFAULT_OUTPUT = PROJECT_ROOT / "data" / "processed" / "experiment_input.jsonl"


SYSTEM_PROMPT = (
    "Solve the math problem. Return the final answer clearly. "
    "Do not include unrelated commentary."
)


def read_jsonl(path):
    with Path(path).open("r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                yield json.loads(line)


def write_jsonl(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            count += 1
    return count


def to_experiment_row(row):
    return {
        "input_id": row["input_id"],
        "original_id": row["original_id"],
        "dataset": row["dataset"],
        "subset": row["subset"],
        "split": row["split"],
        "category": row["category"],
        "level": row["level"],
        "perturbation": row["perturbation"],
        "perturbation_taxonomy": {
            "original": "Unmodified benchmark prompt.",
            "irrelevant_info": "Factually harmless extra context that does not change the answer.",
            "sentence_reordering": "Information-bearing sentences reordered when possible.",
            "paraphrase": "Meaning-preserving wording change.",
            "extended_context": "Longer task framing that preserves the original question.",
        }.get(row["perturbation"]),
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": row["prompt"]},
        ],
        "gold_answer": row["answer"],
        "gold_solution": row["solution"],
        "source_path": row["source_path"],
    }


def main():
    parser = argparse.ArgumentParser(description="Create the full model/API experiment input JSONL.")
    parser.add_argument("--input", default=DEFAULT_INPUT)
    parser.add_argument("--output", default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    rows = (to_experiment_row(row) for row in read_jsonl(args.input))
    count = write_jsonl(Path(args.output), rows)
    print(f"Wrote {count} experiment inputs to {args.output}")


if __name__ == "__main__":
    main()
