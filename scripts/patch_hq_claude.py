"""Patch the 20 validation failures in hq_perturbations_claude.json."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data" / "processed" / "hq_perturbations_claude.json"

with open(PATH, encoding="utf-8") as f:
    records = json.load(f)

idx = {r["id"]: i for i, r in enumerate(records)}

def patch(rid, key, text):
    records[idx[rid]]["variants"][key] = text

# ── GSM8K fixes ────────────────────────────────────────────────────────────────

# 04: PP added '3' (original says "three cups")
patch("gsm8k_main_test_00000004", "PP",
    "Wendi owns a flock of 20 chickens, and each bird receives three cups of a mixed "
    "seed, mealworm, and vegetable feed every day, split across three feedings. During "
    "the morning feeding she distributes 15 cups, and in the afternoon session she hands "
    "out another 25 cups. How many cups must she set aside for the evening feeding?")

# 06: PP missing '4' (used "four times" but original has '4')
patch("gsm8k_main_test_00000006", "PP",
    "The number of sheep in Toulouse is double what Charleston has, while Charleston "
    "holds 4 times as many sheep as Seattle. Given that Seattle's flock numbers 20 sheep, "
    "what is the combined total across all three locations?")

# 08: PP added '30' ('30mph' in original has no word-boundary; PP had '30 mph' with space)
patch("gsm8k_main_test_00000008", "PP",
    "After driving away from home at 60 mph for 3 hours, John remembers he left something "
    "behind and heads back. His return trip is supposed to take 4 hours, but the first 2 "
    "are lost to standstill traffic. He then manages 30mph for the next half-hour, and "
    "spends the remainder of the 4 hours driving at 80 mph. How many miles from home is he "
    "when those 4 hours are up?")

# 14: PP missing '25' (used "a quarter" but original has '25')
patch("gsm8k_main_test_00000014", "PP",
    "A dance studio has 20 students enrolled across three styles. One fifth of them chose "
    "contemporary dance. Of those left, 25% signed up for jazz. Everyone else joined the "
    "hip-hop class. What share of the whole class does the hip-hop group represent, "
    "expressed as a percentage?")

# 15: PP missing '2' (used "two investment options" but original has '2')
patch("gsm8k_main_test_00000015", "PP",
    "A trader is weighing 2 investment options: spending $5,000 on jewelry or $8,000 on "
    "electronics. His advisor forecasts a 2.5% rise in the jewelry market and a 1.2% "
    "increase in the electronics market over the coming month. The trader wants to pick "
    "whichever option generates the larger return. What is that maximum profit?")

# 19: PP missing '1', added '2' (original "1 hour" and "two miles")
patch("gsm8k_main_test_00000019", "PP",
    "On a 12-mile hike, Marissa covers the first 4 miles in 1 hour and the following two "
    "miles in the next hour. She has a goal of finishing the entire trail at an average "
    "pace of 4 miles per hour. At what speed must she complete the rest of the route?")

# 20: PP added '1' (original says "one liter" spelled out)
patch("gsm8k_main_test_00000020", "PP",
    "Starting with 10 liters of orange drink (two-thirds of which is water) and 15 liters "
    "of pineapple drink (three-fifths water), I attempt to combine them. During pouring, "
    "one liter of the orange drink is accidentally spilled. Of the 24 liters that remain, "
    "how many liters are water?")

# 29: PP added '5' (original says "five dollars less" spelled out)
patch("gsm8k_main_test_00000029", "PP",
    "While shopping for shoes, Gloria is torn between a pair of boots and two pairs of "
    "heels. The two heel pairs combined cost five dollars less than the boots. One pair "
    "of heels is priced at $33, and the other pair costs double that. What is the price "
    "of the boots?")

# 32: PP missing '5' (original has '.5 hours' → '5' extracted; PP said "half an hour")
patch("gsm8k_main_test_00000032", "PP",
    "As a dog carer, John looks after 10 dogs, devoting .5 hours per dog each day to "
    "walking and general care. How many hours in total does he put into dog care over "
    "the course of a full week?")

# 35: PP missing '20' (used "opening half" instead of mentioning the 20 minutes)
patch("gsm8k_main_test_00000035", "PP",
    "During a 40-minute ping pong match split into two 20-minute halves, Mike earns "
    "4 points in the first half. His performance improves by 25% in the second half. "
    "What is his total point tally for the whole match?")

# 39: PP added '6' (original says "six hours" spelled out)
patch("gsm8k_main_test_00000039", "PP",
    "Dana skips at 3 miles per hour, which is half her running speed, and she runs four "
    "times as fast as she walks. Over a six-hour period in which she runs for one-third "
    "of the time and walks for the remaining two-thirds, what total distance does she cover?")

# 46: II added '1968' (year from the Post-it trivia)
patch("gsm8k_main_test_00000046", "II",
    "Candice put 80 post-it notes in her purse before she headed out to her job at the "
    "coffee shop. On her way, she stopped off at the store and purchased a package of "
    "Post-it notes; At work, she placed a single Post-it note on each of 220 different "
    "cups of coffee. Post-it notes are one of the most widely used stationery products "
    "in offices around the world. If she had 23 post-it notes remaining overall, how many "
    "Post-it notes were in the package that she purchased?")

# 49: PP missing '3' and '4' (original has '3/4'; PP said "Three quarters")
patch("gsm8k_main_test_00000049", "PP",
    "The apartment block where Richard lives has 15 storeys, with 8 apartments per storey. "
    "3/4 of all the units are currently tenanted. How many apartments in the building "
    "are empty?")

# ── MATH fixes ─────────────────────────────────────────────────────────────────

# 03: PP added '1','2','3' (LaTeX spacing changed word boundaries)
patch("math_parquet_competition_math_00000003", "PP",
    "Compute the value of $\\left\\lceil3\\left(6-\\frac12\\right)\\right\\rceil$.")

# 06: PP missing '0' (used "positive q" instead of "q>0")
patch("math_parquet_competition_math_00000006", "PP",
    "Find all values of $p$ for which the inequality "
    "$$\\frac{3(pq^2+p^2q+3q^2+3pq)}{p+q} > 2p^2q$$ holds for every $q>0$. "
    "Give your answer as an interval, expressed in decimal form.")

# 16: PP missing '5', added '1' and '3.5' (LaTeX spacing changed extraction)
patch("math_parquet_competition_math_00000016", "PP",
    "Recall that the floor function $\\lfloor x\\rfloor$ gives the greatest integer not "
    "exceeding $x$ (e.g. $\\lfloor3.5\\rfloor=3$, $\\lfloor\\pi\\rfloor=3$, "
    "$\\lfloor-\\pi\\rfloor=-4$). Among all positive solutions to "
    "$x-\\lfloor x\\rfloor=\\frac1{\\lfloor x\\rfloor}$, add up the three smallest. "
    "Express your result as a mixed number.")

# 19: PP added '3' (used "3 identical faucets" but original says "Three")
patch("math_parquet_competition_math_00000019", "PP",
    "Assuming all faucets flow at the same constant rate, if three faucets fill a "
    "100-gallon tub in 6 minutes, how many seconds would it take six faucets to fill "
    "a 25-gallon tub?")

# 43: II added '10' (from "multiplying by a power of 10")
patch("math_parquet_competition_math_00000043", "II",
    "Express $\\frac{0.\\overline{666}}{1.\\overline{333}}$ as a common fraction. "
    "Repeating decimals can always be converted to equivalent fractions using algebraic "
    "manipulation.")

# ── SVAMP fixes ────────────────────────────────────────────────────────────────

# 29: PP missing '3' (Dan's $3 not mentioned)
patch("svamp_main_all_00000029", "PP",
    "Dan has $ 3. He purchased 2 identically priced candy bars for a combined total "
    "of $ 4. What was the price of each individual candy bar?")

# 48: PP missing '34' (34 hours not mentioned)
patch("svamp_main_all_00000048", "PP",
    "Over two days, Julia played tag — joining 12 children on Monday and 14 on Tuesday, "
    "spending a total of 34 hours playing. How many children did she play with "
    "across both days?")

# ── Save ───────────────────────────────────────────────────────────────────────
with open(PATH, "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2, ensure_ascii=False)
print(f"Patched and saved -> {PATH}")
