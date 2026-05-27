"""
Build the unified Milestone 3 comparison summary — combines all 3 models'
evaluation reports into a single structured summary suitable for figures,
tables, and the journal.

Writes:
  milestone3/comparison_summary.json   (machine-readable)
  milestone3/comparison_tables.md      (human-readable tables for the report)
"""
import json
import math
import sys
from pathlib import Path
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[1]
EVAL_DIR = ROOT / "results" / "hq"
OUT_DIR = ROOT / "milestone3"
OUT_DIR.mkdir(parents=True, exist_ok=True)

MODELS = [
    ("gpt4o",  "GPT-4o",                "OpenAI"),
    ("claude", "Claude Sonnet 4.6",     "Anthropic"),
    ("gemini", "Gemini 2.5 Flash",      "Google"),
]


def load_eval(tag: str) -> dict:
    with open(EVAL_DIR / f"eval_{tag}" / "evaluation_report.json", encoding="utf-8") as f:
        return json.load(f)


def load_details(tag: str) -> list:
    out = []
    with open(EVAL_DIR / f"eval_{tag}" / "evaluation_details.jsonl", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                out.append(json.loads(line))
    return out


def pct(n, d):
    return round(100 * n / d, 2) if d else 0.0


def main():
    summary = {"models": {}, "datasets": ["gsm8k", "math", "svamp"],
               "perturbations": ["original", "irrelevant_info", "sentence_reordering",
                                  "paraphrase", "extended_context"]}

    for tag, display, provider in MODELS:
        ev = load_eval(tag)
        det = load_details(tag)

        # Overall
        summary["models"][tag] = {
            "display":  display,
            "provider": provider,
            "overall":  ev["overall"],
            "by_dataset":      ev["by_dataset"],
            "by_perturbation": ev["by_perturbation"],
            "by_math_level":   ev["by_math_level"],
            "by_category":     ev["by_category"],
            "truncation":      ev["truncation"],
            "match_type_usage":      ev["match_type_usage"],
            "extract_strategy_usage": ev["extract_strategy_usage"],
        }

        # Per (dataset × perturbation) accuracy
        dxp = {}
        for r in det:
            ds, p = r["dataset"], r["perturbation"]
            dxp.setdefault(ds, {}).setdefault(p, {"total": 0, "correct": 0})
            dxp[ds][p]["total"] += 1
            dxp[ds][p]["correct"] += int(r["correct"])
        for ds, perts in dxp.items():
            for p, c in perts.items():
                c["accuracy"] = round(c["correct"]/c["total"], 4) if c["total"] else 0
        summary["models"][tag]["by_dataset_perturbation"] = dxp

        # Accuracy drop (AD) per dataset per perturbation = orig - perturbed
        ad = {}
        for ds, perts in dxp.items():
            if "original" not in perts:
                continue
            orig_acc = perts["original"]["accuracy"]
            ad[ds] = {"original_accuracy": round(orig_acc, 4)}
            for p in ["irrelevant_info", "sentence_reordering", "paraphrase", "extended_context"]:
                if p in perts:
                    ad[ds][p] = round(orig_acc - perts[p]["accuracy"], 4)
        summary["models"][tag]["accuracy_drop"] = ad

        # RSS = 1 - population std of accuracies across all variants for that dataset
        rss = {}
        for ds, perts in dxp.items():
            accs = [perts[p]["accuracy"] for p in perts]
            mean = sum(accs)/len(accs)
            std  = math.sqrt(sum((a-mean)**2 for a in accs)/len(accs))
            rss[ds] = round(1.0 - std, 4)
        summary["models"][tag]["rss"] = rss
        summary["models"][tag]["rss_avg"] = round(sum(rss.values())/len(rss), 4)

        # Answer flip rate: % of (original_id, perturbation) pairs where extracted answer
        # differs from the original prompt's extracted answer
        from collections import defaultdict
        sys.path.insert(0, str(ROOT / "scripts"))
        from extract import normalize_for_comparison  # noqa: E402
        grouped = defaultdict(dict)
        for r in det:
            key = (r["dataset"], r["original_id"])
            grouped[key][r["perturbation"]] = r["extracted"]
        flip = defaultdict(lambda: defaultdict(lambda: {"total": 0, "flipped": 0}))
        for (ds, _), preds in grouped.items():
            if "original" not in preds:
                continue
            orig_norm = normalize_for_comparison(preds["original"])
            for p, val in preds.items():
                if p == "original":
                    continue
                flip[ds][p]["total"] += 1
                if normalize_for_comparison(val) != orig_norm:
                    flip[ds][p]["flipped"] += 1
        flip_clean = {}
        for ds, perts in flip.items():
            flip_clean[ds] = {}
            for p, c in perts.items():
                flip_clean[ds][p] = {
                    "total":   c["total"],
                    "flipped": c["flipped"],
                    "rate":    round(c["flipped"]/c["total"], 4) if c["total"] else 0
                }
        summary["models"][tag]["flip_rate"] = flip_clean

    # ── Save machine-readable JSON ──
    out_json = OUT_DIR / "comparison_summary.json"
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    print(f"Wrote {out_json}")

    # ── Markdown tables for the report ──
    md = []
    md.append("# Milestone 3 — Comparison Tables\n")
    md.append(f"_Generated from {EVAL_DIR}_\n\n")

    md.append("## Overall accuracy by model and dataset\n")
    md.append("| Model | Overall | GSM8K | MATH | SVAMP | Truncation |")
    md.append("|---|---|---|---|---|---|")
    for tag, display, _ in MODELS:
        m = summary["models"][tag]
        md.append(f"| **{display}** | {m['overall']['accuracy']:.2%} | "
                  f"{m['by_dataset']['gsm8k']['accuracy']:.2%} | "
                  f"{m['by_dataset']['math']['accuracy']:.2%} | "
                  f"{m['by_dataset']['svamp']['accuracy']:.2%} | "
                  f"{m['truncation']['rate']:.2%} |")
    md.append("")

    md.append("## Accuracy by perturbation (overall, all datasets combined)\n")
    md.append("| Perturbation | GPT-4o | Claude | Gemini |")
    md.append("|---|---|---|---|")
    for p in summary["perturbations"]:
        cells = []
        for tag, _, _ in MODELS:
            acc = summary["models"][tag]["by_perturbation"].get(p, {}).get("accuracy", 0)
            cells.append(f"{acc:.2%}")
        md.append(f"| {p} | {cells[0]} | {cells[1]} | {cells[2]} |")
    md.append("")

    md.append("## Per-model: dataset × perturbation accuracy + RSS\n")
    for tag, display, _ in MODELS:
        md.append(f"### {display}\n")
        m = summary["models"][tag]
        md.append("| Dataset | Original | Irrel. Info | Reordering | Paraphrase | Ext. Context | RSS |")
        md.append("|---|---|---|---|---|---|---|")
        for ds in ["gsm8k", "math", "svamp"]:
            perts = m["by_dataset_perturbation"][ds]
            row = [f"**{ds.upper()}**"]
            for p in ["original", "irrelevant_info", "sentence_reordering",
                      "paraphrase", "extended_context"]:
                v = perts.get(p, {}).get("accuracy")
                row.append(f"{v:.2%}" if v is not None else "—")
            row.append(f"{m['rss'][ds]:.4f}")
            md.append("| " + " | ".join(row) + " |")
        md.append(f"\n**Avg RSS: {m['rss_avg']:.4f}**\n")

    md.append("## Accuracy Drop (AD) per model — positive = perturbation hurt accuracy\n")
    for tag, display, _ in MODELS:
        md.append(f"### {display}\n")
        m = summary["models"][tag]
        md.append("| Dataset | Orig ACC | Irrel. Info | Reordering | Paraphrase | Ext. Context |")
        md.append("|---|---|---|---|---|---|")
        for ds in ["gsm8k", "math", "svamp"]:
            ad = m["accuracy_drop"][ds]
            row = [f"**{ds.upper()}**", f"{ad['original_accuracy']:.2%}"]
            for p in ["irrelevant_info", "sentence_reordering", "paraphrase", "extended_context"]:
                v = ad.get(p, 0)
                sign = "+" if v >= 0 else ""
                row.append(f"{sign}{100*v:.2f}pp")
            md.append("| " + " | ".join(row) + " |")
        md.append("")

    md.append("## Answer flip rate per model — % of perturbed prompts where answer changed\n")
    for tag, display, _ in MODELS:
        md.append(f"### {display}\n")
        m = summary["models"][tag]
        md.append("| Dataset | Irrel. Info | Reordering | Paraphrase | Ext. Context |")
        md.append("|---|---|---|---|---|")
        for ds in ["gsm8k", "math", "svamp"]:
            row = [f"**{ds.upper()}**"]
            for p in ["irrelevant_info", "sentence_reordering", "paraphrase", "extended_context"]:
                fr = m["flip_rate"].get(ds, {}).get(p)
                if fr:
                    row.append(f"{fr['rate']:.2%}")
                else:
                    row.append("—")
            md.append("| " + " | ".join(row) + " |")
        md.append("")

    md.append("## MATH level breakdown\n")
    md.append("| MATH Level | GPT-4o | Claude | Gemini |")
    md.append("|---|---|---|---|")
    levels = sorted(set().union(*(summary["models"][t]["by_math_level"].keys() for t,_,_ in MODELS)))
    for lvl in levels:
        cells = [lvl]
        for tag, _, _ in MODELS:
            v = summary["models"][tag]["by_math_level"].get(lvl)
            cells.append(f"{v['accuracy']:.2%} ({v['correct']}/{v['total']})" if v else "—")
        md.append("| " + " | ".join(cells) + " |")
    md.append("")

    out_md = OUT_DIR / "comparison_tables.md"
    out_md.write_text("\n".join(md), encoding="utf-8")
    print(f"Wrote {out_md}")
    print("\nPreview:")
    print("\n".join(md[:30]))


if __name__ == "__main__":
    main()
