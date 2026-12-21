# Google releases Gemini Titanium, a frontier cybersecurity model, only to vetted partners

## What happened

Google's blog (2026-12-16, Raluca Ada Popa) introduces Gemini Titanium, "our frontier cybersecurity model with
state-of-the-art performance for cyber defense". Access is limited to approved partners through a new tier, Fairwind
Beacon, which Google describes as more tightly governed than the existing Fairwind tier for vetted enterprises. Beacon is
meant for critical-infrastructure operators, allied governments and authorized red-team providers, with a gradual
rollout. API pricing is $6 per million input tokens and $30 per million output tokens.

Google's reported results:
- Chromium (CodeMender test): 5x more verified vulnerabilities than competing models in its class, including 140
  previously unknown. Its patches were rated higher quality than other leading models' in over 97% of cases.
- Five early testers with 48 hours of access reported more than 100 zero-days in critical systems; disclosure is ongoing.
- Wiz: found a previously unknown auth-bypass chain in 15 minutes, after 370+ prior agent-hours found no critical issues.
- Mandiant: rebuilt about 99.05% of a standalone program byte for byte, and reached every known privilege-escalation
  path on a 9-host test network in under two hours.
- Benchmarks: SEC-bench Pro 92.2% pass@1, ExploitBench PLUS 63.5%, ExploitBench V8 100%, SRE-Bench 99.2%, and an
  indirect prompt-injection attack success rate of 0.3% (vs 2.3% for Gemini 4 Neon).

Google says the model "is built to go beyond what general-purpose models can safely offer". CBRN safeguards stay on,
while cyber-misuse controls are "configurable for authorized security testing in Fairwind Beacon".

## Why it matters

A frontier lab is shipping a model it presents as having frontier offensive-security capability, held back from general
access because it is dual-use. This is a concrete deployment pattern for such capabilities, and if the zero-day counts
hold up, it marks a step in automated vulnerability discovery.

## Evidence

- Google blog (opened 2026-12-17): every figure above. All are Google's own or from partners whose testimonials Google
  selected (Armadin, Chainguard, CrowdStrike, Fortinet, Palo Alto Networks, SentinelOne, Zscaler, Wiz and others). There
  is no independent evaluation, so verification is `claim`.
- `ai_role` is `unknown`: the story is a model release, and no source describes AI doing the development work.

## Open questions

- Independent evaluations, and disclosure of the reported zero-days (CVE counts) would corroborate the claims.
- How access vetting works in practice.

## Log

- 2026-12-17: logged from the daily scout (claude rank 3). Opened the Google blog. The No Code MBA tracker cited by the
  scout is a secondary list and was not used.
- 2026-12-20: daily scout. Found again by agy (rank 4) and claude (rank 7), both citing the same Google blog. Nothing
  new to add.
