# Anthropic and OpenAI disclose AI-found weaknesses in classical cryptography as NSA, CISA and major tech firms accelerate post-quantum shift

## What happened

On 2026-12-02 the NSA, CISA and ONCD alongside nine major technology companies—Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI and Oracle—urged organizations to accelerate migration to NIST post-quantum cryptography standards. On 2026-12-05 Anthropic and OpenAI jointly disclosed that researchers testing unreleased frontier AI models at both labs had independently uncovered pre-existing mathematical weaknesses in some classical cryptography protecting internet traffic. Both labs reported the findings to the U.S. government and pulled forward their own post-quantum migrations to the first half of 2027, while stating that NIST's post-quantum standards are unaffected.

## Why it matters

Frontier AI models independently surfaced cryptanalytic weaknesses serious enough to trigger coordinated federal advisories and pull internet-wide encryption transitions forward by years. Neither lab published the affected algorithms, methods or severity for security reasons, and officials say there is no immediate widespread threat to deployed traffic.

## Evidence

- CISA / NSA / ONCD joint statement (2026-12-02): the government side.
- Nine-company statement (Anthropic site, 2026-12-02; opened 2026-12-10): Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI and Oracle back US guidance to accelerate migration to the NIST PQC standards.
- Anthropic–OpenAI joint statement (both sites, 2026-12-05; opened 2026-12-10):
  - Each lab separately found weaknesses in the underlying mathematics of some internet cryptography while testing unreleased models.
  - The weaknesses are not an immediate public threat, and NIST PQC is unaffected.
  - Both labs are migrating in H1 2027, with critical systems sooner.
  - Methods and timelines are withheld.
  - The weaknesses are unrelated to Anthropic's lattice-cryptography papers.
- The Hacker News (2026-12-05, Swati Khandelwal; opened 2026-12-11): downstream moves after the disclosures. Chrome will stop trusting certificate-authority keys using ECDSA P-256 on 2027-03-15; Cloudflare moved its full post-quantum target from 2029 to 2027; Let's Encrypt aims to offer quantum-resistant certificates from early February 2027. The labs still have not said which algorithms are affected, whether a quantum computer is needed, or what an attack costs.
- The White House PDF of the statement loaded, but its text could not be extracted, so it is not cited.

## Open questions

- Which algorithms and parameters are affected?
- How severe: practical attacks or theoretical?
- Independent confirmation outside the two labs

## Log

- 2026-12-10: migrated from the flat event list. Not yet researched beyond the original sources.
- 2026-12-10: daily scout: found again by codex and agy. Added the lab statements as primary sources. Verification unchanged (corroborated: government agencies acted on the disclosure; no technical details are public).
- 2026-12-11: daily scout: found again by claude and codex. Added The Hacker News with the Chrome, Cloudflare and Let's Encrypt dates.
