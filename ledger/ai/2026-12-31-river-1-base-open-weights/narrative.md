# River AI releases River-1-Base

## What happened

River AI published River-1-Base on 2026-12-31, with weights on Hugging Face the same day. It is a base model, not tuned
to follow instructions: 2.66 trillion parameters in total, 52.8 billion active per token, 62 layers and a native
1-million-token context. Training used 15.42 trillion tokens on 2,304 GB300 GPUs.

## Why it matters

If the figures hold, a very small team can train a model of this size for a few million dollars of compute.

## Evidence

- **Cost and team:** "A 4-person team at River", "roughly 60 days", and "~$7.5M all-in at an example $5.45/hr market
  rate". The cost rests on that assumed price. The Next Web (2027-01-01) says it covers one
  training run and leaves out earlier ablation runs and a smaller earlier model, and that "no outsider has checked the
  results".
- **Self-reported scores against DeepSeek-V4-Pro-Base:** SWE-bench Verified Func 59.91% to 44.40%, MATH 82.18% to 71.24%,
  GPQA Diamond 57.07% to 51.52%, LongBench-v2 at 256K 50.50% to 47.71%. It trails on SimpleQA and TriviaQA.
- **Size:** its own table lists Kimi K3.1 Pro as larger, at 2.78 trillion.
- **Licence:** the River Open Model License, which requires derivatives to keep "River" in their name.
- `ai_role: unknown`: nothing read says how AI was used in development.

## Open questions

- Independent benchmarks, and instruction-tuned versions.

## Log

- 2027-01-01: daily scout, found by claude (rank 9).
- 2027-01-02: daily scout, found again by claude (rank 6) and agy (rank 8). S4 kept against agy's S6.
