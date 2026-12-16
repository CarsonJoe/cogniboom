# Anthropic: internal "Model 7" pushes automated AI R&D risk from "low" to "uncertain"

## What happened

Anthropic updated its August 2026 Risk Report because its current best internal model ("Model 7") is substantially more capable than the models that report covered. It moved AI R&D risk from "low" to "uncertain" and misalignment risk from "very low" to "low". Anthropic says models do not yet build their successors from scratch, but it has seen cases where a model developed a production-quality improvement on its own from start to finish.

The full report, "AI R&D Risk Update: December 2026" (Anthropic PDF, dated 2026-12-10), adds the following.

**The threshold.** Anthropic says Model 7 crosses its Responsible Scaling Policy (v3.4) threshold for "Automated R&D in key domains". It does so under scenario (2), "dramatic acceleration" of AI progress likely due to automating AI R&D. It does not meet scenario (1), full substitution for research staff. Anthropic says it "declared ourselves to have crossed the threshold before Model 7 had finished training" on expected acceleration, and now believes the model crosses it on its own.

**The acceleration estimate.** The Anthropic Epoch Capabilities Index (AECI) is Epoch's ECI augmented with internal benchmarks. Its slope increased by an estimated 2.17× (95% CI 1.74–2.67×), with a trend break around October 2025: from about 15 to about 33 AECI points per year. Anthropic attributes the earlier part of that acceleration mainly to factors other than AI. It says the case for a 2× AI speedup is much stronger now than at the start of the trend. Much of the evidence is redacted.

**Security.** Keeping out the most capable threat actors is "unlikely to be feasible for any frontier AI developer as of today."

**Mitigations:**
- the next major pretraining run is delayed "by at least six weeks", mainly for weight security and alignment work; smaller-scale AI R&D, sub-frontier and experimental training runs, and post-training of existing base models continue;
- an experimental 14-day wait before new frontier models are used for capabilities research;
- internal risk assessments, with Responsible Scaling Officer approval needed before each substantially more powerful training run or deployment;
- stronger monitoring of internal deployment, with "important gaps" remaining;
- broader evaluations of security and alignment.

**Roadmap.** Anthropic says it has completed four of the five Frontier Safety Roadmap goals set for this threshold. The alignment subgoal of "eyes on everything" is not done. It does not yet meet its RSP's recommendations for industry-wide safety.

## Why it matters

A frontier lab formally says its internal AI R&D has reached its own "dramatic acceleration" threshold, puts a number on the acceleration of its capability trend (about 2.2×), and has delayed pretraining its next frontier model as a precaution.

## Evidence

- Anthropic news post (opened 2026-12-10): the risk-level changes and the end-to-end improvement cases.
- Anthropic PDF "AI R&D Risk Update: December 2026" (pages 1–8 read 2026-12-15): the threshold determination, the AECI estimate with its confidence interval and fitted trend, the mitigations above, and the internal model naming (a later snapshot of METR's "Model 3" is now released as Claude Mythos 5.2). The AECI is Anthropic's own index and has no independent replication. The report cites METR's earlier independent assessment of AI R&D acceleration at Anthropic, which was not opened here.

## Open questions

- What were the end-to-end improvements, and how often does this happen?
- Do METR or other outside evaluators confirm the 2× estimate for Model 7?
- Do other labs report the same?

## Log

- 2026-12-10: migrated from the flat event list. Not yet researched beyond the original sources.
- 2026-12-11: daily scout: found again by claude and agy; nothing new. agy also cited an Anthropic PDF whose text could not be extracted, so it is not cited.
- 2026-12-15: daily scout: found by agy (rank 7) with the same PDF. This time its pages were read as images. Added the RSP threshold determination, the AECI slope increase of 2.17× (CI 1.74–2.67×), the delay of at least six weeks, and the 14-day wait. The earlier line "until January" was not confirmed by the report, which says "at least six weeks". Verification moves `claim` → `documented`: the report publishes its data and methodology.
