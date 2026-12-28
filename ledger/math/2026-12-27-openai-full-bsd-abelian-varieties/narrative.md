# OpenAI model claims Lean-formalized proofs of the full Birch and Swinnerton-Dyer conjecture for abelian varieties over number fields

## What happened

On 2026-12-27, OpenAI's `openai/math` repository merged PR #11, "Add December 25 mathematics manuscripts and Lean
formalizations". The PR was opened by `dr-openai`, approved by `balexeev-oai` and merged as commit `0364b3e`, all on
2026-12-27. `history.md` labels the batch "December 25, 2026", but the PR shows it went public on 2026-12-27. That is
the date used here, following the same UTC convention as family 386 and the Beal story.

`history.md` lists it as family 387, "The Birch and Swinnerton-Dyer conjecture for abelian varieties over number
fields". It contains eight manuscripts:

1. Artin holomorphy and positive interpolation
2. Synthetic arithmetic cohomology I. Construction and Riemann–Roch
3. Synthetic arithmetic cohomology II. Comparison to Galois cohomology
4. Synthetic arithmetic cohomology III. Periods, heights and regulators
5. The strong Birch and Swinnerton-Dyer conjecture for elliptic curves over ℚ
6. Synthetic arithmetic cohomology IV. L-functions of abelian varieties
7. The Birch and Swinnerton-Dyer conjecture for abelian varieties over number fields
8. Artin twists and the equivariant Birch and Swinnerton-Dyer conjecture

The PR description states the main theorem (Paper VII, Theorem 1.1) as the full BSD formula for an abelian variety
over a number field:
- the Hasse–Weil L-function's order of vanishing at s = 1 equals the Mordell–Weil rank;
- the leading Taylor coefficient is the predicted arithmetic value.

Paper V, Theorem 1.1 gives strong BSD for elliptic curves over ℚ.

`lean/docs/387.md` lists eleven Comparator challenges:
1. full BSD for abelian varieties over number fields (`NumberFieldBSD`);
2. nonvanishing of the L-function for Re(s) > 1;
3. strong BSD for E/ℚ for any global minimal Weierstrass equation;
4. strong BSD for E/ℚ in the Formal Conjectures formulation, which assumes finite generation of rational points;
5. the Riemann hypothesis for E/ℚ;
6. equal analytic ranks for Galois-conjugate weight-two eigenforms;
7. order of vanishing of Artin twists at s = 1;
8. Sato–Tate equidistribution for abelian varieties over number fields;
9. independence of ℓ for monodromy groups;
10. realization of prescribed p-primary Sha over ℚ;
11. a cyclotomic length formula (Kato).

The PR also makes a one-sentence correction to Proposition 18.3 of the December 19 finiteness paper (family 386). The
PR says the theorem statement there is unchanged.

## Why it matters

BSD is one of the seven Clay Millennium Prize problems. Family 386 (2026-12-20) claimed only the rank equality over ℚ.
Its README said that "leaves the leading coefficient undetermined in general". Family 387 claims the whole conjecture,
leading coefficient included, and for every abelian variety over every number field, not only elliptic curves over ℚ.
If correct, this resolves a Millennium Prize problem in full. It is the strongest claim yet in OpenAI's December run of
AI-generated proofs of famous conjectures.

## Evidence

- PR #11 (github.com, read 2026-12-27) gives the claims and the merge.
  - It links all eleven Comparator statements but does not say Comparator was run.
  - It gives two scope caveats. The Artin-twist challenge covers only the order at s = 1. Identifying the cyclotomic
    classes with Kato's original classes "uses comparison results outside Lean".
- `lean/docs/387.md` (raw.githubusercontent, read 2026-12-27) lists the eleven challenges and their scope.
  - It states no Lean version or module count.
  - The Kato formula is proved only for zeta classes characterized by their periods, at height-one primes not
    containing 2.
  - It lists no gap for the main `NumberFieldBSD` challenge.
- Andrew Sutherland's check page (math.mit.edu, last updated 2026-12-27 17:27 UTC) says "11 of 11 exports available;
  checks running: 70 of 88 passed so far".
  - Fully passed, 8/8: EllipticCurveRiemannHypothesis and MonodromyIndependence.
  - Partly passed, 6 of 8 each: the other nine, including NumberFieldBSD. Those six are the export, two `--compare`
    checks, and the nanoda, con-leche and con-ron kernels. Their Comparator and Lean paranoid checks are still running.
  - Versions: built with Lean/Mathlib v4.34.1. Comparator ran under v4.36.0. con-leche and con-ron used v4.37.0-rc2,
    because v4.36.0 declined the exports.
  - Size: 18,097 modules and 3,577,472 lines in all. NumberFieldBSD alone is 12,858 modules and 2,556,560 lines.
  - Axioms: propext, Classical.choice and Quot.sound only.
  - The page warns: "The statements checked are those of OpenAI's challenge files. Whether they say what the scope
    document and the papers claim is a separate question, which these checks do not answer."
- Authorship: neither PR #11, 387.md nor history.md says who or what wrote the manuscripts. `ai_role: autonomous`
  follows the repo README, which attributes its manuscripts to an unnamed internal OpenAI model (quoted in the Beal and
  Schanuel stories). The batch was committed from a branch named `codex/update-12-25`.
- No expert reaction or news coverage was found yet.

## Links

None. None of the pages read says that family 387 uses the family 386 results (`2026-12-20-openai-bsd-rank-conjecture-
sha-finiteness`) as its basis. The only tie the PR states is editorial: it corrects one 386 paper, and two earlier Lean
files now import shared definitions. A `builds_on` link needs a source that states the dependency.

## Open questions

- When Sutherland's Comparator and Lean paranoid checks finish on NumberFieldBSD and the other eight challenges, a full
  pass would make this `replicated`, as it did for family 386.
- An expert check that the `NumberFieldBSD` Lean statement says what the BSD conjecture means (periods, regulators,
  Tamagawa numbers, Sha), since kernels check only the challenge file.
- Expert review of the eight manuscripts, and the Clay Institute's own process.
- Which model did the work, and what humans did.

## Log

- 2026-12-27: daily scout (bench 2026-12-27). Found by agy (rank 1). Read PR #11, lean/docs/387.md, history.md and
  Sutherland's page (70/88 checks passed at 17:27 UTC). Logged as a new story rather than an update to family 386,
  because the full leading-coefficient formula over number fields is a different and stronger claim than the 386 rank
  equality, and 386 explicitly left it open. Set to S10 on the Millennium Prize anchor. Verification is `documented`
  until the independent checks complete.
