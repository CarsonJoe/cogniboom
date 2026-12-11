# Google DeepMind releases CellGemma, an open model predicting cell responses to perturbations

## What happened

Google's blog post of 2026-12-01 introduces CellGemma. It is built on the Gemma 4 E4B architecture ("one-sixth the size" of the 27B Gemma model) with about 20,000 dedicated gene tokens, and was trained on more than 564 million cell states. The weights are on Hugging Face under Apache 2.0. Google says it captures about 50% more "true biological signal" than a simple statistical average and was the only model in its study to beat the population-average baseline on all 32 benchmark evaluations. In a proof of concept the team ran over a million virtual simulations (about 20,000 genes × 15,000 drugs) to find ways to raise GPNMB on tumour cells. Several prioritised drugs did so in thyroid cancer cell lines, and pretreated cells were then cleared by GPNMB CAR T cells, which failed without pretreatment.

## Why it matters

An open virtual-cell model small enough to run on one GPU lets labs screen perturbations in silico before wet-lab work. The benchmarks are self-reported against a mean baseline, and the lab validation is qualitative.

## Evidence

- Google blog (opened 2026-12-10): figures above. A technical report PDF is linked but has not been read yet.
- Hugging Face model card: status 200 in the scout run.
- No independent benchmark found yet.

## Open questions

- Independent benchmarks against other virtual-cell models.
- Quantitative results of the GPNMB validation.

## Log

- 2026-12-10: logged from the daily scout (claude). Google blog checked. Linked to AlphaFold Kinome (another DeepMind biology release the same fortnight).
