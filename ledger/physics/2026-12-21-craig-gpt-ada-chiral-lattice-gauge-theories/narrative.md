# Nathaniel Craig and GPT-Ada propose a Hamiltonian lattice formulation of 3+1D chiral gauge theories

## What happened

On 2026-12-21 (v1 submitted 03:56 UTC) Nathaniel Craig posted "Hamiltonian Formulation of Chiral Lattice Gauge
Theories" to arXiv (2612.33953; hep-lat, cross-listed hep-ph and hep-th; 11 pages plus 213 pages of supplemental
material, 2 figures; sole author). According to the abstract:
- it presents a Hamiltonian lattice formulation, continuous in time and discrete in space, of 3+1-dimensional
  chiral gauge theories;
- the mirror fermions that a lattice discretization brings along are given an energy gap by a pairing field that
  preserves gauge symmetry;
- it gives two realizations of a gauge-invariant Hamiltonian that couples three generations of 10 ⊕ 5̄ fermions to
  dynamical SU(5) gauge fields, and the same matter interaction also admits the Standard Model gauge group;
- the first realization is described as a rigorous proof of principle, the second as having realistic prospects for
  simulation.

The same day OpenAI posted "GPT-Ada helps physicists make progress on decades-old problems". It says Craig "worked
with GPT-Ada to construct a way to simulate the full Standard Model over time", that "GPT-Ada produced a proof that
this could be done in principle" while keeping the unwanted partners out at low energies, and that "Craig then worked
with OpenAI models to put the method into practice". It links the preprint as a PDF on cdn.openai.com. It describes
an earlier (November) proposal by Craig and GPT-6 Astra for a lattice definition of the full Standard Model, which
Astra "could not simulate real-time physics" with.

## Why it matters

A lattice is how physicists compute non-perturbatively in quantum field theory, but the simplest lattice rules for a
left-handed fermion also produce an unwanted right-handed partner, and the weak force treats the two differently.
OpenAI's post says physicists have tried to put the full Standard Model on a lattice "for more than 50 years". Abelian
chiral gauge theories have had a lattice construction since Lüscher's work at the end of the 1990s, but non-abelian
chiral theories, including the Standard Model's electroweak sector, have not had an accepted one, and earlier attempts
to gap mirror fermions with interactions failed. A working Hamiltonian formulation would also matter for quantum
simulation, which needs real-time evolution.

## Evidence

- arXiv abstract page (read 2026-12-26): title, author, date, the claims above. The abstract page carries no AI
  acknowledgement; the PDF body was not read.
- OpenAI post (read 2026-12-26): the account of GPT-Ada's role quoted above. This is the only source for the AI
  contribution, and it comes from the model's developer.
- No independent expert reaction or check was found. The prior-work context (Lüscher, Eichten-Preskill) is standard
  background, not taken from these sources.

## Open questions

- Does the proof of principle hold up under expert scrutiny (would go to `reviewed` on publication)?
- Does the gapping interaction leave exactly the intended chiral spectrum at low energies, with no symmetry broken?
- Will the second realization actually be simulated, classically or on quantum hardware?
- What exactly did GPT-Ada contribute? The paper's own acknowledgements were not read.

## Log

- 2026-12-26: logged from the daily scout (codex rank 2). Read the arXiv abstract page and OpenAI's post. Scored S7
  (codex S6): the claim, if true, is a long-sought lattice formulation of non-abelian chiral gauge theories; kept
  below S8 because it is unchecked and Hamiltonian-only. Linked builds_on the GPT-Ada release, which OpenAI's post says
  the work used.
