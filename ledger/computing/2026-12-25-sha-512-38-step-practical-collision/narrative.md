# First practical collisions for 37- and 38-step SHA-512

## What happened

"New Collision Attacks on SHA-512" (ePrint 2026/3595) gives concrete colliding messages from the standard starting value
for 37 and 38 steps. The costs are about 2^52.39 compressions with 99.29 MiB of memory at 37 steps, and 2^53.58 with 7.06
GiB at 38. At 39 steps the attack stays theoretical at 2^93.01.

## Why it matters

SHA-512 is used in signatures and integrity checks. How many steps can be broken in practice is a standard measure of its
safety margin. Full SHA-512 has 80 steps.

## Evidence

- **Prior results, per the paper:** 35 steps, then 36 steps by two groups, were made practical in 2026. 37 and 38 steps
  stood at 2^75.2 and 2^99.0, and 39 at about 2^101.
- **AI use, per the paper:** "Substantial AI contribution. The main research ideas and methodology were proposed by the
  authors, while AI agents were mainly used for code implementation, detail refinements, and manuscript polishing". The
  ideas are credited to people, so `ai_role` is `tool`.
- **Dates:** the listing shows 2026-12-23. DEV says ePrint received it that day and approved it on 2026-12-25. That second
  date is used as first public appearance, and it rests on this secondary source.
- No independent check of the message pairs was found.

## Open questions

- An independent check of the collisions would make this `replicated`.

## Log

- 2027-01-01: daily scout, found by claude (rank 10).
