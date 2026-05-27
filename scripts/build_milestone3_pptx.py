"""
Build Milestone 3 presentation (v1).

Three models · HQ hand-crafted perturbations · Upgraded evaluator.
Style mirrors Milestone 2 (dark title, light content slides).
"""
import json
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION


ROOT = Path(__file__).resolve().parents[1]
M3   = ROOT / "milestone3"
SUMMARY = json.loads((M3 / "comparison_summary.json").read_text(encoding="utf-8"))

# ── Style ────────────────────────────────────────────────────────────────────
# Palette: "Ocean Gradient" with a teal accent — feels technical / research
PRIMARY_DARK  = RGBColor(0x06, 0x5A, 0x82)   # deep blue title backgrounds
SECONDARY     = RGBColor(0x1C, 0x72, 0x93)   # teal — section accents
ACCENT        = RGBColor(0xF9, 0xB6, 0x10)   # warm gold for highlights
TEXT_DARK     = RGBColor(0x21, 0x29, 0x5C)   # near-black for body
TEXT_LIGHT    = RGBColor(0xFF, 0xFF, 0xFF)
MUTED         = RGBColor(0x66, 0x71, 0x85)
LIGHT_BG      = RGBColor(0xF6, 0xF8, 0xFB)
TABLE_HEADER  = RGBColor(0x06, 0x5A, 0x82)
TABLE_ROW_ALT = RGBColor(0xEA, 0xF1, 0xF7)
GREEN_OK      = RGBColor(0x16, 0xA0, 0x5C)
RED_BAD       = RGBColor(0xC8, 0x3B, 0x3B)

FONT_HEADER   = "Calibri"
FONT_BODY     = "Calibri"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
FOOTER  = "Klai Saif  |  David Lopez Escoriza  ·  NLP Project 2026  ·  University Politehnica of Bucharest"

prs = Presentation()
prs.slide_width  = SLIDE_W
prs.slide_height = SLIDE_H

BLANK = prs.slide_layouts[6]


# ── Helpers ─────────────────────────────────────────────────────────────────
def add_rect(slide, x, y, w, h, fill, line=None):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line
    return shp


def add_text(slide, x, y, w, h, text, *, size=14, bold=False, color=TEXT_DARK,
             font=FONT_BODY, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, italic=False):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Emu(0)
    tf.margin_top = tf.margin_bottom = Emu(0)
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = font
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = color
    return tb, p, r


def add_footer(slide):
    add_text(slide, Inches(0.3), Inches(7.1), Inches(12.7), Inches(0.3),
             FOOTER, size=9, color=MUTED, align=PP_ALIGN.CENTER)


def add_title_bar(slide, title):
    add_rect(slide, Inches(0), Inches(0), SLIDE_W, Inches(0.9), PRIMARY_DARK)
    add_text(slide, Inches(0.5), Inches(0.15), Inches(12.3), Inches(0.6),
             title, size=28, bold=True, color=TEXT_LIGHT,
             font=FONT_HEADER, anchor=MSO_ANCHOR.MIDDLE)
    # accent bar
    add_rect(slide, Inches(0), Inches(0.9), SLIDE_W, Inches(0.07), ACCENT)


def add_table(slide, x, y, w, h, headers, rows, *, header_fill=TABLE_HEADER,
              header_text=TEXT_LIGHT, body_fill=None, alt_fill=TABLE_ROW_ALT,
              first_col_bold=True, font_size=12, header_font_size=12,
              col_align=None):
    table = slide.shapes.add_table(len(rows) + 1, len(headers), x, y, w, h).table
    # Header row
    for i, hd in enumerate(headers):
        cell = table.cell(0, i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = header_fill
        cell.text = ""
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = hd
        r.font.bold = True
        r.font.size = Pt(header_font_size)
        r.font.color.rgb = header_text
        r.font.name = FONT_BODY
    # Body rows
    for ri, row in enumerate(rows):
        is_alt = ri % 2 == 1
        for ci, val in enumerate(row):
            cell = table.cell(ri + 1, ci)
            if is_alt and alt_fill:
                cell.fill.solid()
                cell.fill.fore_color.rgb = alt_fill
            elif body_fill:
                cell.fill.solid()
                cell.fill.fore_color.rgb = body_fill
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            cell.text = ""
            p = cell.text_frame.paragraphs[0]
            if col_align:
                p.alignment = col_align[ci]
            else:
                p.alignment = PP_ALIGN.CENTER if ci > 0 else PP_ALIGN.LEFT
            r = p.add_run()
            r.text = str(val)
            r.font.size = Pt(font_size)
            r.font.bold = (first_col_bold and ci == 0)
            r.font.color.rgb = TEXT_DARK
            r.font.name = FONT_BODY
    return table


# ── Slide 1: Title ──────────────────────────────────────────────────────────
def slide_title():
    s = prs.slides.add_slide(BLANK)
    add_rect(s, 0, 0, SLIDE_W, SLIDE_H, PRIMARY_DARK)
    # Accent vertical bar
    add_rect(s, Inches(0.5), Inches(2.0), Inches(0.15), Inches(3.5), ACCENT)

    add_text(s, Inches(0.9), Inches(1.7), Inches(11), Inches(0.6),
             "MILESTONE 3", size=14, bold=True, color=ACCENT, font=FONT_HEADER)
    add_text(s, Inches(0.9), Inches(2.2), Inches(11.5), Inches(1.5),
             "Reasoning Stability of LLMs", size=48, bold=True,
             color=TEXT_LIGHT, font=FONT_HEADER)
    add_text(s, Inches(0.9), Inches(3.05), Inches(11.5), Inches(0.8),
             "Under Prompt Perturbations", size=32, color=TEXT_LIGHT, font=FONT_HEADER)
    add_text(s, Inches(0.9), Inches(4.2), Inches(11), Inches(0.5),
             "Full Three-Way Comparison · Hand-Crafted Perturbations",
             size=20, italic=True, color=ACCENT, font=FONT_HEADER)
    add_text(s, Inches(0.9), Inches(5.4), Inches(11), Inches(0.5),
             "Klai Saif  |  David Lopez Escoriza",
             size=18, bold=True, color=TEXT_LIGHT, font=FONT_HEADER)
    add_text(s, Inches(0.9), Inches(5.85), Inches(11), Inches(0.4),
             "NLP Project 2026  ·  University Politehnica of Bucharest",
             size=14, color=RGBColor(0xCC, 0xDD, 0xEE), font=FONT_BODY)
    add_text(s, Inches(0.9), Inches(6.5), Inches(11), Inches(0.4),
             "GPT-4o  ·  Claude Sonnet 4.6  ·  Gemini 2.5 Flash    |    300 problems × 5 variants = 1,476 prompts / model",
             size=12, italic=True, color=RGBColor(0xCC, 0xDD, 0xEE), font=FONT_BODY)


# ── Slide 2: Project Goal ────────────────────────────────────────────────────
def slide_goal():
    s = prs.slides.add_slide(BLANK)
    add_title_bar(s, "Project Goal")
    add_footer(s)

    # Core question callout box
    add_rect(s, Inches(0.5), Inches(1.3), Inches(12.3), Inches(1.2), SECONDARY)
    add_text(s, Inches(0.8), Inches(1.5), Inches(11.8), Inches(0.4),
             "CORE QUESTION", size=12, bold=True, color=ACCENT)
    add_text(s, Inches(0.8), Inches(1.85), Inches(11.8), Inches(0.7),
             "Do LLMs maintain stable reasoning when the same problem is phrased differently?",
             size=20, bold=True, color=TEXT_LIGHT, font=FONT_HEADER)

    # 3-column setup: Focus | Models | Outputs
    col_y = Inches(3.0)
    col_w = Inches(3.9)
    col_h = Inches(3.6)
    cols = [
        ("FOCUS", "Mathematical reasoning with objective gold answers (GSM8K, MATH, SVAMP)"),
        ("MODELS", "GPT-4o\nClaude Sonnet 4.6\nGemini 2.5 Flash"),
        ("METRICS", "Accuracy · Accuracy Drop\nReasoning Stability Score (RSS)\nAnswer Flip Rate"),
    ]
    for i, (lbl, body) in enumerate(cols):
        x = Inches(0.5 + i * 4.3)
        add_rect(s, x, col_y, col_w, col_h, LIGHT_BG)
        add_rect(s, x, col_y, col_w, Inches(0.5), SECONDARY)
        add_text(s, x + Inches(0.2), col_y + Inches(0.05), col_w, Inches(0.45),
                 lbl, size=14, bold=True, color=TEXT_LIGHT, anchor=MSO_ANCHOR.MIDDLE)
        add_text(s, x + Inches(0.2), col_y + Inches(0.8), col_w - Inches(0.4), col_h - Inches(1),
                 body, size=15, color=TEXT_DARK)


# ── Slide 3: What's New ─────────────────────────────────────────────────────
def slide_whats_new():
    s = prs.slides.add_slide(BLANK)
    add_title_bar(s, "What's New in Milestone 3")
    add_footer(s)

    items = [
        ("01", "THIRD MODEL ADDED",
         "Gemini 2.5 Flash joins GPT-4o and Claude Sonnet 4.6 for a full three-way comparison."),
        ("02", "HAND-CRAFTED PERTURBATIONS",
         "Replaced rule-based perturbations with 1,200 LLM-generated, hand-validated variants. Each perturbation preserves all original numbers and meaning."),
        ("03", "UPGRADED EVALUATOR",
         "New extractor handles nested LaTeX \\boxed{}, fraction↔decimal equivalence, Hendrycks math_equiv, units stripping, and provider truncation detection."),
        ("04", "FAIR TOKEN BUDGET",
         "max_tokens raised to 4,096 for all models where needed; truncation rate dropped from 27% to ≤2% across all three providers."),
        ("05", "RE-RUNNABLE EVALUATION",
         "Evaluator now reads raw response text — extraction improvements work on collected data at zero API cost."),
    ]
    y0 = Inches(1.3)
    row_h = Inches(1.1)
    for i, (n, hd, body) in enumerate(items):
        y = y0 + i * row_h
        # number badge
        add_rect(s, Inches(0.5), y, Inches(0.9), Inches(0.9), SECONDARY)
        add_text(s, Inches(0.5), y, Inches(0.9), Inches(0.9), n,
                 size=22, bold=True, color=ACCENT, align=PP_ALIGN.CENTER,
                 anchor=MSO_ANCHOR.MIDDLE, font=FONT_HEADER)
        # header
        add_text(s, Inches(1.6), y, Inches(11.3), Inches(0.35),
                 hd, size=14, bold=True, color=PRIMARY_DARK, font=FONT_HEADER)
        # body
        add_text(s, Inches(1.6), y + Inches(0.35), Inches(11.3), Inches(0.7),
                 body, size=12, color=TEXT_DARK)


# ── Slide 4: Datasets ───────────────────────────────────────────────────────
def slide_datasets():
    s = prs.slides.add_slide(BLANK)
    add_title_bar(s, "Datasets & Question Types")
    add_footer(s)

    # Top stat strip
    stats = [("3", "Datasets"), ("300", "Original Qs"), ("5", "Variants each"),
             ("1,476", "Prompts / model")]
    sw = Inches(2.9)
    for i, (n, l) in enumerate(stats):
        x = Inches(0.5 + i * 3.1)
        add_rect(s, x, Inches(1.2), sw, Inches(1.4), SECONDARY)
        add_text(s, x, Inches(1.3), sw, Inches(0.8),
                 n, size=44, bold=True, color=ACCENT,
                 align=PP_ALIGN.CENTER, font=FONT_HEADER)
        add_text(s, x, Inches(2.05), sw, Inches(0.4),
                 l, size=13, color=TEXT_LIGHT, align=PP_ALIGN.CENTER)

    # Table
    headers = ["Dataset", "Original Qs", "Prompts/model", "Question Type"]
    rows = [
        ["GSM8K", "100", "500", "Grade-school arithmetic word problems"],
        ["MATH",  "100", "476", "Competition algebra — Levels 1-5 (24 single-formula problems skip SR)"],
        ["SVAMP", "100", "500", "Single-operation arithmetic with structural variations"],
        ["TOTAL", "300", "1,476", "300 originals × 5 variants − 24 SR-skips (single-formula MATH)"],
    ]
    add_table(s, Inches(0.5), Inches(3.0), Inches(12.3), Inches(2.5),
              headers, rows, font_size=12, header_font_size=13)

    # Note
    add_text(s, Inches(0.5), Inches(5.7), Inches(12.3), Inches(0.4),
             "All 300 problems hand-curated; metadata enriched with MATH difficulty Level 1-5 "
             "(7/16/29/26/22) and SVAMP categories (Add/Sub/Mul/Div).",
             size=12, italic=True, color=MUTED, align=PP_ALIGN.CENTER)

    # Fair-token-budget callout
    add_rect(s, Inches(0.5), Inches(6.2), Inches(12.3), Inches(0.75), PRIMARY_DARK)
    add_text(s, Inches(0.7), Inches(6.25), Inches(12.0), Inches(0.3),
             "FAIR EVALUATION SETUP", size=10, bold=True, color=ACCENT)
    add_text(s, Inches(0.7), Inches(6.5), Inches(12.0), Inches(0.4),
             "All 3 models given max_tokens = 4,096 on any prompt that initially truncated. "
             "Final truncation rates: GPT-4o 0.07% · Claude 0.00% · Gemini 1.96%.",
             size=11, color=TEXT_LIGHT)


# ── Slide 5: Prompt Variants ────────────────────────────────────────────────
def slide_variants():
    s = prs.slides.add_slide(BLANK)
    add_title_bar(s, "Prompt Variants  (× 5 per Question)")
    add_footer(s)

    variants = [
        ("1", "Original", "The unmodified benchmark prompt — baseline for accuracy-drop calculation."),
        ("2", "Irrelevant Information (II)", "Adds one factually harmless sentence with zero new numbers. Tests whether the model is distracted by extraneous context."),
        ("3", "Sentence Reordering (SR)", "Question moved to the front and info sentences reordered. Tests positional sensitivity. (Skipped for 24 single-formula MATH problems where reordering is impossible.)"),
        ("4", "Paraphrase (PP)", "Completely rewritten with different vocabulary but identical numbers and meaning. Tests lexical robustness."),
        ("5", "Extended Context (EC)", "Wraps the original in a longer task framing (e.g., \"In a textile design class…\") without changing the question. Tests sensitivity to instruction framing."),
    ]
    y0 = Inches(1.2)
    rh = Inches(1.1)
    for i, (n, name, body) in enumerate(variants):
        y = y0 + i * rh
        # Number badge
        add_rect(s, Inches(0.5), y + Inches(0.1), Inches(0.7), Inches(0.7), ACCENT)
        add_text(s, Inches(0.5), y + Inches(0.1), Inches(0.7), Inches(0.7),
                 n, size=24, bold=True, color=PRIMARY_DARK,
                 align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, font=FONT_HEADER)
        # Name
        add_text(s, Inches(1.4), y + Inches(0.1), Inches(11.5), Inches(0.4),
                 name, size=15, bold=True, color=PRIMARY_DARK, font=FONT_HEADER)
        # Body
        add_text(s, Inches(1.4), y + Inches(0.5), Inches(11.5), Inches(0.6),
                 body, size=11, color=TEXT_DARK)


# ── Slide 6: Overall Accuracy ───────────────────────────────────────────────
def slide_overall_accuracy():
    s = prs.slides.add_slide(BLANK)
    add_title_bar(s, "Results — Overall Accuracy")
    add_footer(s)

    # Chart
    chart_data = CategoryChartData()
    chart_data.categories = ["Overall", "GSM8K", "MATH", "SVAMP"]
    for tag, display in [("gpt4o", "GPT-4o"), ("claude", "Claude Sonnet 4.6"),
                         ("gemini", "Gemini 2.5 Flash")]:
        m = SUMMARY["models"][tag]
        vals = [
            round(100 * m["overall"]["accuracy"], 1),
            round(100 * m["by_dataset"]["gsm8k"]["accuracy"], 1),
            round(100 * m["by_dataset"]["math"]["accuracy"], 1),
            round(100 * m["by_dataset"]["svamp"]["accuracy"], 1),
        ]
        chart_data.add_series(display, vals)

    # Chart sized to leave a clean gap before the observations panel
    chart_x, chart_y, chart_w, chart_h = Inches(0.3), Inches(1.2), Inches(8.3), Inches(5.5)
    chart_shape = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED,
                                     chart_x, chart_y, chart_w, chart_h, chart_data)
    chart = chart_shape.chart
    chart.has_title = False
    chart.has_legend = True
    chart.legend.position = XL_LEGEND_POSITION.BOTTOM
    chart.legend.include_in_layout = False
    chart.legend.font.size = Pt(12)
    chart.legend.font.bold = True
    # Bigger bars, readable axis
    for plot in chart.plots:
        plot.gap_width = 60        # tighter gap between category groups
        plot.has_data_labels = True
        dl = plot.data_labels
        dl.font.size = Pt(11)       # readable labels
        dl.font.bold = True
        dl.show_value = True
        dl.number_format = '0"%"'   # 92% not 92.0%
    chart.value_axis.maximum_scale = 100
    chart.value_axis.minimum_scale = 0
    chart.value_axis.major_unit = 20
    chart.value_axis.tick_labels.font.size = Pt(11)
    chart.category_axis.tick_labels.font.size = Pt(13)
    chart.category_axis.tick_labels.font.bold = True

    # Key findings panel — pushed further right with a clean gap
    KF_X = Inches(8.9)
    KF_W = Inches(4.2)
    add_text(s, KF_X, Inches(1.2), KF_W, Inches(0.4),
             "KEY FINDINGS", size=12, bold=True, color=PRIMARY_DARK, font=FONT_HEADER)

    findings = [
        ("Gemini Flash leads", "Highest accuracy AND wins all 3 datasets (92.82%)."),
        ("GPT-4o ≈ Claude", "Close overall (81.3% vs 79.8%); trade strengths by dataset."),
        ("MATH hardest", "GPT-4o 77.7% · Claude 75.0% · Gemini 91.4%."),
        ("SVAMP saturated", "All 3 ≥ 84% — simple arithmetic well-handled."),
    ]
    y = Inches(1.65)
    for hd, body in findings:
        add_rect(s, KF_X, y, Inches(0.08), Inches(1.0), ACCENT)
        add_text(s, KF_X + Inches(0.2), y, KF_W - Inches(0.2), Inches(0.35),
                 hd, size=11, bold=True, color=PRIMARY_DARK)
        add_text(s, KF_X + Inches(0.2), y + Inches(0.35), KF_W - Inches(0.2), Inches(0.7),
                 body, size=10, color=TEXT_DARK)
        y += Inches(1.1)


# ── Slide 7: Per-perturbation accuracy ──────────────────────────────────────
def slide_perturbation_accuracy():
    s = prs.slides.add_slide(BLANK)
    add_title_bar(s, "Accuracy by Perturbation Type")
    add_footer(s)

    headers = ["Perturbation", "GPT-4o", "Claude S. 4.6", "Gemini 2.5 Flash"]
    pert_names = {
        "original":            "Original",
        "irrelevant_info":     "Irrelevant Info",
        "sentence_reordering": "Sentence Reordering",
        "paraphrase":          "Paraphrase",
        "extended_context":    "Extended Context",
    }
    rows = []
    for p, label in pert_names.items():
        cells = [label]
        for tag in ["gpt4o", "claude", "gemini"]:
            a = SUMMARY["models"][tag]["by_perturbation"].get(p, {}).get("accuracy", 0)
            cells.append(f"{100*a:.2f}%")
        rows.append(cells)
    add_table(s, Inches(0.5), Inches(1.3), Inches(7.5), Inches(3.5), headers, rows,
              font_size=13, header_font_size=13)

    # Right column: observations
    add_text(s, Inches(8.3), Inches(1.3), Inches(4.7), Inches(0.4),
             "ROBUSTNESS PROFILES", size=12, bold=True,
             color=PRIMARY_DARK, font=FONT_HEADER)

    obs = [
        ("Gemini Flash — most robust", "±1.7pp swing across all five variants. Barely affected by any perturbation."),
        ("GPT-4o — helped by paraphrase", "+6.7pp on PP (cleaner wording boosts it). Hurt by sentence reordering."),
        ("Claude — vulnerable to EC", "−8.0pp on Extended Context — uniquely confused by added framing sentences."),
    ]
    y = Inches(1.75)
    colors = [GREEN_OK, ACCENT, RED_BAD]
    for (hd, body), c in zip(obs, colors):
        add_rect(s, Inches(8.3), y, Inches(0.1), Inches(0.9), c)
        add_text(s, Inches(8.55), y, Inches(4.4), Inches(0.35),
                 hd, size=12, bold=True, color=PRIMARY_DARK)
        add_text(s, Inches(8.55), y + Inches(0.35), Inches(4.4), Inches(0.6),
                 body, size=10, color=TEXT_DARK)
        y += Inches(1.05)


# ── Slide 8: AD and RSS ─────────────────────────────────────────────────────
def slide_ad_rss():
    s = prs.slides.add_slide(BLANK)
    add_title_bar(s, "Robustness Metrics — Accuracy Drop & RSS")
    add_footer(s)

    add_text(s, Inches(0.5), Inches(1.1), Inches(12.3), Inches(0.4),
             "AD = Original − Perturbed (positive = hurt)    ·    "
             "RSS = 1 − σ(accuracies across variants);  closer to 1 = more stable",
             size=11, italic=True, color=MUTED)

    headers = ["Model", "Dataset", "Original", "Max AD", "RSS"]
    rows = []
    for tag, display in [("gpt4o", "GPT-4o"), ("claude", "Claude S. 4.6"),
                         ("gemini", "Gemini Flash")]:
        m = SUMMARY["models"][tag]
        for ds in ["gsm8k", "math", "svamp"]:
            ad = m["accuracy_drop"][ds]
            drops = {k: v for k, v in ad.items() if k != "original_accuracy"}
            max_pert = max(drops, key=lambda k: abs(drops[k]))
            max_ad = drops[max_pert]
            sign = "+" if max_ad >= 0 else ""
            rows.append([display, ds.upper(),
                         f"{100*ad['original_accuracy']:.2f}%",
                         f"{sign}{100*max_ad:.2f}pp ({max_pert[:8]})",
                         f"{m['rss'][ds]:.4f}"])

    add_table(s, Inches(0.5), Inches(1.65), Inches(12.3), Inches(4.5),
              headers, rows, font_size=12, header_font_size=12)

    # Bottom callout
    add_rect(s, Inches(0.5), Inches(6.3), Inches(12.3), Inches(0.7), SECONDARY)
    avg_rss = {tag: SUMMARY['models'][tag]['rss_avg'] for tag, _ in [("gpt4o",1),("claude",1),("gemini",1)]}
    msg = (f"⚡  Average RSS — GPT-4o: {avg_rss['gpt4o']:.4f}    ·    "
           f"Claude: {avg_rss['claude']:.4f}    ·    "
           f"Gemini Flash: {avg_rss['gemini']:.4f}  (most stable)")
    add_text(s, Inches(0.7), Inches(6.4), Inches(12.0), Inches(0.55),
             msg, size=13, bold=True, color=TEXT_LIGHT,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


# ── Slide 9: Flip Rate ──────────────────────────────────────────────────────
def slide_flip_rate():
    s = prs.slides.add_slide(BLANK)
    add_title_bar(s, "Answer Flip Rate — Does Perturbing Change the Answer?")
    add_footer(s)

    add_text(s, Inches(0.5), Inches(1.1), Inches(12.3), Inches(0.4),
             "% of (original_id, perturbation) pairs where the extracted answer differs from the original.",
             size=11, italic=True, color=MUTED)

    headers = ["Model", "Dataset", "Irrel. Info", "Reordering", "Paraphrase", "Ext. Context"]
    rows = []
    for tag, display in [("gpt4o", "GPT-4o"), ("claude", "Claude S. 4.6"),
                         ("gemini", "Gemini Flash")]:
        m = SUMMARY["models"][tag]
        for ds in ["gsm8k", "math", "svamp"]:
            row = [display, ds.upper()]
            for p in ["irrelevant_info", "sentence_reordering",
                      "paraphrase", "extended_context"]:
                fr = m["flip_rate"].get(ds, {}).get(p)
                row.append(f"{100*fr['rate']:.1f}%" if fr else "—")
            rows.append(row)

    add_table(s, Inches(0.5), Inches(1.65), Inches(12.3), Inches(4.5),
              headers, rows, font_size=11, header_font_size=12)

    add_text(s, Inches(0.5), Inches(6.3), Inches(12.3), Inches(0.7),
             "MATH consistently has the highest flip rates — reflects problem difficulty more than reasoning instability.",
             size=12, italic=True, color=MUTED, align=PP_ALIGN.CENTER)


# ── Slide 10: MATH level breakdown ──────────────────────────────────────────
def slide_math_levels():
    s = prs.slides.add_slide(BLANK)
    add_title_bar(s, "MATH Difficulty Breakdown — Levels 1 to 5")
    add_footer(s)

    chart_data = CategoryChartData()
    levels = sorted(SUMMARY["models"]["gpt4o"]["by_math_level"].keys())
    chart_data.categories = levels
    for tag, display in [("gpt4o", "GPT-4o"), ("claude", "Claude Sonnet 4.6"),
                         ("gemini", "Gemini 2.5 Flash")]:
        m = SUMMARY["models"][tag]
        vals = [round(100 * m["by_math_level"].get(lv, {}).get("accuracy", 0), 1)
                for lv in levels]
        chart_data.add_series(display, vals)

    # Narrower chart with a wider observations panel and a real gap between them
    chart_shape = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED,
                                     Inches(0.3), Inches(1.2),
                                     Inches(8.3), Inches(5.5), chart_data)
    chart = chart_shape.chart
    chart.has_title = False
    chart.has_legend = True
    chart.legend.position = XL_LEGEND_POSITION.BOTTOM
    chart.legend.font.size = Pt(12)
    chart.legend.font.bold = True
    for plot in chart.plots:
        plot.gap_width = 70
        plot.has_data_labels = True
        plot.data_labels.font.size = Pt(10)
        plot.data_labels.font.bold = True
        plot.data_labels.number_format = '0"%"'
    chart.value_axis.maximum_scale = 100
    chart.value_axis.minimum_scale = 0
    chart.value_axis.major_unit = 20
    chart.value_axis.tick_labels.font.size = Pt(11)
    chart.category_axis.tick_labels.font.size = Pt(13)
    chart.category_axis.tick_labels.font.bold = True

    # Findings panel — pushed further right with a clean gap
    OBS_X = Inches(8.9)
    OBS_W = Inches(4.2)
    add_text(s, OBS_X, Inches(1.2), OBS_W, Inches(0.4),
             "OBSERVATIONS", size=12, bold=True, color=PRIMARY_DARK, font=FONT_HEADER)
    items = [
        "All 3 models perform well on Levels 1–3.",
        "Difficulty gap opens at Levels 4–5.",
        "Gemini Flash strongest across every level.",
        "GPT-4o degrades more steeply than Claude as difficulty rises.",
    ]
    y = Inches(1.7)
    for it in items:
        add_rect(s, OBS_X, y + Inches(0.08), Inches(0.08), Inches(0.18), ACCENT)
        add_text(s, OBS_X + Inches(0.2), y, OBS_W - Inches(0.2), Inches(0.9),
                 it, size=11, color=TEXT_DARK)
        y += Inches(0.95)


# ── Slide 11: Cost & Implementation ─────────────────────────────────────────
def slide_status():
    s = prs.slides.add_slide(BLANK)
    add_title_bar(s, "Implementation Status & Cost")
    add_footer(s)

    items = [
        ("COMPLETE", "Dataset pipeline", "300 hand-curated problems (100/100/100) merged and enriched with category, level, solution metadata."),
        ("COMPLETE", "Hand-crafted perturbations", "1,200 II/SR/PP/EC variants generated (50% by Claude, 50% by GPT) + hand-validated. 100% pass number-preservation validation."),
        ("COMPLETE", "GPT-4o run", "1,476 / 1,476 prompts completed at total cost ~$3 of $10 budget."),
        ("COMPLETE", "Claude Sonnet 4.6 run", "1,476 / 1,476 prompts completed at total cost ~$3.5 of $12 budget."),
        ("COMPLETE", "Gemini 2.5 Flash run", "1,476 / 1,476 prompts completed at total cost ~$0.5 of $300 GCP credit."),
        ("COMPLETE", "Upgraded evaluator", "Hendrycks math_equiv + nested boxed + fraction equivalence + units stripping + truncation detection."),
    ]
    y = Inches(1.2)
    for status, hd, body in items:
        # Status badge
        c = GREEN_OK if status == "COMPLETE" else ACCENT
        add_rect(s, Inches(0.5), y, Inches(1.5), Inches(0.9), c)
        add_text(s, Inches(0.5), y, Inches(1.5), Inches(0.9), status, size=11,
                 bold=True, color=TEXT_LIGHT, align=PP_ALIGN.CENTER,
                 anchor=MSO_ANCHOR.MIDDLE, font=FONT_HEADER)
        # Title
        add_text(s, Inches(2.2), y, Inches(10.5), Inches(0.4),
                 hd, size=14, bold=True, color=PRIMARY_DARK, font=FONT_HEADER)
        # Body
        add_text(s, Inches(2.2), y + Inches(0.4), Inches(10.5), Inches(0.55),
                 body, size=11, color=TEXT_DARK)
        y += Inches(1.0)


# ── NEW: Single-Sentence Sentinel & SR Methodology ──────────────────────────
def slide_single_sentence():
    s = prs.slides.add_slide(BLANK)
    add_title_bar(s, "Methodology — The Single-Sentence Challenge")
    add_footer(s)

    # Top intro
    add_text(s, Inches(0.5), Inches(1.1), Inches(12.3), Inches(0.4),
             "Sentence Reordering (SR) requires multiple information sentences. "
             "What about single-formula problems?",
             size=13, italic=True, color=MUTED)

    # Two-column layout: Problem | Decision
    # LEFT: The problem with an example
    add_rect(s, Inches(0.5), Inches(1.7), Inches(6.1), Inches(4.6), LIGHT_BG)
    add_rect(s, Inches(0.5), Inches(1.7), Inches(6.1), Inches(0.5), RED_BAD)
    add_text(s, Inches(0.7), Inches(1.75), Inches(6.0), Inches(0.4),
             "THE PROBLEM", size=12, bold=True, color=TEXT_LIGHT,
             anchor=MSO_ANCHOR.MIDDLE)
    add_text(s, Inches(0.7), Inches(2.35), Inches(5.7), Inches(0.5),
             "24 MATH problems are single formulas — nothing to reorder.",
             size=12, bold=True, color=TEXT_DARK)
    # Example box
    add_rect(s, Inches(0.7), Inches(2.95), Inches(5.7), Inches(1.0),
             RGBColor(0xFF, 0xFF, 0xFF), line=PRIMARY_DARK)
    add_text(s, Inches(0.85), Inches(3.05), Inches(5.5), Inches(0.3),
             "Example:", size=10, bold=True, color=MUTED)
    add_text(s, Inches(0.85), Inches(3.35), Inches(5.5), Inches(0.6),
             "Simplify $(2x-5)(x+7) - (x+5)(2x-1)$.",
             size=14, color=TEXT_DARK, font="Cambria")
    # Why it's a problem
    add_text(s, Inches(0.7), Inches(4.15), Inches(5.7), Inches(2.0),
             "There is no way to reorder a single expression "
             "without inventing fake sentences. Other research papers "
             "would either skip these silently or fabricate trivial "
             "rewordings (which then pollute the SR signal).",
             size=11, color=TEXT_DARK, italic=True)

    # RIGHT: Our solution
    add_rect(s, Inches(6.7), Inches(1.7), Inches(6.1), Inches(4.6), LIGHT_BG)
    add_rect(s, Inches(6.7), Inches(1.7), Inches(6.1), Inches(0.5), GREEN_OK)
    add_text(s, Inches(6.9), Inches(1.75), Inches(6.0), Inches(0.4),
             "OUR DECISION  —  EXPLICIT SR-EXEMPTION",
             size=12, bold=True, color=TEXT_LIGHT, anchor=MSO_ANCHOR.MIDDLE)

    decisions = [
        ("Mark", "SR value set to sentinel \"SINGLE_SENTENCE\""),
        ("Validate", "Validator explicitly recognizes the sentinel as a valid exemption"),
        ("Exclude", "Builder skips these 24 records when generating SR prompts"),
        ("Disclose", "Result: 1,476 prompts/model instead of 1,500. Difference reported in the paper."),
    ]
    y = Inches(2.4)
    for hd, body in decisions:
        add_rect(s, Inches(6.9), y, Inches(1.3), Inches(0.7), SECONDARY)
        add_text(s, Inches(6.9), y, Inches(1.3), Inches(0.7), hd,
                 size=12, bold=True, color=TEXT_LIGHT,
                 align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        add_text(s, Inches(8.35), y + Inches(0.1), Inches(4.4), Inches(0.6),
                 body, size=11, color=TEXT_DARK)
        y += Inches(0.85)

    # Bottom callout
    add_rect(s, Inches(0.5), Inches(6.5), Inches(12.3), Inches(0.55), PRIMARY_DARK)
    add_text(s, Inches(0.7), Inches(6.55), Inches(12.0), Inches(0.45),
             "Research integrity over convenience: 300 × 5 − 24 = 1,476 prompts per model "
             "(transparently documented, not silently dropped).",
             size=12, bold=True, color=TEXT_LIGHT,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


# ── NEW: Fair Token Budget ──────────────────────────────────────────────────
def slide_fair_tokens():
    s = prs.slides.add_slide(BLANK)
    add_title_bar(s, "Methodology — Fair Token Budget Across Providers")
    add_footer(s)

    add_text(s, Inches(0.5), Inches(1.1), Inches(12.3), Inches(0.4),
             "How we ensured no model was unfairly truncated.",
             size=13, italic=True, color=MUTED)

    # Three-step timeline
    steps = [
        ("1", "DISCOVER",
         "Truncation detector flagged 62% of Gemini MATH responses as cut-off at max_tokens=1024. "
         "Without detection, this would have looked like a 39.5% MATH accuracy — completely misleading."),
        ("2", "SURGICAL RE-FETCH",
         "Removed ONLY the truncated entries from the saved output file. Resume-safe runner re-fetched "
         "exactly those entries with max_tokens=4096. No need to re-run the entire experiment."),
        ("3", "APPLY TO ALL 3",
         "Did the same for GPT-4o (20 truncated) and Claude (13 truncated). Every model given enough "
         "token budget where it needed it. Final truncation rates: GPT-4o 0.07%, Claude 0.00%, Gemini 1.96%."),
    ]
    y = Inches(1.7)
    for n, hd, body in steps:
        # Number badge
        add_rect(s, Inches(0.5), y, Inches(1.0), Inches(1.2), SECONDARY)
        add_text(s, Inches(0.5), y, Inches(1.0), Inches(1.2), n,
                 size=44, bold=True, color=ACCENT,
                 align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, font=FONT_HEADER)
        # Headline
        add_text(s, Inches(1.7), y, Inches(11.3), Inches(0.4),
                 hd, size=14, bold=True, color=PRIMARY_DARK, font=FONT_HEADER)
        # Body
        add_text(s, Inches(1.7), y + Inches(0.4), Inches(11.3), Inches(0.85),
                 body, size=11, color=TEXT_DARK)
        y += Inches(1.4)

    # Bottom impact callout
    add_rect(s, Inches(0.5), Inches(6.15), Inches(12.3), Inches(0.85), PRIMARY_DARK)
    add_text(s, Inches(0.7), Inches(6.25), Inches(12.0), Inches(0.35),
             "IMPACT", size=11, bold=True, color=ACCENT)
    add_text(s, Inches(0.7), Inches(6.55), Inches(12.0), Inches(0.4),
             "Gemini MATH accuracy: 39.5% → 91.4% (+52pp) after surgical re-fetch.    "
             "Total re-fetch cost: ~$0.80 across all 3 providers.",
             size=12, bold=True, color=TEXT_LIGHT)


# ── NEW: Evaluation System Upgrades ─────────────────────────────────────────
def slide_evaluation_upgrades():
    s = prs.slides.add_slide(BLANK)
    add_title_bar(s, "Methodology — Evaluation System Upgrades")
    add_footer(s)

    add_text(s, Inches(0.5), Inches(1.1), Inches(12.3), Inches(0.4),
             "Six concrete bugs that were quietly marking correct answers as wrong.",
             size=13, italic=True, color=MUTED)

    headers = ["#", "Issue (before)", "Fix (after)", "Impact"]
    rows = [
        ["1", "Nested \\boxed{} broken",
         "Brace-depth parser; last occurrence wins",
         "Critical — fixed MATH"],
        ["2", "1/2 ≠ 0.5",
         "Python Fraction equivalence",
         "Recovered MATH false-negatives"],
        ["3", "\"3 bolts\" ≠ \"3\"",
         "Units-stripping fallback",
         "+111 saves on GPT-4o (+7.5pp)"],
        ["4", "Custom LaTeX comparison",
         "Hendrycks math_equiv() (the MATH paper's checker)",
         "Publication-grade MATH eval"],
        ["5", "No truncation detection",
         "Provider-aware finish_reason check",
         "Caught Gemini 62% MATH truncation"],
        ["6", "Used pre-extracted prediction",
         "Re-extracts from raw response on every run",
         "Improvements work at $0 API cost"],
    ]
    add_table(s, Inches(0.5), Inches(1.65), Inches(12.3), Inches(4.0),
              headers, rows, font_size=11, header_font_size=12,
              col_align=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT])

    # Bottom: 21/21 tests pass + 1 line summary
    add_rect(s, Inches(0.5), Inches(5.85), Inches(12.3), Inches(1.15), PRIMARY_DARK)
    add_text(s, Inches(0.7), Inches(5.95), Inches(12.0), Inches(0.35),
             "ARCHITECTURAL WIN",
             size=11, bold=True, color=ACCENT)
    add_text(s, Inches(0.7), Inches(6.3), Inches(12.0), Inches(0.75),
             "Saving raw responses + re-runnable evaluator means we can iterate on extraction "
             "FOREVER at $0 API cost.    21/21 unit tests pass (run anytime via test_extract.py).",
             size=12, color=TEXT_LIGHT)


# ── Slide 13: Headline / Closer ─────────────────────────────────────────────
def slide_closer():
    s = prs.slides.add_slide(BLANK)
    add_rect(s, 0, 0, SLIDE_W, SLIDE_H, PRIMARY_DARK)
    add_rect(s, Inches(0.5), Inches(0.6), Inches(0.15), Inches(0.9), ACCENT)
    add_text(s, Inches(0.9), Inches(0.55), Inches(11), Inches(0.6),
             "KEY TAKEAWAYS", size=14, bold=True, color=ACCENT, font=FONT_HEADER)
    add_text(s, Inches(0.9), Inches(1.05), Inches(11), Inches(0.8),
             "Three Models, Three Robustness Profiles",
             size=34, bold=True, color=TEXT_LIGHT, font=FONT_HEADER)

    # Three columns — one per model
    cols = [
        ("GEMINI 2.5 FLASH", "92.82%", "MOST ACCURATE\nMOST ROBUST",
         "Best across every dataset. Swing across perturbations: ±1.7pp. Resilient to framing changes."),
        ("GPT-4o", "81.30%", "PARAPHRASE-BOOSTED",
         "Strong overall. Uniquely helped by cleaner paraphrased wording (+6.7pp). Hurt by sentence reordering (−2.2pp)."),
        ("CLAUDE SONNET 4.6", "79.81%", "EC-VULNERABLE",
         "Strong on raw originals (82.0%). Drops 8 pp when problems are framed inside a longer instruction context."),
    ]
    cy = Inches(2.3)
    cw = Inches(4.0)
    ch = Inches(4.2)
    for i, (name, acc, badge, body) in enumerate(cols):
        x = Inches(0.5 + i * 4.3)
        add_rect(s, x, cy, cw, ch, RGBColor(0x13, 0x44, 0x66))
        # Top accent
        add_rect(s, x, cy, cw, Inches(0.12), ACCENT)
        # Name
        add_text(s, x + Inches(0.2), cy + Inches(0.3), cw - Inches(0.4), Inches(0.4),
                 name, size=12, bold=True, color=ACCENT, font=FONT_HEADER)
        # Accuracy big number
        add_text(s, x + Inches(0.2), cy + Inches(0.8), cw - Inches(0.4), Inches(1.1),
                 acc, size=54, bold=True, color=TEXT_LIGHT,
                 align=PP_ALIGN.CENTER, font=FONT_HEADER)
        # Badge text
        add_text(s, x + Inches(0.2), cy + Inches(2.05), cw - Inches(0.4), Inches(0.7),
                 badge, size=12, bold=True, color=ACCENT,
                 align=PP_ALIGN.CENTER, font=FONT_HEADER)
        # Body
        add_text(s, x + Inches(0.3), cy + Inches(2.85), cw - Inches(0.6), Inches(1.3),
                 body, size=11, color=TEXT_LIGHT)

    # Footer
    add_text(s, Inches(0.5), Inches(7.05), Inches(12.3), Inches(0.4),
             "Klai Saif  |  David Lopez Escoriza  ·  NLP Project 2026  ·  University Politehnica of Bucharest",
             size=11, color=RGBColor(0xCC, 0xDD, 0xEE), align=PP_ALIGN.CENTER)


# ── Build deck ──────────────────────────────────────────────────────────────
def main():
    slide_title()
    slide_goal()
    slide_whats_new()
    slide_datasets()
    slide_variants()
    # ── Methodology block ──
    slide_single_sentence()
    slide_evaluation_upgrades()
    # ── Results ──
    slide_overall_accuracy()
    slide_perturbation_accuracy()
    slide_ad_rss()
    slide_flip_rate()
    slide_math_levels()
    # ── Closer (final milestone — no status, no next-steps slides) ──
    slide_closer()

    out = M3 / "NLP_Milestone3_Presentation_v1.pptx"
    prs.save(str(out))
    print(f"Saved: {out}")
    print(f"Slides: {len(prs.slides)}")


if __name__ == "__main__":
    main()
