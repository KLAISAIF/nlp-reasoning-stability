import argparse
import json
import re
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = PROJECT_ROOT / "data" / "processed" / "unified_problems.jsonl"
DEFAULT_MATH_DIR = PROJECT_ROOT / "data" / "raw" / "competition_math"
DEFAULT_SVAMP_PATH = PROJECT_ROOT / "SVAMP-main" / "SVAMP.json"


def write_jsonl(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            count += 1
    return count


def clean_text(value):
    return re.sub(r"\s+", " ", str(value)).strip()


def extract_gsm8k_final_answer(answer):
    match = re.search(r"####\s*(.+?)\s*$", str(answer), flags=re.DOTALL)
    if match:
        return clean_text(match.group(1))
    return clean_text(answer)


def iter_gsm8k(gsm8k_dir, subsets):
    gsm8k_dir = Path(gsm8k_dir)
    for parquet_path in sorted(gsm8k_dir.glob("*/*.parquet")):
        subset = parquet_path.parent.name
        if subsets and subset not in subsets:
            continue
        split = parquet_path.name.split("-", 1)[0]
        frame = pd.read_parquet(parquet_path)

        missing = {"question", "answer"} - set(frame.columns)
        if missing:
            raise ValueError(f"{parquet_path} is missing columns: {sorted(missing)}")

        for idx, (_, row) in enumerate(frame.iterrows()):
            source_id = f"gsm8k_{subset}_{split}_{idx:08d}"
            full_answer = clean_text(row["answer"])
            yield {
                "id": source_id,
                "dataset": "gsm8k",
                "subset": subset,
                "split": split,
                "category": "grade_school_math",
                "level": None,
                "question": clean_text(row["question"]),
                "solution": full_answer,
                "answer": extract_gsm8k_final_answer(full_answer),
                "source_path": str(parquet_path.relative_to(PROJECT_ROOT)),
            }


def extract_math_final_answer(solution):
    text = str(solution)
    boxed = re.findall(r"\\boxed\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", text)
    if boxed:
        return clean_text(boxed[-1])

    answer_match = re.search(r"(?:answer is|answer:)\s*(.+?)(?:\.|$)", text, flags=re.I | re.S)
    if answer_match:
        return clean_text(answer_match.group(1))

    return clean_text(text.splitlines()[-1] if text.splitlines() else text)


def find_math_root(math_dir):
    math_dir = Path(math_dir)
    candidates = [
        math_dir,
        math_dir / "MATH",
        math_dir / "data",
        DEFAULT_MATH_DIR,
        PROJECT_ROOT / "MATH",
        PROJECT_ROOT / "math",
    ]
    candidates.extend(path.parents[2] for path in PROJECT_ROOT.glob("**/train/*/*.json"))

    for candidate in candidates:
        if (candidate / "train").exists() or (candidate / "test").exists():
            if list(candidate.glob("train/*/*.json")) or list(candidate.glob("test/*/*.json")):
                return candidate
    return math_dir


def iter_math_parquet(math_dir):
    math_dir = Path(math_dir)
    parquet_paths = sorted(math_dir.rglob("*.parquet"))
    if not parquet_paths:
        return

    for parquet_path in parquet_paths:
        frame = pd.read_parquet(parquet_path)
        missing = {"problem", "solution"} - set(frame.columns)
        if missing:
            continue

        for idx, (_, row) in enumerate(frame.iterrows()):
            category = row.get("type")
            level = row.get("level")
            source_id = f"math_parquet_{parquet_path.stem}_{idx:08d}"
            yield {
                "id": re.sub(r"[^A-Za-z0-9_]+", "_", source_id),
                "dataset": "math",
                "subset": "competition_math",
                "split": "all",
                "category": clean_text(category) if category is not None else "unknown",
                "level": clean_text(level) if level is not None else None,
                "question": clean_text(row["problem"]),
                "solution": clean_text(row["solution"]),
                "answer": extract_math_final_answer(row["solution"]),
                "source_path": str(parquet_path.relative_to(PROJECT_ROOT)),
            }


def iter_math(math_dir):
    math_dir = find_math_root(math_dir)
    yielded_any = False
    split_dirs = [path for path in (math_dir / "train", math_dir / "test") if path.exists()]
    for split_dir in split_dirs:
        split = split_dir.name
        for json_path in sorted(split_dir.glob("*/*.json")):
            with json_path.open("r", encoding="utf-8") as f:
                item = json.load(f)

            missing = {"problem", "solution"} - set(item)
            if missing:
                raise ValueError(f"{json_path} is missing fields: {sorted(missing)}")

            category = item.get("type") or json_path.parent.name
            level = item.get("level")
            source_id = "math_" + "_".join(json_path.relative_to(math_dir).with_suffix("").parts)
            yield {
                "id": re.sub(r"[^A-Za-z0-9_]+", "_", source_id),
                "dataset": "math",
                "subset": "main",
                "split": split,
                "category": clean_text(category),
                "level": clean_text(level) if level is not None else None,
                "question": clean_text(item["problem"]),
                "solution": clean_text(item["solution"]),
                "answer": extract_math_final_answer(item["solution"]),
                "source_path": str(json_path.relative_to(PROJECT_ROOT)),
            }
            yielded_any = True

    if yielded_any:
        return

    yield from iter_math_parquet(math_dir)


def format_svamp_answer(value):
    text = clean_text(value)
    if re.fullmatch(r"-?\d+\.0", text):
        return text[:-2]
    return text


def iter_svamp(svamp_path):
    svamp_path = Path(svamp_path)
    if not svamp_path.exists():
        return

    with svamp_path.open("r", encoding="utf-8") as f:
        items = json.load(f)

    for idx, item in enumerate(items):
        missing = {"Body", "Question", "Answer"} - set(item)
        if missing:
            raise ValueError(f"{svamp_path} row {idx} is missing fields: {sorted(missing)}")

        source_id = f"svamp_main_all_{idx:08d}"
        body = clean_text(item["Body"])
        question = clean_text(item["Question"])
        yield {
            "id": source_id,
            "dataset": "svamp",
            "subset": "main",
            "split": "all",
            "category": clean_text(item.get("Type", "arithmetic")),
            "level": None,
            "question": clean_text(f"{body}. {question}"),
            "solution": clean_text(item.get("Equation", "")),
            "answer": format_svamp_answer(item["Answer"]),
            "source_path": str(svamp_path.relative_to(PROJECT_ROOT)),
        }


def main():
    parser = argparse.ArgumentParser(description="Standardize GSM8K, MATH, and SVAMP into one JSONL schema.")
    parser.add_argument("--gsm8k-dir", default=PROJECT_ROOT / "gsm8k")
    parser.add_argument(
        "--gsm8k-subsets",
        nargs="+",
        default=["main"],
        help="GSM8K subsets to include. Use 'main socratic' to include both.",
    )
    parser.add_argument("--math-dir", default=DEFAULT_MATH_DIR)
    parser.add_argument("--svamp-path", default=DEFAULT_SVAMP_PATH)
    parser.add_argument("--output", default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    rows = []
    rows.extend(iter_gsm8k(args.gsm8k_dir, set(args.gsm8k_subsets)))
    rows.extend(iter_math(args.math_dir))
    rows.extend(iter_svamp(args.svamp_path))

    if not rows:
        raise SystemExit("No examples found. Check the dataset paths.")

    count = write_jsonl(Path(args.output), rows)
    datasets = sorted({row["dataset"] for row in rows})
    print(f"Wrote {count} unified examples to {args.output}")
    print(f"Datasets included: {', '.join(datasets)}")
    if "math" not in datasets:
        print("Note: MATH files were not found. Add JSON folders or parquet files to include MATH.")
    if "svamp" not in datasets:
        print("Note: SVAMP.json was not found. Add SVAMP-main/SVAMP.json to include SVAMP.")


if __name__ == "__main__":
    main()
