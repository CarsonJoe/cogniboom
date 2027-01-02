# OpenAI model claims stable blowup for unforced Navier-Stokes

## What happened

On 2026-12-31 OpenAI added family 388, "Robust blowup in unforced 3D Navier–Stokes", to `openai/math`: five papers dated
December 28. Paper IV's Theorem 1.1 says that for every viscosity there is a smooth, compactly supported, divergence-free
initial velocity, and open balls around it in H³ and L^∞, for which every solution becomes singular in finite time at
exactly one point. A similar ball exists in L³. The time and place of the singularity vary continuously with the data.

Paper V, per the changelog, builds infinitely many stable profiles that repeat up to rotation in rescaled variables.

## Why it matters

Whether smooth 3D flows can break down is a Clay Millennium Prize problem. Stability adds that breakdown would occur for
a whole neighbourhood of starting conditions. The paper notes that Klainerman conjectured regularity outside a null set,
and that others supposed such singularities must be unstable.

## Evidence

- **Paper IV** (pages 1–5 read):
  - it "implies Statement (C) of Fefferman's whole-space problem with force zero, hence the negation of Statement (A)";
  - "We make no claims of priority, insofar as this notion is applicable";
  - it describes Alpöge and Buckmaster's route to unforced breakdown, which builds a profile "given a computational
    certificate" that the cited version announces separately, and says its own argument "is independent of that
    construction";
  - it uses results from companion Papers I–III.
- **Lean scope note** (388.md): lists statements for breakdown on R³ and the 3-torus with zero forcing, and for blowup on
  open balls in H³, L^∞ and L³. It gives no axioms or outside check results.
- **Context:** OfficeChai (2027-01-01) says none of the batch has been peer reviewed and quotes no mathematician on it.
  It recounts Buckmaster's September accusation that OpenAI took credit for work he and Alpöge had been doing, and their
  November unforced claim. Neither earlier result is in the ledger, which began in December.
- **Millillion's report** (GitHub, "Written by an AI, Claude Opus 5.6, on 31 December 2026"): six checkers accepted the two
  Lean theorems that negate Clay statements (A) and (B) without forcing, at commit `a2bbc6f`. It doesn't cover the
  open-ball (stability) statements, and the papers weren't checked. Its verdict is "clear and convincing evidence, but
  ... not yet proven beyond a reasonable doubt", because no named outside person has run several checkers.
- **SteamDB news** (2027-01-01): Andrew Sutherland's page on the December 31 batch "does not cover Navier-Stokes."
- **`ai_role: autonomous`:** the README attributes the repository's manuscripts to an unreleased internal OpenAI model. Its
  totals predate this batch.

## Links

None: the earlier results the paper cites have no ledger story.

## Open questions

- A check of the stability statements by a named outsider would make this `replicated`.
- Expert review, and how the Clay Institute treats the competing claims.

## Log

- 2027-01-01: daily scout, found by claude (rank 4). S8 kept.
- 2027-01-02: daily scout, found again by agy (rank 1, S10). Added Millillion's report. S8 and `documented` kept.
