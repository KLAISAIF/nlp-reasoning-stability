"""
Surgically remove truncated entries from a provider's output file so that
relaunching api_runner with higher --max-tokens will re-fetch only them.

Usage:
  py -3 scripts/rerun_truncated_gemini.py <provider_tag>
  e.g.   py -3 scripts/rerun_truncated_gemini.py gpt4o
         py -3 scripts/rerun_truncated_gemini.py claude
         py -3 scripts/rerun_truncated_gemini.py gemini
"""
import argparse
import json
import shutil
import sys
from pathlib import Path
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from extract import is_truncated  # type: ignore  # noqa: E402

RESULTS = SCRIPT_DIR.parent / "results" / "hq"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("tag", choices=["gemini", "gpt4o", "claude"],
                   help="Provider tag (matches raw_outputs_<tag>.json)")
    args = p.parse_args()

    output = RESULTS / f"raw_outputs_{args.tag}.json"
    backup = RESULTS / f"raw_outputs_{args.tag}.before_rerun.json"

    with open(output, encoding="utf-8") as f:
        rows = json.load(f)
    print(f"Loaded {len(rows)} rows from {output.name}")

    truncated, clean = [], []
    for r in rows:
        if is_truncated(r.get("raw_response")):
            truncated.append(r)
        else:
            clean.append(r)

    print(f"Truncated: {len(truncated)}")
    by_ds = Counter(r["input_id"].split("_")[0] for r in truncated)
    print(f"  by dataset prefix: {dict(by_ds)}")

    if not truncated:
        print("No truncated entries — nothing to do.")
        return

    shutil.copy(output, backup)
    print(f"Backup saved -> {backup.name}")

    with open(output, "w", encoding="utf-8") as f:
        json.dump(clean, f, indent=2, ensure_ascii=False)
    print(f"Saved cleaned file with {len(clean)} rows (removed {len(truncated)})")
    print()
    print(f"Next: .\\scripts\\run_model.ps1 {args.tag.replace('gpt4o','openai').replace('claude','anthropic')} "
          f"--max-tokens 4096 --max-requests {len(truncated)+5}")


if __name__ == "__main__":
    main()
