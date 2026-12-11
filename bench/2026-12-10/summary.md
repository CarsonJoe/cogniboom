# Scout benchmark, 2026-12-10 (window 2026-11-26 to 2026-12-10)

Same prompt (`bench.md`), run in parallel, each engine in an isolated copy with an empty ledger and no git history.
The first attempt was discarded: claude read the git history, so it saw what was already logged, and agy's shell was blocked.

| | claude | codex | agy |
|---|---|---|---|
| candidates | 8 | 7 | 10 |
| share of all 22 distinct finds | 36% | 32% | 45% |
| found only by this engine | 6 | 6 | 7 |
| domains covered | 7 | 5 | 9 |
| links that load | 13/15 (2× 403) | 7/9 (403, 203) | 21/22 (1× 429) |
| outside the date window | 0 | 2 (incl. its #1) | 0 |
| magnitude-4 finds (research 3) | 1 | 2 | 3 |
| time | 6.4 min | 3.4 min | 17.6 min |

Found by two engines; none was found by all three:
- smooth 4D Poincaré disproof (claude, agy)
- Roman first images (claude, agy)
- AI-found crypto weaknesses (agy, codex)

Notable finds only one engine made:
- agy: the invariant subspace problem settled by Claude, rarefaction shock waves, and blood-brain-barrier-crossing CAR T cells
- codex: AI-assisted construction of 4D Yang–Mills theory (dated 2026-11-10, outside the window), and abiotic
  phosphorylation in the Bennu samples
- claude: Quantinuum's fault-tolerant computation, and November 2026 as the first month above 2°C

Scoring disagreements on the same event:
- smooth 4D Poincaré: claude rated the evidence `data` (it found only OpenAI's side); agy rated it `verified` (both proofs plus MIT's checks)
- crypto weaknesses: research 1 from agy and codex; 3 in the ledger
- Yang–Mills is a Millennium problem, research 4 by the rubric; codex gave it 3, and `verified` while the
  proof is still "released for checking"

Takeaways:
1. Overlap is tiny. The space of candidates is large and each run only samples it: codex's two runs today shared one
   item. Rotating one engine a day misses most things. Running all three and merging finds about 2.5× what any one finds.
2. agy found the most, covered the most domains, and had the best links, but took the longest. codex was fastest
   but had the weakest grip on the date window and the rubric. claude sat between them.
3. Engines score the same event differently. Ratings need a reconciliation step: reference events, or a second scorer.
