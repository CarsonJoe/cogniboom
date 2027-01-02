# OpenAI model claims cosmic censorship fails in vacuum

## What happened

On 2026-12-31 OpenAI added family 390 to its `openai/math` repository: six papers, dated December 30. Paper I, "Failure
of weak and strong cosmic censorship in vacuum", states (Theorem A) that there is a nonempty open set of smooth vacuum
data on R³ for which:
- the black region is empty and there is no closed trapped surface;
- two geodesics reach a singular end where curvature takes arbitrarily large values, and light from them reaches every
  direction at infinity;
- future null infinity ends at a finite time in each direction;
- the spacetime continues smoothly past its Cauchy horizon, except possibly along one generator, in a continuum of
  different ways.

Theorem B says incoming gravitational waves can produce this from an exactly flat early past.

Per the changelog, Paper V separates stable attractors by their curvature growth, and Paper VI treats cases where a
black hole forms while light from arbitrarily large curvature still reaches the whole sky.

## Why it matters

Penrose's conjectures say that, generically, singularities stay hidden (weak) and general relativity stays predictive
(strong). An open set of counterexamples would mean the failure is not just fine-tuning.

## Evidence

- **Paper I** (pages 1–7 read). On prior work, it says Christodoulou built naked singularities with a scalar field and
  proved them unstable in a class allowing perturbations of bounded variation. Rodnianski and Shlapentokh-Rothman built
  vacuum examples with limited regularity. "Here the data are smooth and we allow general vacuum perturbations."
- **Limits the paper states:**
  - openness is in a finite-order weighted topology;
  - it "gives no conclusion about density in the full class" of one formulation (Shlapentokh-Rothman's Conjecture 5);
  - it "does not settle" Christodoulou's own criterion;
  - smoothness along one horizon generator "remains an open question".
  - It relies on companion Papers II–IV.
- **Lean scope note** (390.md): "Lean proves that weak and strong cosmic censorship fail on the same open set." It links
  the Comparator statements, but gives no axioms or outside check results.
- **Reaction:** OfficeChai quotes John Preskill on X: "I'm not completely sure, but (if correct)" the result "seems to
  settle in our favor" the 1997 bet with Hawking. It says no independent mathematician or physicist has verified it.
- **`ai_role: autonomous`:** the repository README attributes its manuscripts to an unreleased internal OpenAI model. The
  paper itself is signed only "OpenAI". The README's totals predate this batch.

## Links

None. No source read says this builds on a story in the ledger.

## Open questions

- An independent Lean check would make this `replicated`, as for OpenAI's earlier families.
- Do relativists accept that the statement refutes the conjectures as usually meant?

## Log

- 2027-01-01: daily scout, found by claude (rank 3). S8 kept.
- 2027-01-02: daily scout, found again by agy (rank 5). The Next Web (2027-01-01) "found no independent check", says OpenAI's
  list gives the review status as "unchecked", and notes experts must still decide whether the result meets the bet's
  exact terms. Nothing else new.
