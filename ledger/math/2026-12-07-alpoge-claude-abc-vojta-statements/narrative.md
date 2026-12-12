# Alpöge claims Claude-aided proofs of abc, Vojta and effective Mordell; only statements released

## What happened

On 2026-12-07 (23:21 UTC), Levent Alpöge, the Anthropic mathematician behind the Claude-produced Lean proof of the
Riemann hypothesis (2026-11-20), posted on X that, a few days after the GRH result, he and an anonymous colleague
had obtained a list of results "heavily using Claude":

1. an effective abc theorem over number fields (reports say uniform, "optimal to first order", with Szpiro);
2. effective Roth (reports add the subspace theorem);
3. effective Mordell, with Shafarevich-type finiteness;
4. Vojta's conjecture, with Bombieri–Lang;
5. effective Zilber–Pink for all mixed Shimura varieties;
6. a candidate notion of "absolute shtuki" (he expects Scholze and collaborators were there first);
7. a new proof of ERH, Artin and Dedekind, with a stated line toward RH for motives;
8. further corollaries (Vibe Math Lab lists Skolem decidability among them).

He said the key step was finding the right definition, that they tried to avoid contamination from existing work,
that the GRH proof used Stepanov's method, and that the full release is coming "soon". No date was given.

He linked `https://alpo.ge/statements_only.tar.gz`, a statements-only archive (about 68 KB) that he said still
contains some unwanted material. Vibe Math Lab reports it holds 41 Lean files, each with its proof replaced by
`sorry`. His homepage (alpo.ge) does not mention the new results. The post had about 9.7 million views by 2026-12-10.

## Why it matters

The abc conjecture is perhaps the central open problem of Diophantine analysis. Mochizuki's 2012 claim is still
disputed after Scholze and Stix's 2018 report. Vojta's conjecture contains abc as a special case. Effective Mordell
would give a way to compute all rational points on curves of genus 2 or more. If true, the list would remake
Diophantine geometry. Andrew Sutherland (MIT), quoted via Scientific American by Vibe Math Lab, said most
mathematicians would put several items among the top 10 results of the year. Alpöge's own 2024 effective Mordell
paper was conditional on the Hodge, Tate and Fontaine–Mazur conjectures (i10x).

## Evidence

- The X post (read via fxtwitter) is the only first-hand statement. It is a claim with no proofs.
- The statements archive loads (HTTP 200, gzip). It was not opened here. Per Vibe Math Lab it has statements only, and
  the critical new definitions are reportedly withheld.
- Notes on Michael Rubinstein's Waterloo page (reported by Vibe Math Lab, not opened here) translate the 41 statements
  into ordinary mathematics. They were written by Claude and audited by Codex and Gemini. They did not compile the
  files, and they say the archive contains no proofs.
- Reactions: Daniel Litt (Toronto): "It's just statements at present, no proofs", though he expects proofs soon
  (Raw Story). Sutherland: "until we have proofs, these should all be regarded as unverified claims" (via Vibe Math
  Lab). Bartosz Naskręcki called it "the single most significant day in the modern era of number theory" (Raw
  Story). That is enthusiasm, not a check.
- Track record: the RH Lean proof was certified by Lean FRO and Mathlib within a day of release. A Nacionale piece
  (HTTP 403, not read) reportedly reviews his earlier Jacobian and Navier–Stokes claims and says one still has a gap.
  Those stories are not in the ledger yet.
- Quanta (2026-12-11, opened 2026-12-11): Alpöge and an anonymous colleague say they solved at least eight important
  number theory problems "heavily using Claude" via a new definition. As of writing he had released 41 formal theorem
  statements and no proofs.

## Open questions

- Release of proofs, ideally full Lean proofs that compile against Mathlib. That would move verification to
  `documented`, and to `replicated` once Lean FRO or Mathlib certify them as they did for RH.
- Who the co-author is, and what the "right definition" is.
- Overlap with Scholze et al. on "absolute shtuki" and with Mochizuki's IUT, if any.
- Whether the Lean statements actually say what the post claims (see the Yang–Mills story, 2026-10-26-openai-yang-mills-existence-construction, where the Lean statement turned out narrower than the headline).

## Log

- 2026-12-10: logged from the owner's link. Read the post via fxtwitter and confirmed that the archive and homepage
  load. Read four news reports (Vibe Math Lab, MLQ.ai, i10x, ForkLog) and Raw Story. Nacionale and technology.org
  returned 403. No proofs exist yet, so verification is `claim`.
- 2026-12-11: daily scout: found by claude. Added Quanta; still statements only, verification unchanged.
