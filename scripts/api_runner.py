import argparse
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

from evaluate import extract_candidate_answer


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = PROJECT_ROOT / "data" / "processed" / "experiment_input.jsonl"
DEFAULT_OUTPUT = PROJECT_ROOT / "results" / "raw_outputs.json"
DEFAULT_LOG = PROJECT_ROOT / "results" / "api_runner.log.jsonl"


def read_jsonl(path):
    with Path(path).open("r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                yield json.loads(line)


def read_json_array(path):
    path = Path(path)
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def write_json_array_atomic(path, rows):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_suffix(path.suffix + ".tmp")
    with tmp_path.open("w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2, ensure_ascii=False)
    tmp_path.replace(path)


def append_log(path, event):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(event, ensure_ascii=False) + "\n")


def load_existing_keys(path):
    rows = read_json_array(path)
    keys = {(row["id"], row["model"], row["variant"]) for row in rows}
    return rows, keys


def row_to_prompt(row):
    messages = row.get("messages")
    if messages:
        return "\n\n".join(f"{message['role'].upper()}: {message['content']}" for message in messages)
    return row.get("prompt") or row.get("question") or ""


def openai_chat_completion(model, messages, temperature, timeout, max_tokens):
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set.")

    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
    }
    if max_tokens:
        payload["max_tokens"] = max_tokens
    body = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        "https://api.openai.com/v1/chat/completions",
        data=body,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        data = json.loads(response.read().decode("utf-8"))
    return data["choices"][0]["message"]["content"], data


def anthropic_messages(model, messages, temperature, timeout, max_tokens):
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError("ANTHROPIC_API_KEY is not set.")

    system_messages = [message["content"] for message in messages if message["role"] == "system"]
    chat_messages = [
        {"role": message["role"], "content": message["content"]}
        for message in messages
        if message["role"] in {"user", "assistant"}
    ]
    payload = {
        "model": model,
        "max_tokens": max_tokens or 256,
        "temperature": temperature,
        "messages": chat_messages,
    }
    if system_messages:
        payload["system"] = "\n\n".join(system_messages)

    body = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=body,
        headers={
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        data = json.loads(response.read().decode("utf-8"))
    text = "".join(block.get("text", "") for block in data.get("content", []) if block.get("type") == "text")
    return text, data


def gemini_generate_content(model, messages, temperature, timeout, max_tokens):
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY or GOOGLE_API_KEY is not set.")

    system_messages = [message["content"] for message in messages if message["role"] == "system"]
    user_parts = [
        {"text": message["content"]}
        for message in messages
        if message["role"] in {"user", "assistant"}
    ]
    payload = {
        "contents": [{"role": "user", "parts": user_parts}],
        "generationConfig": {
            "temperature": temperature,
        },
    }
    if max_tokens:
        payload["generationConfig"]["maxOutputTokens"] = max_tokens
    if system_messages:
        payload["systemInstruction"] = {"parts": [{"text": "\n\n".join(system_messages)}]}

    body = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}",
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        data = json.loads(response.read().decode("utf-8"))
    parts = data.get("candidates", [{}])[0].get("content", {}).get("parts", [])
    text = "".join(part.get("text", "") for part in parts)
    return text, data


def call_model(provider, model, messages, temperature, timeout, dry_run):
    if dry_run:
        user_message = next((message["content"] for message in reversed(messages) if message["role"] == "user"), "")
        return "[DRY RUN] No API call was made.", {"dry_run": True, "prompt_preview": user_message[:300]}

    if provider == "openai":
        return openai_chat_completion(model, messages, temperature, timeout, call_model.max_tokens)
    if provider == "anthropic":
        return anthropic_messages(model, messages, temperature, timeout, call_model.max_tokens)
    if provider == "gemini":
        return gemini_generate_content(model, messages, temperature, timeout, call_model.max_tokens)

    raise ValueError(f"Unsupported provider: {provider}")


call_model.max_tokens = None


def run_with_retries(args, row):
    last_error = None
    for attempt in range(1, args.retries + 2):
        try:
            response, raw_response = call_model(
                provider=args.provider,
                model=args.model,
                messages=row["messages"],
                temperature=args.temperature,
                timeout=args.timeout,
                dry_run=args.dry_run,
            )
            return response, raw_response, attempt
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError,
                RuntimeError, ValueError, OSError, ConnectionError,
                __import__("http").client.RemoteDisconnected,
                __import__("http").client.IncompleteRead) as exc:
            last_error = f"{type(exc).__name__}: {exc}"
            if attempt <= args.retries:
                time.sleep(args.retry_delay * attempt)
            else:
                raise RuntimeError(last_error) from exc


def make_output_row(row, model, response, raw_response):
    prompt = row_to_prompt(row)
    return {
        "id": row["original_id"],
        "input_id": row["input_id"],
        "model": model,
        "variant": row["perturbation"],
        "prompt": prompt,
        "response": response,
        "prediction": extract_candidate_answer(response),
        "gold_answer": row["gold_answer"],
        "raw_response": raw_response,
    }


def main():
    parser = argparse.ArgumentParser(description="Safely run model APIs over experiment inputs.")
    parser.add_argument("--input", default=DEFAULT_INPUT)
    parser.add_argument("--output", default=DEFAULT_OUTPUT)
    parser.add_argument("--log", default=DEFAULT_LOG)
    parser.add_argument("--provider", default="openai", choices=["openai", "anthropic", "gemini"])
    parser.add_argument("--model", default="gpt-4o")
    parser.add_argument("--max-requests", type=int, default=20)
    parser.add_argument("--max-tokens", type=int, default=256)
    parser.add_argument("--start-at", type=int, default=0)
    parser.add_argument("--variant", choices=["original", "irrelevant_info", "sentence_reordering", "paraphrase", "extended_context"])
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--retries", type=int, default=3)
    parser.add_argument("--retry-delay", type=float, default=2.0)
    parser.add_argument("--call-delay", type=float, default=0.0,
                        help="Seconds to sleep between calls (for rate-limit-restricted APIs).")
    parser.add_argument("--timeout", type=int, default=60)
    parser.add_argument("--dry-run", action="store_true", help="Validate the pipeline without making API calls.")
    args = parser.parse_args()
    call_model.max_tokens = args.max_tokens

    if args.max_requests < 1:
        raise SystemExit("--max-requests must be at least 1.")

    outputs, existing_keys = load_existing_keys(args.output)
    processed = 0
    attempted = 0
    seen = 0

    for row in read_jsonl(args.input):
        if args.variant and row["perturbation"] != args.variant:
            continue
        if seen < args.start_at:
            seen += 1
            continue
        seen += 1

        key = (row["original_id"], args.model, row["perturbation"])
        if key in existing_keys:
            continue
        if attempted >= args.max_requests:
            break
        attempted += 1

        event_base = {
            "input_id": row["input_id"],
            "model": args.model,
            "variant": row["perturbation"],
        }
        append_log(args.log, {**event_base, "event": "start", "time": time.time()})

        try:
            response, raw_response, attempts = run_with_retries(args, row)
            output_row = make_output_row(row, args.model, response, raw_response)
            outputs.append(output_row)
            existing_keys.add(key)
            write_json_array_atomic(args.output, outputs)
            append_log(args.log, {**event_base, "event": "success", "attempts": attempts, "time": time.time()})
            processed += 1
            print(f"Saved {processed}/{args.max_requests}: {row['input_id']}")
        except RuntimeError as exc:
            append_log(args.log, {**event_base, "event": "error", "error": str(exc), "time": time.time()})
            print(f"Failed: {row['input_id']} -- {exc}")

        # Inter-call delay (useful for free-tier rate-limited APIs like Gemini)
        if args.call_delay > 0:
            time.sleep(args.call_delay)

    print(f"Finished. Requests attempted: {attempted}. New outputs saved: {processed}. Output file: {args.output}")


if __name__ == "__main__":
    main()
