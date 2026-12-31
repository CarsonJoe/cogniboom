# Russian and Brazilian draughts are solved

## What happened

Victor and Vasily Naumik posted arXiv:2612.47009 on 2026-12-29. It shows that neither side can force a win from the
starting position in Russian or Brazilian draughts. Both games are weakly solved: the result and a safe strategy from
the start are known, not the value of every position.

| | Russian | Brazilian |
|---|---|---|
| Endgame-table positions | 613 billion | 638 billion |
| Positions searched | 164 billion | 213 billion |
| Claims in the certificates | 1.35 billion | 1.14 billion |
| Lean verification run | 18 hours | 25 hours |

The Russian search took 14.3 hours on one laptop. Each game has about 5 × 10²⁰ possible positions.

## Why it matters

The 2007 checkers proof was hard to audit because most of it was not kept. Here every step is a small claim that anyone
can check without repeating the search. It also shows independent researchers using AI-written code for a result of this
kind.

## Evidence

- The paper reports no failures from three verifying programs for Russian draughts. The Lean verifier comes with a
  proof that it accepts only if the game is a draw under the formal rules.
- Endgame tables agree with two outside programs, Aurora and Taiga, wherever they could be compared.
- The two non-Lean verifiers for the Brazilian game share code, so the authors call those checks less independent.
- Stated limits: "No person has yet read these programs line by line" and "Nobody outside it has yet repeated the check."
- The authors found no earlier proof for either game. They note Italian draughts was announced as solved shortly before.
- **AI use (`major`).** "All programs were written by AI systems under the direction of Victor N.", mainly Claude Opus
  5.5 and 5.6 and OpenAI models. Claude Opus 5.6 drafted the manuscript. A small neural network also guided the search.
- Competing interest: Vasily Naumik is the author of the draughts program Edeon.
- Zenodo (2026-12-29): 17.8 GB of certificates, tables and verifiers for the Russian game. The search programs will be
  released only on journal publication.

## Open questions

- An outside run of the verifiers would move this to `replicated`.
- Can the method reach international draughts on 100 squares? The authors intend to try.

## Log

- 2026-12-31: daily scout, found by claude (rank 6). Read the paper's main text and the Zenodo record.
