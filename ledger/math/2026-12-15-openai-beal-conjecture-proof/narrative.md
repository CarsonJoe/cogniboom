# OpenAI model claims a Lean-checked proof of Beal's conjecture, plus the Erdős–Mollin–Walsh conjecture

## What happened

OpenAI's `openai/math` repository added a "December 14, 2026" batch in commit `b114a055` ("Add December 14
mathematics manuscripts and Lean formalizations", 2026-12-15 07:37 UTC), merged as PR #9 at 07:46 UTC. OpenAI
scientist Dan Roberts posted it on X the same minute as "a marginal update to our math repo". The repo README says its
manuscripts come from an unnamed internal OpenAI model.

The batch is family 385, "Beal's conjecture and powerful progressions": four manuscripts that, per `history.md`,
"develop arithmetic tensor geometry further to study sums of perfect powers and gaps between powerful integers".
Claims, from the `CONTENTS.md` abstracts:

1. **Beal's conjecture and primes of order three**: "We prove Beal's conjecture" (if A^x + B^y = C^z with x, y, z ≥ 3
   then A, B, C share a prime factor). Equal exponents give "a new proof of Fermat's Last Theorem". It also solves the
   Nagell–Ljunggren equation in positive integers and the signed Catalan equation over the rationals, and shows two
   signed powers (exponents ≥ 2, not both 2) sum to 1 only as 9 − 8 = 1.
2. **The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions**: no three consecutive positive integers are
   all powerful. More generally, if n − d, n, n + d are powerful with n > d > 0 then d ≥ 3 and d > n^(1−3/√10)/52; the
   cases d = 1, 2 are finished by a computer-assisted search over pairs of ideal lattices.
3. **Simultaneous adelic comparison and arithmetic tensor geometry**: a comparison inequality for tensors with
   algebraic-integer entries across all places.
4. **Absolute spectral height inequalities on the projective line**: bounds on how closely algebraic points can
   approach rational targets at several finite places.

## Why it matters

Beal's conjecture (1993) generalises Fermat's Last Theorem to unequal exponents and carries a $1M prize from the
AMS-administered Beal Prize; it was known to follow from the abc conjecture only for all but finitely many cases.
Erdős–Mollin–Walsh is a long-standing problem on powerful numbers. If correct, the batch would settle both and give
a second, independent proof of FLT, again from the tensor-geometry framework the same model built a week earlier.

## Evidence

- `history.md` (opened 2026-12-15): the December 14 entry lists the four manuscripts and links the 2026-12-11
  "Arithmetic tensor geometry" preprint as the framework they develop further. That preprint is part of family 382
  (2026-12-12-openai-schanuel-conjecture-transcendence), hence the `builds_on` link. The entry names no
  human reviewers and does not mention Lean.
- `lean/docs/385.md` (opened 2026-12-15): says Lean proves Beal's conjecture, with FLT as the equal-exponent case,
  and that the Lean proof "differs from the proof in the first paper". It says the formalization "does not cover the
  main results of the other three papers", so Erdős–Mollin–Walsh and the two tensor/height papers rest on the
  manuscripts alone. Nagell–Ljunggren and Catalan are not listed. Comparator statements end in `sorry` and point to
  solution modules under `OAI/NumberTheory/Beal/`; those modules were not read and nothing was compiled here.
- The paper PDFs load on GitHub, but their text was not extracted on this pass (page counts, dependencies and any
  authorship statement unknown).
- The repo README (as quoted in the Schanuel story) says about 42% of top-line results are formalized and that
  unformalized results "could have issues".
- No independent reaction found: the batch was a few hours old when logged.
- Andrew Sutherland (MIT), check page for family 385 (opened 2026-12-15; last updated 2026-12-15 15:21 UTC, run "with
  Claude Code", openai/math commit `d8a83e9`): challenges `Beal` (`beal_conjecture`, gcd form) and
  `FermatLastTheorem`. Results:
  - Sandboxed build of 925 modules (176,218 lines) with 0 errors.
  - Standard axioms only for both theorems.
  - `leanchecker` and lean4lean accept 925/925.
  - Exports pass con-leche, con-ron, nanoda, the default and paranoid Lean kernels.
  - Both `lake comparator` and standalone Comparator v4.34.0 with OpenAI's configuration: "Your solution is okay!".
  - The first export run ran out of memory and was rerun one checker at a time.
  - Statements: FLT is Mathlib's `FermatLastTheorem` unchanged. The Beal statement matches Formal Conjectures by
    source text, not by compilation.
  - "The proof relies on large finite computations carried out by the kernel".
  - Like OpenAI, he notes the Lean proof differs from the paper's.

## Open questions

- The Beal/FLT Lean proof is now independently checked (`replicated`). Still open: an expert reading of the formal
  statement, and whether the paper's different argument holds.
- The paper proof and the Lean proof differ; does the paper's own argument hold?
- Erdős–Mollin–Walsh and the d ≤ 2 computer search have no formal check.
- Which model did the work and what humans did.

## Log

- 2026-12-15: logged from the owner's link (Dan Roberts post). Read the fxtwitter copy of the post, openai/math
  history.md, CONTENTS.md family 385, lean/docs/385.md and the commit list. The PDFs returned only GitHub's page shell.
  One story for the batch: the Beal and Erdős–Mollin–Walsh claims share a family, framework and release. Linked
  `builds_on` the Schanuel story because history.md says the papers develop its arithmetic tensor geometry.
- 2026-12-15: daily scout. Found by agy (rank 3). Read Sutherland's MIT Beal check page: every check passes for Beal
  and FLT, so verification moves `documented` → `replicated`. Erdős–Mollin–Walsh is still unformalized.
- 2026-12-17: daily scout. Found by claude (rank 2), codex (rank 3) and agy (rank 4). Sutherland's Beal page is
  unchanged since 2026-12-15 15:21 UTC ("all pass"). No expert review yet; nothing new.
