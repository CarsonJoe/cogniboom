# OpenAI's arithmetic tensor curve: Bloch–Kato, GL_n Langlands and the grand Riemann hypothesis

## What happened

On 2026-12-31 OpenAI added family 389, "The arithmetic tensor curve", to its `openai/math` repository: 29 numbered papers
and 10 lettered companions, dated December 30. The changelog says the series proves, for GL_n over number fields:
- the grand Riemann hypothesis and the generalized Ramanujan conjecture for unitary cuspidal representations;
- a global Langlands group, with reciprocity and functoriality.

It lists as applications the strong Artin conjecture, Hasse–Weil for smooth proper varieties, Fontaine–Mazur in
Hodge–Tate weights zero and one, and "the Bloch–Kato conjecture on orders of vanishing".

## Why it matters

Bloch–Kato relates the order of vanishing of an L-function to the size of a Selmer group, for Galois representations in
general. The rank part of Birch and Swinnerton-Dyer is the best-known example. Most of the other results overlap with
the anonymous Lean library of 2026-12-29 (`2026-12-29-anonymous-lean-langlands-reciprocity-gln`). Two separate proofs of
them would make a shared error less likely, if they really are separate.

## Evidence

- **Changelog:** "Proofs of some of the results have also been established elsewhere. We make no priority claim for those
  results. This series develops a common geometric approach to them using the arithmetic tensor curve."
- **Lean scope note** (389.md): eleven Comparator statements.
  - The Bloch–Kato one covers geometric Galois representations of weight −1: the order of vanishing at zero equals the
    dimension of the Bloch–Kato Selmer group. It doesn't cover leading coefficients.
  - The Fontaine–Mazur one covers only representations unramified above p, which is narrower than Paper XVII's title.
  - The note names eleven papers, so most of the 39 are outside its scope.
- **Sutherland's page** (updated 2027-01-01 16:55 UTC): "all 88 checks passed, 8 for each challenge", at commit
  `a2bbc6fd79ca`, run on a separate isolated machine.
  - Of the 88, 11 are export steps; the rest are Comparator, `--compare` and kernel runs.
  - Only the three standard axioms are used, with no `sorry`.
  - Whether the statements say what the papers claim is "a separate question".
  - Its definitions differ from those in `constantterm/gln`, and "we have not compared the two."
- **David Loeffler** (number theorist), as reported by SteamDB news, finds most of it closely parallel to the anonymous
  library. For him the surprise is Bloch–Kato, which that library lacked. His forum post couldn't be opened, so this is
  second-hand.
- **`ai_role: autonomous`:** the repository README attributes its manuscripts to an unnamed internal OpenAI model and calls
  them "a form of raw research data, rather than polished academic papers."

## Links

None. The pages read name neither the anonymous library nor the BSD series as a basis. It isn't recorded as confirming the
anonymous library either: no source says so, and the two sets of definitions haven't been compared.

## Open questions

- Do the eleven Lean statements mean what their names say? No expert audit has been found.
- How independent is this from the anonymous library?
- Expert reading of the papers, above all the Bloch–Kato ones (XI–XIII).

## Log

- 2027-01-02: daily scout, found by agy (rank 3). S8 against agy's S10. The papers themselves were not read.
