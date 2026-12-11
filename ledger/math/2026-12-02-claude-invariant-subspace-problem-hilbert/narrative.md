# Claude constructs a counterexample to the invariant subspace problem on Hilbert space, with a Lean proof

## What happened

The anthropics/formal-math repository gained the folder `isp-hilbert-spaces` in a single commit dated 2026-12-02, authored as Claude. The README, "A bounded operator on ℓ² with no non-trivial closed invariant subspace", says the result "was discovered by an internal Claude research model". It says the same model also wrote the paper ("A counterexample to the invariant subspace problem on ℓ²", by Claude) and the Lean formalization. The operator T is a contraction, built as a norm limit of operators based on nilpotents. The Lean proof uses only the axioms propext, Classical.choice and Quot.sound, and a Comparator plus nanoda-kernel script checks it. "Anthropic researchers read and confirmed the paper's argument and worked with Claude to improve the presentation."

On 2026-12-05 Lua Viana Reis registered Palomar entry PALOMAR-2026-12-05-000022, "A bounded operator on ℓ² with no non-trivial closed invariant subset". It ports the Anthropic formalization (its `Minimal/` folder is copied, modified only for a newer Lean and Mathlib). Building on it and on Grivaux–Roginskaya, it gives an operator whose only closed T-invariant sets are ∅, {0} and ℓ², a strictly stronger result. It was checked with the nanoda and con-ron kernels, and the registry's trust level is "high".

## Why it matters

Enflo and Read found operators without invariant subspaces on certain Banach spaces in the 1970s–80s. The Hilbert-space case, the one most of analysis and quantum mechanics uses, stayed open. A counterexample settles it, and the stronger invariant-subset result followed within three days. It is another frontier problem settled mostly by an AI system in the same fortnight as the smooth 4D Poincaré disproof.

## Evidence

- Anthropic repo README (opened 2026-12-10) and commit history (GitHub API: one commit, 2026-12-02T17:38Z).
- Palomar entry (opened 2026-12-10): an independent party re-checked the ported formalization on two other kernels. That is the basis for `replicated` (formally machine-checked by others).
- Caveat in the README: "no machine checks that Statement.lean says what the paper says". DEVIATIONS.md lists where the Lean route differs from the paper. There has been no human peer review.
- No reactions from operator theorists found yet.

## Open questions

- Do operator theorists accept the paper's construction?
- An independent human check that Statement.lean is the standard ISP statement.

## Log

- 2026-12-10: logged from the daily scout (agy). Repo README, commit date and Palomar entry checked.
