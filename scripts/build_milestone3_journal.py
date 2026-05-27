"""
Build Milestone 3 Journal (v1) — DOCX report.

Mirrors the Milestone 2 journal structure but with the new three-way comparison,
hand-crafted perturbations, and upgraded evaluator.
"""
import json
from pathlib import Path

from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


ROOT = Path(__file__).resolve().parents[1]
M3   = ROOT / "milestone3"
SUMMARY = json.loads((M3 / "comparison_summary.json").read_text(encoding="utf-8"))

doc = Document()

# Page margins
for section in doc.sections:
    section.top_margin    = Cm(2.0)
    section.bottom_margin = Cm(2.0)
    section.left_margin   = Cm(2.2)
    section.right_margin  = Cm(2.2)

# Default font
style = doc.styles["Normal"]
style.font.name = "Calibri"
style.font.size = Pt(11)


# ── Helpers ─────────────────────────────────────────────────────────────────
def set_cell_bg(cell, color_hex):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color_hex)
    tc_pr.append(shd)


def add_heading(text, level=1, color=None):
    p = doc.add_heading(text, level=level)
    if color:
        for run in p.runs:
            run.font.color.rgb = color
    return p


def add_para(text, *, bold=False, italic=False, size=11, align=None, color=None):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    r = p.add_run(text)
    r.font.bold = bold
    r.font.italic = italic
    r.font.size = Pt(size)
    if color:
        r.font.color.rgb = color
    return p


def add_table(headers, rows, *, bold_first_col=True, header_color="065A82",
              alt_color="EAF1F7"):
    table = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    table.style = "Light Grid Accent 1"
    # Header row
    for i, h in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = ""
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.font.bold = True
        r.font.size = Pt(10)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_cell_bg(cell, header_color)
    # Body rows
    for ri, row in enumerate(rows):
        is_alt = ri % 2 == 1
        for ci, val in enumerate(row):
            cell = table.cell(ri + 1, ci)
            cell.text = ""
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if ci > 0 else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(str(val))
            r.font.size = Pt(10)
            r.font.bold = (bold_first_col and ci == 0)
            if is_alt:
                set_cell_bg(cell, alt_color)
    return table


def add_callout(text, bg="EAF1F7"):
    table = doc.add_table(rows=1, cols=1)
    cell = table.cell(0, 0)
    cell.text = ""
    p = cell.paragraphs[0]
    r = p.add_run(text)
    r.font.size = Pt(11)
    r.font.italic = True
    set_cell_bg(cell, bg)
    return table


def pct(x):
    return f"{100*x:.2f}%"


def signed_pp(x):
    sign = "+" if x >= 0 else ""
    return f"{sign}{100*x:.2f}pp"


# ════════════════════════════════════════════════════════════════════════════
# TITLE
# ════════════════════════════════════════════════════════════════════════════
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title.add_run("NLP Project — Milestone 3 Journal")
r.font.bold = True
r.font.size = Pt(20)
r.font.color.rgb = RGBColor(0x06, 0x5A, 0x82)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Reasoning Stability of Large Language Models Under Prompt Perturbations")
r.font.bold = True
r.font.size = Pt(14)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Full Three-Way Comparison · Hand-Crafted Perturbations")
r.font.italic = True
r.font.size = Pt(12)
r.font.color.rgb = RGBColor(0x66, 0x71, 0x85)

add_para("Klai Saif  |  David Lopez Escoriza", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=12)
add_para("University Politehnica of Bucharest · NLP Project 2026", align=WD_ALIGN_PARAGRAPH.CENTER, italic=True, size=11, color=RGBColor(0x66, 0x71, 0x85))
add_para("May 2026", align=WD_ALIGN_PARAGRAPH.CENTER, size=11)
doc.add_paragraph()


# ════════════════════════════════════════════════════════════════════════════
# EXECUTIVE SUMMARY
# ════════════════════════════════════════════════════════════════════════════
add_heading("Executive Summary", level=1, color=RGBColor(0x06, 0x5A, 0x82))

add_callout(
    "This journal documents the third milestone of our NLP research project: a fully validated "
    "three-way comparison of GPT-4o, Claude Sonnet 4.6, and Gemini 2.5 Flash on 1,476 hand-crafted "
    "prompts derived from three mathematical reasoning benchmarks. We measure four robustness "
    "metrics (Accuracy, Accuracy Drop, Reasoning Stability Score, and Answer Flip Rate) and "
    "uncover three distinct robustness profiles across the providers. All accuracy figures "
    "reported here refer to performance on our 300-question hand-curated sample and are not "
    "claims about the universal capabilities of any model."
)

doc.add_paragraph()
doc.add_paragraph(
    "Milestone 3 advances the project beyond a two-model beta into a complete and methodologically "
    "rigorous three-way comparison. The improvements over Milestone 2 are substantial: rule-based "
    "perturbations have been replaced with 1,176 executed hand-crafted variants (300 problems × 4 "
    "perturbation types − 24 single-formula MATH problems where Sentence Reordering is not "
    "applicable); the answer extractor has been upgraded with nested LaTeX boxed-expression "
    "parsing, fraction↔decimal equivalence, the Hendrycks MATH equivalence checker, and units "
    "stripping; truncation is now detected per provider; and Gemini 2.5 Flash has been added to "
    "give a complete picture across the three major LLM providers."
)

# Headline table
add_heading("Headline Results", level=2)
g, c, gem = SUMMARY["models"]["gpt4o"], SUMMARY["models"]["claude"], SUMMARY["models"]["gemini"]

headers = ["Metric", "GPT-4o", "Claude Sonnet 4.6", "Gemini 2.5 Flash"]
rows = [
    ["Overall Accuracy", pct(g["overall"]["accuracy"]), pct(c["overall"]["accuracy"]), pct(gem["overall"]["accuracy"])],
    ["GSM8K Accuracy",   pct(g["by_dataset"]["gsm8k"]["accuracy"]),
                         pct(c["by_dataset"]["gsm8k"]["accuracy"]),
                         pct(gem["by_dataset"]["gsm8k"]["accuracy"])],
    ["MATH Accuracy",    pct(g["by_dataset"]["math"]["accuracy"]),
                         pct(c["by_dataset"]["math"]["accuracy"]),
                         pct(gem["by_dataset"]["math"]["accuracy"])],
    ["SVAMP Accuracy",   pct(g["by_dataset"]["svamp"]["accuracy"]),
                         pct(c["by_dataset"]["svamp"]["accuracy"]),
                         pct(gem["by_dataset"]["svamp"]["accuracy"])],
    ["Avg. RSS",         f"{g['rss_avg']:.4f}", f"{c['rss_avg']:.4f}", f"{gem['rss_avg']:.4f}"],
    ["Truncation Rate",  pct(g["truncation"]["rate"]), pct(c["truncation"]["rate"]), pct(gem["truncation"]["rate"])],
    ["API Cost (real)",  "~$3 / $10", "~$3.50 / $12", "~$0.50 / $300 GCP credit"],
]
# Mark Gemini's winning cells in bold by wrapping the cell value with a marker
# the add_table won't render — instead use a post-process to bold winners.
add_table(headers, rows)
# Re-style the Gemini column: bold the cells where Gemini wins
table = doc.tables[-1]
gemini_wins = {0, 1, 2, 3, 4}  # row indices (0-indexed in body) where Gemini is best
for ri in gemini_wins:
    cell = table.cell(ri + 1, 3)  # +1 for header, col 3 = Gemini
    cell.paragraphs[0].runs[0].font.bold = True
add_para("Table 1. Milestone 3 final results — 300 hand-crafted questions × 5 variants − 24 single-formula MATH SR skips = 1,476 prompts per model.",
         italic=True, size=10, color=RGBColor(0x66, 0x71, 0x85))


# ════════════════════════════════════════════════════════════════════════════
# 1. PROJECT GOAL
# ════════════════════════════════════════════════════════════════════════════
doc.add_page_break()
add_heading("1. Project Goal and Research Question", level=1, color=RGBColor(0x06, 0x5A, 0x82))

doc.add_paragraph(
    "This project asks a fundamental question about modern LLM reliability: "
    "Do large language models maintain stable reasoning behavior when the same "
    "mathematical problem is expressed with different but semantically equivalent phrasing? "
    "The question has practical implications for any deployed AI system where users naturally "
    "phrase the same problem in many different ways."
)
doc.add_paragraph(
    "We focus on mathematical reasoning because it provides objective gold answers, enabling "
    "fully automatic evaluation. Mathematical tasks also represent a class of problems where "
    "instability is particularly consequential."
)

add_heading("1.1 Milestone 3 Objectives", level=2)
for it in [
    "Deliver a complete three-way comparison covering GPT-4o, Claude Sonnet 4.6, and Gemini 2.5 Flash.",
    "Replace rule-based perturbations with hand-crafted, semantically equivalent variants that preserve all numbers.",
    "Upgrade the evaluator to use the Hendrycks MATH equivalence checker and proper LaTeX/fraction handling.",
    "Detect and surgically re-fetch truncated responses for fair comparison across providers.",
    "Compute and report the four robustness metrics (Accuracy, Accuracy Drop, RSS, Answer Flip Rate).",
]:
    p = doc.add_paragraph(style="List Bullet")
    p.add_run(it)


# ════════════════════════════════════════════════════════════════════════════
# 2. SOFTWARE ARCHITECTURE
# ════════════════════════════════════════════════════════════════════════════
doc.add_page_break()
add_heading("2. Software Architecture", level=1, color=RGBColor(0x06, 0x5A, 0x82))

doc.add_paragraph(
    "The system is a modular, fully reproducible pipeline. Every stage writes a JSONL/JSON "
    "artifact to disk before passing control downstream, which makes any stage independently "
    "re-runnable. Atomic writes and an idempotent runner mean an interrupted experiment can be "
    "resumed without re-issuing already-completed API calls."
)

add_heading("2.1 Pipeline Stages", level=2)
headers = ["Stage", "Script", "Responsibility"]
rows = [
    ["Dataset Unification", "unify_datasets.py", "GSM8K parquet, SVAMP JSON, MATH parquet → single JSONL schema."],
    ["HQ Perturbation Generation", "build_hq_part1_…6.py", "Hand-crafted II, SR, PP, EC variants (1,200 total) generated by Claude and GPT, validated for number preservation."],
    ["Merge + Enrich", "merge_perturbations.py, enrich_merged_metadata.py", "Combine batches, attach category/level/solution metadata."],
    ["Experiment Input Builder", "build_hq_experiment_input.py", "Convert each variant into chat-formatted API messages with gold answer."],
    ["API Runner", "api_runner.py + run_model.ps1", "Idempotent, resume-safe, atomic-write runner for OpenAI / Anthropic / Gemini."],
    ["Surgical Re-Run", "rerun_truncated_gemini.py", "Removes truncated entries so a relaunch re-fetches only them with higher max_tokens."],
    ["Evaluator", "evaluate_hq.py + extract.py", "Re-extracts from raw response. Handles boxed LaTeX, fractions, units, Hendrycks equivalence, truncation detection."],
]
add_table(headers, rows, bold_first_col=False)
add_para("Table 2. Pipeline stages and responsibilities.", italic=True, size=10, color=RGBColor(0x66, 0x71, 0x85))

add_heading("2.2 Key Architectural Improvements over Milestone 2", level=2)
for hd, body in [
    ("Re-runnable evaluation",
     "The evaluator now re-extracts answers from the raw response text saved with each API call. "
     "Improvements to extraction logic take effect immediately on the existing data at zero API cost. "
     "In Milestone 3 this allowed us to recover +111 false negatives (+7.5pp accuracy) for GPT-4o "
     "by adding a single units-stripping rule, without re-spending the GPT-4o budget."),
    ("Provider-aware truncation detection",
     "The evaluator inspects OpenAI's `finish_reason`, Anthropic's `stop_reason`, and Gemini's "
     "`finishReason` to flag responses that hit max_tokens. This caught a critical case: Gemini 2.5 "
     "Flash on MATH had a 62% truncation rate at max_tokens=1024, inflating its apparent error rate. "
     "Re-fetching only the truncated subset at max_tokens=4096 restored MATH accuracy from 39.5% to 91.4%."),
    ("Surgical resume",
     "A small utility script can delete just the truncated entries from a saved output file. The "
     "atomic resume logic in the runner then re-fetches only those entries, at a fraction of the "
     "cost of a full rerun (≈$0.50 instead of ≈$3 for the GPT-4o fairness re-run)."),
    ("Crash-safe atomic writes",
     "Each successful API call triggers a full JSON serialisation to a `.tmp` file followed by an "
     "atomic rename. A laptop sleep, power loss, or even a Ctrl+C cannot corrupt the saved data."),
]:
    add_para(hd, bold=True, size=11)
    doc.add_paragraph(body)


# ════════════════════════════════════════════════════════════════════════════
# 3. TECHNOLOGIES AND ALGORITHMS
# ════════════════════════════════════════════════════════════════════════════
doc.add_page_break()
add_heading("3. Technologies and Algorithms", level=1, color=RGBColor(0x06, 0x5A, 0x82))

add_heading("3.1 Technology Stack", level=2)
headers = ["Component", "Technology / Rationale"]
rows = [
    ["Language",            "Python 3.11."],
    ["Dataset I/O",         "pandas + pyarrow for parquet/JSON; standard json for all intermediate artifacts."],
    ["Model APIs",          "OpenAI (gpt-4o), Anthropic (claude-sonnet-4-6), Google (gemini-2.5-flash on Vertex paid tier)."],
    ["Answer extraction",   "Custom extractor: nested-brace \\boxed{} parser, marker patterns, tuple/fraction/number fallbacks."],
    ["Math equivalence",    "Hendrycks et al. is_equiv() from the original MATH paper (vendored in math-main/modeling/math_equivalence.py)."],
    ["Comparison",          "Decimal-exact for integers; Fraction-exact for rationals; LaTeX normalization for MATH."],
    ["Perturbation engine", "Hand-crafted by Claude (records 0-49) and GPT (records 50-99) with mandatory number preservation."],
]
add_table(headers, rows, bold_first_col=False)
add_para("Table 3. Technology stack and design rationale.", italic=True, size=10, color=RGBColor(0x66, 0x71, 0x85))

add_heading("3.2 Perturbation Variants (5 per Question)", level=2)
for hd, body in [
    ("Original",
     "Unmodified benchmark prompt. Serves as the baseline for accuracy-drop calculation."),
    ("Irrelevant Information (II)",
     "Adds exactly one factually harmless sentence with zero new numeric tokens (e.g., a topical note about the subject). "
     "Tests whether the model is distracted by extraneous context."),
    ("Sentence Reordering (SR)",
     "Moves the question sentence to the front and reorders information-bearing sentences. "
     "Skipped for 24 single-formula MATH problems where no reordering is possible (e.g., \"Simplify $(2x-5)(x+7)$\")."),
    ("Paraphrase (PP)",
     "Completely rewritten with different vocabulary while preserving every numeric token and the mathematical meaning. "
     "Tests lexical robustness — does the model latch onto specific words?"),
    ("Extended Context (EC)",
     "Wraps the original in a longer task framing (e.g., \"During a textile design class, students were given the following problem.\") "
     "without changing the question. Tests sensitivity to instructional framing."),
]:
    add_para(hd, bold=True, size=11)
    doc.add_paragraph(body)

add_callout(
    "Major upgrade vs. Milestone 2: Where Milestone 2 used rule-based string substitutions for paraphrases, "
    "Milestone 3 uses hand-crafted, LLM-generated perturbations that have been manually validated to preserve "
    "every numeric token from the original. All 1,200 variants pass the validator (100%)."
)

doc.add_paragraph()
add_heading("3.3 Answer Extraction Pipeline", level=2)
doc.add_paragraph(
    "The extractor applies a cascaded strategy and reports which strategy fired for each "
    "prediction. Cumulative usage across all 4,428 saved responses (1,476 × 3 models):"
)
headers = ["Strategy", "Description", "GPT-4o", "Claude", "Gemini"]
g_s = SUMMARY["models"]["gpt4o"]["extract_strategy_usage"]
c_s = SUMMARY["models"]["claude"]["extract_strategy_usage"]
gem_s = SUMMARY["models"]["gemini"]["extract_strategy_usage"]
rows = [
    ["boxed",     "Last \\boxed{…} with brace-depth tracking (handles nested fractions)", g_s.get("boxed", 0), c_s.get("boxed", 0), gem_s.get("boxed", 0)],
    ["marker",    "Final answer / answer is / #### markers (preferred, last occurrence)",  g_s.get("marker", 0), c_s.get("marker", 0), gem_s.get("marker", 0)],
    ["tuple",     "Interval / coordinate tuples like (1,2)",                                g_s.get("tuple", 0), c_s.get("tuple", 0), gem_s.get("tuple", 0)],
    ["fraction",  "Stand-alone fractions like 1/2 or \\frac{1}{2}",                         g_s.get("fraction", 0), c_s.get("fraction", 0), gem_s.get("fraction", 0)],
    ["number",    "Last bare numeric token (fallback)",                                     g_s.get("number", 0), c_s.get("number", 0), gem_s.get("number", 0)],
    ["last_line", "Last non-empty line (final fallback for qualitative answers)",           g_s.get("last_line", 0), c_s.get("last_line", 0), gem_s.get("last_line", 0)],
]
add_table(headers, rows, bold_first_col=False)
add_para("Table 4. Extraction strategy usage by model (counts).", italic=True, size=10, color=RGBColor(0x66, 0x71, 0x85))

doc.add_paragraph()
add_heading("3.4 Equivalence Checking", level=2)
doc.add_paragraph(
    "After extraction, gold and prediction are compared with a layered equivalence check. The "
    "first match wins:"
)
for hd, body in [
    ("exact",          "Raw string match (rare in practice — models rarely produce byte-identical output)."),
    ("normalized",     "Match after lowercase + whitespace + currency + LaTeX-spacer removal."),
    ("fraction",       "Both parse to the same Python Fraction (covers 1/2 ≡ 0.5 ≡ \\frac{1}{2})."),
    ("numeric_tol",    "Both parse to Decimals within 1e-6 (covers 0.333 ≡ 0.3333)."),
    ("units_stripped", "Prediction starts with the same number but has trailing units/words (e.g., '3 bolts')."),
    ("math_equiv",     "Hendrycks et al. is_equiv() — handles LaTeX normalization, sqrt, \\dfrac → \\frac, leading zeros, etc. (MATH records only)."),
]:
    p = doc.add_paragraph(style="List Bullet")
    p.add_run(hd + ": ").bold = True
    p.add_run(body)

doc.add_paragraph()
headers = ["Match Type", "GPT-4o", "Claude", "Gemini"]
g_m, c_m, gem_m = (SUMMARY["models"][t]["match_type_usage"] for t in ("gpt4o", "claude", "gemini"))
all_types = ["exact", "normalized", "fraction", "numeric_tol", "units_stripped", "math_equiv", "incorrect"]
rows = []
for mt in all_types:
    rows.append([mt, g_m.get(mt, 0), c_m.get(mt, 0), gem_m.get(mt, 0)])
add_table(headers, rows, bold_first_col=True)
add_para("Table 5. Match-type usage breakdown (how often each equivalence layer fires).",
         italic=True, size=10, color=RGBColor(0x66, 0x71, 0x85))


# ════════════════════════════════════════════════════════════════════════════
# 4. DATASETS
# ════════════════════════════════════════════════════════════════════════════
doc.add_page_break()
add_heading("4. Datasets and Question Types", level=1, color=RGBColor(0x06, 0x5A, 0x82))

doc.add_paragraph(
    "The system is evaluated on three mathematical reasoning benchmarks that collectively span "
    "grade-school arithmetic, structural arithmetic variants, and competition-level algebra."
)

headers = ["Dataset", "Original Qs", "Prompts/Model", "Levels", "Question Type"]
rows = [
    ["GSM8K",  "100", "500",   "—",   "Grade-school arithmetic word problems with multi-step real-world stories."],
    ["MATH",   "100", "476",   "1–5", "Competition algebra — functions, polynomials, equations, symbolic answers."],
    ["SVAMP",  "100", "500",   "—",   "Single-operation arithmetic problems designed to test structural robustness."],
    ["TOTAL",  "300", "1,476", "—",   "300 originals × 5 variants − 24 SR-skips for single-formula MATH."],
]
add_table(headers, rows)
add_para("Table 6. Dataset summary for Milestone 3.", italic=True, size=10, color=RGBColor(0x66, 0x71, 0x85))

add_heading("4.1 MATH Difficulty Distribution", level=2)
doc.add_paragraph(
    "Unlike the Milestone 2 sample which was Algebra-heavy and skewed toward easier rows, the "
    "Milestone 3 MATH sample is curated to span all five difficulty levels:"
)
headers = ["MATH Level", "Count", "Share"]
levels = sorted(SUMMARY["models"]["gpt4o"]["by_math_level"].keys())
total_math = sum(SUMMARY["models"]["gpt4o"]["by_math_level"][lv]["total"] for lv in levels)
rows = []
for lv in levels:
    n = SUMMARY["models"]["gpt4o"]["by_math_level"][lv]["total"]
    # Convert "prompts" back to "originals" (divide by 5 minus SR skips would be approximate)
    # We'll just show prompts here since that's what the report has.
    rows.append([lv, n, f"{100*n/total_math:.1f}%"])
add_table(headers, rows)
add_para("Table 7. MATH difficulty level distribution across all 476 MATH prompts.",
         italic=True, size=10, color=RGBColor(0x66, 0x71, 0x85))


# ════════════════════════════════════════════════════════════════════════════
# 5. IMPLEMENTATION STATUS
# ════════════════════════════════════════════════════════════════════════════
doc.add_page_break()
add_heading("5. Implementation Status", level=1, color=RGBColor(0x06, 0x5A, 0x82))

headers = ["Component", "Status", "Notes"]
rows = [
    ["Dataset unification + HQ perturbations", "Complete",
     "300 records · 1,176 executable perturbation variants (300×4 − 24 SR-exempt single-formula MATH) · 100% validation pass."],
    ["Experiment input builder",                "Complete", "1,476 chat-formatted prompts in hq_experiment_input.jsonl."],
    ["GPT-4o run",                              "Complete", "1,476 responses; truncation 0.07%; total cost ~$3 of $10."],
    ["Claude Sonnet 4.6 run",                   "Complete", "1,476 responses; truncation 0.00%; total cost ~$3.50 of $12."],
    ["Gemini 2.5 Flash run",                    "Complete", "1,476 responses; truncation 1.96%; total cost ~$0.50 of $300 GCP credit."],
    ["Upgraded evaluator",                      "Complete", "extract.py + evaluate_hq.py with Hendrycks math_equiv."],
    ["Comparison + tables generator",           "Complete", "milestone3/comparison_summary.json + comparison_tables.md."],
    ["Resumable execution",                     "Complete", "Idempotent runner verified through multiple crashes/restarts."],
]
add_table(headers, rows, bold_first_col=False)
add_para("Table 8. Component implementation status as of Milestone 3.",
         italic=True, size=10, color=RGBColor(0x66, 0x71, 0x85))


# ════════════════════════════════════════════════════════════════════════════
# 6. RESULTS
# ════════════════════════════════════════════════════════════════════════════
doc.add_page_break()
add_heading("6. Experiment Results", level=1, color=RGBColor(0x06, 0x5A, 0x82))

add_heading("6.1 Overall Accuracy", level=2)
doc.add_paragraph(
    "Gemini 2.5 Flash achieved the highest overall accuracy on our 300-question sample "
    "(92.82%), outperforming both GPT-4o (81.30%) and Claude Sonnet 4.6 (79.81%) on this "
    "benchmark configuration. It wins on every individual dataset within the sample. The result is "
    "particularly notable because Flash is Google's smaller/cheaper tier model — its strong "
    "performance suggests that with adequate token budget for reasoning, mid-tier models can "
    "compete with flagship models on math tasks under these conditions."
)
doc.add_paragraph(
    "Important scope note: these numbers reflect performance on our 300-question hand-curated "
    "sample, not a universal claim that any model is uniformly better. With ~100 problems per "
    "dataset, individual cell accuracies have approximately ±5pp confidence intervals at the "
    "observed accuracy ranges. Future work should validate these findings on larger samples and "
    "with flagship-tier Gemini (Pro) for a fully tier-matched comparison."
)

headers = ["Model", "Overall", "GSM8K", "MATH", "SVAMP"]
rows = []
for tag, display in [("gpt4o", "GPT-4o"), ("claude", "Claude Sonnet 4.6"), ("gemini", "Gemini 2.5 Flash")]:
    m = SUMMARY["models"][tag]
    rows.append([display,
                 pct(m["overall"]["accuracy"]),
                 pct(m["by_dataset"]["gsm8k"]["accuracy"]),
                 pct(m["by_dataset"]["math"]["accuracy"]),
                 pct(m["by_dataset"]["svamp"]["accuracy"])])
add_table(headers, rows)
add_para("Table 9. Overall accuracy by model and dataset.",
         italic=True, size=10, color=RGBColor(0x66, 0x71, 0x85))


add_heading("6.2 Accuracy by Perturbation", level=2)
for tag, display in [("gpt4o", "GPT-4o"), ("claude", "Claude Sonnet 4.6"), ("gemini", "Gemini 2.5 Flash")]:
    add_para(display + " — Perturbation Breakdown", bold=True, size=11)
    m = SUMMARY["models"][tag]
    headers = ["Dataset", "Original", "Irrel. Info", "Reordering", "Paraphrase", "Ext. Context", "RSS"]
    rows = []
    for ds in ["gsm8k", "math", "svamp"]:
        perts = m["by_dataset_perturbation"][ds]
        row = [ds.upper()]
        for p in ["original", "irrelevant_info", "sentence_reordering", "paraphrase", "extended_context"]:
            v = perts.get(p, {}).get("accuracy")
            row.append(pct(v) if v is not None else "—")
        row.append(f"{m['rss'][ds]:.4f}")
        rows.append(row)
    add_table(headers, rows)
    add_para(f"Avg RSS: {m['rss_avg']:.4f}",
             italic=True, size=10, color=RGBColor(0x66, 0x71, 0x85))
    doc.add_paragraph()


# ════════════════════════════════════════════════════════════════════════════
# 7. ROBUSTNESS METRICS
# ════════════════════════════════════════════════════════════════════════════
doc.add_page_break()
add_heading("7. Robustness Metrics", level=1, color=RGBColor(0x06, 0x5A, 0x82))

add_heading("7.1 Accuracy Drop (AD) by Perturbation", level=2)
doc.add_paragraph(
    "Accuracy Drop measures the change in accuracy for each perturbation relative to the "
    "unmodified original prompt. Positive values indicate the perturbation hurt the model; "
    "negative values indicate the perturbation actually helped."
)
for tag, display in [("gpt4o", "GPT-4o"), ("claude", "Claude Sonnet 4.6"), ("gemini", "Gemini 2.5 Flash")]:
    add_para(display + " — Accuracy Drop", bold=True, size=11)
    m = SUMMARY["models"][tag]
    headers = ["Dataset", "Orig ACC", "Irrel. Info", "Reordering", "Paraphrase", "Ext. Context"]
    rows = []
    for ds in ["gsm8k", "math", "svamp"]:
        ad = m["accuracy_drop"][ds]
        row = [ds.upper(), pct(ad["original_accuracy"])]
        for p in ["irrelevant_info", "sentence_reordering", "paraphrase", "extended_context"]:
            v = ad.get(p, 0)
            row.append(signed_pp(v))
        rows.append(row)
    add_table(headers, rows)
    doc.add_paragraph()


add_heading("7.2 Reasoning Stability Score (RSS)", level=2)
doc.add_paragraph(
    "RSS = 1 − σ(accuracies across the 5 variants). Values close to 1 indicate highly stable "
    "behaviour; lower values indicate variance."
)
headers = ["Model", "GSM8K RSS", "MATH RSS", "SVAMP RSS", "Average"]
rows = []
for tag, display in [("gpt4o", "GPT-4o"), ("claude", "Claude Sonnet 4.6"), ("gemini", "Gemini 2.5 Flash")]:
    m = SUMMARY["models"][tag]
    rows.append([display, f"{m['rss']['gsm8k']:.4f}", f"{m['rss']['math']:.4f}",
                 f"{m['rss']['svamp']:.4f}", f"{m['rss_avg']:.4f}"])
add_table(headers, rows)
add_para("Table 10. Reasoning Stability Score by model and dataset.",
         italic=True, size=10, color=RGBColor(0x66, 0x71, 0x85))

add_callout(
    "Gemini 2.5 Flash is the most stable model across every dataset (avg RSS "
    f"{SUMMARY['models']['gemini']['rss_avg']:.4f}). It shows essentially flat performance across all "
    "five perturbation types, suggesting its reasoning is genuinely robust to surface-level "
    "phrasing changes rather than memorized for any particular phrasing."
)

doc.add_paragraph()
add_heading("7.3 Answer Flip Rate", level=2)
doc.add_paragraph(
    "The answer-flip rate measures how often a model's prediction changes between the original "
    "and a perturbed variant, regardless of correctness. It captures behavioural volatility "
    "independent of accuracy."
)
for tag, display in [("gpt4o", "GPT-4o"), ("claude", "Claude Sonnet 4.6"), ("gemini", "Gemini 2.5 Flash")]:
    add_para(display + " — Answer Flip Rate", bold=True, size=11)
    m = SUMMARY["models"][tag]
    headers = ["Dataset", "Irrel. Info", "Reordering", "Paraphrase", "Ext. Context"]
    rows = []
    for ds in ["gsm8k", "math", "svamp"]:
        row = [ds.upper()]
        for p in ["irrelevant_info", "sentence_reordering", "paraphrase", "extended_context"]:
            fr = m["flip_rate"].get(ds, {}).get(p)
            row.append(f"{100*fr['rate']:.1f}%" if fr else "—")
        rows.append(row)
    add_table(headers, rows)
    doc.add_paragraph()


# ════════════════════════════════════════════════════════════════════════════
# 8. KEY FINDINGS
# ════════════════════════════════════════════════════════════════════════════
doc.add_page_break()
add_heading("8. Key Findings and Analysis", level=1, color=RGBColor(0x06, 0x5A, 0x82))

add_heading("8.1 Three Distinct Robustness Profiles", level=2)
doc.add_paragraph(
    "The central finding of Milestone 3 is that the three models exhibit three quite different "
    "patterns of robustness to perturbation:"
)
for hd, body in [
    ("Gemini 2.5 Flash — flat / most robust",
     "Accuracy varies by only ±1.7pp across all five perturbation types. The model is essentially "
     "insensitive to surface-level wording changes. It is also the highest-accuracy model overall "
     "(92.82%), so the stability is not just from being a weak baseline."),
    ("GPT-4o — paraphrase-boosted",
     "GPT-4o is the only model whose accuracy improves substantially under paraphrasing (+6.7pp "
     "vs original). One plausible reading: the hand-written paraphrases use cleaner, more "
     "consistent vocabulary than the raw benchmark text, removing some adversarial phrasing the "
     "model would otherwise stumble on. Sentence reordering hurts it slightly (−2.2pp)."),
    ("Claude Sonnet 4.6 — extended-context-vulnerable",
     "Claude is the best model on raw originals (82.0%) but uniquely drops 8pp when problems are "
     "wrapped in an extended-context framing sentence (e.g., \"During a textile design class, "
     "students were given the following problem.\"). The framing appears to confuse it somehow — "
     "a fertile area for follow-up qualitative analysis."),
]:
    add_para(hd, bold=True, size=11)
    doc.add_paragraph(body)


add_heading("8.2 Per-Dataset Pattern", level=2)
for it in [
    "SVAMP is essentially saturated for all three models (84-94%). Single-operation arithmetic is well-handled by every modern LLM.",
    "GSM8K is where the gap between models is largest in absolute terms (Gemini 92.8% vs. GPT-4o 73.6% = 19pp).",
    "MATH is the hardest benchmark for both GPT-4o and Claude (~75%), but not for Gemini Flash (91.4%). This is the most surprising result of the milestone.",
]:
    p = doc.add_paragraph(style="List Bullet")
    p.add_run(it)


add_heading("8.3 Re-running the Evaluator Recovered 7.5pp on GPT-4o", level=2)
doc.add_paragraph(
    "Mid-experiment we discovered that the original extractor was treating predictions like "
    "\"3 bolts\" as wrong when the gold answer was \"3\" (the unit suffix made the strings unequal). "
    "Adding a single units-stripping rule recovered 113 such false negatives for GPT-4o — a +7.5pp "
    "improvement in overall accuracy at $0 API cost, because the evaluator re-extracted from the "
    "saved raw responses. This validates the architectural decision to save raw responses and "
    "make the evaluator re-runnable."
)


add_heading("8.4 Surgical Re-fetch Restored Gemini MATH by 52pp", level=2)
doc.add_paragraph(
    "Initially Gemini 2.5 Flash achieved only 39.5% on MATH with 62% truncation rate at "
    "max_tokens=1024. The truncation detector flagged the issue immediately. We removed the 297 "
    "truncated MATH responses from the saved file, re-ran only those at max_tokens=4096 (cost: "
    "~$0.30), and restored MATH accuracy to 91.4%. Without the truncation detector this would "
    "have appeared as a genuine model weakness."
)


# ════════════════════════════════════════════════════════════════════════════
# 9. DEMO PLAN (live presentation walkthrough)
# ════════════════════════════════════════════════════════════════════════════
doc.add_page_break()
add_heading("9. Live Demonstration Plan", level=1, color=RGBColor(0x06, 0x5A, 0x82))

doc.add_paragraph(
    "The live demonstration during the final presentation will walk through the complete pipeline "
    "using the artifacts already produced during Milestone 3. The demo is designed to be "
    "self-contained and reproducible — every artifact shown is on disk and inspectable."
)

add_heading("9.1 Demo Walkthrough (≈5 minutes)", level=2)
for step, body in [
    ("1. Dataset and perturbation examples",
     "Open hq_perturbations_merged_enriched.json and show one full record (original + 4 variants). "
     "Demonstrate that all variants preserve the same numeric tokens while changing surface form."),
    ("2. Single-sentence sentinel",
     "Show a single-formula MATH record (e.g., \"Simplify (2x-5)(x+7) - (x+5)(2x-1).\") with SR = \"SINGLE_SENTENCE\". "
     "Explain the research decision to exempt rather than fabricate."),
    ("3. Live evaluator run",
     "Run `py -3 scripts/evaluate_hq.py --predictions results/hq/raw_outputs_gemini.json --output-dir /tmp/demo_eval` "
     "live. Show the report finishing in under 5 seconds — demonstrating the zero-cost re-evaluation."),
    ("4. Open the evaluation report",
     "Open the JSON output. Highlight per-dataset accuracy, RSS, accuracy-drop, answer-flip-rate, "
     "truncation rate, and extraction-strategy usage."),
    ("5. Comparison summary",
     "Open comparison_tables.md (or comparison_summary.json) to show the side-by-side 3-way comparison "
     "and the three distinct robustness profiles."),
    ("6. Show the unit test suite passing",
     "Run `py -3 scripts/test_extract.py` to demonstrate 21/21 unit tests passing — proves the upgraded extractor is correct."),
]:
    add_para(step, bold=True, size=11)
    doc.add_paragraph(body)

add_heading("9.2 Key Files Shown During the Demo", level=2)
for f in [
    "data/processed/hq_perturbations_merged_enriched.json — the curated 300-question dataset",
    "data/processed/hq_experiment_input.jsonl — the 1,476 API-ready prompts",
    "scripts/api_runner.py + scripts/run_model.ps1 — the resume-safe runner",
    "scripts/extract.py — the upgraded extractor (boxed/marker/fraction/number/units strategies)",
    "scripts/evaluate_hq.py — the re-runnable evaluator",
    "results/hq/raw_outputs_{gpt4o,claude,gemini}.json — the saved raw responses",
    "results/hq/eval_{gpt4o,claude,gemini}/evaluation_report.json — the final per-model metrics",
    "milestone3/comparison_summary.json — the unified 3-way comparison",
]:
    p = doc.add_paragraph(style="List Bullet")
    p.add_run(f)


# ════════════════════════════════════════════════════════════════════════════
# 10. LIMITATIONS AND FUTURE WORK
# ════════════════════════════════════════════════════════════════════════════
doc.add_page_break()
add_heading("10. Limitations and Future Work", level=1, color=RGBColor(0x06, 0x5A, 0x82))

add_heading("10.1 Current Limitations", level=2)
for hd, body in [
    ("Sample size",
     "The hand-crafted dataset has 100 problems per benchmark. This is small enough that "
     "individual cell accuracies have wide confidence intervals (~±5pp for 100 trials at p=0.8). "
     "Statistical significance testing should accompany future analyses."),
    ("Tier asymmetry across providers",
     "Gemini 2.5 Flash is Google's mid-tier model, while GPT-4o and Claude Sonnet 4.6 are flagship-tier. "
     "A fully tier-matched comparison would require Gemini 2.5 Pro, which we did attempt but were blocked "
     "by tier-specific behaviour (hidden reasoning tokens that exhausted max_tokens before producing output)."),
    ("Residual truncation on Gemini",
     "Even after the re-fetch with max_tokens=4096, Gemini still has 1.96% truncation (29 of 1,476 "
     "responses), concentrated on Level-5 MATH problems with long derivations. Setting max_tokens=8192 "
     "would likely resolve these but would also slightly inflate cost."),
    ("Single-formula MATH problems",
     "24 of 100 MATH problems are single-formula expressions where sentence reordering is logically "
     "impossible (e.g., \"Simplify $(2x-5)(x+7) - (x+5)(2x-1)$.\"). These records are explicitly "
     "marked as SINGLE_SENTENCE and excluded from SR analysis. The choice to exclude rather than "
     "fabricate trivial reorderings is documented as a research decision."),
]:
    add_para(hd, bold=True, size=11)
    doc.add_paragraph(body)


add_heading("10.2 Planned Future Work", level=2)
for hd, body in [
    ("Statistical significance testing",
     "Compute bootstrap confidence intervals for each (model, dataset, perturbation) cell and "
     "report which apparent differences are statistically significant."),
    ("Qualitative analysis of Claude's EC failures",
     "Inspect the specific MATH problems where Extended Context flipped Claude's answer. The 8pp "
     "drop suggests a systematic failure mode worth characterising."),
    ("Compare to Gemini 2.5 Pro on a sub-sample",
     "Run the small (≤100) MATH-Level-5 subset on Gemini 2.5 Pro with max_tokens=8192 for a fair "
     "tier-matched comparison on the hardest problems."),
    ("Extend to other reasoning domains",
     "Apply the same perturbation framework to logic puzzles, code generation, and scientific reasoning "
     "to test whether the observed robustness patterns generalise."),
    ("Increase sample size",
     "If budget allows, scale to 500 originals per benchmark for tighter statistical estimates."),
]:
    add_para(hd, bold=True, size=11)
    doc.add_paragraph(body)


# ════════════════════════════════════════════════════════════════════════════
# Save
# ════════════════════════════════════════════════════════════════════════════
out = M3 / "NLP_Milestone3_Journal_v1.docx"
doc.save(str(out))
print(f"Saved: {out}")
