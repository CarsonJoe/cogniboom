# Anthropic releases Claude Opus 5.6 and Sonnet 5.6, and says Opus 5.6 meets its CB-2 biology threshold without safeguards

## What happened

Anthropic's launch page, "Published Dec 21, 2026", releases Claude Opus 5.6 "at the same price" as Opus 5.5 and
Sonnet 5.6 "priced the same per token" as Sonnet 5.5; Sonnet 5.6 becomes the Free-plan default.

Anthropic-reported scores (highest effort unless noted), Opus 5.6 vs Opus 5.5; Sonnet 5.6 vs Sonnet 5.5:
- FrontierCode 2.0 Main: 57.6% vs 47.3%; 52.1% vs 42.2% (Fable 5.2 50.2%, GPT-6.3 Astra 44.1%)
- Terminal-Bench 4.1: 73.0% vs 69.2%; 67.9% vs 68.8%
- Terminal-Bench-Science 0.1: 79.3% vs 58.7%; 74.9% vs 59.9%
- Artificial Analysis Intelligence Index v5.1: 65 vs 55; 59 vs 52
- AutomationBench 1.5: 63.0% vs 27.0%; 50.0% vs 35.0%
- BenchCAD 2.1: 91.4% vs 65.3%; RoboDojo Sim: 82.2% vs 39.4%
- CVE Rediscovery (safeguards off): 91.2% vs 81.2%

**CB-2.** "We have now determined that, without safeguards, Opus 5.6 meets this threshold." Sonnet 5.6 "does not meet
the CB-2 threshold" but gets the same biology safeguards. Anthropic says it "delayed the model's public deployment"
this fall until its safeguards' coverage met a higher bar.

**Safeguards.** Classifiers redirect flagged queries to a less capable model and tell the user: biology (Opus 5.6 →
Opus 5), cryptography and related fields (→ the 5.5 models), and, on Opus 5.6 only, LLM pretraining research (data,
architectures, optimizers, and kernel work for some nonstandard chips), with a trigger rate shown under 0.1%.
Verification programs exist for life-sciences and cyber professionals. External testers named include the UK AI
Security Institute and METR.

## Why it matters

A large single-step gain on agentic benchmarks from a frontier lab, and the first time Anthropic says a released
model meets its CB-2 threshold for chemical and biological weapons. The pretraining-research block announced on
2026-12-18 takes effect with this model.

## Evidence

- Anthropic's launch page (read 2026-12-21) is the only source opened. The system card PDF exceeded the fetch size
  limit and was not read, so the reasoning behind the CB-2 determination is not checked here.
- All benchmark numbers are Anthropic's; Artificial Analysis's own listing was not opened.

## Open questions

- Independent benchmark listings would raise verification to `corroborated`.
- What does the system card say about AI R&D and other thresholds?
- How often do the redirects hit legitimate work?

## Log

- 2026-12-21: logged from the daily scout (codex rank 8, agy rank 5). Read the launch page. Kept separate from the
  2026-12-18 pretraining-block story: that is a policy announcement; this is the model release that implements it.
  No `builds_on` link, since the launch page does not refer back to that post.
