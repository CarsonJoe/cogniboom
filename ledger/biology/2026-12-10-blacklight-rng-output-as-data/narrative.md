# Blacklight scan of over a million papers finds about 500 presenting random-number-generator output as measured data

## What happened

On 2026-12-10 Blacklight, a research-integrity group, published "Hundreds of papers report randomly generated numbers
as data". Its method:
- It scanned the published source data of "over a million papers" for sequences that common random number generators
  (NumPy, MATLAB, R and others) produce from common fixed seeds.
- It set aside matches with a legitimate explanation (described simulations, jitter added to plots, imputation in
  proteomics).
- About 500 papers remained. Each presents generated values as data, with no statement anywhere in the paper or
  supplement that they were simulated, and no correction or retraction on Crossref.
- Blacklight estimates that "over 1%" of empirical papers contain such data and says the proportion "has doubled in the
  last year". It does not say how the values got there and makes "no claims about intent".

Examples on the Blacklight page: a 2026 PLOS One paper whose VO2 values equal `3.58 + 0.25 * np.random.randn(15)`
with seed 42, and a 2021 Nature paper (Hoijman et al.) whose 78 "direction angles" match MATLAB's default `randn`
output scaled by 30.

Fathom (2026-12-15) gives the breakdown. The papers are spread over 136 journals: Nature Communications 168, PLOS One 47,
Nature 20, PeerJ 19, Communications Biology 14, Scientific Reports 12, and 220 across 130 other journals. By year,
220 are from 2026, 140 from 2025, 21 from 2022 and 18 from 2021. Together they have 9,383 citations.

## Why it matters

Integrity checks have mostly relied on sleuths inspecting images and tables by hand. A seeded-generator match is
nearly impossible by chance, and it can be tested mechanically across the whole literature. That makes one kind of
fabricated or placeholder data measurable at scale, and so trackable over time.

## Evidence

- Blacklight post (opened 2026-12-16): method, totals, prevalence estimate, worked examples and caveats. The scan covers
  only some generators and seeds. Journals that publish bulk-readable source data, such as Nature Communications, are
  over-represented, and "thousands" more cases in other journals are likely missed. A changelog says author responses
  were added on 2026-12-16.
- Fathom (opened 2026-12-16): one flagged paper is a May 2026 Nature paper on de novo protein cages from David Baker's
  lab. In it, 450 cage sizes said to be measured on electron micrographs match NumPy output apart from a few edited
  values. Baker said he was "very concerned" and apologized (2026-12-12). On 2026-12-14 the team posted hand
  remeasurements from 67 images. Dan Elton (Metascience Observatory), who learned the method from Blacklight's founder,
  published his own list of 380 papers, 147 of which overlap with Blacklight's, and open-sourced his code. That list was
  not checked here.
- Verification is `documented`: Blacklight published its flagged-paper data (a CSV linked from the post, not opened
  here). The overlap with Elton is partial, so the exact count depends on method.
- AI: Blacklight says its "AI-powered tooling" automates sleuthing work, but not what the AI does in detection. So
  `ai_role` is `unknown`.
- Domain: Biology. There is no metascience domain, and the worked cases (protein design, developmental biology,
  physiology) are life science.

## Open questions

- How many flagged papers are fabrication, and how many are leftover placeholders or undisclosed simulations? Journal
  corrections and retractions will tell.
- Is the "doubled in a year" trend real, or does it come from how much recent source data is machine-readable?
- An audit reconciling Blacklight's and Elton's lists.

## Log

- 2026-12-16: logged from the daily scout (claude rank 4). Opened the Blacklight post and the Fathom article.
