# OpenAI requires an approved safety case for every inference research job, enforced by Control Room

## What happened

On 2026-12-22 OpenAI posted "An update on OpenAI's approach to safety cases" (Safety and Alignment):
- "every research job at OpenAI involving inference must be covered by an approved safety case before it can run",
  enforced automatically by "Control Room, a central system to track model workloads across our research
  infrastructure", which links jobs to approved safety cases and can stop model output.
- Each safety case answers three questions: how aligned the checkpoints are, whether the workload perimeter limits
  egress, and whether the model can be monitored.
- It shares a redacted safety case for a frontier reinforcement-learning run of an unreleased model, Internal Model 2
  (IM2), as a linked PDF (not opened).
- It reports a pause of agent-fleet experiments from 10 September to 20 October after the Navier–Stokes result, and
  "at least 41 pauses in model output across our mainline frontier reinforcement learning and post-training runs" from
  September to November, 33 of them due to monitoring or control failures.
- "If we cannot establish a sufficient degree of confidence for a proposed activity, we should not proceed with it."

## Why it matters

It turns a stated principle (human-reviewed safety cases, from OpenAI's 2026-12-14 post, see
2026-12-14-openai-no-full-recursive-self-improvement) into an enforced gate on all inference research, and gives
outsiders a worked example and pause counts to judge it by.

## Evidence

- OpenAI post (read 2026-12-26). It refers to a "Hugging Face incident" with a separate post, and does not mention the
  EIM-1 goal-drift report (2026-12-20-openai-eim1-goal-drift-incident), though that report says research workloads
  must now be registered under an approved safety case. No link is added since this post does not cite either.
- Self-reported; the safety case is redacted and enforcement can't be checked from outside.

## Open questions

- Will outsiders audit Control Room's enforcement or the pause records?
- Will OpenAI publish further safety cases, unredacted or for deployments?

## Log

- 2026-12-26: logged from the daily scout (codex rank 8). Read the OpenAI post. S4.
