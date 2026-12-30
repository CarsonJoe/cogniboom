# GPT-6.3 Astra proof extends the strong Littlewood conjecture to every N

## What happened

Abdulaziz E. Alsalem (University of Warwick) posted "The Strong Littlewood Conjecture for Every N and a Simpler Inverse
Theorem" (arXiv:2612.39753, v1 2026-12-23 18:57 UTC, 8 pages). Theorem 3.1 says that if A is a set of N integers that
isn't an arithmetic progression, the L¹ norm of its exponential sum is at least the norm for {1, …, N} plus 1/32000.
Progressions are therefore the exact minimizers for every N. The paper also gives a much shorter proof of a stronger
form of the inverse Littlewood theorem, extended to integer-valued functions with finite support.

## Why it matters

Littlewood's original conjecture, a lower bound of order log N, was proved in the 1980s. The strong version, as stated by
Green, asks for the sharp value. Alsalem's earlier paper (arXiv:2612.03970, 2026-12-02) proved it for large N, with the
constant 4/π². The new paper covers every N "with a brief computer-assisted proof".

## Evidence

- Both arXiv records and the text of the new paper were read on 2026-12-29.
- AI disclosure: "The proofs are due to GPT 6.3 Astra. The author used Claude Opus 5.6 for assistance with writing and
  simplifying Astra's output." The author takes responsibility for errors. Recorded as `major`, not `autonomous`, because
  nothing read describes how the model was directed.
- "The paper is fully formalised in Lean", with code on Zenodo (doi:10.5281/zenodo.25565337). The finite cases are
  checked in that code. It was not opened in this pass, and no independent check was found.
- The earlier paper isn't a ledger story. It predates this scout's window, so it is cited here as prior work and no link
  is made.

## Open questions

- An independent run of the Lean code and a check of its statements would raise the verification.

## Log

- 2026-12-29: daily scout (bench 2026-12-29), found by codex (rank 3). S4.
