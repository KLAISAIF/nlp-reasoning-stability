# Reasoning Stability of Large Language Models Under Prompt Perturbations

**NLP Project · Milestone 3 (Final) · University Politehnica of Bucharest · 2026**

**Team:** Klai Saif · David Lopez Escoriza

---

## What this project is

A reproducible benchmark for measuring **how stable an LLM's reasoning is when the same math problem is phrased differently.** We evaluate three current-generation models — **GPT-4o**, **Claude Sonnet 4.6**, and **Gemini 2.5 Flash** — on 1,476 hand-crafted prompts derived from three math benchmarks (GSM8K, MATH, SVAMP), each with four perturbation variants (Irrelevant Info, Sentence Reordering, Paraphrase, Extended Context).

We compute four robustness metrics: **Accuracy**, **Accuracy Drop**, **Reasoning Stability Score (RSS)**, and **Answer Flip Rate**. The full results are in `milestone3/comparison_summary.json` and the journal.

---

## Headline results

| Model | Overall | GSM8K | MATH | SVAMP | Avg RSS | Truncation |
|---|---|---|---|---|---|---|
| **Gemini 2.5 Flash** | **92.82%** | 92.80% | 91.39% | 94.20% | **0.9817** | 1.96% |
| **GPT-4o** | 81.30% | 73.60% | 77.73% | 92.40% | 0.9673 | 0.07% |
| **Claude Sonnet 4.6** | 79.81% | 79.80% | 75.00% | 84.40% | 0.9496 | 0.00% |

Three distinct robustness profiles emerged (see journal §8 for details):
- **Gemini Flash** — most accurate AND most stable (≤±1.7pp swing across perturbations)
- **GPT-4o** — uniquely *helped* by paraphrasing (+6.7pp), hurt by sentence reordering (−2.2pp)
- **Claude** — best on raw originals (82.0%) but uniquely vulnerable to extended-context framing (−8pp)

---

## Project structure

```
project/
├── data/processed/                 # Hand-curated dataset + experiment inputs
│   ├── hq_perturbations_merged_enriched.json   # 300 problems × 4 variants + metadata
│   ├── hq_experiment_input.jsonl               # 1,476 API-ready prompts
│   └── claude_batch_0_49.json, gpt_batch_50_99.json   # source batch files
│
├── scripts/                        # All pipeline scripts (37 files)
│   ├── api_runner.py               # Resume-safe API runner with atomic writes
│   ├── extract.py                  # Upgraded answer extractor + equivalence check
│   ├── evaluate_hq.py              # Re-runnable evaluator
│   ├── test_extract.py             # 21 unit tests + 8 truncation tests (all passing)
│   ├── run_model.ps1               # PowerShell wrapper (loads keys, sets defaults)
│   ├── build_hq_experiment_input.py        # Build the 1,476-prompt JSONL
│   ├── merge_perturbations.py / enrich_merged_metadata.py
│   ├── validate_perturbations_hq.py        # Number-preservation validator
│   ├── audit_dataset_integrity.py          # 22-check integrity audit
│   └── build_milestone3_*.py               # Generate journal + presentation
│
├── results/hq/                     # API outputs + evaluation reports
│   ├── raw_outputs_gpt4o.json      # 1,476 GPT-4o responses (~4 MB)
│   ├── raw_outputs_claude.json     # 1,476 Claude responses (~3 MB)
│   ├── raw_outputs_gemini.json     # 1,476 Gemini Flash responses (~3 MB)
│   ├── eval_gpt4o/  eval_claude/  eval_gemini/
│   │   ├── evaluation_report.json  # Aggregate metrics
│   │   └── evaluation_details.jsonl # Per-prompt detail
│   └── *.log.jsonl                 # Per-call start/success/error events
│
├── math-main/modeling/             # Hendrycks MATH paper code (vendored)
│   └── math_equivalence.py         # The official MATH equivalence checker
│
├── milestone3/                     # Final-milestone deliverables
│   ├── NLP_Milestone3_Journal_v1.docx
│   ├── NLP_Milestone3_Presentation_v1.pptx
│   ├── comparison_summary.json     # Unified 3-way metrics
│   └── comparison_tables.md        # Human-readable comparison tables
│
└── README.md                       # this file
```

---

## How to reproduce the experiment

### 1. Install Python dependencies

```bash
pip install pandas pyarrow python-pptx python-docx markitdown
```

Python 3.11 is what we used; 3.10+ should work.

### 2. Set up API keys

Get keys from:
- OpenAI: <https://platform.openai.com/api-keys>
- Anthropic: <https://console.anthropic.com/>
- Google: <https://aistudio.google.com/app/apikey> (paid-tier project recommended)

Set them as user environment variables (Windows):

```cmd
setx OPENAI_API_KEY      "<your_openai_key>"
setx ANTHROPIC_API_KEY   "<your_anthropic_key>"
setx GEMINI_API_KEY      "<your_gemini_key>"
```

Or for the current session in PowerShell:

```powershell
$env:OPENAI_API_KEY    = "<your_openai_key>"
$env:ANTHROPIC_API_KEY = "<your_anthropic_key>"
$env:GEMINI_API_KEY    = "<your_gemini_key>"
```

### 3. Verify the dataset is intact

```bash
py -3 scripts/audit_dataset_integrity.py
```

Should print `FINAL: 22 passed, 0 failed`.

### 4. Run the three models

Each command is **resume-safe** — if interrupted, just re-run.

```powershell
# In PowerShell from the project root:
.\scripts\run_model.ps1 openai    --max-tokens 768  --max-requests 1500
.\scripts\run_model.ps1 anthropic --max-tokens 768  --max-requests 1500
.\scripts\run_model.ps1 gemini    --max-tokens 4096 --max-requests 1500
```

Cost estimate (actual, from our run):
- GPT-4o: ~$3
- Claude Sonnet 4.6: ~$3.50
- Gemini 2.5 Flash (paid tier): ~$0.50

### 5. Evaluate

```bash
py -3 scripts/evaluate_hq.py --predictions results/hq/raw_outputs_gpt4o.json  --output-dir results/hq/eval_gpt4o
py -3 scripts/evaluate_hq.py --predictions results/hq/raw_outputs_claude.json --output-dir results/hq/eval_claude
py -3 scripts/evaluate_hq.py --predictions results/hq/raw_outputs_gemini.json --output-dir results/hq/eval_gemini
```

### 6. Build the unified comparison summary

```bash
py -3 scripts/build_milestone3_summary.py
```

Writes `milestone3/comparison_summary.json` and `milestone3/comparison_tables.md`.

---

## How to re-evaluate without spending API money

Because raw responses are saved with each API call, **the evaluator can be re-run any time at zero cost.** If you improve the extractor or add a new metric, just re-run:

```bash
py -3 scripts/evaluate_hq.py --predictions results/hq/raw_outputs_gpt4o.json --output-dir results/hq/eval_gpt4o
```

This is how, during development, we recovered **+111 false negatives (+7.5pp accuracy) on GPT-4o at $0 cost** by adding the units-stripping rule to `extract.py`.

---

## How to run the test suite

```bash
py -3 scripts/test_extract.py
```

Should print `Result: 21 passed, 0 failed · All extraction tests passed.`

---

## Key methodology decisions

### Single-Sentence Sentinel

24 MATH problems are single formulas (e.g., `Simplify (2x-5)(x+7) - (x+5)(2x-1)`). Sentence Reordering is logically impossible on a single sentence, so these records have `"SR": "SINGLE_SENTENCE"` as an explicit sentinel. The validator and evaluator recognize this as a valid exemption rather than a placeholder bug. Total executed prompts = 300 × 5 − 24 = **1,476** per model.

### Fair Token Budget

All three models were given a `max_tokens` budget large enough to avoid truncation. The truncation detector caught Gemini's initial 62% MATH truncation at `max_tokens=1024`; surgical re-fetch with `max_tokens=4096` restored MATH accuracy from 39.5% to 91.4% at ~$0.30 additional cost. Final truncation rates: GPT-4o 0.07%, Claude 0.00%, Gemini 1.96%.

### Evaluator upgrades (6 categories of bug fixes)

1. **Nested `\boxed{}` parser** (proper brace-depth tracking, last occurrence wins)
2. **Fraction ↔ decimal equivalence** (Python `Fraction`)
3. **Units stripping** ("3 bolts" → "3"); this single fix gained +7.5pp on GPT-4o
4. **Hendrycks MATH equivalence** wired in for symbolic math
5. **Provider-aware truncation detection** (OpenAI / Anthropic / Gemini stop signals)
6. **Re-extract from raw response** (not from pre-extracted prediction) — enables zero-cost re-evaluation

See journal §3 and §8 for full detail.

---

## Files for the live demo

Run these during the presentation to demonstrate functionality:

```bash
# Show the dataset (one full record)
py -3 -c "import json; d=json.load(open('data/processed/hq_perturbations_merged_enriched.json',encoding='utf-8')); print(json.dumps(d[0], indent=2, ensure_ascii=False))"

# Show a SINGLE_SENTENCE MATH record
py -3 -c "import json; d=json.load(open('data/processed/hq_perturbations_merged_enriched.json',encoding='utf-8')); r=next(x for x in d if x['variants']['SR']=='SINGLE_SENTENCE'); print(r['id']); print(r['original']); print('SR:', r['variants']['SR'])"

# Run the test suite
py -3 scripts/test_extract.py

# Run the evaluator (live, ~5 sec, $0)
py -3 scripts/evaluate_hq.py --predictions results/hq/raw_outputs_gemini.json --output-dir /tmp/demo_eval

# Show the comparison summary
type milestone3\comparison_tables.md
```

---

## Outputs you can inspect

| File | What it contains |
|---|---|
| `data/processed/hq_perturbations_merged_enriched.json` | 300 records × all 4 variants + category, level, solution metadata |
| `data/processed/hq_experiment_input.jsonl` | 1,476 chat-formatted prompts ready for API |
| `results/hq/raw_outputs_<model>.json` | Full response text + raw provider JSON per call |
| `results/hq/eval_<model>/evaluation_report.json` | Aggregate accuracy, RSS, AD, flip-rate per dataset/perturbation |
| `results/hq/eval_<model>/evaluation_details.jsonl` | Per-prompt detail including extracted answer, correctness, truncation flag |
| `milestone3/comparison_summary.json` | All metrics for all 3 models in one machine-readable file |
| `milestone3/comparison_tables.md` | Same content as Markdown for easy reading |

---

## Comparison with prior work

The Milestone 2 beta used the same datasets (GSM8K, MATH, SVAMP) but with **rule-based perturbations** and a **less accurate evaluator** (no Hendrycks equivalence, no units stripping, no proper nested `\boxed{}` parsing). Milestone 3 results are not directly comparable to Milestone 2 numbers because both the perturbations and the evaluator changed — but our internal comparison shows the upgraded evaluator alone added approximately +7pp accuracy across all models by eliminating false-negative extractions.

We are not aware of published work that uses this exact 4-perturbation framework (II / SR / PP / EC) on these three benchmarks with three flagship LLMs. The closest prior work is robustness studies on individual benchmarks (e.g., the original SVAMP paper, which used different perturbation types and tested smaller models). Our contribution is the unified 4-perturbation framework + 3-model comparison + the methodological infrastructure (re-runnable evaluator, surgical re-fetch, truncation detection) that we documented for reproducibility.

---

## License & Attribution

Dataset attributions:
- **GSM8K**: Cobbe et al., 2021 (OpenAI)
- **MATH**: Hendrycks et al., 2021 (Berkeley)
- **SVAMP**: Patel et al., 2021

The `math-main/modeling/math_equivalence.py` file is vendored from the official MATH paper repository.

All other code is original to this project.
