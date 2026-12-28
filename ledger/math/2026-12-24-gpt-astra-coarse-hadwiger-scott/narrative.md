# GPT-6.3 Astra finds proofs of the non-uniform coarse Hadwiger conjecture and a relaxation of Scott's conjecture

## What happened

Bartosz Walczak is the sole author of arXiv:2612.40211, "On the coarse Hadwiger conjecture and Scott's conjecture"
(v1 submitted 2026-12-24 02:51 UTC). The abstract says: "We present proofs, found by GPT-6.3 Astra, of the following
two results."

1. **Non-uniform coarse Hadwiger.** For every graph H there is a constant c_H such that every graph excluding H as a
   d-fat minor has Assouad–Nagata dimension at most c_H. A follow-up paper is said to give the absolute bound 2, a
   proof "also found by GPT-6.3 Astra".
2. **Relaxed Scott's conjecture.** Graphs excluding induced subdivisions of H can be coloured with f(ω) colours so that
   each monochromatic component lies in a ball of radius ρ. The abstract says this implies Burling's construction is
   the only counterexample to Scott's conjecture, in a sense it states.

## Why it matters

Both are named open problems in coarse graph theory and χ-boundedness. A named mathematician credits a commercial
general-purpose model with finding the proofs. This adds to a December run of reports of AI-found proofs in combinatorics.

## Evidence

- arXiv abstract page (read 2026-12-27): statements, date and the AI credit quoted above. The page has no comments field.
  The full text was not read.
- `ai_role: major`: the author says the model found both proofs. The abstract does not say how the model was prompted
  or how the proofs were checked, so `autonomous` is not justified.
- No peer review, Lean formalization or expert reaction found yet.

## Open questions

- Expert checking of the proofs, and the promised follow-up with the absolute bound 2.
- How much the author contributed beyond verifying and writing up the proofs.

## Log

- 2026-12-27: daily scout (bench 2026-12-27). Found by agy (rank 9). Read the arXiv page. No link to other GPT-6.3 Astra
  stories, since the source cites none.
