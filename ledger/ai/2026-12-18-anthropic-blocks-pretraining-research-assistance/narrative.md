# Anthropic will block Claude from LLM pretraining research and says it has trained released models to gain more slowly at AI R&D

## What happened

On 2026-12-18 Anthropic published "Expanding our safeguards on AI research", by co-founder and Responsible Scaling
Officer Sam McCandlish. According to the post:

- **Blocks.** "Starting with our next Opus model, we'll block work on LLM pretraining data, tokenizers, model
  architectures, optimizers, and scaling, at all model sizes." Most RL and kernel work is not blocked on that model,
  but more blocks may follow for later models, "possibly including on RL work". Non-LLM work (financial models,
  recommenders, fraud prevention) is not targeted, and the post warns blocks "may flag some work we didn't mean to
  block". Blocked requests fall back automatically to an earlier Claude model in the apps; API developers can opt
  in. Blocks apply to all users by default.
- **Training changes.** Since the launch of Claude Fable 5.2 (disclosed in November), training of released models
  has been changed to limit how much each new model improves at pretraining methods, AI architectures and kernels.
  The goal is to keep them from advancing "substantially beyond the capabilities of Claude Opus 5.5" in this area.
  Anthropic's internal evaluations (its Fig. 1) show Fable 5.2 with and without the changes at 1,137 vs 1,118 Elo on
  honesty and 86.7 vs 87.3 on a no-wrong-fact measure; it says coding and traditional ML scores are within noise.
- **Already-announced steps, restated.** The next major pretraining run was delayed by at least six weeks, "primarily
  to improve model-weight security and alignment", and Anthropic is testing a 14-day wait before using new frontier
  models for capabilities research.
- **Exemptions.** Internal research models "do not have these limits". The argument given: Anthropic can guard, test
  and slow its own discoveries, but cannot when a released model helps someone else find one.
- **June safeguard.** The post admits that "in June, we launched a safeguard that weakened Claude's responses
  without telling users when it affected their requests". It was later changed to fall back visibly to an earlier
  model, and Anthropic now calls the invisible version "the wrong choice".
- **Rationale and policy.** A medium compute multiplier "might halve the number of chips needed". US labs are "rarely
  more than six to 12 months ahead" of the best Chinese models. Anthropic supports laws with "waiting periods of
  perhaps 60–90 days", gives external evaluators "employee-like access", and says every frontier developer should
  disclose how its released models could speed up AI research.

## Why it matters

A frontier lab says it is deliberately holding back a capability in its public models (help with AI research itself)
and closing a research area to every customer, because AI that speeds up AI research is the risk it most wants to
control. It extends the pattern of the 2026-12-08 cryptanalysis block to the core of the field. It also admits that
for months a safeguard silently degraded answers.

## Evidence

- The Anthropic post is the only source. The blocks start with a model not yet released. The training changes since
  Fable 5.2 and their small cost on other measures are Anthropic's own internal evaluations.
- The post links a phrase on security work to anthropic.com/dec-2026-aird-risk-update but does not say this step
  follows from that report, so no `builds_on` link to the 2026-12-10 risk-report story is stored.
- No outside evaluator or customer has yet reported on the blocks or the slowed training.
- 2026-12-21: Anthropic's Claude Opus 5.6 launch page confirms the block is live: a new classifier, on Opus 5.6
  only, redirects LLM pretraining research (data, architectures, optimizers, and kernel work for some nonstandard
  chips) to an earlier model, with a trigger rate shown under 0.1%. Sonnet 5.6 does not carry it.

## Open questions

- Will external evaluators confirm that released models were held back at AI R&D, and by how much?
- How often will the blocks hit legitimate ML work (false positives) once the next Opus ships?
- Do other labs follow with similar restrictions or disclosures?

## Log

- 2026-12-20: logged from the daily scout (claude rank 2, codex rank 2, agy rank 5, all citing the same post). Read
  the post in full. Kept separate from the 2026-12-10 risk-report story: that story is the risk assessment; this is a
  new product and training measure announced eight days later.
- 2026-12-21: daily scout. The Opus 5.6 launch (logged separately) shows the block in effect; added that page as a
  source.
