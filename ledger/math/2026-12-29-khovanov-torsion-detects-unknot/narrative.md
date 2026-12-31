# 2-torsion in Khovanov homology detects the unknot

## What happened

arXiv:2612.46750 (v1 2026-12-29), by Zhechi Cheng, proves Shumakovitch's conjecture: the integral Khovanov homology of
every nontrivial knot has a Z/2Z summand. It also shows that reduced Bar-Natan homology over F₂[h] has an F₂[h]/(h)
summand. As a consequence, a knot is the unknot if and only if its reduced Khovanov homology is supported in one quantum
grading modulo four.

## Why it matters

Khovanov homology is a central knot invariant, and its torsion has been observed in every nontrivial example without a
general explanation. The theorem supplies one and gives another way to detect the unknot.

## Evidence

- Prior cases, per the introduction: alternating knots (Shumakovitch), unknotting number one (Gujral and Wang) and
  semi-adequate knots (Cheng). Kronheimer and Mrowka proved unknot detection by reduced Khovanov homology.
- **AI use (`major`).** The acknowledgements say "ChatGPT proposed Proposition 2.3 and the argument used to prove it in
  Sections 3 and 4." The main theorems are derived from that proposition. The author checked the argument "line by line"
  and "substantially revised and expanded the exposition".
- Single-author and unreviewed. No formal check or outside reaction was found.

## Open questions

- Expert review or formalization, especially of Proposition 2.3, would raise the verification.

## Log

- 2026-12-31: daily scout, found by claude (rank 8, `ai_role` tool). Read the introduction and acknowledgements. Set to
  `major` because the AI supplied the central step.
