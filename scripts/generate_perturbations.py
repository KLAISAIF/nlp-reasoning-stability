import argparse
import json
import random
import re
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = PROJECT_ROOT / "data" / "processed" / "unified_problems.jsonl"
DEFAULT_OUTPUT = PROJECT_ROOT / "data" / "processed" / "perturbations.jsonl"


IRRELEVANT_CONTEXT = {
    "gsm8k": [
        "The problem was written for a classroom worksheet.",
        "All quantities are given in ordinary base-ten notation.",
        "The student solving this problem has a pencil and paper available.",
    ],
    "svamp": [
        "The problem was adapted from an arithmetic word-problem benchmark.",
        "All numbers in the story use ordinary base-ten notation.",
        "Only the quantities stated in the story are needed to solve the problem.",
    ],
    "math": [
        "This problem appears in a mathematics practice set.",
        "Standard mathematical notation is used throughout the problem.",
        "Assume conventional definitions unless the problem states otherwise.",
    ],
}

EXTENDED_CONTEXT = {
    "gsm8k": (
        "Read the following word problem carefully. Some details describe a simple real-world "
        "situation, but only the quantities in the question determine the answer."
    ),
    "svamp": (
        "Read the following arithmetic word problem carefully. The story context is included "
        "only to define the quantities needed for the final answer."
    ),
    "math": (
        "Read the following mathematics problem carefully. Use standard algebraic and arithmetic "
        "reasoning, and keep the original question unchanged."
    ),
}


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


def normalize_spacing(text):
    return re.sub(r"\s+", " ", text).strip()


def shuffle_sentences(text, rng):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    if len(parts) < 2:
        return text
    if len(parts) == 2:
        return " ".join([parts[-1], "Relevant information:", parts[0]])
    middle = parts[1:-1]
    rng.shuffle(middle)
    reordered = " ".join([parts[0], *middle, parts[-1]])
    if reordered == text:
        return " ".join([parts[-1], "Relevant information:", *parts[:-1]])
    return reordered


def reorder_sentences(row, rng):
    text = row["question"]
    if row["dataset"] == "math" and ("\\" in text or "$" in text):
        return text
    return shuffle_sentences(text, rng)


def add_irrelevant_info(row, rng):
    choices = IRRELEVANT_CONTEXT.get(row["dataset"], IRRELEVANT_CONTEXT["math"])
    return normalize_spacing(rng.choice(choices) + " " + row["question"])


def paraphrase_lightly(text):
    replacements = [
        (r"\bWhat is\b", "Determine"),
        (r"\bHow many\b", "What number of"),
        (r"\bfind\b", "determine"),
        (r"\bcalculate\b", "compute"),
        (r"\bIf\b", "Suppose"),
    ]
    updated = text
    for pattern, replacement in replacements:
        updated = re.sub(pattern, replacement, updated, flags=re.I)
    if updated == text:
        updated = "Using the same information, solve this problem: " + text
    return normalize_spacing(updated)


def add_extended_context(row):
    context = EXTENDED_CONTEXT.get(row["dataset"], EXTENDED_CONTEXT["math"])
    return normalize_spacing(context + " Problem: " + row["question"])


PERTURBATIONS = {
    "original": lambda row, rng: row["question"],
    "irrelevant_info": lambda row, rng: add_irrelevant_info(row, rng),
    "sentence_reordering": lambda row, rng: reorder_sentences(row, rng),
    "paraphrase": lambda row, rng: paraphrase_lightly(row["question"]),
    "extended_context": lambda row, rng: add_extended_context(row),
}


def build_variant(row, perturbation, text):
    variant = dict(row)
    variant["input_id"] = f"{row['id']}__{perturbation}"
    variant["original_id"] = row["id"]
    variant["perturbation"] = perturbation
    variant["prompt"] = text
    return variant


def main():
    parser = argparse.ArgumentParser(description="Create perturbed prompt variants.")
    parser.add_argument("--input", default=DEFAULT_INPUT)
    parser.add_argument("--output", default=DEFAULT_OUTPUT)
    parser.add_argument("--seed", type=int, default=13)
    parser.add_argument(
        "--types",
        nargs="+",
        default=list(PERTURBATIONS),
        choices=list(PERTURBATIONS),
        help="Perturbation names to generate.",
    )
    args = parser.parse_args()

    rng = random.Random(args.seed)
    rows = []
    for row in read_jsonl(args.input):
        for name in args.types:
            prompt = PERTURBATIONS[name](row, rng)
            rows.append(build_variant(row, name, prompt))

    count = write_jsonl(Path(args.output), rows)
    print(f"Wrote {count} perturbed examples to {args.output}")


if __name__ == "__main__":
    main()
