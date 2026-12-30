# Preprint claims a proof of Bouchet's 6-flow conjecture

## What happened

Miaomiao Han, Jiaao Li, You Lu and Rong Luo posted "A proof of Bouchet's 6-flow conjecture" (arXiv:2612.40142, v1
2026-12-24 01:13 UTC, 212 pages). Theorem 1.1: "Every flow-admissible signed graph admits a nowhere-zero 6-flow." In a
signed graph each edge carries a plus or minus sign. A 6-flow assigns each edge an integer of size 1 to 5 so that the
contributions at every vertex sum to zero.

The paper reduces the problem to cubic graphs, removes the bridges, and proves a stronger statement for bridgeless cubic
graphs with loose edge ends ("ports"), followed by a long case analysis of small cuts.

## Why it matters

Seymour proved the 6-flow theorem for ordinary bridgeless graphs (published 1981). Bouchet extended flows to signed
graphs in 1983 and conjectured the same bound. The paper's introduction gives the progress since then:
- 11-flow for all flow-admissible signed graphs (DeVos, Li, Lu, Luo, Zhang and Zhang, 2021);
- 8-flow in the 3-edge-connected case (DeVos, Nurse and Šámal, 2025);
- 6-flow for cyclically 5-edge-connected cubic signed graphs (Nurse, 2026);
- 9-flow in general (Han, Li, Luo and Zhou, arXiv:2611.27023);
- 8-flow in general (Echeverría and Henderschedt, arXiv:2612.06685).

## Evidence

- The arXiv page and PDF (read 2026-12-29: introduction, last proof page, AI declaration and references). The body of
  the proof was not checked.
- Page 212, "Declaration of AI use": "AI tools (OpenAI's ChatGPT and Codex) were used to explore proof strategies,
  develop and check parts of the mathematical arguments, and assist in drafting and revising the manuscript." This is
  recorded as `tool`, since the authors don't say AI found the proof.
- MathWorld says Han et al. "reported a proof" and repeats the AI disclosure.
- No peer review, formalization or independent expert reaction was found.

## Open questions

- Does the 212-page case analysis hold up? A Lean formalization or journal review would raise the verification.

## Log

- 2026-12-29: daily scout (bench 2026-12-29), found by codex (rank 1). Set to S5, not S6: a named central conjecture,
  but within one area, closing the gap from 8 to 6.
