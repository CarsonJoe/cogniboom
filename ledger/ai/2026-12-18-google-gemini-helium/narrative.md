# Google releases Gemini Helium, an efficient model for high-volume work and subagents, succeeding Gemini Hydrogen

## What happened

On 2026-12-18 Google published "Introducing Gemini Helium", bylined by Koray Kavukcuoglu. The post describes Helium as
built for "high-volume workloads, parallel subagents, and complex everyday tasks". It succeeds Gemini Hydrogen. At its
default thinking setting, Google says, it "matches Hydrogen's top intelligence score while using over 40% fewer output
tokens".

Google-reported scores, Helium vs Hydrogen:
- Artificial Analysis Intelligence Index v5.1 (xhigh): 55 vs 50
- Arena WebDev: 1,755 vs 1,699
- HLE-Diamond (xhigh): 64.7% vs 58.8%
- Agents' Last Exam: 74.3% vs 67.3%
- GraphWalks (256k–1M tokens): 86.8% vs 58.5%
- SWE-sweep (Antigravity CLI): 18.9% vs 13.5%
- AutomationBench v1.5: 52.0% (no Hydrogen figure)

Google also estimates internal live-coding costs fall 20–30% at medium thinking.

Price is $1.50 per million input tokens and $7.50 per million output tokens, with a 1M-token context. It is rolling out
in the Gemini API, Google AI Studio, Google Antigravity, Gemini for business and the Gemini app, and is the default
model for the new Gemini agent.

## Why it matters

A widely deployed efficiency-tier model from a frontier lab, with a large long-context gain, now running by default
inside Google's agent products. It is a point update, not a new capability class.

## Evidence

- Google's launch post (opened 2026-12-19) is the only source. Every figure in it is Google's own. No independent
  evaluation was found.

## Open questions

- Independent benchmark results (for example Artificial Analysis's own listing) would move this to `corroborated`.

## Log

- 2026-12-19: daily scout. Found by claude (rank 9). Read Google's post.
- 2026-12-20: daily scout. Found by codex (rank 7) via the same post. Nothing new.
