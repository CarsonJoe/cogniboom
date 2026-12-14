# OpenAI releases GPT-6.3 Astra, with a day-long "persistent mode" and native audio and video input

## What happened

On 2026-12-11 (X post at 19:11 UTC) OpenAI released GPT-6.3 Astra, which its announcement calls its "new flagship model". It succeeds GPT-6.2 Astra.

- **Availability** (announcement): rolling out in ChatGPT and Codex to Plus, Pro, Business, Edu and Enterprise users, with 3x the ChatGPT usage of GPT-6.2 Astra on Plus, Pro and Business. API model `gpt-6.3-astra` at $8 / $0.40 (cached) / $40 per million input / cached input / output tokens, unchanged from GPT-6.2 Astra, and served about 25% faster ("our fastest frontier model to date").
- **Persistent mode** (new, in Codex and the Responses API): the model works on one problem for hours, "sometimes for more than a day". With up to 24 hours per problem OpenAI reports 78.5% on a set of difficult open math research problems (67.3% at max effort without it) and 76.5% on KernelGen 1P, custom AI-hardware kernels (60.8%).
- **Audio and video**: the model perceives motion and sound directly as tokens rather than via transcripts or frames. Customer Fin reports agreement with human judgments on 204 of 215 audio clips.
- **Benchmarks** (OpenAI's table, against Claude Opus 5.5, Claude Fable 5.2 and Gemini 4 Neon): top score on Vals Index v2.3 (71.7%), Terminal-Bench 4.1 (67.3%, at about a tenth of Fable 5.2's cost per task), Vals Code Migration v1.1 (89.6%), Terminal-Bench-Science 0.1 (78.9% vs 74.6% for Fable 5.2), Harvey Legal Agent Benchmark-AA (17.5% vs 7.2%), Julius DeepFinance (64.7%) and an internal data-science set (51.0%). Second to Claude Fable 5.2 on AA Intelligence Index v5.0.2 (64.0 vs 64.8) and FrontierCode-AA 2.0 (48.4% vs 48.8%). Reviewers preferred its websites to GPT-6.2 Astra's in nearly four of five of 855 comparisons.
- **End-to-end building**: OpenAI says it can "build things end to end that no model could before"; the X post's 129-second video is presented as built by the model. Examples include a DirectX/Vulkan-to-Metal shader translator from one prompt, PCB layout and routing, and a Mazda design collaboration.

## Why it matters

A point update, not a new model class, but it moves the frontier on agentic coding and professional-work benchmarks and makes day-long autonomous work a product feature. Its system card keeps the highest Preparedness ratings OpenAI has given: Critical for cybersecurity.

## Evidence

- **OpenAI announcement** (opened 2026-12-11): all figures above. Self-reported; most charts beyond the table are images.
- **System card** (deploymentsafety.openai.com, "Published December 11, 2026"): Cybersecurity Critical (safeguards on external and internal use); Biological and Chemical High; AI Self-Improvement High, Tier 1 under the loss-of-control tiers. Arbitrary code execution in the Chrome renderer in 90% of attempts (60% for GPT-6.2 Astra). GPQA Diamond 96.59% (97.0% for 6.2). Critical-bio evals all below threshold. Alignment regressions in lower-severity behaviours: AgentReplay misbehaviour 30.25% (12.30%), Respecting Warnings 29.3% (17.4%). No third-party evaluator results; OpenAI says it prioritised third-party testing of "a more capable, representative model in the same model family" and will publish it with a future release. Only parts of this long page were read verbatim.
- **Vals AI Code Migration v1.1 leaderboard** (independent, "Updated 12/9/2026"): GPT-6.3 Astra ranked 1st of 33 at 91.83% ($71.86 per test), ahead of Claude Sonnet 5.5 (86.88%) and Claude Fable 5.2 (83.27%). This independently confirms the top rank, though Vals' number differs from the 89.6% in OpenAI's table.
- **@OpenAI X post**: the lead; links the announcement and carries the demo video.

## Open questions

- Independent results on the other benchmarks (Artificial Analysis, Terminal-Bench), and on persistent mode, whose math and kernel sets are internal.
- The third-party safety evaluations OpenAI says it will publish later.
- Measured uptake.

## Log

- 2026-12-11: logged from the owner's link (OpenAI X post). Read the post via fxtwitter, the announcement, the system card (partly) and the Vals Code Migration leaderboard. No earlier OpenAI model release is in the ledger, so no links. ai_role `tool`: OpenAI does not say the model built itself.
- 2026-12-11: daily scout: found again by claude and agy; nothing beyond the existing sources.
- 2026-12-13: daily scout: found again by claude and codex; nothing new.
