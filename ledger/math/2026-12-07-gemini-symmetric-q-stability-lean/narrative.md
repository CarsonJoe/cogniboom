# Google researchers prove Yu's symmetric q-stability conjecture on [1/2, 9] with Gemini, in Lean

## What happened

On 2026-12-07 Adel Javanmard (USC and Google), Vahab Mirrokni (Google) and David P. Woodruff (Google and CMU) posted
arXiv:2612.11578, "A Proof of the Symmetric q-Stability Conjecture for Boolean Functions on [1/2,9]" (cs.IT, v1).
Google Research announced it on X on 2026-12-11 as "a complete, formally verified resolution" of the conjecture.

The question: for a balanced Boolean function g on the hypercube and the noise operator T_ρ, which g minimizes
E[(T_ρ g)^q + (1 − T_ρ g)^q] (for q < 1) or maximizes it (for q > 1)? Lei Yu conjectured that dictators and anti-dictators
are extremal for all q in [1/2, 9] (Conjecture 5.16 at q = 1/2 and Conjecture 1.4 on [1, 9] of Yu, Ann. Appl. Probab.
36 (2026), arXiv:2410.10147). The bounds are sharp: odd majority beats dictators for every q < 1/2, and three-bit
majority beats them at q = 10 (Mossel–O'Donnell 2005). Per the paper's Figure 1, before this work the middle was
settled (Yu: order 7/8 to 1, arXiv:2611.00868; Li–Médard on (1, 2); Yu 2023 up to q = 5), leaving [1/2, 7/8) and (5, 9] open.

The paper proves:
- Theorems 1.1–1.2: the q = 1/2 inequality for every ρ in [−1, 1], with equality for 0 < |ρ| < 1 only at dictators and anti-dictators.
- Theorem 1.3: the q = 9 inequality, same extremizers.
- Both extend to balanced [0, 1]-valued functions; interval interpolation then gives the conjecture on [1/2, 1) ∪ (1, 9]
  (Corollary 3.6) and recovers balanced Courtade–Kumar as q → 1.
- An order-1/2 Tsallis mutual-information inequality for |ρ| in [9/10, 1].

Formal verification (paper abstract and Appendix L; GitHub README): Theorems 1.1–1.3 and Corollary 3.6, including all
numerical certificates, are proved in Lean 4 (v4.33.1) with no `sorry`, no `native_decide` and only Lean's three
standard axioms. The q = 9 certificates were also cross-checked in exact rational arithmetic and `flint.arb`. Per the
README the full release is 656,221 .lean files, 169.7 GiB, about 1.78 billion lines, nearly all machine-generated
certificates in the YuQ9 library (the readable q = 9 proof code is 138,380 lines in 142 modules). It was checked in 30
clean-rebuild runs (20.6 h total, peak 103 GiB RAM); assembling it as a single term would need over 220 GiB, so that
was not done.

AI use (paper, "Statement on AI Use"): the results were "obtained through extensive use of Google Gemini-4 models and
/teamwork, a multi-agent orchestration framework in Google Antigravity" in four stages: proof discovery and
formulation (strategies, auxiliary kernels, reductions, stress-testing against counterexamples), numerical
certification code and adversarial audits, the Lean formalization, and manuscript preparation. The authors say they
directed the research program and proof architecture, inspected the formal specifications by hand, and take
responsibility for the paper. The X post also names "Stellar Colosseum", not mentioned in the paper.

## Why it matters

It closes a named conjecture in the analysis of Boolean functions up to its sharp limits at both ends, including the
upper range left open since Mossel and O'Donnell's 2005 correlation-distillation question. It is another case of an
AI lab's models doing much of the work on an open math problem, with the result delivered as a machine-checked proof.
The closely related Courtade–Kumar conjecture was already resolved in Sept 2026 by several groups (the paper cites
arXiv:2609.24931 by Chen, Gohari, Javanmard, Lin, Mirrokni, Nair and Woodruff, plus Ky–Tran and Mahdavifar–Beirami), so this is
an extension of that line of work, not its headline result.

## Evidence

- arXiv:2612.11578: the full paper (about 90 pages), theorems, AI statement and Lean appendix.
- GitHub repo google-research/symmetric-q-stability-lean (Apache-2.0, release v1.0.0): Lean sources, checksums and
  `HOW_TO_VERIFY.md` with the build and checking commands.
- Google Research X post (2026-12-11): the announcement, crediting Gemini 4 models, Stellar Colosseum and Antigravity /teamwork.
- Interesting Engineering (2026-12-11): says Lei Yu (Nankai), who posed the conjecture, called it "a major advance" giving
  "an almost complete picture", and that Yu's group established the q = 1/2 case independently in concurrent work.
  Neither claim is sourced there; no criticism was found.

## Open questions

- No independent re-check of the Lean development found yet. Its size (170 GiB) makes rechecking expensive. An outside
  build, or a check by Lean FRO or Mathlib people, would make this `replicated`.
- Yu's concurrent q = 1/2 proof: not located. If public, it would corroborate that half.
- Peer review: v1 preprint only.

## Log

- 2026-12-11: logged from the owner's link (Google Research X post). Read the arXiv paper (abstract, intro, Figure 1,
  AI statement, references), the repo README and Interesting Engineering. Verification `documented` (paper and Lean
  code public, checked only by the authors so far). S2. AI role `major`: the paper credits the models across discovery
  and formalization, with humans directing.
