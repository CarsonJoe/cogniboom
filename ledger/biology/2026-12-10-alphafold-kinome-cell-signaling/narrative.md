# Google DeepMind and EMBL-EBI release AlphaFold Kinome, mapping over 150 million kinase signaling links

## What happened

Google DeepMind, EMBL-EBI and collaborators at the Francis Crick Institute introduced AlphaFold Kinome, an AlphaFold 3-based model that predicts which protein kinases phosphorylate specific serine and threonine sites using 3D structures of full-length kinases, cofactors and substrates. Previously over 95% of catalogued phosphorylation sites lacked a known upstream kinase; the partners released more than 150 million pre-computed predictions across humans and five model organisms in the AlphaFold Database. In benchmarks the model outperforms wet-lab peptide-specificity screens and sequence-based models, transfers zero-shot across species, and guided in vivo validation of new mitotic substrates in fission yeast.

## Why it matters

Kinase phosphorylation coordinates much of eukaryotic cell signaling and is a major drug-discovery target; turning structural predictions into a proteome-wide signaling map shifts biologists from blind screening to targeted experiments. The release is a preprint focused on serine/threonine rather than tyrosine kinases, most predictions remain experimentally untested, and the dataset is licensed for non-commercial use.

## Evidence

- Preprint "Structure-based prediction of kinase signalling across evolution" (DeepMind, 2026-12-10): the primary technical source.
- Google DeepMind blog (2026-12-10, opened 2026-12-11): more than 150 million predictions across six species (human, mouse, fruit fly, nematode, budding and fission yeast), hosted by EMBL-EBI and free for non-commercial research. A known kinase typically ranks in the top 12 of 372 human Ser/Thr kinases, against the top 33 for wet-lab peptide screens. In fission yeast (109 active kinases, no yeast training examples) the median rank is 4, and live-cell validation of the kinase Ark1 was done with Paul Nurse's lab at the Crick. All figures are DeepMind's own.

## Open questions

- How many predictions survive wet-lab validation?
- Does it extend to tyrosine kinases?

## Log

- 2026-12-10: migrated from the flat event list. Not yet researched beyond the original sources.
- 2026-12-10: daily scout: found again by agy; nothing new. Linked Google DeepMind's CellGemma (2026-12-01), another open biology model from the same fortnight.
- 2026-12-11: daily scout: found again by claude. Added DeepMind's announcement and its benchmark figures.
