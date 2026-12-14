# Anthropic bars Claude from developing new attacks on widely used cryptography

## What happened

On 8 December 2026 Anthropic posted "Updates to our Usage Policy and cyber safeguards for cryptanalysis" on the Claude changelog. Effective that day, the Usage Policy prohibits using Claude to "develop novel or improved methods to break widely used cryptography", and to solve the mathematical problems that cryptography's security relies on. The safeguards cover research aimed at new ways to break widely used cryptography: attacks on today's standard algorithms, on their post-quantum replacements, and on the design of secure communication protocols. They are live on Claude Opus 5.5, Fable 5.2 and Mythos 5.2 and apply to all customers, including those in the Cyber Verification Program; Anthropic expects them to affect less than 0.006% of sessions on Opus. Flagged requests will show under a "cryptanalysis" category.

Carve-outs: adding encryption to an app, non-cryptographic quantum algorithms, and finding bugs in cryptography code (outdated cipher suites, weak random seeds) remain allowed. Anthropic says the safeguards "may block some non-violative work, including the design of new cryptography and math research that overlaps with it, like number theory and computational complexity theory", and asks users to report false positives with `/feedback`.

## Why it matters

A frontier lab is closing a whole line of mathematical research to every customer because its models have become capable of it. The changelog gives the reason as "the accelerating mathematical capabilities of advanced models". It follows the 5 December Anthropic–OpenAI statement that unreleased models found weaknesses in some classical cryptography (2026-12-02-ai-classical-cryptography-weaknesses-pqc).

## Evidence

- Claude changelog (8 Dec, opened 2026-12-13): the policy text, models covered, carve-outs and false-positive caveat above. It links to the joint statement page but does not name OpenAI or any affected algorithm.
- Help Net Security (7 Dec, updated 9 Dec, opened 2026-12-13): reports the joint statement ("on Saturday") that the flaws are "in the underlying mathematics and have always existed", don't affect NIST's post-quantum standards and are unrelated to Anthropic's lattice papers; its 9 Dec update reports the expanded safeguards on Opus 5.5, Fable 5.2 and Mythos 5.2 for all customers as a follow-on. This is the link source for builds_on. It quotes cryptographer Filippo Valsorda's opinion that 256-bit elliptic curves are likely broken or weaker than thought; no lab has confirmed which algorithms are affected.

## Open questions

- Whether OpenAI or other labs adopt matching restrictions.
- How many legitimate mathematics requests are blocked in practice.

## Log

- 2026-12-13: logged from the daily scout (claude). Opened the changelog and Help Net Security. Logged as a separate signal from the 2026-12-02 cryptography story: that story is the capability; this is Anthropic's policy response to it.
