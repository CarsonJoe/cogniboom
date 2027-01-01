# OpenAI model claims to disprove Simon's conjecture on the N-body problem

## What happened

On 2026-12-31 OpenAI added family 391 to `openai/math`: five papers dated December 29. The first, "Sharp phase-volume
thresholds for Newtonian explosion and superhyperbolic escape", states (Theorem 1.1), for any positive masses in two or
three dimensions:
- with up to five bodies, almost every solution exists for all time;
- with six or more, a set of positive volume has its diameter go to infinity in finite time;
- with up to four, almost every solution has finite mean velocities at both ends, while from five on a set of positive
  volume escapes faster than linearly.

The mechanism is a tightening pair that shuttles between the other bodies, gaining speed at each encounter.

Other papers in the family, per the changelog, tie six-body survival probability to a halting probability and treat the
semiclassical limit.

## Why it matters

It answers how often Newton's equations themselves break down: never, in the measure sense, up to five bodies, and with
positive probability from six.

## Evidence

- **Paper** (pages 1–8 read): cites Simon's Problem 1A, that for fixed masses in three dimensions almost every initial
  condition gives a global motion. It says the positive-volume construction "relies on the four computer checks in Paper
  II", while the results for five or fewer bodies don't.
- It leaves open whether the exploding initial conditions contain an open set.
- **Lean scope note** (391.md): lists the matching statements, without axioms or outside check results.
- No reaction or independent check was found.
- **`ai_role: autonomous`:** the README attributes the repository's manuscripts to an unreleased internal OpenAI model. Its
  totals predate this batch.
- **Prior work, per the paper:** Xia built a five-body collision-free escape and Xue one with four bodies. Gerver, Huang
  and Xue's travelling binary "is central to our construction". Saari proved almost-everywhere global existence for four
  bodies. The five-body result in space "also appears in the preprint submitted by Tanaka", so that part isn't unique to
  OpenAI.

## Open questions

- An independent Lean check would make this `replicated`.
- Are the four computer checks reproducible by others?

## Log

- 2027-01-01: daily scout, found by claude (rank 7). S6 kept.
