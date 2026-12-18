# OpenAI model claims proofs of Schanuel's conjecture, Mumford–Tate for abelian varieties and the independence of odd zeta values

## What happened

On 2026-12-12 (repo merge 17:28 UTC per MLQ.ai and Chip Dispatch) OpenAI's `openai/math` repository added 12
manuscripts, all with preprint folders dated 2026-12-11. Both news reports say they come from an unnamed internal
model; the repo describes no human involvement. This story is family 382, eight papers on "arithmetic tensor geometry,
periods and transcendence" (claims from the `CONTENTS.md` abstracts):

1. **Arithmetic tensor geometry**: bounds on how well an algebraic tensor can reproduce shared indices across the
   places of a number field, with half-perimeter costs (e.g. sharing n bits across a unit equilateral triangle needs
   about 3n/2 − o(n) bits of capacity).
2. **Adelic comparison for tensors and Hodge filtrations**.
3. **Monodromy and algebraic relations among periods**: for a non-CM elliptic curve over a number field, the two
   periods and two quasiperiods are algebraically independent.
4. **Schanuel's conjecture**: a full proof, giving the algebraic independence of e, π, log π, e^π, π^e and (per the
   abstract) decidability of the real exponential field. MLQ.ai says the paper is 21 pages and opens "We prove
   Schanuel's conjecture".
5. **The Mumford–Tate conjecture for abelian varieties** over number fields at every prime, and for 1-motives.
6. **Algebraic independence of odd zeta values**: π, ζ(3), ζ(5), … are algebraically independent, and the
   Hoffman-type words in 2 and 3 form a basis of multiple zeta values with Zagier's dimensions.
7. **The conjectures of Leopoldt and Gross–Kuz'min** for every number field and prime, with Gross's leading-term formulas.
8. **The p-adic Schanuel conjecture** for every prime.

The other four papers in the batch (abc, Vojta/Bombieri–Lang, effective Zilber–Pink, ERH for Dedekind zeta) are the
same claims Levent Alpöge made with Claude on 2026-12-07 and are logged there:
2026-12-07-alpoge-claude-abc-vojta-statements.

The owner's lead (kimmonismus on X, read via fxtwitter) says the method came from a framework built to study the
complexity of matrix multiplication. MLQ.ai says the framework grew out of OpenAI's 2026-11-24 tensor results; per
the repo, that batch included "Euclidean geometry in the asymptotic spectrum of tensors" and a matrix multiplication
exponent paper (not in the ledger).

## Why it matters

Schanuel's conjecture (1960s) is the central open problem of transcendence theory: it implies almost every known and
conjectured algebraic-independence result for e, π and logarithms; even whether e + π is irrational was open. The
Mumford–Tate conjecture for abelian varieties and the algebraic independence of odd zeta values are each major open
problems, and Leopoldt's conjecture is a long-standing question of Iwasawa theory. If correct, the batch would remake
transcendence theory and parts of arithmetic geometry, and would show an AI system building a new theory that links
tensor complexity to number theory.

## Evidence

- `history.md` (opened 2026-12-12): the 2026-12-12 entry lists the 12 manuscripts (8 in family 382, 3 in 383, 1 in
  384). It names no model, no checker and no human reviewers.
- `lean/docs/382.md` (opened 2026-12-12): Lean covers complex Schanuel and the four exponentials conjecture
  (`Schanuel.lean`), the odd zeta value and MZV results (`HoffmanBasis`, `ZagierMZV`, `RiemannZetaValues`), the
  Leopoldt and Gross–Kuz'min rank formulas (`PadicLogarithms`) and the p-adic Schanuel bound (`PadicSchanuel`). Not
  covered: the general tensor bounds, the monodromy theorem, Mumford–Tate, Gross's leading-term formulas, the p-adic
  local dimension formula, and decidability of the real exponential field.
- Lean code (opened 2026-12-12): `ComparatorChallenges/Schanuel.lean` is the statement, ending in `sorry`.
  `Schanuel.json` points the comparator at solution theorem `OAI.NumberTheory.Transcendence.schanuel` and allows only
  `propext`, `Quot.sound` and `Classical.choice`. The solution file and its `Schanuel/Proof.lean` have no `sorry` or
  `axiom`; the many modules they import were not read, and nothing was compiled here. Lean 4.34.1, Mathlib pinned to
  `d13f23b`.
- MLQ.ai and Chip Dispatch (2026-12-12): no independent mathematician had publicly reviewed the results. Chip
  Dispatch notes that a Lean proof still needs experts to confirm the formal statement matches the conjecture.
- The paper PDFs load on GitHub but their text was not extracted here.
- `openai/math` README (opened 2026-12-14): the manuscripts come from "an unnamed internal OpenAI model". On average
  each result used three hours of ChatGPT Pro thinking compute. About 42% of top-line results are formalized in Lean.
  It warns that "some of the unformalized results could have issues" and calls the manuscripts "raw research data"
  rather than polished papers. For this family the unformalized parts are Mumford–Tate, the monodromy theorem and
  the tensor bounds.
- Quanta editor's note (2026-12-14, on its 2026-12-11 article): OpenAI posted 12 results on 2026-12-12, with full Lean
  code for some, and "the mathematical community has just begun to work through the new arguments". No mathematician
  is quoted on the OpenAI claims.
- Andrew Sutherland (MIT), check page for family 382 (opened 2026-12-15; last updated 2026-12-12 22:01 UTC, run "with
  Claude Code", openai/math commit `0a7d702`): nine Comparator challenges. The main one is `schanuel`: for n complex
  numbers linearly independent over ℚ, the transcendence degree of ℚ(z, e^z) is at least n. Others include
  `algebraicIndependent_e_pi`, `exp_exp_transcendental`, `four_exponentials_conjecture` and
  `algebraicIndependent_logarithms`. Results:
  - Sandboxed build of 5,993 modules (1,410,020 lines) with 0 errors, in 4,891 s.
  - Standard axioms only for all 14 theorems.
  - Whole-closure lean4lean replay (`--fresh`) passes.
  - Each challenge's export passes con-leche, con-ron, nanoda, the default and paranoid Lean kernels, and
    `lake comparator` ("Your solution is okay!").
  - Still marked running at the 2026-12-12 update: a whole-closure `leanchecker --fresh` replay. The page as reopened on
    2026-12-17 (last updated 2026-12-14 01:05 UTC) says that replay "did not complete": the 384 GB machine ran out of
    memory and the run was stopped after 24 h 35 min, with "no declaration rejected. Not a verdict." Overall status:
    "every check that completed passes; one or more did not complete."
  - Caveat, the same as on his other pages: the checked statements are OpenAI's challenge files, and "whether they say
    what the papers claim is a separate question".
- Sutherland's second family 382 page, "p-adic Schanuel, Leopoldt, zeta values and periods" (opened 2026-12-17; last
  updated 2026-12-14 01:05 UTC, same commit `0a7d702`, "All checks have finished"): eight more challenges, each marked
  "every check passes". They are `PadicSchanuel`, `PadicLogarithms` (includes the `leopoldt` theorem), `HoffmanBasis`
  (includes `algebraicIndependent_pi_oddZeta`, the odd zeta values result), `ZagierMZV`, `RiemannZetaValues` and three
  curve-period/π approximation challenges. `lake comparator` reports "Your solution is okay!" for each. lean4lean is
  listed as "cannot run" per challenge (it can't read Lean 4.34 exports), and a whole-closure `leanchecker --fresh` run is
  listed as a pass, though its log was not kept. So p-adic Schanuel, Leopoldt and the odd zeta values result are now
  machine-checked by an outside party too, with the same statement-fidelity caveat.

## Open questions

- The Lean proofs are now independently checked (`replicated`). On the Schanuel page the whole-closure `leanchecker`
  replay ran out of memory with no verdict (lean4lean's whole-closure replay passed), and experts have yet to read whether the formal statements match the conjectures. A credible mismatch would
  make this `disputed`.
- Mumford–Tate, the monodromy theorem and the tensor bounds have no Lean proof; they rest on the manuscripts alone.
- What role humans played, and which model did the work.

## Log

- 2026-12-12: logged from the owner's link (kimmonismus post about the 12-paper batch). Read openai/math history.md,
  CONTENTS.md, the 382 scope page, the Schanuel comparator config and solution files, MLQ.ai and Chip Dispatch. Split
  the batch: the abc/Vojta/Zilber–Pink/ERH papers went to the existing Alpöge story as the same claims; this story is
  the transcendence family. No link: no source says one builds on the other.
- 2026-12-14: daily scout. Claude submitted the whole batch, and codex submitted Schanuel, odd zeta values,
  Mumford–Tate and p-adic Schanuel as four candidates. All are this story's family 382. Added the README's
  formalization share, compute and caveats, plus Quanta's editor's note. Still no independent check of
  family 382, so verification stays documented.
- 2026-12-15: daily scout. Found by agy (rank 2) and claude (rank 1, the whole batch, which is merged into the abc
  story). Read Sutherland's MIT family 382 page, dated 2026-12-12 but not found on earlier passes. Every completed check
  passes for all nine challenges, including the main Schanuel statement. That counts as formally machine-checked by
  others, so verification moves `documented` → `replicated`. Mumford–Tate remains unformalized.
- 2026-12-17: daily scout. Found by codex (Schanuel rank 1, odd zeta values rank 2, p-adic Schanuel rank 4) and agy
  (rank 3), plus claude's whole-batch candidate, which was merged into the abc story. Read Sutherland's second family 382 page
  (p-adic Schanuel, Leopoldt, zeta values, periods), where all eight challenges pass. Reread the Schanuel page: the
  whole-closure leanchecker replay ran out of memory with no verdict. Verification stays `replicated`.
