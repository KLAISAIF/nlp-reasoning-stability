# Milestone 3 — Comparison Tables

_Generated from C:\NLP\Project version3\results\hq_


## Overall accuracy by model and dataset

| Model | Overall | GSM8K | MATH | SVAMP | Truncation |
|---|---|---|---|---|---|
| **GPT-4o** | 81.30% | 73.60% | 77.73% | 92.40% | 0.07% |
| **Claude Sonnet 4.6** | 79.81% | 79.80% | 75.00% | 84.40% | 0.00% |
| **Gemini 2.5 Flash** | 92.82% | 92.80% | 91.39% | 94.20% | 1.96% |

## Accuracy by perturbation (overall, all datasets combined)

| Perturbation | GPT-4o | Claude | Gemini |
|---|---|---|---|
| original | 79.00% | 82.00% | 93.33% |
| irrelevant_info | 81.67% | 82.00% | 93.33% |
| sentence_reordering | 76.81% | 79.35% | 92.03% |
| paraphrase | 85.67% | 81.67% | 93.67% |
| extended_context | 83.00% | 74.00% | 91.67% |

## Per-model: dataset × perturbation accuracy + RSS

### GPT-4o

| Dataset | Original | Irrel. Info | Reordering | Paraphrase | Ext. Context | RSS |
|---|---|---|---|---|---|---|
| **GSM8K** | 70.00% | 74.00% | 68.00% | 80.00% | 76.00% | 0.9573 |
| **MATH** | 76.00% | 79.00% | 71.05% | 82.00% | 79.00% | 0.9630 |
| **SVAMP** | 91.00% | 92.00% | 90.00% | 95.00% | 94.00% | 0.9815 |

**Avg RSS: 0.9673**

### Claude Sonnet 4.6

| Dataset | Original | Irrel. Info | Reordering | Paraphrase | Ext. Context | RSS |
|---|---|---|---|---|---|---|
| **GSM8K** | 82.00% | 81.00% | 79.00% | 82.00% | 75.00% | 0.9736 |
| **MATH** | 76.00% | 80.00% | 71.05% | 69.00% | 78.00% | 0.9584 |
| **SVAMP** | 88.00% | 85.00% | 86.00% | 94.00% | 69.00% | 0.9169 |

**Avg RSS: 0.9496**

### Gemini 2.5 Flash

| Dataset | Original | Irrel. Info | Reordering | Paraphrase | Ext. Context | RSS |
|---|---|---|---|---|---|---|
| **GSM8K** | 93.00% | 93.00% | 91.00% | 96.00% | 91.00% | 0.9817 |
| **MATH** | 93.00% | 92.00% | 93.42% | 88.00% | 91.00% | 0.9807 |
| **SVAMP** | 94.00% | 95.00% | 92.00% | 97.00% | 93.00% | 0.9828 |

**Avg RSS: 0.9817**

## Accuracy Drop (AD) per model — positive = perturbation hurt accuracy

### GPT-4o

| Dataset | Orig ACC | Irrel. Info | Reordering | Paraphrase | Ext. Context |
|---|---|---|---|---|---|
| **GSM8K** | 70.00% | -4.00pp | +2.00pp | -10.00pp | -6.00pp |
| **MATH** | 76.00% | -3.00pp | +4.95pp | -6.00pp | -3.00pp |
| **SVAMP** | 91.00% | -1.00pp | +1.00pp | -4.00pp | -3.00pp |

### Claude Sonnet 4.6

| Dataset | Orig ACC | Irrel. Info | Reordering | Paraphrase | Ext. Context |
|---|---|---|---|---|---|
| **GSM8K** | 82.00% | +1.00pp | +3.00pp | +0.00pp | +7.00pp |
| **MATH** | 76.00% | -4.00pp | +4.95pp | +7.00pp | -2.00pp |
| **SVAMP** | 88.00% | +3.00pp | +2.00pp | -6.00pp | +19.00pp |

### Gemini 2.5 Flash

| Dataset | Orig ACC | Irrel. Info | Reordering | Paraphrase | Ext. Context |
|---|---|---|---|---|---|
| **GSM8K** | 93.00% | +0.00pp | +2.00pp | -3.00pp | +2.00pp |
| **MATH** | 93.00% | +1.00pp | -0.42pp | +5.00pp | +2.00pp |
| **SVAMP** | 94.00% | -1.00pp | +2.00pp | -3.00pp | +1.00pp |

## Answer flip rate per model — % of perturbed prompts where answer changed

### GPT-4o

| Dataset | Irrel. Info | Reordering | Paraphrase | Ext. Context |
|---|---|---|---|---|
| **GSM8K** | 18.00% | 23.00% | 37.00% | 27.00% |
| **MATH** | 22.00% | 26.32% | 23.00% | 20.00% |
| **SVAMP** | 14.00% | 24.00% | 31.00% | 18.00% |

### Claude Sonnet 4.6

| Dataset | Irrel. Info | Reordering | Paraphrase | Ext. Context |
|---|---|---|---|---|
| **GSM8K** | 10.00% | 14.00% | 18.00% | 19.00% |
| **MATH** | 19.00% | 32.89% | 24.00% | 31.00% |
| **SVAMP** | 16.00% | 15.00% | 15.00% | 34.00% |

### Gemini 2.5 Flash

| Dataset | Irrel. Info | Reordering | Paraphrase | Ext. Context |
|---|---|---|---|---|
| **GSM8K** | 7.00% | 12.00% | 15.00% | 7.00% |
| **MATH** | 3.00% | 3.95% | 9.00% | 4.00% |
| **SVAMP** | 4.00% | 6.00% | 4.00% | 5.00% |

## MATH level breakdown

| MATH Level | GPT-4o | Claude | Gemini |
|---|---|---|---|
| Level 1 | 97.06% (33/34) | 97.06% (33/34) | 100.00% (34/34) |
| Level 2 | 71.05% (54/76) | 78.95% (60/76) | 93.42% (71/76) |
| Level 3 | 76.30% (103/135) | 74.81% (101/135) | 97.04% (131/135) |
| Level 4 | 80.31% (102/127) | 63.78% (81/127) | 89.76% (114/127) |
| Level 5 | 75.00% (78/104) | 78.85% (82/104) | 81.73% (85/104) |
