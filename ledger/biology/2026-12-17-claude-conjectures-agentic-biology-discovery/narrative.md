# Swarms of Claude agents mine public biology data for 2.3 million leads; Anthropic lab-verifies four and publishes 270 conjectures

## What happened

On 17 December 2026 Anthropic announced "Claude Conjectures". This is an open catalog (conjectures.claude.com) of candidate discoveries in biology produced by teams of Claude agents working on public data, then refined by Anthropic's molecular biology team. Alongside it Anthropic released a technical paper, "Scaling agentic discovery reveals anomalous biological phenomena", by Peter H. Yoon, Jonah Kallenbach, Tianyi Peng, Raul S. Molina and 16 others. All authors are at Anthropic; the corresponding authors are Kauderer-Abrams, Durrant and Perry. It is a PDF on Anthropic's site and is not peer-reviewed.

What the paper reports:
- **Models and duration.** Campaigns ran mainly on two internal models: "Model 4" for seven weeks, then "Model 7" for four weeks. Some campaigns were fully autonomous; in others, human experts gave feedback.
- **Three campaigns.**
  - *Genome gazing:* about 600 billion bases from about 530,000 genomes and viral contigs, in windows of up to 64 kb. Claude read the raw DNA without tools, and agents with tools followed up. This produced about 2.1 million leads.
  - *FLSHclust re-analysis:* about 128,000 protein clusters associated with repeats. This produced about 7,600 leads.
  - *Structure comparison:* an all-by-all comparison of 2.27 million protein structures (2.6 trillion pairs) using VIA-align, an aligner built by the agents. This produced about 73,000 leads.
- **The funnel.** About 2.3 million unique leads → about 331,000 flagged as promising by agents → about 60,000 posted to a forum for humans → about 2,000 engaged by scientists → 270 curated conjectures → 4 tested experimentally. About 75% of the curated conjectures were first found during the 4 weeks of Model 7.
- **Lab tests in Anthropic's own lab** (Fig. 3):
  - *ebg operon:* agents proposed galactosyl-hydroxylysine, a collagen breakdown product, as the substrate of E. coli's EbgA/EbgC beta-galactosidase, whose natural substrate had been unknown for over 50 years. In thin-layer chromatography, EbgA with EbgC released galactose and hydroxylysine substantially faster than LacZ did.
  - *FRIDGE* (five-ribonucleotide-instructed dual-guide endonucleases): a RuvC nuclease family related to TasR and IS110. Agents predicted that two 5-nt guides together specify an 8 bp target. Of 24 orthologs assayed cell-free, 4 cut both strands at the predicted sites and left non-target DNA alone. Mutating the RuvC active site abolished cutting. The paper says the agents deduced the RNA, the guides and the targeting rules before any experiment, and the first experiment confirmed them.
  - *Coral restriction-like nuclease:* found in 50 species of stony coral. Of 12 tested proteins, 3 degraded phage DNA and their catalytic mutants did not.
  - *Animal inteins:* found in the DNA polymerases of Polinton transposons in at least ten animal phyla. All 5 tested spliced in a SNAP–GFP reporter, and asparagine mutants did not. The paper calls these the first inteins described in animal genomes.
- **Untested conjectures** (Fig. 5), all from the Model 7 period:
  - *A candidate 23rd amino acid:* soil Solirubrobacterales may encode homocysteate at GAA codons. Public metaproteomes show more than 100 GAA positions with the homocysteate mass.
  - mRNAs assembled from guide RNAs in a marine flagellate.
  - Exons of 1–2 nt in peritrich ciliates.
  - A family of about 3,700 GPR139-like olfactory receptors in sharks.
  - A possible natural base editor in *Wolbachia*.
  - "Ring swarms": circular DNAs carrying giant-virus genes, found in 235 of 1,101 Mucorales mold strains.
- **Controlled autonomous runs** (Fig. 4): teams of 1 to 100 agents with no human input, for 24 hours. Top-rated leads per token rose about 50-fold across six models. One agent would need an estimated two months to match 100 agents running for a day. In a rederivation test with species names hidden and no access to the literature, Model 7 stated the central claim of a conjecture in 99.7% of attempts; Model 4 did so in 97% and Mythos 5.2 in 91%. An AI judge scored these results, and the leads themselves were also rated by Claude graders.

The announcement page adds:
- Anthropic will fund up to $100M in grants. Each project gets $120,000 cash (including up to $20,000 indirect) plus $100,000 in Claude credits, with one grant per conjecture.
- Applicants must be at academic or nonprofit institutions. Reviews begin in the first week of January.
- Grantees own their results and must publish them, null results included, within six months.
- A public version of the agents' "mgdb" protein/DNA database is available as a Claude connector.
- VIA-align is described as open source.

## Why it matters

This is the first large report of AI agents generating biology hypotheses at industrial scale from raw public data, with experimental follow-up. Several of the verified findings would be notable on their own: a new RNA-guided nuclease family with a distinct targeting logic, inteins in animals, and the answer to a 50-year-old enzyme puzzle. The 23rd-amino-acid conjecture would be a major result if it holds up. The paper also claims that discovery rate scales with model capability and team size, which bears on whether AI is speeding up progress in biology.

## Evidence

- **Anthropic announcement** (opened 2026-12-17): the catalog, the grant terms and the four preliminarily supported conjectures. It states that conjectures "haven't been confirmed by experiment" and that "some will undoubtedly prove false; others may already be known." The page names Johns Hopkins, IBE (CSIC-UPF), Indiana University and University of Chicago scientists as collaborators on some conjectures.
- **Technical paper** (PDF opened 2026-12-17, pages 1–19 read): all numbers above. It is written and reviewed by Anthropic alone; no external replication or peer review yet. Lead significance was rated by Claude graders on a 5-point rubric, so the scaling results measure AI-rated output, not confirmed discoveries. Three of the four validated conjectures came from the older Model 4.
- **Unite.AI** (opened 2026-12-17; an AI-written article reviewed by editors): repeats the paper's numbers. It notes that all authors are Anthropic employees and that Anthropic has filed provisional patents on FRIDGE and Ebg. It quotes Keerthi Gottipati (Indiana University, a collaborator) positively. I found no independent expert critique on the day of release.
- **bioRxiv** (opened 2026-12-18): the same paper, posted 2026-12-18 as doi 10.64898/2026.12.17.774882; 20 authors, all
  at Anthropic (correspondence Nicholas T. Perry). The competing-interest statement says authors may hold equity and
  Anthropic has filed provisional patent applications.
- **Catalog site:** loads, but the entries render dynamically, so I did not read individual conjectures.
- **AI role:** agents generated, filtered and ranked the leads and built VIA-align. Humans picked about 2,000 of roughly 60,000 forum leads, refined 270 into conjectures and ran all wet-lab experiments. Hence `major` rather than `autonomous`.

## Open questions

- **Peer review** of the paper, and independent replication of FRIDGE cleavage, animal intein splicing, the coral nuclease and the Ebg substrate, would raise verification.
- **Hit rate:** what share of the 270 conjectures turn out true, novel and not already known? The six-month public reporting rule for grantees should show this, null results included.
- **The 23rd amino acid:** confirmation would require direct biochemical evidence (tRNA charging, an isolated aminoacyl-tRNA synthetase and the product).
- **Identity of the models:** Anthropic has not published which released models "Model 4" and "Model 7" correspond to.
- **Expert scrutiny** of novelty: how many conjectures were already in the literature?

## Log

- 2026-12-17: logged from the owner's link (Anthropic X post). Read the fxtwitter JSON, anthropic.com/conjectures, the paper PDF (pp. 1–19), the catalog front page, and Unite.AI, StockAnalysis and The Circuitry coverage (the last two only restate the announcement). Ledger has no earlier story on this; the Anthropic internal-agents adoption story (2026-12-15) is related in topic only, so it is not linked.
- 2026-12-18: daily scout (claude rank 4, codex rank 3, agy rank 4) found it. Added the bioRxiv version of the paper.
  Codex framed it as a catalog release (S5); kept as one capability story, score unchanged.
