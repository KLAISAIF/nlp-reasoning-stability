"""Generate proper SR (sentence-reordering) variants for the 25 records that
were incorrectly marked SINGLE_SENTENCE in the Claude batch."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data" / "processed" / "hq_perturbations_claude.json"

with open(PATH, encoding="utf-8") as f:
    records = json.load(f)

idx = {r["id"]: i for i, r in enumerate(records)}


def patch_sr(rid, text):
    records[idx[rid]]["variants"]["SR"] = text


def get_orig(rid):
    return records[idx[rid]]["original"]


# ── GSM8K (6 records) ─────────────────────────────────────────────────────────

patch_sr("gsm8k_main_test_00000001",
    "How many bolts in total does it take? A robe takes 2 bolts of blue fiber and half that much white fiber.")

patch_sr("gsm8k_main_test_00000017",
    "If she works 50 weeks a year, 35 hours a week as a teacher and 15 hours a week as a coach, what's her annual salary? "
    "Jill gets paid $20 per hour to teach and $30 to be a cheerleading coach.")

patch_sr("gsm8k_main_test_00000018",
    "How many dozens of eggs will she eat in 4 weeks? "
    "Claire makes a 3 egg omelet every morning for breakfast.")

patch_sr("gsm8k_main_test_00000023",
    "How many centimeters shorter will a candle be after burning from 1:00 PM to 5:00 PM? "
    "A candle melts by 2 centimeters every hour that it burns.")

patch_sr("gsm8k_main_test_00000026",
    "How many dollars did Mishka spend on all the clothing items? "
    "One pair of pants costs $22.50 and one pair of shoes costs $42. "
    "One pair of shorts costs $16.50. "
    "Mishka bought 3 pairs of shorts, 3 pairs of pants, and 3 pairs of shoes.")

patch_sr("gsm8k_main_test_00000030",
    "If their total age now is 162, calculate Allen's age 10 years from now. "
    "Darrell and Allen's ages are in the ratio of 7:11.")

# ── SVAMP (2 records) ─────────────────────────────────────────────────────────

patch_sr("svamp_main_all_00000028",
    "How many bottles of regular soda and diet soda did they have? "
    "A grocery store had 49 bottles of regular soda, 40 bottles of diet soda and 6 bottles of lite soda..")

patch_sr("svamp_main_all_00000046",
    "How many emails did Jack receive in the afternoon and evening? "
    "Jack received 4 emails in the morning, 5 emails in the afternoon and 8 emails in the evening..")

# ── MATH (17 records) ─────────────────────────────────────────────────────────

# math_8: contains ASY code — reuse it verbatim from the original
_o8 = get_orig("math_parquet_competition_math_00000008")
_asy8_s = _o8.index("[asy]")
_asy8_e = _o8.index("[/asy]") + len("[/asy]")
patch_sr("math_parquet_competition_math_00000008",
    "What is the value of $N$? "
    "The sequence of integers in the row of squares and in each of the two columns of squares form three distinct arithmetic sequences. "
    + _o8[_asy8_s:_asy8_e])

patch_sr("math_parquet_competition_math_00000010",
    "What is the sum of the coordinates of the center of the circle? "
    "The points $(9, -5)$ and $(-3, -1)$ are the endpoints of a diameter of a circle.")

patch_sr("math_parquet_competition_math_00000014",
    "What is $g(f(-2))$? Let $f(x)=x^3+3$ and $g(x) = 2x^2 + 2x +1$.")

patch_sr("math_parquet_competition_math_00000016",
    "Find the sum of the three smallest positive solutions to $x-\\lfloor x\\rfloor=\\frac1{\\lfloor x\\rfloor}.$ "
    "Express your answer as a mixed number. "
    "The greatest integer function, $\\lfloor x\\rfloor$, denotes the largest integer less than or equal to $x$. "
    "For example, $\\lfloor3.5\\rfloor=3$, $\\lfloor\\pi\\rfloor=3$ and $\\lfloor -\\pi\\rfloor=-4$.")

patch_sr("math_parquet_competition_math_00000019",
    "Assume that all faucets dispense water at the same rate. "
    "How long, in seconds, does it take six faucets to fill a 25-gallon tub? "
    "Three faucets fill a 100-gallon tub in 6 minutes.")

patch_sr("math_parquet_competition_math_00000020",
    "Express your answer as an ordered pair. "
    "At what point does the line containing the points $(1, 7)$ and $(3, 11)$ intersect the $y$-axis?")

patch_sr("math_parquet_competition_math_00000023",
    "Find the greatest possible value of $k$. "
    "The roots of the equation $x^2+kx+5 = 0$ differ by $\\sqrt{61}$.")

patch_sr("math_parquet_competition_math_00000024",
    "Express your answer as a common fraction. "
    "Find the value of $x$ that satisfies $\\frac{\\sqrt{3x+5}}{\\sqrt{6x+5}}=\\frac{\\sqrt{5}}{3}$.")

patch_sr("math_parquet_competition_math_00000025",
    "What is the area of the square? "
    "The points $(-1,4)$ and $(2,-3)$ are adjacent vertices of a square.")

patch_sr("math_parquet_competition_math_00000030",
    "Express your answer in simplest form. Rationalize the denominator: $\\frac{1}{\\sqrt{2}-1}$.")

patch_sr("math_parquet_competition_math_00000035",
    "Express your answer as a decimal. "
    "Find the value of $x$ if $x$ is positive and $x\\cdot\\lfloor x\\rfloor=70$.")

patch_sr("math_parquet_competition_math_00000037",
    "What is the value of $f(4)$? The function $f(x)$ is defined by $f(x)=x^{2}-x$.")

patch_sr("math_parquet_competition_math_00000038",
    "Separate your answers using commas and express them in increasing order. "
    "What are all of the positive integer values of $x$ such that the triangle exists? "
    "A triangle has three sides of the following side lengths: $7$, $10$, and $x^2$.")

patch_sr("math_parquet_competition_math_00000039",
    "What is the sum of all integers for which this is true? "
    "The square of an integer is 182 greater than the integer itself.")

patch_sr("math_parquet_competition_math_00000040",
    "What is the maximum height of the ball, in feet? "
    "A ball travels on a parabolic path in which the height (in feet) is given by the expression $-16t^2+64t+31$, "
    "where $t$ is the time after launch.")

patch_sr("math_parquet_competition_math_00000046",
    "If $(a,b)$ is the center of $C$ and $r$ is its radius, what is the value of $a+b+r$? "
    "Let $C$ be the circle with equation $x^2-6y-3=-y^2-4x$.")

patch_sr("math_parquet_competition_math_00000047",
    "What is the value of $m$ if $2f(4) = g(4)$? "
    "The functions $f(x) = x^2-2x + m$ and $g(x) = x^2-2x + 4m$ are evaluated when $x = 4$.")

# ── Save ──────────────────────────────────────────────────────────────────────
with open(PATH, "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2, ensure_ascii=False)
print(f"Patched 25 SR variants -> {PATH}")
