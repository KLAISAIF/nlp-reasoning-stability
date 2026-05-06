# NLP Math Robustness Pipeline

This project prepares GSM8K and MATH problems for the project described in the
Milestone 1 journal and presentation:

**Reasoning Stability of Large Language Models Under Prompt Perturbations**

## Expected Raw Data

The current project already contains GSM8K parquet files:

- `gsm8k/main/train-00000-of-00001.parquet`
- `gsm8k/main/test-00000-of-00001.parquet`

The downloaded `math-main` folder currently contains the MATH code package, but not the problem JSON files. Add the MATH dataset folders before running the full pipeline:

- `math-main/train/<category>/*.json`
- `math-main/test/<category>/*.json`

## Install

```bash
pip install -r requirements.txt
```

## Run Steps

1. Unify GSM8K and MATH into one schema.
2. Generate the four planned perturbation types.
3. Save the complete model/API experiment input.
4. Evaluate predictions before adding any API automation.

```bash
python scripts/unify_datasets.py
python scripts/generate_perturbations.py
python scripts/build_experiment_input.py
python scripts/evaluate.py --gold data/processed/experiment_input.jsonl --predictions data/outputs/sample_predictions.jsonl
```

## Perturbation Taxonomy

The generator follows the four perturbation categories from the journal:

- `irrelevant_info`: adds harmless context that does not change the answer
- `sentence_reordering`: reorders information-bearing sentences when possible
- `paraphrase`: applies a lightweight meaning-preserving wording change
- `extended_context`: wraps the problem in longer domain-relevant context

It also keeps `original` as the baseline needed for Accuracy Drop.

The evaluator can run before API usage if you create a prediction JSONL with:

```json
{"input_id": "gsm8k_main_train_00000000__original", "model": "gpt-4o", "prediction": "42"}
```

The `model` field is optional, but including it enables cross-model comparisons
for GPT-4o, Claude, Gemini, LLaMA, Mistral, or any later model.

## Evaluation Metrics

The evaluator computes:

- `ACC`: accuracy overall and by dataset / perturbation
- `AD`: `ACC_original - ACC_perturbed`
- `RSS`: `1 - std(ACC across perturbations)`
- `answer_flip_rate`: how often a perturbed prompt changes the model answer

## API Runner

Phase 4 is implemented in `scripts/api_runner.py`. It saves every response after
each request and skips already-saved model/input/variant combinations when run
again.

Validate the runner without spending API credits:

```bash
python scripts/api_runner.py --dry-run --max-requests 5
```

Run a small real OpenAI batch after setting your API key:

```bash
set OPENAI_API_KEY=your_key_here
python scripts/api_runner.py --model gpt-4o --max-requests 20
```

Outputs:

- `results/raw_outputs.json`: full prompt, response, extracted prediction, and gold answer
- `results/api_runner.log.jsonl`: start/success/error events for reproducibility

## Output Files

- `data/processed/unified_problems.jsonl`: one standardized row per original problem
- `data/processed/perturbations.jsonl`: original plus perturbed variants
- `data/processed/experiment_input.jsonl`: final input for model/API experiments
- `data/outputs/evaluation_report.json`: aggregate evaluation metrics
- `data/outputs/evaluation_details.jsonl`: per-example evaluation results
