# Anonymous 4.5-million-line Lean proof claims resolution of singularities in positive and mixed characteristic

## What happened

On 2026-12-06 Bhargav Bhatt (IAS) and János Kollár (Princeton) posted about 4.5 million lines of Lean 4 code, shipped as eight archives, sent to them by an author who asked to stay anonymous. The code claims resolution of singularities and semistable reduction in positive and mixed characteristic, with no dimension bound. Hironaka proved the characteristic-zero case in 1964; the general case has been open since. The code compiled on the hosts' machines (Quanta says two days; AI/TLDR says several). Three explanatory PDFs (overview, local uniformization, varieties) were written by an LLM that read the codebase. Peter Scholze announced it on the Lean Zulip the same day.

## Why it matters

If the Lean statements say what they appear to, a central problem of algebraic geometry is settled, and in machine-checked form. Max Lieblich (University of Washington) told Quanta it "was one of the biggest unsolved problems in algebraic geometry" and that it feels like "an alien oracle". A 4.5-million-line anonymous proof also points to machine-scale mathematics, but no source says AI produced it.

## Evidence

- CBirkbeck/resolutionOfSingularities on GitHub (opened 2026-12-11): a public mirror "for inspection and independent compilation", with checksums for the eight archives. `lake comparator` checks two targets: the Formal Conjectures statement `resolution_of_singularities` in positive characteristic (revision e1528c8) and an arithmetic analogue over Spec ℤ. The README says it does not claim the statements are verified; definitions, hypotheses and axiom use still need inspection.
- Quanta (2026-12-11, opened 2026-12-11): Bhatt and Kollár know who the author is; Kollár: "I do not understand why the anonymity, but I agreed to it." Quanta says only the explanatory papers are LLM-written and does not say who or what wrote the Lean code.
- Lean Weekly (2026-12-06, opened 2026-12-11): Scholze's Zulip announcement, with Kevin Buzzard pointing to a discussion thread.
- AI/TLDR (2026-12-06, opened 2026-12-11): status "compiles; statements and expositions not yet verified"; the hosts only briefly reviewed the PDFs; no AI model or lab is named.
- Bhatt's overview PDF loaded but its text could not be extracted here, so nothing above rests on it.

## Open questions

- Do algebraic geometers agree the top-level Lean statements match the classical theorem? That, plus independent compilation, would move verification to `replicated`.
- Who (or what) wrote the proof? If AI, `ai_role` goes to `major` or `autonomous`.
- Does the mixed-characteristic statement also have a vetted formal target?

## Log

- 2026-12-11: logged from the daily scout (claude, agy). Read Quanta, the GitHub mirror, Lean Weekly and AI/TLDR; the IAS overview PDF loaded but was unreadable. `ai_role: tool` because the only stated AI use is the LLM-written expositions.
