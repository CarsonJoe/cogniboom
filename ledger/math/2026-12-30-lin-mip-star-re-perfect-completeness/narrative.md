# LIN-MIP* = RE with perfect completeness

## What happened

In a linear-system game, a verifier asks one player to solve a parity equation and another for the value of one of its
variables. Without entanglement, Gaussian elimination decides whether such a game can be won with certainty. Two
preprints posted on 2026-12-30 show that with entanglement the question is as hard as the halting problem, even when
the alternative is a winning probability below a fixed constant.

- **Fu, Yu, Zhang and Zhao** (arXiv:2612.47621): a polynomial-time reduction from halting to explicit systems with
  exactly three variables per equation. If the machine halts, a perfect finite-dimensional strategy exists; otherwise
  the value is at most 0.9135. Consequences include a proof of MIP* = RE without recursive compression and a finitely
  presented non-hyperlinear group. A second theorem bounds the quantum soundness of the line-versus-point test.
- **Haochen Xu** (arXiv:2612.47756): the same class equality with at most four variables per equation, verifier
  randomness and question length log n − log log n + O(1), matching lower bounds, and a perfect zero-knowledge version.

Xu reports learning of the other work on December 28 and that the groups agreed to coordinate the release of
three manuscripts, including joint work with Fu, Qin and Yao on which Xu's proof relies.

## Why it matters

For classical players, requiring perfect wins makes the problem easy. Entanglement removes that difference completely.
The result also ties undecidability to the structure of infinite groups.

## Evidence

- Prior work, per both papers: Ji et al. proved MIP* = RE. Taller and Vidick reached linear games with completeness
  1−ε, losing perfection to a noisy test. Whether completeness 1 was possible stayed open.
- The non-hyperlinear group is not the first. Xu says such groups "have since been shown to exist by Alekseev, Liu and
  Thom" (arXiv:2609.37761, v1 2026-09-29), and that the new result is not an independent proof because it uses one of
  theirs. Fu et al. also use that paper's internality theorem.
- **AI use (`major`).** Fu et al.: GPT-6.2 Astra "was used to develop the initial argument for the quantum soundness of
  the low-degree test", and GPT-6.3 Astra was used "in particular to obtain the final proof of LIN-MIP* = RE". Xu: an
  initial proof came "by GPT-6.2 on December 7, 2026"; GPT-6.3 and Claude Opus 5.6 "worked out nearly all of the proof
  details and developed the accompanying Lean formalization".
- **Lean.** Fu et al.'s README reports only the three standard axioms and no `sorry`. It adds that the match between the
  formal statements and the paper is documented, not machine-checked. Xu links a separate repository, not opened here.
- No independent check or expert reaction was found.

## Open questions

- An outside run of either Lean development, and a check of its statements, would raise the verification.
- How low can the soundness go with perfect completeness? Fu et al. leave this open.

## Log

- 2026-12-31: daily scout, found by claude (rank 4, S6). Read both introductions, both AI statements and one README.
  S5, because the first non-hyperlinear group and the near-perfect version came earlier.
