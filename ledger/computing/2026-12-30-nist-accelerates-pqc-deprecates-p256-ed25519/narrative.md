# NIST deprecates P-256 and Ed25519 immediately and accelerates the post-quantum transition

## What happened

On 2026-12-30 NIST published new transition dates that supersede the guidelines in SP 800-131A and NIST IR 8547:

- **Now:** elliptic-curve cryptography on curves smaller than 384 bits, including P-256 and Ed25519, is deprecated.
  "NIST recommends migrating off these curves now." Finite-field Diffie-Hellman and MQV with FIPS 186-type parameters
  are disallowed.
- **After 2027-12-31:** those curves are disallowed, except for verifying signatures and recomputing keys for
  information that is already protected.
- **After 2028-12-31:** other quantum-vulnerable public-key algorithms, such as RSA and P-384 or larger, are deprecated.
- **After 2032-12-31:** quantum-vulnerable public-key algorithms are "planned to be generally disallowed".

The same day ODNI, ONCD, NSA, CISA and NIST issued a joint statement. It says DSA, deprecated Diffie-Hellman groups
(such as IKE groups 22–24) and pairing-based cryptography "should be mitigated immediately", and that prime-field
curves other than P-384 and P-521 should be moved off on an accelerated timeline.

## Why it matters

P-256 and Ed25519 are used throughout web security, code signing and identity systems. A one-year limit on new use
forces changes far faster than the earlier plan. It is also a government schedule changed partly because of results from
AI labs.

## Evidence

- Joint statement (nist.gov): a follow-up to the December 2 statement. It says the government "has determined that
  mathematical discoveries by US frontier SI labs have revealed novel findings that pose a risk to some traditional
  public key cryptography." It gives priorities, not dates.
- CSRC notice: gives the dates above. Its reasons are progress toward a relevant quantum computer and "cryptanalytic
  advances recently disclosed by U.S. frontier SI labs". NIST "remains confident in the security of its PQC standards".
- Timelines page (last updated 2026-12-30): matches those dates and says NIST revises them as knowledge advances. Only
  the first part of the page was read.
- PostQuantum.com (secondary): the October 2026 final IR 8547 had deprecation after 2030 and disallowance after 2035
  for both P-256 and RSA-2048. An update of 2026-12-31 confirms the new dates supersede these.
- `ai_role: unknown`: this is a policy decision, and nothing says how it was prepared. The AI-led work is in the linked
  December 2 story.

## Links

`builds_on` 2026-12-02-ai-classical-cryptography-weaknesses-pqc: the joint statement calls itself a follow-up to the
December 2 statement and names the frontier labs' findings as a reason.

## Open questions

- What are the findings, and how practical are they? They remain unpublished.
- How will procurement rules and industry standards adopt the dates? The pages read don't state a scope explicitly.

## Log

- 2026-12-31: daily scout, found by agy (rank 3). Read the three NIST pages (timelines in part) and one commentary.
