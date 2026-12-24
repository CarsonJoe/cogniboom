# Claude agents build a 77-million-line Lean library of quantum topology

## What happened

On 2026-12-23 Anthropic published "Tools for building a golden library for all of mathematics", a guest post by David
Jordan (University of Edinburgh, quantum topologist) written with Anthropic engineers, and released the library at
`github.com/formal-math-library/quantum-topology` (Apache-2.0 code, CC-BY-4.0 text; copyright Anthropic PBC; one
commit on main; outside pull requests not accepted).

- Models: Claude Opus 5.5, Claude Opus 5.6 and Claude Fable 5.2, which the post says each "wrote Lean code and
  coordinated with the others". The post describes an agent orchestration with roles such as cataloger, author,
  referee, auditor, conductor, tribunal and engineer, and a decision-card workflow in which Claude made many rulings.
  The README says "David led the mathematical direction and audited the library."
- Scale (blog): 421 "pinnacles" (385 landmark theorems plus 36 high-profile conjectures), 1,819 supporting proven
  theorems, 58 related conjectures, 24,957 definitions, 356,248 Lean files, about 77 million lines. The README gives
  356,343 files.
- Status (README): of 421 pinnacles, 380 fully proved, 34 contain conjectures stated without proof, 5 contain a claim
  that Lean contradicts, 1 an open result, 1 a published result not yet proved. It says 44 published claims are
  contradicted by Lean under the library's formal reading, not refereed. Known faults: 94 minor, 4 major openly stated
  differences, 34 traced to the literature.
- Highlights: the README lists the geometric Langlands equivalence in characteristic zero among fully proved results,
  "in a formulation of our own". The blog shows a Lean statement `cobordism_hypothesis_framed` that took 15,661 lines
  in 83 modules just to state. Whether the cobordism hypothesis is proved or only stated was not settled from what we
  read (the blog's wording and the extracted summary conflict); treat it as unconfirmed.
- Build: Lean 4.33.1 with Mathlib v4.33.1; checking everything "takes many hours on a large machine".

## Why it matters

Earlier AI-written Lean libraries targeted one result each (the RH library, resolution of singularities). This builds
the definitions and landmark theorems of a whole research area together, which is what a shared formal library of
research mathematics would need. The post's main theme is that the bottleneck has moved to definition fidelity.

## Evidence

- Blog (2026-12-23): the counts, models, workflow, and fidelity data. In spot checks of six outside AI-generated
  libraries, about 1% of 13,605 sampled items had a critical or major error (0.2–1.6%); an adversarial audit of 11
  outside libraries flagged 3,916 items, not yet confirmed by human inspection. The post says its own self-audit's
  zero confirmed critical or major errors "should be taken with a grain of salt".
- README: "Lean cannot tell whether a definition means what its source means"; 412 pinnacles are "finished" by AI
  judgement, "and it misses faults"; "Mathematicians audited parts of the library. None has refereed the proofs. Most
  audits were done by AI."
- No independent check of the build or the definitions found yet. Code public, so documented.

## Open questions

- An independent full build of the library (as Sutherland did for OpenAI's BSD work) would show the proofs check.
- Human review of key definitions (e.g. the geometric Langlands formulation) would show they mean what the literature
  means.
- Whether the cobordism hypothesis is proved in the library or only stated.

## Log

- 2026-12-23: logged from the daily scout (agy rank 4). Blog read (first ~40k characters verbatim, rest via summary)
  and the full README.
