# FDA approves GRAIL's Galleri, the first multi-cancer detection blood test, for adults 50 and older

## What happened

On 2026-12-15 the FDA approved GRAIL Inc.'s Galleri through premarket approval (PMA P260005), after Breakthrough
Device designation. According to the FDA press release and device page:
- **Test:** a blood draw (two tubes, no fasting). Next-generation sequencing reads cell-free DNA methylation patterns.
  A "Cancer Signal Detected" result comes with a predicted Cancer Signal Origin (organ or tissue) to guide follow-up.
- **Indication:** adults 50 and older who are not already being evaluated for suspected cancer or referred for that
  evaluation.
- **Not for:** people 21 or younger, people who are or may be pregnant, people with symptoms or pending workups,
  recent cancer treatment, certain methylation-affecting drugs, or a recent transfusion or serious illness.

Evidence the FDA cites:
- **PATHFINDER 2** (about 35,000 adults, US and Canada): 35% of cancers diagnosed within 12 months were detected.
  Specificity was 99.85% (0.15% false positives), and about 77% of positive results were confirmed as cancer.
- **NHS-Galleri** (more than 140,000 adults, UK): sensitivity 31.6%, specificity 99.74%.
- **Per 1,000 people tested** (device page): about 7 test positive, of whom about 5 are diagnosed with cancer. Of the
  about 993 who test negative, about 9 are diagnosed with cancer within a year.
- Sensitivity was higher for cancers that have no guideline screening than for those that do, and it rose with stage.

## Why it matters

Until now the only approved cancer screening tests targeted one cancer at a time (mammography, colonoscopy and
stool tests, cervical tests, lung CT). Most cancer deaths come from cancers with no screening at all. Galleri had been
sold since 2021 as an unapproved laboratory-developed test. The FDA says this is "the first multi-cancer detection
test to receive FDA approval", which opens a regulated category of population blood screening.

## Evidence

- FDA press release and device page (both opened 2026-12-15): approval date, indication, the trial figures above, and
  the warnings: a negative result "does not rule out the presence of cancer", and the test "is not a replacement for
  recommended cancer screening tests". Neither page reports how accurate the cancer signal origin prediction is.
- PATHFINDER 2 and NHS-Galleri are prospective trials. Verification is `reviewed` because a regulator reviewed the
  trial data. Neither page reports a mortality outcome.
- AI: neither FDA page describes machine learning in the classifier, so `ai_role` is `unknown`.

## Open questions

- Does screening with Galleri reduce cancer deaths? Neither page reports a mortality outcome.
- How often is the predicted cancer origin correct, and what harm do false positives and follow-up workups cause?
- Coverage decisions (Medicare and insurers) and actual uptake would raise readiness beyond `available`.

## Log

- 2026-12-15: logged from the daily scout (claude rank 3, agy rank 5). Opened the FDA press release and device page.
