# OpenAI model constructs four-dimensional quantum Yang–Mills theory in Lean, without the mass gap

## What happened

- **2026-10-26.** OpenAI's post "Working with academic communities to build scientific understanding" announced three
  model-produced results. Two were mathematical (local smoothing/Kakeya, and a disproof of the Exponential Time
  Hypothesis). The third was in physics: "a mathematically rigorous existence proof of certain interacting quantum
  field theories containing gauge fields and fermions in four dimensions, including Quantum Chromodynamics (QCD) and
  a unified completion of the Standard Model", which "as a subproblem" includes the existence of pure Yang–Mills
  theory. The post gives this timeline: on 2026-09-09 "our models produced a natural language proof for Yang–Mills
  existence", a QCD proof followed on 2026-09-18, and the Lean formalization of Yang–Mills existence finished on
  2026-10-16. The post does not name the model or describe any human contribution. It says the work "builds on
  Balaban's approach". Unlike the two math results, the physics artifacts were not released. They went to a group
  that would "shepherd" the work: David Gross (chair), Michael Douglas, Arthur Jaffe, Igor Klebanov and Nikita
  Nekrasov.
- **2026-10-28.** OpenAI submitted the full Lean code to the committee. The committee's YM repository gives this
  submission as 27 October. Comparator passed for OpenAI's public target `YangMills.jointExistence` on 2026-10-30,
  and for the committee's own stronger target on 2026-11-03.
- **2026-11-09.** The committee's 3rd statement announced the next day's release.
- **2026-11-10.** The committee published the Lean code (yang-mills-group/OpenAI-YM-20261028) and its assessment,
  "Validation of the OpenAI Yang–Mills construction".
- **The assessment's verdict.** In the committee's judgment, the submission "proves that a relativistic quantum field
  theory satisfying the Wightman axioms can be constructed as a scaling limit of four-dimensional Wilson lattice
  gauge theory for any simple compact gauge group. It does not prove that the infinite-volume limit is unique or that
  there is a mass gap."
- **How the construction works.**
  - Correlation functions converge at fixed volume along a chosen sequence of lattice spacings, using an explicit
    Balaban-style RG map.
  - Infinite volume is reached only through subsequences, by compactness.
  - Any subsequential limit splits into pure phases, each satisfying the Osterwalder–Schrader axioms. OS
    reconstruction, also proved in the submission, then gives a Wightman QFT.
  - Evidence that the theory is Yang–Mills comes from four things: a local stress tensor obeying a Ward identity, a
    nonzero trace with a short-distance law, an operator product expansion with error bounds, and asymptotic-freedom
    scaling of β.
  - On the mass gap, "The construction provides no evidence for or against a mass gap in the theory."
- **Size and axioms.** The code has 9,477 Lean files and 250,319 project declarations, of which the 17 principal
  theorems depend on 100,168. The axioms are only propext, Classical.choice and Quot.sound, and there is no sorry in
  the solution. Armstrong's repo and Quanta both put it at about one million lines.
- **2026-11-25.** In its 4th statement, the committee responded to criticism of withholding by releasing "all the
  remaining OpenAI material in our possession", including the informal proofs, each item marked unassessed. Quanta
  calls this OpenAI's "slop proof". Woit reported it as a 1,147-page document.

## Why it matters

Clay's Yang–Mills problem (Jaffe–Witten) has two halves:
- construct quantum Yang–Mills on R⁴ satisfying the QFT axioms;
- prove it has a positive mass gap.

No interacting four-dimensional gauge theory had ever been rigorously constructed. Balaban's 1980s program stopped
short, and four-dimensional constructive QFT had been stalled since. If the committee's reading holds, the main
technical obstacle of the existence half has been cleared by an AI system. Antti Kupiainen (Helsinki), quoted by
Quanta: "most people believe [Yang–Mills] is something that will be done now."

This is not a solution of the Millennium problem.
- The mass gap is untouched.
- The infinite-volume limit is only subsequential and not proven unique.
- Convergence holds along one chosen spacing sequence, so there is no universality result.

Jaffe and Witten's statement excludes such weak existence, a point Woit presses. That is why this story is S4 and
not S5.

## Evidence

- **Formal check (committee assessment, Part II).**
  - A clean rebuild on Lean 4.32.0 with pinned Mathlib rebuilt 9,470 modules in about 184 minutes with zero errors.
  - An inventory of all declarations found no extra axioms, sorryAx or unsafe declarations.
  - Comparator passed on 30 Oct, 3 Nov and 5 Nov. The control runs rejected a changed statement, a forbidden axiom
    and a changed definition.
  - Caveats the assessment states itself: the macOS runs lacked process isolation, no external kernel was used, and
    the committee used OpenAI's Astra model to help digest the code and does "not claim to fully understand the
    proof yet".
  - The committee says its only connection to OpenAI is accepting submissions and using Astra. It has no connection to
    Clay.
- **The theorem matches Yang–Mills only after a fix.** OpenAI's own public target `YangMills.jointExistence` "omitted
  some of the connections to the lattice construction". The committee therefore wrote a stronger combined target,
  `YMReview.Acceptance.combined_acceptance`, which passed. The 4th statement says the offered theorem "was initially
  a bit too weak to establish that the theory constructed is Yang–Mills theory". It also says "the earlier work on
  which the construction rests is not properly credited".
- **Independent cross-checks.**
  - Adapters prove that the stress-trace Schwinger functions satisfy the OS axioms as formalized independently
    beforehand (xiyin137/OSreconstruction).
  - The Wilson law matches an independent lattice formalization (mrdouglasny/lgt).
  - The assessment also notes the code-quality concerns: odd names, and 150k unused declarations.
- **Experts quoted by Quanta.**
  - John Imbrie, who worked with Balaban, called the UV step a "huge accomplishment" but the infinite-volume step "a
    bit of a cop-out". Kupiainen called that step "soft".
  - Roland Bauerschmidt (Bonn): "These results are really only scratching the surface."
  - Kasia Rejzner (York) was positive.
- **Criticism of the process.** Scott Armstrong (NYU) said "They did not need shepherds" (Quanta) and that the review
  "can be done more efficiently and quickly in the open" (Scientific American). Peter Woit (Columbia) called the
  framing a "publicity stunt". He argues that the pure Yang–Mills existence claim is misleading against
  Jaffe–Witten's criteria, and that nothing has been released to back the QCD and Standard Model claims.
- **Human-readable versions (in progress).**
  - Armstrong produced an AI-written 287-page outline, which he says is to be "checked, corrected and rewritten by
    people".
  - Martin Hairer's humanise-yang-mills is a crowd-sourced monograph effort. It states that "a full build, axiom
    audit, and line-by-line mathematical audit are still outstanding" for its side of the work.
- **A follow-up preprint.** Alexander Ross Cohen's Zenodo preprint (2026-11-27) proves in Lean, against the
  submission, that one-phase status is equivalent to several clustering conditions. It does not settle whether the
  construction is a single phase. It was produced by Claude models and checked by AI models.
- **A competing construction.** Quanta reports that Ethan Sussman (Northwestern) and Levent Alpöge (Anthropic, using
  Claude) posted a Balaban-based construction of their own on Nov 9, with a Lean version on Nov 20. It runs to about
  1,400 pages and, like OpenAI's, covers short distances only. It is not yet logged: no primary source was opened for
  it.
- **Unread criticism.** A PhilArchive paper titled "The OpenAI Yang–Mills Formalization Does Not Establish
  Existence" (Jenny Lorraine) turned up in search but returned 403. It is not cited.

## Open questions

- Is the infinite-volume limit unique? Does a uniform mass gap hold? Those two would complete the Clay problem.
  - The committee lists the remaining open items as: convergence and uniqueness in infinite volume, a continuum
    probability measure, a uniform mass gap, and Wilson loops with an area law.
- The QCD and "unified completion of the Standard Model" claims have no assessed artifact yet. The committee's
  assessment of the Nov 25 material and OpenAI's later (4 Nov) submission will decide them.
- Attribution to prior work (Balaban and others) is promised in a later committee release.
- A peer-reviewed human account, from the Hairer and Armstrong projects or the committee, would allow `reviewed`.
- An independent verification beyond the OpenAI-appointed committee would strengthen the formal check. That could be
  an external kernel replay of the Lean code, such as Sutherland did for the Riemann and Poincaré proofs.
- Expert dispute of whether the Lean definitions faithfully encode Yang–Mills would move this to `disputed`.

## Log

- 2026-12-10: Logged from a scout-benchmark lead (codex, rejected by the merge for its date).
  - Read: the committee's 3rd and 4th statements, its assessment (pp. 1–6 and 13–18), the OpenAI post, the
    submission, YM, Hairer and Armstrong repos, Quanta, Scientific American, Woit, and Cohen's preprint.
  - Dated the story to OpenAI's 2026-10-26 announcement, not to the 2026-11-10 code release.
  - Set S4 rather than S5: it is the existence half only, weak in infinite volume, with no mass gap.
  - Set verification to `replicated` for the formal theorem, which was rebuilt and Comparator-checked by the
    committee against its own stronger target.
