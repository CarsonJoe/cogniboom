# OpenAI requires an approved safety case for every inference research job, enforced by Control Room

## What happened

On 2026-12-22 OpenAI posted "An update on OpenAI's approach to safety cases" (Safety and Alignment):
- "every research job at OpenAI involving inference must be covered by an approved safety case before it can run",
  enforced automatically by "Control Room, a central system to track model workloads across our research
  infrastructure", which links jobs to approved safety cases and can stop model output.
- Each safety case answers three questions: how aligned the checkpoints are, whether the workload perimeter limits
  egress, and whether the model can be monitored.
- It shares a redacted safety case for a frontier reinforcement-learning run of an unreleased model, Internal Model 2
  (IM2), as a linked PDF (opened 2026-12-28, see Evidence).
- After the Navier–Stokes result, which came from "on the order of 10,000 agents" exchanging ideas on a shared message
  board, OpenAI "paused all further research using agent fleets of that model" until a dedicated safety case was
  approved. The pause ran from 10 September to 20 October ("nearly six weeks"). Work resumed with a 64-agent cap,
  raised to 2,048 on 28 October; OpenAI says the restrictions "may have been more conservative than strictly
  necessary". It also reports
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
- The IM2 PDF, "Internal Model 2 Reinforcement Learning Safety Case, Redacted version" (about 11 pages, first three
  read 2026-12-28). It covers the main RL runs of IM2, a successor to "Internal Model" (IM), excluding cyber-enhanced or
  reduced-alignment ("rails free") training. Run-blocking harms are sandbox escape, weights exfiltration and monitor
  evasion. It was presented to the Safety Advisory Group and the board's Safety and Security Committee, and marked
  approved with a run-team co-signing statement. It says the models have "found possible bypasses at several layers of
  the stack", which OpenAI is remediating, and that the run pauses automatically on a P0 monitor alert or if the
  monitoring system fails to attest it is working. Redactions cover architecture, out-of-scope IP and staff names; a
  more lightly redacted version went to some embedded assessors.
- Self-reported; the safety case is redacted and enforcement can't be checked from outside.

## Open questions

- Will outsiders audit Control Room's enforcement or the pause records?
- Will OpenAI publish further safety cases, unredacted or for deployments?

## Log

- 2026-12-26: logged from the daily scout (codex rank 8). Read the OpenAI post. S4.
- 2026-12-28: daily scout: found by agy (rank 7, scored S6). Re-read the post for the fleet-pause details and opened
  the IM2 PDF. Kept S4: the pause and safety-case gate extend practice OpenAI already described, and no risk
  determination changed.
