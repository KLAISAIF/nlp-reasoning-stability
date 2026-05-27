"""Fix residual UTF-8/latin-1 mojibake in the source batch files and the part
files so re-enrichment never re-introduces broken characters."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

PROCESSED = Path(__file__).resolve().parents[1] / "data" / "processed"

# Mojibake mappings: corrupted -> correct (longest first so we don't double-replace)
FIXES = [
    ("â€\x9d",  "”"),  # right double quote
    ("â€\x9c",  "“"),  # left double quote
    ("â€\x99",  "'"),       # right single quote (apostrophe)
    ("â€™",    "'"),         # same as above, different encoding form
    ("â€œ",    "“"),
    ("â€”", "—"),  # em dash
    ("â€\"",   "—"),    # em dash variant
    ("Ã©",     "é"),    # é
    ("Ã¨",     "è"),    # è
    ("Ã ",     "à"),    # à
]


def clean_value(v):
    if isinstance(v, str):
        for bad, good in FIXES:
            v = v.replace(bad, good)
    return v


def deep_clean(obj):
    if isinstance(obj, dict):
        return {k: deep_clean(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [deep_clean(x) for x in obj]
    return clean_value(obj)


def fix_file(path: Path) -> int:
    with open(path, encoding="utf-8") as f:
        before = f.read()
    cleaned = deep_clean(json.loads(before))
    after = json.dumps(cleaned, indent=2, ensure_ascii=False)
    if after == before:
        return 0
    # Count how many of each pattern were replaced
    n_replacements = sum(before.count(bad) for bad, _ in FIXES)
    with open(path, "w", encoding="utf-8") as f:
        f.write(after)
    return n_replacements


TARGETS = [
    "claude_batch_0_49.json",
    "gpt_batch_50_99.json",
    "hq_part1_gsm8k_0_24.json",
    "hq_part2_gsm8k_25_49.json",
    "hq_part3_math_0_24.json",
    "hq_part4_math_25_49.json",
    "hq_part5_svamp_0_24.json",
    "hq_part6_svamp_25_49.json",
    "hq_perturbations_claude.json",
    "hq_perturbations_gpt.json",
]

total = 0
for name in TARGETS:
    p = PROCESSED / name
    if not p.exists():
        print(f"  SKIP (not found): {name}")
        continue
    n = fix_file(p)
    print(f"  {name}: {n} replacements")
    total += n

print(f"\nTotal mojibake characters replaced: {total}")
