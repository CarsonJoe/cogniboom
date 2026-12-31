# J-PARC E42 reports a narrow ΛΛ structure it interprets as the H-dibaryon

## What happened

On 2026-12-24 (v1 submitted 05:42 UTC) the J-PARC E42 collaboration, Woo Seung Jung and 33 co-authors, posted
arXiv:2612.40369, "First observation of an H-dibaryon state between the ΛΛ and Ξ⁻p thresholds". The abstract reports:

- kaon-induced reactions on a carbon target at 1.8 GeV/c beam momentum at J-PARC;
- a narrow resonance-like structure in the ΛΛ invariant-mass spectrum, lying between the ΛΛ and ΞN thresholds;
- Breit-Wigner mass 2250.6 ± 1.5 (stat.) MeV/c² and width 9.4 ± 4.3 (stat.) MeV;
- significance 6.1σ local, 5.6σ global.

The collaboration interprets the structure as the H-dibaryon (uuddss), the six-quark state proposed by R. Jaffe in
1977.

## Why it matters

The H-dibaryon is one of the longest-standing predictions in hadron physics; decades of searches produced limits but
no confirmed state. A genuine six-quark state would be a new kind of hadron and would constrain the strong
interaction between hyperons, which matters for models of dense matter in neutron stars.

## Evidence

- arXiv abstract (opened 2026-12-24): the figures above. It is a fresh preprint, not peer-reviewed, from a single
  experiment. The abstract does not mention AI.
- Full text (arXiv HTML, read 2026-12-31):
  - Systematic errors are small next to the statistical ones: +0.2/−0.3 MeV/c² on the mass and +1.6/−1.0 MeV on the width.
  - The signal is 103 ± 20 (stat.) events among 1,088 candidates in the fit region.
  - The global significance comes from a million simulated background-only experiments, with an exponential fitted to the
    tail and extrapolated to p = 9.6 × 10⁻⁹. It therefore depends on that tail shape and the background model.
  - A Flatté fit, which allows for the nearby threshold, gives a different mass parameter (2237.9 MeV/c²) but peaks at
    almost the same place (2251.2 MeV/c²).
  - Earlier searches at Belle, ALICE and BESIII found no convincing evidence. KEK experiments saw an enhancement near the
    ΛΛ threshold without establishing a resonance.
  - `ai_role: tool`: "the authors used OpenAI Codex to assist with manuscript preparation and code development."
- No independent reaction, confirmation or criticism was found on the logging date.

## Open questions

- Whether the structure is a true resonance or a threshold cusp: it sits between the ΛΛ and Ξ⁻p thresholds, where
  coupled-channel effects can mimic a peak.
- Confirmation by another experiment or another reaction channel, and peer review, would raise verification.

## Log

- 2026-12-24: logged from the daily scout (claude). Read the arXiv abstract. Scored S6 (claude also S6): if true it
  is a first observation of a long-predicted exotic hadron, comparable to the LHCb pentaquark; not S8 while the
  interpretation rests on one near-threshold structure.
- 2026-12-31: daily scout, found again by claude (rank 3, S7). Read the full text. S6 kept, for the same reason.
