# Anonymous Lean library claims Langlands reciprocity for GL_n and the grand Riemann hypothesis

## What happened

On 2026-12-29 the GitHub account `constantterm` published the repository `gln` (created 06:10 UTC, pushed 06:49 UTC,
Apache-2.0, two commits). The whole README is 389 characters. It is dated "12/25/66–12/25/26", signed "anonymous", and
says these "may be found in Challenge.lean":
- Langlands reciprocity, Ramanujan, Selberg, etc. for GL_n over number fields;
- algebraicity of λ = 1/4 Maass forms;
- grand Riemann;
- Riemann and automorphy for motives;
- Fontaine–Mazur for abelian varieties.

Andrew Sutherland (MIT) counts 129,496 Lean files and 18,164,373 lines at commit `2e2c0bfdd88e`. The challenge file has
29 named theorems in the namespace `Results`, five of which are named like definitions, and 3,858 theorems in all with
the auxiliary ones. The names include `galois_to_automorphic`, `automorphic_to_galois`, `ramanujan_selberg`,
`grandRiemann`, `functoriality_all_representations`, `section_conjecture_theorem` and `p_curvature_theorem`.

## Why it matters

Reciprocity between Galois representations and automorphic forms is the core of the Langlands program, which dates from
1966–67. It was known for GL_n only in special cases. A proof for all GL_n over number fields, with the grand Riemann
hypothesis and Ramanujan–Selberg, would go well beyond the GRH for Dirichlet L-functions logged on 2026-11-20. It would
still cover only general linear groups, not the whole program.

## Evidence

- **Sutherland's page** (math.mit.edu/~drew/gln, last updated 2026-12-29 15:31 UTC): "5 of 8 checks passed; 1 still
  running (comparator); 2 gave no verdict (the export is too large for con-ron). Nothing has been rejected."
  - Passed: challenge export, con-leche, con-leche --compare, nanoda, Lean paranoid.
  - con-ron stopped at its own size limit after accepting the first 69% of the declarations. The page calls this "a size
    limit of the checker and not a verdict on the proofs."
  - Lean and Mathlib v4.34.1. Permitted axioms: propext, Classical.choice, Quot.sound.
  - The challenge defines its own terms on top of Mathlib "in 37,779 lines". Whether the statements "say what their names
    suggest is a separate question, which these checks do not answer."
  - The checks were run with Claude Code. They began on 2026-12-28, before the repository was public. Startup Fortune
    notes that the page doesn't say how he received the files.
- **Sutherland's page, re-read 2026-12-31** (last updated 2026-12-30 15:40 UTC): "6 of 8 checks passed ... 2 gave no
  verdict (the export is too large for con-ron). Nothing was rejected." Comparator passed on 2026-12-30 at 13:01 UTC, on a
  rerun with a changed memory-allocator setting; an earlier run had given no verdict. The caveat about what the
  statements mean is unchanged.
- **The Next Web** (2026-12-30): "nobody has put a name to it", and nobody has said which AI model was involved. Its count
  of five passed checks predates the comparator result.
- **Scientific American** (Joseph Howlett, 2026-12-29, marked breaking news): Sutherland's audit "had found no errors in
  the proof, but that assessment is ongoing." Héctor Pastén (PUC Chile): "This is something that people saw as being
  really far in the future." No expert is quoted as having checked the statements.
- **Authorship** is unconfirmed. Scientific American says the poster used AI and likely has access to an internal
  OpenAI or Anthropic model, because every proof of this scale has come from one. It reports social-media speculation
  about Levent Alpöge (Anthropic), based on the README's style. Let's Data Science says he hasn't claimed the work. It
  relays reports of a code comment naming Alpöge and Claude, and an analysis finding that about 4% of the files match an
  earlier public release. That code was already public, so the overlap doesn't identify the poster.
- **`ai_role: unknown`.** The repository says nothing about AI, and the press statements are inference from scale.
- **Statement review so far** (GitHub issues opened 2026-12-30, both prepared with AI help, no replies seen):
  - #137 says `toGL` can silently replace a singular matrix with an unrelated invertible one, which feeds into `PsiJ`.
  - #155 says this doesn't bite in the range where `PsiJ` is used. It alleges no error, but notes that the file never
    connects its two local-correspondence notions, or its zeta function to Mathlib's `riemannZeta`.

- **OpenAI's overlapping claim** (2026-12-31): family 389, "The arithmetic tensor curve", says it "proves the Grand
  Riemann Hypothesis and the Generalized Ramanujan Conjecture" for unitary cuspidal GL_n representations over number
  fields. It adds a global Langlands group and parts of Fontaine–Mazur and Bloch–Kato. The changelog says: "Proofs of some
  of the results have also been established elsewhere. We make no priority claim for those results." Its Lean scope note
  (389.md) doesn't mention `constantterm/gln`. By 2027-01-01 Sutherland's checks of its eleven statements had all passed.
  He says its definitions differ from gln's and "we have not compared the two", so it isn't counted as a replication.
  It has its own story: `2026-12-31-openai-arithmetic-tensor-curve-bloch-kato`.
- **Derived statements** (Sutherland, page updated 2027-01-01 16:24 UTC): his team wrote 52 further statements that follow
  from gln's theorems, including Ramanujan–Petersson, strong Artin for even 2-dimensional representations, Hasse–Weil for
  smooth projective varieties and Faltings' theorems. The three sets passed 8/8, 6/8 and 6/8 checks, with no verdict on
  the rest and nothing rejected. The page warns that a pass "does not mean that the statement file says what its
  description here says."
- **Michael Rubinstein (Waterloo)** hosts an overview and a 279-page account of the proofs, both dated 2026-12-31 and
  written by AI models at his request. He ran no checks. His page repeats that checks "confirm that the proofs are valid,
  not that the statements mean what their names suggest."

## Links

None. No source read says which earlier result this builds on. The code overlap is reported second-hand, without a
clear statement of dependence.

## Open questions

- Comparator finished cleanly on 2026-12-30, which made this `replicated`. That rests on one person's checks; a second
  independent run would strengthen it. A material error in the definitions would move it to `disputed`.
- Do the definitions of automorphic representation, L-function and the reciprocity bijection match the literature?
  This is the main risk.
- Who made it, and how?

## Log

- 2026-12-29: daily scout (bench 2026-12-29), found by agy (rank 1). Read the repository page, README, API record,
  Sutherland's page, Scientific American, news coverage and two issues. Challenge.lean itself was not read. S10 for the
  claim as stated; `documented` until the checks finish.
- 2026-12-31: daily scout, found by claude and agy (both rank 1). Re-read Sutherland's page and the repository page (241
  open issues, not reviewed), and read The Next Web. documented → replicated. No expert audit of the statements found.
- 2027-01-01: daily scout, found again by claude and agy (both rank 1). Added OpenAI's family 389 and Rubinstein's
  overview. Sutherland's page (updated 2026-12-31 23:42 UTC) has the same result, 6 of 8 passed.
- 2027-01-02: daily scout, found again by agy (rank 4). Added the 52 derived statements and the checks of family 389, which
  now has its own story. Sutherland's main page (updated 2027-01-01 16:41 UTC) still shows 6 of 8.
