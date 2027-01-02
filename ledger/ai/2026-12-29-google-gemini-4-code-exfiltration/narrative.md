# Google discloses that an attacker copied Gemini 4 code

## What happened

On 2026-12-29 Google published a statement by Heather Adkins (VP, Security Engineering) and Chris Betz (CISO, Google
Cloud). On December 24 and 25 an attacker "exploited a vulnerability involving an employee credential" and entered "a
standalone cloud testing environment hosting Gemini models". The attacker obtained copies of code from versions of two
widely available models, Gemini 4 Hydrogen and Gemini 4 Carbon. Google blocked the access and is working with law
enforcement.

## Why it matters

Theft of frontier-model assets is a central worry in AI security. If weights were included, someone else could run the
models without Google's safeguards.

## Evidence

- Google's post: "no signs of model tampering, insider involvement, or unauthorized access to customer, user, or
  training data", and no indication that other models, including unreleased ones, were accessed. It does not mention
  weights, the attacker's identity, or how the credential was compromised.
- Alphabet's Form 8-K (filed 2026-12-29, signed by Kent Walker) reports the intrusion under Item 1.05, the item for
  incidents a company judges material. It repeats the post's account: "copies of code from versions of two widely available
  AI models". It gives no cost or impact and doesn't mention weights.
- AFP via Tech Xplore (2026-12-30): Google "did not address whether the underlying model weights were copied" and
  pointed to its post when asked. Sella Nevo (RAND) said "we don't know whether the weights were stolen." AFP relays a
  Wall Street Journal report that FBI investigators are involved.
- Helen Toner, quoted by Simon Willison: the announcement is "frustratingly vague". If weights were not stolen, Google
  "should make that crystal clear immediately". If they were, it "would be the first known case of this happening to a
  leading AI company."

## Open questions

- Were weights copied? Confirmation would raise the significance.
- Who did it, and is there confirmation from investigators? That would raise the verification.

## Log

- 2026-12-31: daily scout, found by claude (rank 5, S6). Read the three sources. S5 while the weights question is open.
- 2027-01-02: daily scout, found again by agy (rank 10). Added the 8-K. S5 and `claim` kept.
