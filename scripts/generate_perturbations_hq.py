"""
High-Quality Perturbation Generator
Uses an LLM (Claude or GPT-4o) to generate the 4 perturbation variants.

Claude batch  : questions with source_index 0-49  per dataset
GPT batch     : questions with source_index 50-99 per dataset

Usage:
    # Claude generates its batch (needs ANTHROPIC_API_KEY)
    python scripts/generate_perturbations_hq.py --provider anthropic --batch claude --model claude-sonnet-4-6

    # GPT generates its batch (needs OPENAI_API_KEY)
    python scripts/generate_perturbations_hq.py --provider openai --batch gpt --model gpt-4o

Outputs:
    data/processed/hq_perturbations_claude.json
    data/processed/hq_perturbations_gpt.json
"""

import argparse
import json
import os
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT         = Path(__file__).resolve().parents[1]
CLAUDE_BATCH = ROOT / "data" / "processed" / "claude_batch_0_49.json"
GPT_BATCH    = ROOT / "data" / "processed" / "gpt_batch_50_99.json"
OUT_CLAUDE   = ROOT / "data" / "processed" / "hq_perturbations_claude.json"
OUT_GPT      = ROOT / "data" / "processed" / "hq_perturbations_gpt.json"


# ---------------------------------------------------------------------------
# Generation prompt
# ---------------------------------------------------------------------------

SYSTEM_PROMPT = """You are an expert at creating high-quality mathematical word problem perturbations for NLP research.

Your task is to generate 4 semantically-equivalent variants of a math problem. Each variant must:
- Preserve the EXACT same gold answer
- Preserve ALL key numbers from the original
- Be clearly written in English

STRICT RULES per variant type:

II — Irrelevant Information:
  - Add ONE realistic sentence that adds zero mathematical information
  - Do NOT add any new numbers (not even obviously irrelevant ones)
  - The sentence should sound natural, not like a disclaimer

SR — Sentence Reordering:
  - Rearrange the ORDER of information-bearing sentences
  - Keep ALL facts, numbers, and the question sentence intact
  - The final question (e.g. "How many...?") must remain last
  - For LaTeX/formula problems: only reorder natural-language sentences; never split a formula
  - Do NOT return placeholders such as "SINGLE_SENTENCE"
  - If the problem is a single sentence, restructure the sentence by moving the request/question first and the given facts after it, while preserving all formulas and numbers

PP — Paraphrase:
  - Completely rewrite the problem using different vocabulary and sentence structure
  - Do NOT do simple word swaps (e.g. "What is" → "Determine")
  - Write it as a native English speaker would naturally say the same thing
  - Every number from the original MUST appear in the paraphrase
  - The mathematical meaning must be identical

EC — Extended Context:
  - Add a realistic framing sentence BEFORE the problem (classroom, shop, trip, exam, tutoring, recipe, etc.)
  - Do NOT change the original problem text itself — append it after the context
  - Do NOT add new numbers

Return ONLY a valid JSON object in this exact format (no markdown, no explanation):
{
  "II": "...",
  "SR": "...",
  "PP": "...",
  "EC": "..."
}"""

USER_TEMPLATE = """Generate 4 high-quality perturbations for this math problem.

Dataset: {dataset}
Gold answer: {answer}
Original problem:
{question}

Return only the JSON object with keys II, SR, PP, EC."""


# ---------------------------------------------------------------------------
# API callers (raw urllib, no external dependencies)
# ---------------------------------------------------------------------------

def call_anthropic(question: str, dataset: str, answer: str, model: str, timeout: int) -> str:
    api_key = os.environ.get("ANTHROPIC_API_KEY", "")
    if not api_key:
        raise RuntimeError("ANTHROPIC_API_KEY not set")

    user_msg = USER_TEMPLATE.format(dataset=dataset, answer=answer, question=question)
    payload = json.dumps({
        "model": model,
        "max_tokens": 1024,
        "temperature": 0.3,
        "system": SYSTEM_PROMPT,
        "messages": [{"role": "user", "content": user_msg}],
    }).encode("utf-8")

    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=payload,
        headers={
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return "".join(b.get("text", "") for b in data.get("content", []) if b.get("type") == "text")


def call_openai(question: str, dataset: str, answer: str, model: str, timeout: int) -> str:
    api_key = os.environ.get("OPENAI_API_KEY", "")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not set")

    user_msg = USER_TEMPLATE.format(dataset=dataset, answer=answer, question=question)
    payload = json.dumps({
        "model": model,
        "temperature": 0.3,
        "max_tokens": 1024,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user",   "content": user_msg},
        ],
    }).encode("utf-8")

    req = urllib.request.Request(
        "https://api.openai.com/v1/chat/completions",
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data["choices"][0]["message"]["content"]


# ---------------------------------------------------------------------------
# Parse + light-validate the LLM JSON response
# ---------------------------------------------------------------------------

REQUIRED_KEYS = {"II", "SR", "PP", "EC"}


def parse_response(raw: str) -> dict | None:
    """Extract the JSON object from the LLM response."""
    # Strip markdown code fences if present
    raw = re.sub(r"```(?:json)?", "", raw).strip()
    # Find first { ... }
    match = re.search(r"\{.*\}", raw, re.DOTALL)
    if not match:
        return None
    try:
        obj = json.loads(match.group())
    except json.JSONDecodeError:
        return None
    if not REQUIRED_KEYS.issubset(obj.keys()):
        return None
    return obj


def quick_validate(variants: dict, original: str, answer: str) -> dict:
    """
    Lightweight sanity checks. Full validation is done by validate_perturbations_hq.py.
    Returns a quality dict with flags.
    """
    issues = []

    for key in REQUIRED_KEYS:
        v = variants.get(key, "").strip()
        if not v:
            issues.append(f"{key} is empty")
            continue
        if v.strip().upper() == "SINGLE_SENTENCE":
            issues.append(f"{key} is a placeholder, not a usable perturbation")
        if v == original:
            issues.append(f"{key} is identical to original")
        if len(v) < 10:
            issues.append(f"{key} is suspiciously short")

    # PP-specific: check it's not a trivial word swap
    pp = variants.get("PP", "")
    if pp and pp.lower().replace(" ", "") == original.lower().replace(" ", ""):
        issues.append("PP appears to be a trivial rewrite")

    return {
        "same_answer": True,   # deep check is in validate_perturbations_hq.py
        "same_numbers": True,  # deep check is in validate_perturbations_hq.py
        "issues": issues,
        "passed": len(issues) == 0,
    }


# ---------------------------------------------------------------------------
# Main generation loop
# ---------------------------------------------------------------------------

def load_batch(batch: str) -> list[dict]:
    path = CLAUDE_BATCH if batch == "claude" else GPT_BATCH
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    records = []
    for dataset_name, items in data.items():
        for source_index, item in enumerate(items):
            records.append({**item, "source_index": source_index})
    return records


def load_existing(out_path: Path) -> tuple[list, set]:
    if not out_path.exists():
        return [], set()
    with open(out_path, encoding="utf-8") as f:
        existing = json.load(f)
    done = {r["id"] for r in existing}
    return existing, done


def save_atomic(results: list, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_suffix(".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    tmp.replace(out_path)


def generate(args) -> None:
    records  = load_batch(args.batch)
    out_path = OUT_CLAUDE if args.batch == "claude" else OUT_GPT
    results, done = load_existing(out_path)

    generated_by = f"claude-{args.model}" if args.provider == "anthropic" else f"gpt-{args.model}"

    print(f"Batch: {args.batch} | Provider: {args.provider} | Model: {args.model}")
    print(f"Questions: {len(records)} | Already done: {len(done)}")

    for i, rec in enumerate(records):
        rec_id = rec["id"]
        if rec_id in done:
            print(f"  [{i+1}/{len(records)}] SKIP {rec_id}")
            continue

        dataset  = rec["dataset"]
        question = rec["question"]
        answer   = str(rec["answer"])

        print(f"  [{i+1}/{len(records)}] {rec_id} ({dataset}) answer={answer}")

        raw = None
        for attempt in range(1, args.retries + 2):
            try:
                if args.provider == "anthropic":
                    raw = call_anthropic(question, dataset, answer, args.model, args.timeout)
                else:
                    raw = call_openai(question, dataset, answer, args.model, args.timeout)
                break
            except urllib.error.HTTPError as e:
                try:
                    body = e.read().decode("utf-8", errors="replace")[:500]
                except Exception:
                    body = ""
                wait = 2 ** attempt
                print(f"    Attempt {attempt} failed: {e}. {body} Retrying in {wait}s...")
                time.sleep(wait)
            except urllib.error.URLError as e:
                wait = 2 ** attempt
                print(f"    Attempt {attempt} failed: {e}. Retrying in {wait}s...")
                time.sleep(wait)

        if raw is None:
            print(f"    ERROR: all retries failed for {rec_id}")
            continue

        variants = parse_response(raw)
        if variants is None:
            print(f"    ERROR: could not parse JSON for {rec_id}. Raw: {raw[:200]}")
            continue

        quality = quick_validate(variants, question, answer)
        if quality["issues"]:
            print(f"    WARN: quality issues: {quality['issues']}")

        result = {
            "id":           rec_id,
            "source_index": rec["source_index"],
            "dataset":      dataset,
            "generated_by": generated_by,
            "gold_answer":  answer,
            "original":     question,
            "variants":     variants,
            "quality":      quality,
        }
        results.append(result)
        done.add(rec_id)
        save_atomic(results, out_path)

        time.sleep(args.delay)

    passed  = sum(1 for r in results if r["quality"]["passed"])
    print(f"\nDone. {len(results)} generated | {passed} passed quick validation | saved to {out_path}")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--provider", choices=["anthropic", "openai"], required=True)
    parser.add_argument("--batch",    choices=["claude", "gpt"],       required=True)
    parser.add_argument("--model",    default=None,
                        help="Model ID. Defaults: anthropic=claude-3-5-sonnet-20241022, openai=gpt-4o")
    parser.add_argument("--retries",  type=int,   default=3)
    parser.add_argument("--timeout",  type=int,   default=60)
    parser.add_argument("--delay",    type=float, default=0.5,
                        help="Seconds between API calls")
    args = parser.parse_args()

    if args.model is None:
        args.model = "claude-sonnet-4-6" if args.provider == "anthropic" else "gpt-4o"

    generate(args)
