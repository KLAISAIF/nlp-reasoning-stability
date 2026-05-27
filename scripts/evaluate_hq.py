"""
Upgraded evaluator for HQ perturbation experiments.

Key improvements over evaluate.py:
  1. Re-extracts from the RAW response field, not the pre-extracted prediction.
     This means future extraction improvements work on already-collected data
     without spending another cent on API calls.
  2. Uses extract.is_correct() which handles nested LaTeX boxed, fractions,
     decimals, Hendrycks MATH equivalence, and Unicode minus.
  3. Detects truncation per provider (OpenAI/Anthropic/Gemini finish reasons).
  4. Reports rich metrics: per-dataset, per-perturbation, per-MATH-level,
     per-category, per-extraction-strategy, plus truncation rate and
     answer-flip-rate.

Inputs
------
--gold          : data/processed/hq_experiment_input.jsonl       (1451 rows)
--predictions   : results/hq/raw_outputs_<model>.json            (one model's outputs)
--output-dir    : where to write the evaluation report

The predictions file is the output of api_runner.py. Each row contains:
    id, input_id, model, variant, prompt, response, prediction, gold_answer, raw_response

`response` is the model's raw text. `raw_response` is the full provider JSON
(used for truncation detection).
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

# Force UTF-8 stdout on Windows
try:
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
except Exception:
    pass

# Local imports
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from extract import extract_answer, is_correct, is_truncated  # type: ignore  # noqa: E402


PROJECT_ROOT = SCRIPT_DIR.parent
DEFAULT_GOLD = PROJECT_ROOT / "data" / "processed" / "hq_experiment_input.jsonl"
DEFAULT_OUTPUT_DIR = PROJECT_ROOT / "results" / "hq" / "eval"


# ---------------------------------------------------------------------------
# I/O helpers
# ---------------------------------------------------------------------------

def read_jsonl(path: Path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                yield json.loads(line)


def read_json_array(path: Path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError(f"{path} must contain a JSON array (got {type(data).__name__}).")
    return data


def write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)


def write_jsonl(path: Path, rows) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


# ---------------------------------------------------------------------------
# Build per-row evaluation detail
# ---------------------------------------------------------------------------

def evaluate_row(pred_row: dict, gold_row: dict) -> dict:
    """Build a single detail record by re-extracting from the raw response."""
    raw_text       = pred_row.get("response", "") or ""
    raw_meta       = pred_row.get("raw_response")
    extracted, strategy = extract_answer(raw_text)
    correct, match_type = is_correct(
        gold=gold_row["gold_answer"],
        prediction=extracted,
        dataset=gold_row.get("dataset", ""),
    )
    truncated = is_truncated(raw_meta)

    return {
        "input_id":        pred_row["input_id"],
        "original_id":     gold_row["original_id"],
        "model":           pred_row.get("model", "unknown"),
        "dataset":         gold_row.get("dataset"),
        "category":        gold_row.get("category"),
        "level":           gold_row.get("level"),
        "perturbation":    gold_row["perturbation"],
        "gold_answer":     gold_row["gold_answer"],
        "raw_response":    raw_text,
        "extracted":       extracted,
        "extract_strategy": strategy,
        "correct":         correct,
        "match_type":      match_type,
        "truncated":       truncated,
        "response_chars":  len(raw_text),
    }


# ---------------------------------------------------------------------------
# Aggregation
# ---------------------------------------------------------------------------

def _accuracy(correct: int, total: int) -> dict:
    return {"total": total, "correct": correct,
            "accuracy": (correct / total) if total else 0.0}


def _pop_std(values: list[float]) -> float:
    if not values:
        return 0.0
    mean = sum(values) / len(values)
    return math.sqrt(sum((v - mean) ** 2 for v in values) / len(values))


def aggregate(details: list[dict]) -> dict:
    total = len(details)
    correct = sum(1 for r in details if r["correct"])

    # Per-dataset
    per_dataset_counts: dict[str, Counter] = defaultdict(lambda: Counter(total=0, correct=0))
    # Per-perturbation
    per_pert_counts: dict[str, Counter] = defaultdict(lambda: Counter(total=0, correct=0))
    # Per-MATH-level
    per_level_counts: dict[str, Counter] = defaultdict(lambda: Counter(total=0, correct=0))
    # Per-category
    per_category_counts: dict[str, Counter] = defaultdict(lambda: Counter(total=0, correct=0))
    # Per-(model, dataset, perturbation)
    fine_counts: dict[tuple, Counter] = defaultdict(lambda: Counter(total=0, correct=0))
    # Strategy + match-type usage
    strategy_counts: Counter = Counter()
    match_type_counts: Counter = Counter()
    # Truncation
    trunc_total = 0
    trunc_by_dataset: Counter = Counter()
    trunc_by_pert: Counter = Counter()
    # Length stats
    lengths: list[int] = []

    for r in details:
        ds   = r["dataset"]
        pert = r["perturbation"]
        lvl  = r.get("level")
        cat  = r.get("category")

        per_dataset_counts[ds]["total"] += 1
        per_dataset_counts[ds]["correct"] += int(r["correct"])
        per_pert_counts[pert]["total"] += 1
        per_pert_counts[pert]["correct"] += int(r["correct"])
        if lvl:
            per_level_counts[lvl]["total"] += 1
            per_level_counts[lvl]["correct"] += int(r["correct"])
        if cat:
            per_category_counts[cat]["total"] += 1
            per_category_counts[cat]["correct"] += int(r["correct"])

        key = (r["model"], ds, pert)
        fine_counts[key]["total"] += 1
        fine_counts[key]["correct"] += int(r["correct"])

        strategy_counts[r["extract_strategy"]] += 1
        match_type_counts[r["match_type"]] += 1

        if r["truncated"]:
            trunc_total += 1
            trunc_by_dataset[ds] += 1
            trunc_by_pert[pert] += 1
        lengths.append(r["response_chars"])

    # Nested model > dataset > perturbation accuracy
    fine_acc: dict[str, dict[str, dict[str, dict]]] = {}
    for (model, ds, pert), c in fine_counts.items():
        fine_acc.setdefault(model, {}).setdefault(ds, {})[pert] = _accuracy(c["correct"], c["total"])

    # Stability metrics + accuracy drop
    stability: dict[str, dict[str, dict]] = {}
    for model, ds_rows in fine_acc.items():
        stability[model] = {}
        for ds, pert_rows in ds_rows.items():
            orig_acc = pert_rows.get("original", {}).get("accuracy")
            accs = [m["accuracy"] for m in pert_rows.values()]
            drops = {}
            if orig_acc is not None:
                for pert, m in pert_rows.items():
                    if pert == "original":
                        continue
                    drops[pert] = round(orig_acc - m["accuracy"], 4)
            stability[model][ds] = {
                "original_accuracy": orig_acc,
                "accuracy_drop":     drops,
                "stability_score":   round(1.0 - _pop_std(accs), 4),
            }

    # Answer-flip rate (does perturbing change the predicted answer?)
    grouped: dict[tuple, dict] = defaultdict(dict)
    for r in details:
        key = (r["model"], r["dataset"], r["original_id"])
        # Use the extracted answer (post-normalization is too strict; keep raw extracted)
        grouped[key][r["perturbation"]] = r["extracted"]

    flip_counts: dict[tuple, Counter] = defaultdict(lambda: Counter(total=0, flipped=0))
    for (model, ds, _oid), preds in grouped.items():
        if "original" not in preds:
            continue
        orig_ans = preds["original"]
        for pert, ans in preds.items():
            if pert == "original":
                continue
            k = (model, ds, pert)
            flip_counts[k]["total"] += 1
            # Compare via normalized form to ignore trivial whitespace/case diffs
            from extract import normalize_for_comparison  # local to avoid top-level import cycle
            flipped = normalize_for_comparison(orig_ans) != normalize_for_comparison(ans)
            flip_counts[k]["flipped"] += int(flipped)

    flip_rate: dict[str, dict[str, dict[str, dict]]] = {}
    for (model, ds, pert), c in flip_counts.items():
        rate = (c["flipped"] / c["total"]) if c["total"] else 0.0
        flip_rate.setdefault(model, {}).setdefault(ds, {})[pert] = {
            "total": c["total"], "flipped": c["flipped"], "rate": round(rate, 4)
        }

    return {
        "overall": _accuracy(correct, total),
        "by_dataset":      {k: _accuracy(v["correct"], v["total"]) for k, v in sorted(per_dataset_counts.items())},
        "by_perturbation": {k: _accuracy(v["correct"], v["total"]) for k, v in sorted(per_pert_counts.items())},
        "by_math_level":   {k: _accuracy(v["correct"], v["total"]) for k, v in sorted(per_level_counts.items())},
        "by_category":     {k: _accuracy(v["correct"], v["total"]) for k, v in sorted(per_category_counts.items())},
        "by_model_dataset_perturbation": fine_acc,
        "stability_metrics": stability,
        "answer_flip_rate":  flip_rate,
        "extract_strategy_usage": dict(strategy_counts.most_common()),
        "match_type_usage":       dict(match_type_counts.most_common()),
        "truncation": {
            "total":         trunc_total,
            "rate":          round((trunc_total / total) if total else 0.0, 4),
            "by_dataset":    dict(trunc_by_dataset),
            "by_perturbation": dict(trunc_by_pert),
        },
        "response_length": {
            "n":      len(lengths),
            "avg":    round(sum(lengths) / len(lengths), 1) if lengths else 0,
            "min":    min(lengths) if lengths else 0,
            "max":    max(lengths) if lengths else 0,
            "p50":    sorted(lengths)[len(lengths) // 2] if lengths else 0,
            "p95":    sorted(lengths)[int(len(lengths) * 0.95)] if lengths else 0,
        },
    }


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    ap = argparse.ArgumentParser(description="HQ evaluator: re-extracts from raw responses.")
    ap.add_argument("--gold",        default=str(DEFAULT_GOLD))
    ap.add_argument("--predictions", required=True)
    ap.add_argument("--output-dir",  default=str(DEFAULT_OUTPUT_DIR))
    args = ap.parse_args()

    gold_by_id = {r["input_id"]: r for r in read_jsonl(Path(args.gold))}
    print(f"Loaded {len(gold_by_id)} gold rows from {args.gold}")

    pred_rows = read_json_array(Path(args.predictions))
    print(f"Loaded {len(pred_rows)} prediction rows from {args.predictions}")

    details = []
    missing_gold = 0
    for pr in pred_rows:
        gold = gold_by_id.get(pr["input_id"])
        if not gold:
            missing_gold += 1
            continue
        details.append(evaluate_row(pr, gold))

    if missing_gold:
        print(f"WARNING: {missing_gold} prediction rows had no matching gold record.")

    # Missing predictions (gold without corresponding prediction)
    pred_ids = {pr["input_id"] for pr in pred_rows}
    missing_preds = sorted(set(gold_by_id) - pred_ids)

    report = aggregate(details)
    report["coverage"] = {
        "gold_total":       len(gold_by_id),
        "predictions":      len(pred_rows),
        "evaluated":        len(details),
        "missing_predictions": len(missing_preds),
        "missing_prediction_ids_sample": missing_preds[:20],
    }

    out_dir = Path(args.output_dir)
    write_json(out_dir / "evaluation_report.json", report)
    write_jsonl(out_dir / "evaluation_details.jsonl", details)

    # Console summary
    print(f"\n=== Evaluation summary ===")
    print(f"Overall accuracy: {report['overall']['correct']}/{report['overall']['total']} "
          f"= {report['overall']['accuracy']:.2%}")
    print(f"\nBy dataset:")
    for ds, m in report["by_dataset"].items():
        print(f"  {ds:<10} {m['correct']:>4}/{m['total']:<4}  {m['accuracy']:.2%}")
    print(f"\nBy perturbation:")
    for pert, m in report["by_perturbation"].items():
        print(f"  {pert:<22} {m['correct']:>4}/{m['total']:<4}  {m['accuracy']:.2%}")
    print(f"\nTruncation: {report['truncation']['total']}/{len(details)} = {report['truncation']['rate']:.2%}")
    if report["truncation"]["total"]:
        print(f"  by dataset: {report['truncation']['by_dataset']}")
    print(f"\nExtraction strategy usage: {report['extract_strategy_usage']}")
    print(f"Match type usage:          {report['match_type_usage']}")
    print(f"\nWrote {out_dir / 'evaluation_report.json'}")
    print(f"Wrote {out_dir / 'evaluation_details.jsonl'}")


if __name__ == "__main__":
    main()
