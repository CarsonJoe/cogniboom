# OpenAI models write an inference kernel for Etched's unfamiliar ASIC and reach 97% of roofline in 28 hours

## What happened

On 2026-12-18 OpenAI published "Faster inference with Etched", describing work on Etched's first-generation
transformer ASIC. Per the post (all figures OpenAI's):

- **From scratch.** Given Etched's programming-model and architecture documentation, which "were not included in our
  models' training data", OpenAI's models wrote a Kimi-K3 Gated MLA kernel with ">0.999 cosine similarity" and
  "optimized it to 97% of roofline in 28 hours". Roofline is the performance ceiling set by the hardware's compute
  and memory bandwidth.
- **Optimizing tuned code.** Starting from a Kimi-K3 implementation already optimized "by both expert kernel engineers
  and AI agents":
  - Kimi-K3 2.8T prefill: 14.21% more throughput per chip in 30 hours (>0.999 cosine similarity).
  - DeepSeek-V3.1 671B decode: +27% at concurrency 1, +49% at 16, +116% at 256 (KL divergence ≤ 0.015). The post
    does not state the baseline for these.
  - Kimi KDA decode at concurrency 8: +21.25% over the engineer baseline.
- The post does not name the models, describe how much humans directed or reviewed the runs, or release code. Etched
  is described as scaling its first-gen system "into mass production", with no shipping date given.

## Why it matters

Hand-writing kernels for new accelerators takes months and is a main barrier for chips competing with GPUs. If models
can bring up near-roofline software for unfamiliar hardware from documentation in about a day, that barrier shrinks.

## Evidence

- Only OpenAI's post. No code, kernels or benchmark harness are released, and Etched hardware is not publicly
  available, so outsiders cannot reproduce the numbers.
- ai_role is `major`: the post credits the models with writing and optimizing the kernels but says nothing on human
  direction, so `autonomous` is not supported.

## Open questions

- Which models, and how much human steering?
- Etched's own account, and independent benchmarks once the hardware ships.

## Log

- 2026-12-20: logged from the daily scout (agy rank 10). Read the post in full. Domain Computing (kernel software for
  AI hardware) rather than AI.
