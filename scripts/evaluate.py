import argparse
import json
import math
import re
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_GOLD = PROJECT_ROOT / "data" / "processed" / "experiment_input.jsonl"
DEFAULT_OUTPUT_DIR = PROJECT_ROOT / "data" / "outputs"


def read_jsonl(path):
    with Path(path).open("r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                yield json.loads(line)


def read_records(path):
    path = Path(path)
    if path.suffix.lower() == ".json":
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, list):
            yield from data
            return
        raise ValueError(f"{path} must contain a JSON array.")
    yield from read_jsonl(path)


def write_jsonl(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def normalize_answer(text):
    text = str(text)
    text = re.sub(r"\\boxed\{([^{}]+)\}", r"\1", text)
    text = text.replace(",", "")
    text = text.replace("$", "")
    text = re.sub(r"\\(?:left|right)", "", text)
    text = re.sub(r"\s+", " ", text).strip().lower()
    text = text.rstrip(".")
    return text


def extract_candidate_answer(text):
    text = str(text).strip()
    boxed = re.findall(r"\\boxed\{([^{}]+)\}", text)
    if boxed:
        return boxed[-1]

    final_patterns = [
        r"(?:final answer|answer)\s*(?:is|:)\s*(.+?)(?:\n|$)",
        r"####\s*(.+?)(?:\n|$)",
    ]
    for pattern in final_patterns:
        match = re.search(pattern, text, flags=re.I | re.S)
        if match:
            return match.group(1).strip()

    expression_text = text
    expression_text = re.sub(r"\\\((.*?)\\\)", r"\1", expression_text, flags=re.S)
    expression_text = re.sub(r"\\\[(.*?)\\\]", r"\1", expression_text, flags=re.S)
    expression_text = expression_text.strip()

    tuple_or_interval = re.findall(
        r"[\[\(]\s*-?\d+(?:\.\d+)?\s*,\s*-?\d+(?:\.\d+)?\s*[\]\)]",
        expression_text,
    )
    if tuple_or_interval:
        return tuple_or_interval[-1]

    if len(expression_text) <= 80 and re.search(r"[\[\](),]", expression_text):
        return expression_text

    numbers = re.findall(r"-?\d+(?:,\d{3})*(?:\.\d+)?", text)
    if numbers:
        return numbers[-1]

    return text.splitlines()[-1] if text.splitlines() else text


def to_decimal(text):
    candidate = normalize_answer(text)
    try:
        return Decimal(candidate)
    except InvalidOperation:
        return None


def is_correct(gold, prediction):
    gold_norm = normalize_answer(gold)
    pred_candidate = extract_candidate_answer(prediction)
    pred_norm = normalize_answer(pred_candidate)

    if gold_norm == pred_norm:
        return True, pred_candidate, "normalized_exact"

    gold_num = to_decimal(gold_norm)
    pred_num = to_decimal(pred_norm)
    if gold_num is not None and pred_num is not None and gold_num == pred_num:
        return True, pred_candidate, "numeric_exact"

    return False, pred_candidate, "incorrect"


def load_predictions(path):
    predictions = []
    for row in read_records(path):
        if "input_id" not in row or "prediction" not in row:
            raise ValueError("Each prediction row must contain input_id and prediction.")
        predictions.append(
            {
                "input_id": row["input_id"],
                "model": row.get("model", "unknown_model"),
                "prediction": row["prediction"],
                "confidence": row.get("confidence"),
            }
        )
    return predictions


def population_std(values):
    if not values:
        return 0.0
    mean = sum(values) / len(values)
    return math.sqrt(sum((value - mean) ** 2 for value in values) / len(values))


def summarize(details):
    total = len(details)
    correct = sum(1 for row in details if row["correct"])
    by_dataset = defaultdict(lambda: Counter(total=0, correct=0))
    by_perturbation = defaultdict(lambda: Counter(total=0, correct=0))
    by_model_dataset_perturbation = defaultdict(lambda: Counter(total=0, correct=0))

    for row in details:
        by_dataset[row["dataset"]]["total"] += 1
        by_dataset[row["dataset"]]["correct"] += int(row["correct"])
        by_perturbation[row["perturbation"]]["total"] += 1
        by_perturbation[row["perturbation"]]["correct"] += int(row["correct"])
        key = (row["model"], row["dataset"], row["perturbation"])
        by_model_dataset_perturbation[key]["total"] += 1
        by_model_dataset_perturbation[key]["correct"] += int(row["correct"])

    def finish(counter):
        total_value = counter["total"]
        correct_value = counter["correct"]
        return {
            "total": total_value,
            "correct": correct_value,
            "accuracy": correct_value / total_value if total_value else 0.0,
        }

    grouped_accuracy = {}
    for (model, dataset, perturbation), counter in by_model_dataset_perturbation.items():
        grouped_accuracy.setdefault(model, {}).setdefault(dataset, {})[perturbation] = finish(counter)

    stability = {}
    for model, dataset_rows in grouped_accuracy.items():
        stability[model] = {}
        for dataset, perturbation_rows in dataset_rows.items():
            original_acc = perturbation_rows.get("original", {}).get("accuracy")
            drops = {}
            accuracies = []
            for perturbation, metrics in sorted(perturbation_rows.items()):
                accuracies.append(metrics["accuracy"])
                if original_acc is not None and perturbation != "original":
                    drops[perturbation] = original_acc - metrics["accuracy"]

            stability[model][dataset] = {
                "accuracy_drop": drops,
                "reasoning_stability_score": 1.0 - population_std(accuracies),
            }

    answer_flip_rates = compute_answer_flip_rates(details)

    return {
        "total": total,
        "correct": correct,
        "accuracy": correct / total if total else 0.0,
        "by_dataset": {key: finish(value) for key, value in sorted(by_dataset.items())},
        "by_perturbation": {key: finish(value) for key, value in sorted(by_perturbation.items())},
        "by_model_dataset_perturbation": grouped_accuracy,
        "stability_metrics": stability,
        "answer_flip_rate": answer_flip_rates,
    }


def compute_answer_flip_rates(details):
    grouped = defaultdict(dict)
    for row in details:
        key = (row["model"], row["dataset"], row["original_id"])
        grouped[key][row["perturbation"]] = normalize_answer(row["extracted_prediction"])

    totals = defaultdict(lambda: Counter(total=0, flipped=0))
    for (model, dataset, _), predictions in grouped.items():
        if "original" not in predictions:
            continue
        original = predictions["original"]
        for perturbation, prediction in predictions.items():
            if perturbation == "original":
                continue
            key = (model, dataset, perturbation)
            totals[key]["total"] += 1
            totals[key]["flipped"] += int(prediction != original)

    result = {}
    for (model, dataset, perturbation), counter in totals.items():
        result.setdefault(model, {}).setdefault(dataset, {})[perturbation] = {
            "total": counter["total"],
            "flipped": counter["flipped"],
            "rate": counter["flipped"] / counter["total"] if counter["total"] else 0.0,
        }
    return result


def main():
    parser = argparse.ArgumentParser(description="Evaluate predictions against experiment_input.jsonl.")
    parser.add_argument("--gold", default=DEFAULT_GOLD)
    parser.add_argument("--predictions", required=True)
    parser.add_argument("--output-dir", default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()

    predictions = load_predictions(args.predictions)
    gold_by_id = {row["input_id"]: row for row in read_jsonl(args.gold)}
    details = []
    predicted_ids = {row["input_id"] for row in predictions}
    missing = sorted(set(gold_by_id) - predicted_ids)

    for prediction_row in predictions:
        input_id = prediction_row["input_id"]
        if input_id not in gold_by_id:
            continue
        gold = gold_by_id[input_id]

        correct, extracted, match_type = is_correct(gold["gold_answer"], prediction_row["prediction"])
        details.append(
            {
                "input_id": input_id,
                "model": prediction_row["model"],
                "original_id": gold["original_id"],
                "dataset": gold["dataset"],
                "split": gold["split"],
                "category": gold["category"],
                "perturbation": gold["perturbation"],
                "gold_answer": gold["gold_answer"],
                "prediction": prediction_row["prediction"],
                "confidence": prediction_row["confidence"],
                "extracted_prediction": extracted,
                "correct": correct,
                "match_type": match_type,
            }
        )

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    report = summarize(details)
    report["missing_predictions"] = len(missing)
    report["missing_prediction_ids"] = missing[:50]

    (output_dir / "evaluation_report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    write_jsonl(output_dir / "evaluation_details.jsonl", details)

    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
