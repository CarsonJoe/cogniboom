# Dexmal releases DM1-Flash

## What happened

Dexmal released DM1-Flash, a 5B robot foundation model built on Qwen3.5-4B, with Apache 2.0 weights on Hugging Face. The
technical report is arXiv:2612.44337 (v1 2026-12-28, v2 2026-12-30). One policy handles reasoning and motor control, with
Thinking and Non-Thinking modes.

Zero-shot results on 178 real tasks, three layouts each:

| Model | Success | Time per success |
|---|---|---|
| DM1-Flash Thinking | 62.92% | 64 s |
| DM1-Flash Non-Thinking | 54.87% | — |
| DM0.5 | 24.16% | 63 s |
| Skydive | 34.27% | 265 s |
| GPT-6.3 Astra | 74.16% | 1,028 s |

On eight robot configurations without fine-tuning, success ranged from 88.46% (W1) to 23.08% (SO-101 with NexArm).

## Why it matters

Labs can run and modify an open general-purpose robot policy on one consumer GPU. The speed gap with a larger closed
model matters for real-time control.

## Evidence

- All figures come from Dexmal's model card and report. No independent evaluation was found.
- The company blog returned no readable content and is not cited.
- The Hugging Face repository was created on 2026-12-25. Early commits mark release information as pending, so the
  public date is taken from arXiv.
- `ai_role: unknown`: the pages read don't discuss AI use in development.

## Open questions

- Do outside labs reproduce the success rates? Results vary widely between robots.

## Log

- 2026-12-31: daily scout, found by agy (rank 8). Read the model card, its commit history and the arXiv page.
