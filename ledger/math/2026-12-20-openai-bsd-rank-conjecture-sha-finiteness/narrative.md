# OpenAI model claims Lean-checked proofs of the Birch and Swinnerton-Dyer rank conjecture over Q and finiteness of Tate–Shafarevich groups

## What happened

OpenAI's `openai/math` repository added a "December 19, 2026" batch in commit `da599f2` ("Add December 19 mathematics
manuscripts and Lean formalizations", authored by Dan Roberts 2026-12-20 00:51 UTC). It was merged as PR #10 at
01:19 UTC. The first public appearance is therefore 2026-12-20 UTC. The Beal story (2026-12-15) used the same UTC
convention.

`history.md` lists it as family 386, "The Birch and Swinnerton-Dyer rank conjecture and Tate–Shafarevich groups". It
contains four manuscripts:

1. On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over ℚ
2. Finiteness of Tate–Shafarevich groups of abelian varieties over number fields
3. The Riemann hypothesis for elliptic curves over ℚ and their symmetric powers
4. The Tate conjecture for divisors in positive characteristic

The BSD README claims the rank part only: for every elliptic curve E over ℚ, the rank of E(ℚ) equals the order of
vanishing of L(E,s) at s = 1. The two inequalities are proved separately, "using results from the papers on symmetric
powers and Tate–Shafarevich groups". README and history.md both say the rank equality "leaves the leading coefficient
undetermined in general". They point to OpenAI's earlier (October 7) low-Selmer-corank paper for the full formula in
coranks zero and one. The fourth paper gives the full BSD formula and Sha finiteness over global function fields.
Neither document names a model. The repo README attributes its manuscripts to an internal OpenAI model, as quoted in
the Beal and Schanuel stories.

## Why it matters

BSD is one of the seven Clay Millennium Prize problems. Before this, the rank statement was known only for curves of
analytic rank 0 or 1 (Gross–Zagier, Kolyvagin) and for a positive proportion of curves (Bhargava–Skinner–Zhang).
Finiteness of Sha was open in general. If correct, the batch settles the rank conjecture for every curve over ℚ and
proves Sha finite for all abelian varieties over number fields, two central problems of arithmetic geometry. It is the
latest in OpenAI's December run of AI-generated claims on famous conjectures (Schanuel, abc, ERH, Beal).

## Evidence

- `history.md` and the BSD README (opened 2026-12-19/20): claims and scope as above. history.md mentions no Lean
  status, no external check and no correction.
- `CONTENTS.md`, as seen in the PR #10 diff by the fetch agent (not opened directly): says "This resolves the Birch and
  Swinnerton-Dyer conjecture in its Millennium Prize formulation". That is stronger than README and history.md, which
  leave the leading coefficient open. The challenge file's docstring also calls the statement "a Clay Millennium Prize
  Problem".
- `lean/docs/386.md`: Lean covers:
  - rank = order of vanishing over ℚ (weak BSD);
  - Sha finite for every abelian variety over a number field, with p-primary Selmer corank = rank;
  - the elliptic Riemann hypothesis over ℚ, as part of the rank argument (stated in the completed normalisation as real
    part 1);
  - the full BSD formula and Sha finiteness over global function fields;
  - the Tate conjecture for divisors on smooth projective schemes of dimension ≤ 2 over finite fields.

  Not covered: higher symmetric powers, the arbitrary-dimension Tate extension, and the leading coefficient over ℚ.
- PR #10 (api.github.com): the author writes "I did not run Lean or Comparator locally". They compared the six
  Comparator theorem headers with their solution counterparts: "All six match after normalizing whitespace".
- Andrew Sutherland (MIT), "Lean exports of OpenAI's proofs of weak BSD and related results" (last updated 2026-12-20
  05:50 UTC, run "with Claude Code"; commit `25d68c0`, Lean/Mathlib v4.34.1):
  - Five challenges: BSD (`WeierstrassCurve.Affine.Rat.weakBSD`), ShaFiniteness, ShaAV, FunctionFieldBSD and
    TateDivisorsSurface. "All 40 checks passed".
  - Checks: challenge export, Comparator (v4.36.0), con-leche/con-ron compare, and the Lean paranoid, nanoda,
    con-leche and con-ron kernels rechecking every declaration.
  - Axioms: propext, Classical.choice and Quot.sound only.
  - Size: the BSD closure is 14,694 modules; all five challenges total 19,775 modules (about 2.94M lines).
  - lean4lean (v4.36) refuses the exports, so it was not used.
  - The weak BSD statement: a meromorphic L agreeing with the Hasse–Weil series for Re s > 3/2, whose order at s = 1
    equals the rank. It covers rank and continuation, not the leading coefficient.
  - He notes that the kernels "do not say what the theorems state". The statement was copied from Formal Conjectures
    and compared by source text only.
  - Update at 2026-12-20 22:42 UTC: a sixth challenge, EllipticRH, which the page's authors extracted from the BSD
    proof (`OAI.NumberTheory.EllipticRank.arithmetic`: every zero of the completed Hasse–Weil L-function of an
    elliptic curve over ℚ has real part 1), since none of OpenAI's five challenges states it directly. All 48 of 48
    checks pass. The six closures total 19,775 modules, 2,937,788 lines. The page lists RH for symmetric powers, RH
    for ζ, GRH for Dirichlet L-functions and ERH for Dedekind zeta as not covered.
- Quanta Magazine, Konstantin Kakaes, 2026-12-21 (corrected 2026-12-22): reports an 896-page manuscript and a Lean proof
  of "nearly 2.1 million lines" that Sutherland "among others" independently verified (the others are not named). It
  says the technique is the "arithmetic tensor geometry" OpenAI's model developed and earlier used for abc, an extended
  RH and Schanuel. It also says "experts have not yet had time to unpack the proof in detail". Expert reactions it quotes:
  - Samit Dasgupta (Duke) says "AI deserves the lion's share of the credit for developing a groundbreaking technique".
    He calls it "theory-building at the highest level", but also says he does not claim to understand arithmetic tensor
    geometry.
  - Bartosz Naskręcki (Adam Mickiewicz University) calls it "the deepest discovery in number theory in many years".

  No critical expert is quoted. Quanta's line count (~2.1M) differs from Sutherland's 2.94M for all six challenge
  closures. The figures likely measure different things, which Quanta doesn't specify.

## Open questions

- Expert review of the manuscripts, and an expert check that the Lean statements say what BSD and Sha finiteness mean.
- The higher symmetric power RH and the general Tate extension are unformalized.
- Does OpenAI claim the Millennium formulation (CONTENTS.md) or only the rank part (README)?
- Which model did the work and what humans did.

## Log

- 2026-12-20: daily scout (bench 2026-12-19). Found by claude (rank 2) and agy (rank 2). Read history.md, the BSD
  README, lean/docs/386.md, the commit and PR #10 metadata via the GitHub API, and Sutherland's check page (all 40
  checks pass), so `replicated`. No `builds_on` link: the sources tie family 386 only to sibling papers and to an
  October paper that is not in the ledger, not to the arithmetic tensor geometry families.
- 2026-12-20: daily scout (bench 2026-12-20), agy rank 1 again. Re-read Sutherland's page (22:42 UTC): six challenges
  including the elliptic-curve RH over ℚ, 48/48 checks pass. Swapped the Lean scope doc to the raw.githubusercontent
  copy (the github.com page returned 429 to the archiver). Significance unchanged at S9: the leading coefficient over
  ℚ is still not claimed.
- 2026-12-22: daily scout, claude rank 1 (already credited). Added Quanta (2026-12-21): manuscript length and the first
  named expert reactions (Dasgupta, Naskręcki), both positive but neither a review of the proof. Verification and
  significance unchanged.
- 2026-12-27: OpenAI's next batch, family 387 (the full BSD formula for abelian varieties over number fields), is
  logged as its own story, `2026-12-27-openai-full-bsd-abelian-varieties`, because it is a stronger claim. Its
  history.md "Fixes" entry and PR #11 add a one-sentence correction to Proposition 18.3 (p. 479) of this family's
  Sha-finiteness paper. They say the theorem statement is unchanged. Verification and significance are unchanged.
