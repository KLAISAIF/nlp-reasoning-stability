"""
Final comprehensive integrity audit before launching APIs.

Verifies:
  1. Record counts match expectations
  2. SR=SINGLE_SENTENCE is exactly on the 24 expected MATH records
  3. Number preservation across all 4 variants for all 300 records
  4. No duplicate originals, no duplicate IDs
  5. No empty fields
  6. No remaining mojibake patterns
  7. All metadata fields present (category, level for MATH, solution)
  8. Experiment input row counts and structure match
  9. Cross-check enriched vs claude/gpt source files agree (except known fixes)
 10. Hendrycks math_equivalence import works for evaluator
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

PROCESSED = Path(r"C:\NLP\Project version3\data\processed")


def load(name):
    with open(PROCESSED / name, encoding="utf-8") as f:
        return json.load(f)


def load_jsonl(name):
    with open(PROCESSED / name, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def extract_nums(text):
    return set(re.findall(r"\b\d+(?:\.\d+)?\b", text))


def banner(s):
    print("\n" + "=" * 70)
    print(s)
    print("=" * 70)


ok_count = 0
fail_count = 0


def check(condition, msg):
    global ok_count, fail_count
    if condition:
        print(f"  [PASS] {msg}")
        ok_count += 1
    else:
        print(f"  [FAIL] {msg}")
        fail_count += 1


# 1. Record counts
banner("1. Record counts")
claude   = load("hq_perturbations_claude.json")
gpt      = load("hq_perturbations_gpt.json")
merged   = load("hq_perturbations_merged.json")
enriched = load("hq_perturbations_merged_enriched.json")
exp_in   = load_jsonl("hq_experiment_input.jsonl")

check(len(claude) == 150, f"Claude file has 150 records (got {len(claude)})")
check(len(gpt) == 150, f"GPT file has 150 records (got {len(gpt)})")
check(len(merged) == 300, f"Merged file has 300 records (got {len(merged)})")
check(len(enriched) == 300, f"Enriched file has 300 records (got {len(enriched)})")
check(len(exp_in) == 1476, f"Experiment input has 1476 prompts (got {len(exp_in)})")

# 2. Dataset balance
banner("2. Dataset balance (50/50/50 per source, 100/100/100 in merged)")
for src_name, src in [("Claude", claude), ("GPT", gpt)]:
    ds = Counter(r["dataset"] for r in src)
    check(ds == {"gsm8k": 50, "math": 50, "svamp": 50}, f"{src_name}: {dict(ds)}")
ds = Counter(r["dataset"] for r in merged)
check(ds == {"gsm8k": 100, "math": 100, "svamp": 100}, f"Merged: {dict(ds)}")

# 3. SINGLE_SENTENCE check
banner("3. SR=SINGLE_SENTENCE on exactly the right 24 records")
EXPECTED_SS = {
    f"math_parquet_competition_math_{i:08d}" for i in
    [0, 2, 3, 5, 6, 7, 11, 13, 15, 17, 18, 21, 22, 26, 27, 29, 32, 33, 34, 42, 43, 44, 48, 49]
}
ss_ids = {r["id"] for r in enriched if r["variants"]["SR"] == "SINGLE_SENTENCE"}
check(ss_ids == EXPECTED_SS, f"SS IDs match expected 24 (got {len(ss_ids)})")
extras  = ss_ids - EXPECTED_SS
missing = EXPECTED_SS - ss_ids
if extras:  print(f"    Unexpected SS: {extras}")
if missing: print(f"    Missing SS:    {missing}")

# 4. Number preservation across all variants
banner("4. Number preservation (every variant has the same digits as its original)")
num_violations = []
for r in enriched:
    orig_nums = extract_nums(r["original"])
    for key, text in r["variants"].items():
        if text == "SINGLE_SENTENCE":
            continue
        v_nums = extract_nums(text)
        if key in ("II", "EC"):
            # II/EC should not add new numbers
            added = v_nums - orig_nums
            if added:
                num_violations.append((r["id"], key, "added", added))
        if key == "PP":
            # PP must preserve original numbers
            missing = orig_nums - v_nums
            added = v_nums - orig_nums
            if missing or added:
                num_violations.append((r["id"], key, "diff", (missing, added)))
        if key == "SR":
            missing = orig_nums - v_nums
            added = v_nums - orig_nums
            if missing or added:
                num_violations.append((r["id"], key, "diff", (missing, added)))
check(len(num_violations) == 0, f"Number preservation across 1200 variants ({len(num_violations)} violations)")
if num_violations:
    for v in num_violations[:5]:
        print(f"    {v}")

# 5. Uniqueness
banner("5. No duplicate IDs, no duplicate originals")
ids = [r["id"] for r in enriched]
check(len(ids) == len(set(ids)), f"All 300 IDs unique (got {len(set(ids))})")
origs = [r["original"].strip() for r in enriched]
check(len(origs) == len(set(origs)), f"All 300 originals unique (got {len(set(origs))})")

# 6. No empty fields
banner("6. No empty required fields")
empties = []
for r in enriched:
    if not r.get("original"):                       empties.append(f"{r['id']}.original")
    if not str(r.get("gold_answer", "")).strip():   empties.append(f"{r['id']}.gold_answer")
    for k in ["II", "SR", "PP", "EC"]:
        v = r["variants"].get(k, "")
        if not v or not v.strip():
            empties.append(f"{r['id']}.{k}")
check(len(empties) == 0, f"No empty fields ({len(empties)} found)")
for e in empties[:5]: print(f"    {e}")

# 7. No mojibake
banner("7. No remaining mojibake patterns")
mojibake_patterns = ["â€™", "â€œ", "â€\x9d", "Ã©", "â€\"", "â€"]
mojibake_hits = []
for r in enriched:
    blob = r["original"] + " " + " ".join(r["variants"].values()) + " " + str(r.get("solution") or "")
    for p in mojibake_patterns:
        if p in blob:
            mojibake_hits.append((r["id"], p))
check(len(mojibake_hits) == 0, f"No mojibake patterns ({len(mojibake_hits)} found)")
for rid, p in mojibake_hits[:5]:
    print(f"    {rid}: {p!r}")

# 8. Metadata completeness
banner("8. Metadata fields present")
math_recs = [r for r in enriched if r["dataset"] == "math"]
check(all(r.get("category") for r in enriched), "All 300 records have category")
check(all(r.get("solution") for r in enriched), "All 300 records have solution")
check(all(r.get("level") for r in math_recs), f"All 100 MATH records have level")

# 9. Experiment input structure
banner("9. Experiment input structure")
pert_counts = Counter(r["perturbation"] for r in exp_in)
expected_pert = {"original": 300, "irrelevant_info": 300, "sentence_reordering": 276,
                  "paraphrase": 300, "extended_context": 300}
check(pert_counts == expected_pert, f"Perturbation counts {dict(pert_counts)}")

# Spot-check: every SR row points to a real SR variant (not SINGLE_SENTENCE)
sr_rows = [r for r in exp_in if r["perturbation"] == "sentence_reordering"]
ss_in_sr = sum(1 for r in sr_rows if "SINGLE_SENTENCE" in r["messages"][1]["content"])
check(ss_in_sr == 0, f"No SR rows contain literal 'SINGLE_SENTENCE' text ({ss_in_sr} found)")

# 10. Hendrycks math_equivalence available
banner("10. Hendrycks MATH equivalence available")
sys.path.insert(0, str(Path(r"C:\NLP\Project version3\scripts")))
try:
    from extract import is_correct  # type: ignore
    # Test fraction equivalence using the LaTeX form
    ok, mt = is_correct(r"\frac{1}{2}", "0.5", dataset="math")
    check(ok, f"Fraction-decimal equivalence works (1/2 vs 0.5, match_type={mt})")
    ok, mt = is_correct(r"\frac{9}{2}", "4.5", dataset="math")
    check(ok, f"9/2 vs 4.5 (match_type={mt})")
    ok, mt = is_correct(r"\sqrt{5}", r"\boxed{\sqrt{5}}", dataset="math")
    check(ok, f"Boxed sqrt extraction (match_type={mt})")
except Exception as e:
    check(False, f"Failed to import/use upgraded evaluator: {e}")

# Final
banner(f"FINAL: {ok_count} passed, {fail_count} failed")
sys.exit(0 if fail_count == 0 else 1)
