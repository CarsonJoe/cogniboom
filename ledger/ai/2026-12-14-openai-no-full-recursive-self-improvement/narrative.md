# OpenAI says it is not pursuing full recursive self-improvement and will keep humans approving AI-proposed research

## What happened

On 2026-12-14 OpenAI published "Preserving human understanding in the age of superintelligence", by Kai Chen (Head
of Alignment) and OpenAI. The post argues that human understanding should be an explicit goal alongside material
benefits, and that OpenAI should accept slower progress if needed to keep it. It lists three current commitments:

1. **Research that preserves understanding**: more work on training under weaker supervision, legibility of model
   explanations, transparent scaling of test-time compute, interpretability and monitoring, and internal tools for
   research oversight.
2. **Human accountability**: humans write and review safety cases. Workload owners attest that they understand what
   a safety case covers and must investigate incidents.
3. **Recursive self-improvement under human direction**: "We are not pursuing full recursive self-improvement."
   Full RSI is defined as a closed loop in which AI systems design, train and use successive generations of models
   without humans assessing the research and deciding which results to adopt or scale. Automating experiments or
   synthetic-data generation within human-defined, reviewed limits does not count, though the post says it can still
   need pacing. Before a method goes into large-scale training, a human research owner must present the
   experimental evidence. Training and deployment decisions need human-reviewed safety cases.

The post says OpenAI is developing quantitative metrics of researchers' understanding and control of AI-assisted
research. It says benchmarks of the gap between what AI produces and what humans can verify "should inform when
further development must slow or pause", but how to turn them into limits "remains an open question". OpenAI will
share measurements and work toward shared pacing rules across developers. A team previously named "RSI" is being
renamed "Research Intelligence". The post closes by saying OpenAI would rather never build superintelligence than
build it in a way that surrenders human control.

## Why it matters

Days after Anthropic rated automated AI R&D risk "uncertain" (2026-12-10) and California ordered agencies to prepare
caps on recursive self-improvement (2026-12-11), a second frontier lab has publicly drawn a line at closed-loop RSI.
That line is a human approval step before AI-proposed methods are scaled. The post itself cites neither event, so no
link is recorded.

## Evidence

- OpenAI post (opened 2026-12-14): all the content above. It sets no numeric thresholds, gives no timeline, names no
  external enforcement, and refers only to earlier OpenAI posts ("Towards safety cases for frontier AI training",
  "Perplexity and Intelligence", "People must remain in control of the future").
- No independent coverage or reactions were read.

## Open questions

- Whether OpenAI publishes the promised metrics of researcher understanding and control, and any concrete pacing
  thresholds.
- Whether other developers adopt shared pacing rules, and whether any outside party audits the commitment.

## Log

- 2026-12-14: logged from the daily scout (agy). Read the OpenAI post. Scored S4 (a notable statement), against
  agy's S5: it is a voluntary commitment with no thresholds and no change to a formal risk rating.
