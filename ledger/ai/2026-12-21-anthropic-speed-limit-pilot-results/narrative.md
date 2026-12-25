# Anthropic reports its 14-day "speed limit" pilot cut capabilities-research use of a new model by about 98%

## What happened

On 2026-12-21 Anthropic published "Piloting a speed limit on AI self-improvement". It says Anthropic announced on
30 November a pilot waiting period on using a new frontier model to build more advanced AI. The new model, "Model 8",
finished training on 3 December; the internal policy took effect on 4 December and ran 14 days.

- **Paused**: research on compute multipliers, speeding up training (e.g. writing kernels), building capabilities
  environments and data, and directing other models to do this work.
- **Allowed**: math and science research, security fixes, product work and evaluating Model 8. Reward-hack fixes,
  code review and interpretability were permitted grey areas if they proposed nothing to make future models more
  capable.
- **Model**: in early evaluations Model 8 was "no more capable overall than Model 7" but slightly better at ML
  research and substantially better at writing kernels; Anthropic applied the waiting period anyway.
- **Result**: an agent classified a random sample of transcripts and research jobs. Anthropic estimates 0.3% of
  Model 8's compute (95% CI 0.1–1.1%) went to capabilities work, versus 12% (95% CI 11–14%) in the first 14 days of
  Model 7's use, "a reduction of roughly 98%". Evaluation and training compute are excluded. Violations were "generally
  minor and unintentional" (a team briefly using Model 8 on a training-environment simulator; a researcher starting
  an automated compute-multiplier search).
- **Dropped rule**: keeping results of Model 8's math and science work out of training. "We can't yet enforce this
  rule reliably", so it and the other limits on Model 8's work products were lifted after the waiting period; a check
  found nothing that should have been held back, though Anthropic says it "may have missed some".
- **Next**: Anthropic calls it "a proof of concept" and "a small first test", lists options (location-based rules
  such as stricter rules in training compartments, longer waiting periods, red-teaming the policy), says "We're
  still working out the details", and shares a redacted version of the internal policy. It says the pilot reinforced
  its "cautious optimism" that legislation requiring such delays could be workable.

## Why it matters

It is the first published, quantified test of a measure aimed at slowing AI-driven AI research at a frontier lab.

## Evidence

- Anthropic post (opened 2026-12-24): everything above. Model 7 is the internal model described in Anthropic's
  December risk update. No outside audit of the figures.
- The pilot's announcement (30 November) predates this window; the measured results are first public here. The
  2026-12-15 Anthropic internal-workforce story mentions the planned trial period and Anthropic's support for "a
  speed limit on recursive self-improvement".

## Open questions

- Whether the waiting period becomes standing policy (e.g. in the RSP) or is extended to future models.
- Whether anyone independently audits the compute-share estimates.

## Log

- 2026-12-24: logged from the daily scout (claude). Read the Anthropic post. Scored S4 against claude's S5: a
  temporary internal pilot with self-reported figures, one rule abandoned, no standing policy change. Not linked to
  the 2026-12-10 risk update: the post mentions it only to identify Model 7.
