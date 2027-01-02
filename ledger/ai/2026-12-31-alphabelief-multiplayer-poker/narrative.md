# AlphaBelief plays multiplayer poker across stacks and rules

## What happened

Boning Li and Longbo Huang of Tsinghua University posted arXiv:2612.50198 on 2026-12-31. It describes AlphaBelief,
"the first artificial intelligence to beat top professionals at multiplayer poker with varying stacks and rules". Two
professionals, Renji Mao and Lei Yu, each played 2,000 hands in each of three rule variants, 12,000 in all. Stacks were
drawn from 5 to 200 big blinds.

## Why it matters

Real games change stack sizes and rules constantly. Handling them in one system brings hidden-information game AI closer
to real conditions than an agent built for a single table format.

## Evidence

- **Result:** the professionals lost an estimated 97 ± 38 mbb (thousandths of a big blind) per hand in total, after
  variance reduction with AIVAT; one-tailed z-test, P = 0.005.
- **Prior work, per the paper:** Pluribus was "built and evaluated for a single six-player cash table" at 100 big blinds.
  Libratus and DeepStack play two-player poker.
- **Limits:**
  - two professionals and three variants;
  - AlphaBelief had 30 seconds per decision and the professionals up to 10 minutes;
  - the paper says its resource comparison with Pluribus isn't like for like.
- **`ai_role: unknown`:** nothing read says whether AI helped with the research.

## Open questions

- Independent matches, more opponents, and peer review.

## Log

- 2027-01-02: daily scout, found by claude (rank 10). S4 kept.
