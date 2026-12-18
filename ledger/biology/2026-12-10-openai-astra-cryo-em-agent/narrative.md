# GPT-6.2 Astra processes cryo-EM data into atomic models with its own code, OpenAI and Ligo Biosciences report

## What happened

OpenAI's post "Reconstructing molecular structures with AI" (2026-12-10) introduces CryoAnalysisBench, built with Ligo
Biosciences: 100 tasks, made up of 50 map reconstructions, 30 atomic model builds, 10 raw-movie-to-model runs and 10
local-resolution estimates. GPT-6.2 Astra worked in the standard Codex harness with no internet access. It did not use
specialist packages such as RELION or Coot, and wrote its own GPU code for motion correction, classification and
refinement.

OpenAI's reported results:
- Atomic model building: Cα lDDT ≥ 0.85 in "over 80%" of complexes.
- Corrected half-map resolutions within 0.1 Å of deposited values on three standard specimens: apoferritin 1.50 Å,
  β-galactosidase 1.76 Å, 20S proteasome 2.03 Å. On harder targets: 3.17 Å for influenza hemagglutinin and 3.09 Å for
  nitrite reductase.
- Map reconstruction without specialist tools took about half as long on average.

The post says the agent has "mainly shown expert-level performance on easier complexes", and that early bad decisions
sometimes hurt later results. It compares against GPT-6.2 Sol in a chart only, with no direct comparison to RELION or
Coot results.

## Why it matters

Cryo-EM structure determination is a multi-stage expert workflow. A general agent that runs it end to end, writing its
own processing code, suggests AI agents can take on whole experimental-analysis pipelines rather than single steps.

## Evidence

- OpenAI post (opened 2026-12-17): every fact above. It links a CryoAnalysisBench preprint (on cdn.openai.com) that was
  not opened here, and mentions no code release. Verification is `claim` until the preprint is read.
- `ai_role` `autonomous`: the result is the agent itself doing the analysis.

## Open questions

- The preprint's methods and per-task results; an independent run of the benchmark.
- Performance on hard, heterogeneous complexes, and side-chain accuracy, which backbone lDDT does not measure.

## Log

- 2026-12-17: logged from the daily scout (codex rank 9). Opened the OpenAI post.
