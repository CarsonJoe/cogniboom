# Mistral previews Mistral 5 Nano and Flash, open-weight MoE models built with NVIDIA

## What happened

Mistral AI's announcement (2026-12-17) introduces two preview models:
- Mistral 5 Nano: 95B total, 7B active parameters; runs on a single NVIDIA Hopper GPU.
- Mistral 5 Flash: 422B total, 24B active; open-weight mixture of experts.

Both were developed "in close partnership with NVIDIA and the Nemotron Coalition": pre-trained jointly by Mistral and
Nemotron teams, post-trained by Mistral. Weights are on Hugging Face (Flash as NemoChonk-Flash-422B-A24B-Preview) under
the "Mistral Ecosystem Open-Weight 5" licence, a modified MIT licence free unless you make "a lot of money" from the
models. API prices: Flash $0.21/$0.60 per million input/output tokens, Nano $0.105/$0.30.

## Why it matters

It keeps a competitive Western open-weight family alongside the Chinese open models that lead the open rankings.

## Evidence

- Mistral announcement (opened 2026-12-18): Flash 40.4 on the Artificial Analysis Intelligence Index ("clearly
  outperform[s] every US-built open-weight model"); Nano about 35.6, read from a chart; both in the open-weight top five.
  The page says "These are preview releases; more improvement coming soon."
- Benchmarks are Mistral's own report; the Hugging Face page was not opened here, so verification stays `claim`.
- AI: no AI role in building the models is described.

## Open questions

- Independent benchmark listings and the final (non-preview) release.

## Log

- 2026-12-18: logged from the daily scout (claude rank 8).
