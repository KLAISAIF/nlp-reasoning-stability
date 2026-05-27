"""Merge the 6 part files into hq_perturbations_claude.json"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"

PARTS = [
    "hq_part1_gsm8k_0_24.json",
    "hq_part2_gsm8k_25_49.json",
    "hq_part3_math_0_24.json",
    "hq_part4_math_25_49.json",
    "hq_part5_svamp_0_24.json",
    "hq_part6_svamp_25_49.json",
]

all_records = []
for fname in PARTS:
    path = PROCESSED / fname
    with open(path, encoding="utf-8") as f:
        records = json.load(f)
    print(f"  {fname}: {len(records)} records")
    all_records.extend(records)

print(f"\nTotal: {len(all_records)} records")

# Verify no duplicate IDs
ids = [r["id"] for r in all_records]
assert len(ids) == len(set(ids)), "Duplicate IDs found!"
print("No duplicate IDs.")

# Sort: gsm8k first, then math, then svamp; within dataset by source_index
order = {"gsm8k": 0, "math": 1, "svamp": 2}
all_records.sort(key=lambda r: (order.get(r["dataset"], 9), r["source_index"]))

out = PROCESSED / "hq_perturbations_claude.json"
with open(out, "w", encoding="utf-8") as f:
    json.dump(all_records, f, indent=2, ensure_ascii=False)
print(f"Saved -> {out}")
