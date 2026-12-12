# AI models from OpenAI and Anthropic independently disprove the smooth 4D Poincaré conjecture

## What happened

On 2026-12-04 OpenAI posted six manuscripts, attributed to an unreleased internal model, constructing exotic four-spheres via Khovanov homology and nonabelian monopoles, with a Lean proof that a smooth 4-manifold exists that is homeomorphic but not diffeomorphic to S⁴. On 2026-12-07 a separate Lean counterexample produced by Anthropic mathematician Levent Alpöge with an internal Claude model, using a different monopole construction, was posted by Ciprian Manolescu. Andrew Sutherland (MIT) checked both Lean developments with multiple kernels and comparator: both pass.

## Why it matters

The smooth 4D Poincaré conjecture was the last open dimension of the Poincaré conjecture and a central problem in low-dimensional topology; two labs' AI systems settled it within days of each other. Lean checks confirm the formal statement and proof, but topologists have only begun reading the manuscripts, the human-readable claims beyond the existence theorem (infinite families, Yamabe value) are not formalized, and the Anthropic side calls it not an official announcement.

## Evidence

- OpenAI preprint folder (opened 2026-12-10): README and paper.pdf for "Exotic four-spheres detected by Khovanov homology", dated 2026-12-04, claiming infinitely many independent exotic homotopy four-spheres. The README does not mention Lean.
- The Decoder (2026-12-06, Matthias Bastian, citing Nature; opened 2026-12-10): Paul Wedrich (Hamburg) says one of the two arguments appears verified in Lean. Ciprian Manolescu (Stanford) says the work draws partly on his research but "involves some new ideas". Independent review is pending.
- Sutherland (MIT): both Lean developments pass multiple kernels and comparator (see What happened).
- The Next Web (2026-12-07, opened 2026-12-11): citing RuntimeWire, OpenAI's Lean proof covers only the existence of an exotic four-sphere, not "infinitely many" or the exact Yamabe invariant. OpenAI calls the manuscripts "a form of raw research data, rather than polished academic papers." Google DeepMind's Formal Conjectures moved the problem to "solved" on 2026-12-07.
- Quanta (2026-12-11, opened 2026-12-11): OpenAI produced "multiple proofs" of the exotic sphere's existence and also formalized Freedman's 1981 result that the reduction needs. Kim Morrison (Lean FRO): "Wow."

## Open questions

- Do topologists accept the human-readable manuscripts?
- Are the infinite-family claims formalized?

## Log

- 2026-12-10: migrated from the flat event list. Not yet researched beyond the original sources.
- 2026-12-10: daily scout: found again by claude and agy. Added the OpenAI preprint folder and The Decoder's expert reactions. Verification unchanged. Linked the invariant subspace counterexample (2026-12-02).
- 2026-12-11: daily scout: found again by claude and agy. Added Quanta and The Next Web (Lean scope, Formal Conjectures status). Verification unchanged.
