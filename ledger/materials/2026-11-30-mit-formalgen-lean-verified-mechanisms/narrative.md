# MIT's FormalGen: agent-formalized, Lean-verified physical mechanisms for compositional design

## What happened

On 30 November 2026 Lee Marom and Markus J. Buehler (MIT Civil and Environmental Engineering, Mechanical
Engineering, CCSE and Schwarzman College of Computing) posted arXiv 2611.41809 (v1; cs.AI, cond-mat.mtrl-sci, cs.LO),
"FormalGen: Agentic formalization and verification of physical mechanisms for compositional design".

According to the paper, AI agents pick source papers from a corpus of 2,225 (1,362 bioinspired and 863
stimulus-responsive materials papers). They rebuild each paper's mechanism as a category-theoretic model, in which
physical laws are maps between typed interface objects. The agents then write and repair Lean 4 proofs of the
model's behavioral claims, mutate and compose mechanisms with genetic operators, and write and run finite-element
(CalculiX) scripts to test the resulting designs. The repo README says the paper's runs used Lean 4.12.0 with
mathlib, OpenAI's gpt-6-astra, CalculiX 2.23 and JAX.

Numbers stated in the paper:
- Benchmark: 32 formalized mechanisms spanning 295 objects.
- Scaling from 8 to 32 mechanisms: median individual law proofs go from 58 to 234 (about 4x), and certified
  two-mechanism chains from 175 to 4,766 (27x). The full registry also holds 14,872 three-mechanism and 40,015
  four-mechanism chains, 59,653 in total. Their domain-preservation proofs were assembled from existing proofs
  with no new proof search.
- Search: to recover 100 of 220 verified direct connections, ranking by the compositional graph needed rank 455 on
  average, against 15,166 for knowledge-graph connectivity alone (97% fewer candidates) and 3,148 for typed matching.
  1,013 of 33,631 directed object pairs passed the screen, and 220 of those had feasible states.
- Worked example: coupling sunflower phototropism with bamboo's graded-wall mechanics in a stem. The paper says a text
  search of the corpus found no prior report of this coupling. The composed model predicts flexural rigidity rising
  from 6,049 to 14,882 N m² (2.46x). FEM gives 6,090 N m² at 53° and 14,903 N m² at 0°, a ratio of 2.447. Over 24
  sampled designs, simulated rigidity stayed within 1.8% of the composed prediction (stiffness ratios 1.7 to 4.5).
- The first FEM test of the stem candidate missed the prediction by 53.8% and 12.3% at two design points. The agents
  traced the error to the wall law and replaced it, and the revised design passed on the fourth pass.

Buehler announced the work on X on 8 December 2026, extrapolating that formalizing the whole 2,225-paper corpus
would give over 100 million chains (an extrapolation, not a result). He posted a 14-minute video explainer on
15 December, which the owner sent.

## Why it matters

Bioinspired design normally combines mechanisms from different papers by hand, and the combinations go unchecked
until simulation or experiment. FormalGen makes each mechanism a typed, machine-checked object, so whether two
mechanisms fit together can be proved before anything is simulated. Certified compositions then grow much faster
than the number of mechanisms (27x more two-mechanism chains for 4x more mechanisms). If it holds up, it gives
agent-driven materials design a checkable layer between literature mining and simulation.

## Evidence

- **arXiv 2611.41809 (primary)**: the method, all numbers above, and the limits. The paper says "the computational
  stages can run autonomously once the objective and test protocol are specified". Agents choose sources, rebuild
  laws, compose diagrams, write and repair Lean proofs, run mutations, and write and run FEM scripts, and a
  supervisory agent restarts stopped runs. The Figure 3b design is described as "user-guided", and a researcher set
  aside one verified candidate that left the bamboo wall unchanged. Humans designed the framework and interpreted
  the results. Hence `ai_role: major`: agents did the formalization, proofs and simulations, inside a framework
  people built and steered.
- **lamm-mit/FormalGen (code)**: a public Apache-2.0 repo with the Python package, Lean code, benchmark scripts,
  corpus lists and paper data (mechanism graphs, benchmark results, worked-example simulations). The paper PDFs are
  not included. The README says the supervisory agent cannot change the verifier or a test result, and warns that the
  test stage runs scripts the model wrote. Hence `verification: documented`.
- **Buehler's X posts**: the authors' own summaries. They are not independent.
- No independent expert assessment, replication or peer review found as of 2026-12-15. Coverage found in search
  (news and blog write-ups) restates the preprint.

## Open questions

- Physical truth: Lean certifies mathematical consistency under the stated assumptions, not that the laws hold.
  The encoded laws are only as good as the source papers and the agents' extraction. The paper says the screen
  "can omit nonlinear conditions", and that 17 of 220 feasibility checks used interval arithmetic, not Lean.
- No physical prototype: a bonded-strip test reached 16–18° rather than the 0° target fiber state, and the matrix
  exceeded its strength limit. The authors say this motivates a fiber-releasing wall, which they have not tested.
- Peer review, independent reruns of the repo, or a fabricated design matching the prediction would raise
  verification to reviewed or replicated.

## Log

- 2026-12-15: logged from the owner's link (Buehler's X video post of 2026-12-15, quoting his 2026-12-08
  announcement). Read the arXiv abstract page, the HTML full text (the fetch truncated about halfway; every number
  above is from the verbatim part) and the GitHub repo. No ledger story covers it.
