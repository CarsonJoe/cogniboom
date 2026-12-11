# Anthropic's Claude discovers and Lean-formalizes galactic quasi-polynomial quantum algorithms for structured lattices

## What happened

Anthropic published four papers and a machine-checked Lean 4 formalization on GitHub detailing quasi-polynomial-time quantum algorithms discovered by an internal research instance of Claude. The 283-page lead paper targets structured lattice problems—including integral lattices and small-rank module lattices over power-of-two cyclotomic rings related to Ring-LWE and Module-LWE, the mathematical basis of NIST post-quantum standards ML-KEM and ML-DSA. Both Anthropic and the independent Cryptography Incident Review Group (CIRG) concluded the algorithms are strictly galactic, with asymptotic constants too large to threaten deployed cryptographic parameters.

## Why it matters

An AI system autonomously discovered and formally verified a major asymptotic quantum algorithm advance in lattice cryptanalysis, showing AI can push frontier theoretical computer science beyond human-designed methods. The algorithms require fault-tolerant quantum computers and astronomical operation counts far beyond practical feasibility, so deployed post-quantum standards remain safe, and human review of the manuscripts is ongoing.

## Evidence

- anthropics/formal-math lattices README (opened 2026-12-10):
  - Four papers.
  - 132 main statements checked with Comparator, 190 further statements, and 63 theorems in `Challenge/Machine.lean`.
  - Discovered and formalized by an internal Claude model.
  - The results are asymptotic, not practical against ML-KEM or ML-DSA.
- The 2026-12-05 Anthropic–OpenAI cryptography statement says the classical weaknesses it discloses are unrelated to these lattice papers.

## Open questions

- Does human review of the 283-page paper hold up?
- Can the constants be brought down?

## Log

- 2026-12-10: migrated from the flat event list. Not yet researched beyond the original sources.
- 2026-12-10: daily scout: found again by agy. Added the README counts and the separation from the Dec 5 crypto disclosure. Linked the invariant subspace counterexample.
