# abc, Vojta and effective Zilber–Pink claimed proved by AI: Alpöge's Claude statements, then OpenAI's Lean proofs

## What happened

### OpenAI's proofs (2026-12-12)

On 2026-12-12 (repo merge 17:28 UTC per MLQ.ai) OpenAI's `openai/math` repository added 12 manuscripts in three
families, all with preprint folders dated 2026-12-11. MLQ.ai and Chip Dispatch say they are attributed to an unnamed
internal model; the repo describes no human involvement. Two families overlap this story:
- Family 383 (Diophantine): "The abc conjecture" (explicit bound c ≤ K_ε·rad(abc)^(1+ε) with a computable least
  K_ε for rational ε, and abc over every number field); "Vojta's conjecture and strong Bombieri–Lang" (effective
  truncated Vojta, Lang's geometric conjecture, strong Bombieri–Lang over finitely generated fields of characteristic
  zero); "Effective Zilber–Pink for mixed Shimura varieties".
- Family 384: "The extended Riemann hypothesis for Dedekind zeta functions" (every number field; the rational case
  is RH, already proved in Lean on 2026-11-20).

The third family (Schanuel's conjecture, Mumford–Tate, odd zeta values, Leopoldt) is a separate story:
2026-12-12-openai-schanuel-conjecture-transcendence.

`history.md` has an N.B. noting that on 2026-12-07 Alpöge announced that he and a colleague "had used Claude to obtain
results on several of the problems treated here" (families 383 and 384), sharing formal Lean statements, and that
"We wanted to share our own approach". OpenAI ties its approach to a connection between number theory and the
Euclidean geometry of tensors, which grew out of its 2026-11-24 tensor results (MLQ.ai). It does not say whether its
Lean statements are Alpöge's.

### Alpöge's claim (2026-12-07)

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

- OpenAI Lean (opened 2026-12-12): `lean/docs/383.md` and `384.md` say Lean covers abc (`ClassicalABC`,
  `EffectiveABC`, `SharpHigherABC`), truncated/effective Vojta, effective Zilber–Pink and ERH for all number fields
  (plus RH and GRH for primitive Dirichlet characters). The `ComparatorChallenges/*.lean` files are statements ending
  in `sorry`; the comparator configs (e.g. `ClassicalABC.json`) point each to a solution module and allow only
  `propext`, `Quot.sound` and `Classical.choice`. The solution entry modules read here (`ABC/Main.lean`,
  `ExtendedRiemannHypothesis/FormalConjectures.lean`) have real proofs and no `sorry` or `axiom`; their imports were
  not read, and nothing was compiled here. Lean 4.34.1, Mathlib pinned to `d13f23b`.
- Lean scope gap: the `CONTENTS.md` blurb for the Vojta paper says rational points on genus ≥ 2 curves are bounded in
  terms of the genus and number field alone; the 383 scope page says its finiteness result does not give such a bound.
- MLQ.ai and Chip Dispatch (2026-12-12): no independent mathematician had publicly reviewed OpenAI's results.
- openai/math PR #8 (opened 2026-12-12): merged 2026-12-12 as commit `0a7d702`; adds "12 manuscripts in families
  382–384" and 27 Comparator challenges. Its verification section says: "Lean and Comparator were not run while
  preparing this PR."
- Michael Rubinstein's check page (opened 2026-12-12, last updated 22:19 UTC, run by Claude Code on his university
  compute): covers family 384 only (RH, GRH, ERH, and the Hecke/Artin existence theorems). With Lean 4.34.1 and
  Mathlib `d13f23b7`, all 1083 modules build and replay in `leanchecker`; Comparator passes `ExtendedRiemannHypothesis.json`
  and `HeckeArtin.json`; the exported proof passes nanoda, con-ron, con-leche, the Lean kernel and the paranoid kernel,
  and lean4lean replays 820,536 declarations. Axioms: only `propext`, `Classical.choice`, `Quot.sound`. Caveats it
  states: statement fidelity was checked by hand; the challenge file is a modified copy from the Formal Conjectures
  project; Mathlib's `dedekindZeta` is only the series, so the statement quantifies over any holomorphic continuation;
  it says nothing about the manuscript or other results. So ERH is machine-checked by an outside party; abc, Vojta and
  Zilber–Pink are not.
- Rubinstein's Waterloo summary page (opened 2026-12-15) restates the ERH result: "Status (12 December 2026): complete;
  every check passed", and adds a reading guide (v1.1, 2026-12-14, "work in progress") to the 145-page manuscript.
- Andrew Sutherland (MIT) ran his own checks "with Claude Code" (opened 2026-12-15):
  - ERH page (last updated 2026-12-12 21:00 UTC, commit `0a7d702`): family 384, challenges `ExtendedRiemannHypothesis`
    and `HeckeArtin`. Sandboxed build of 1,081 modules (199,784 lines) with 0 errors. Standard axioms only for all 5
    theorems. `leanchecker` and lean4lean per-module replays accept 2008/2008. Exports pass con-leche, con-ron,
    nanoda, the default and paranoid Lean kernels. `lake comparator`: "Your solution is okay!". His note: the
    statement quantifies over continuations (`IsDedekindZeta`) because Mathlib's `dedekindZeta` "takes the junk value
    0" outside Re s > 1.
  - abc page (last updated 2026-12-15 14:23 UTC, commit `d8a83e9`): family 383, all four challenges (`ClassicalABC`,
    `EffectiveABC`, `SharpHigherABC`, `MinimalFourTermException`). Sandboxed build of 1,189 modules (248,201 lines)
    with 0 errors. Standard axioms only for all 11 theorems. `leanchecker` and lean4lean accept 1189/1189. The
    independent kernels and both `lake comparator` and standalone Comparator v4.34.0 pass. The proofs are
    byte-identical to the 12 December commit. OpenAI only edited the `MinimalFourTermException` challenge file after
    Comparator first rejected it over a mismatched auxiliary instance, and the checks were rerun. `ClassicalABC`
    matches the Formal Conjectures statement "by source text, not by compilation". The checked statements are OpenAI's
    challenge files: "whether they say what the papers claim is a separate question, not settled by these checks."
  - So the headline abc statements and ERH are now formally machine-checked by outside parties. The Vojta and
    Zilber–Pink results have no comparator challenge among those checked, and no mathematician has reviewed any of the
    manuscripts.
- The Decoder (Matthias Bastian, 2026-12-13; opened 2026-12-17) gives the first named expert reaction to the ERH
  manuscript. Abhishek Saha, a math professor, wrote on X that the proof "reads like a psychedelic dream conjured up by a
  superhuman AI" and that "it is very, very weird". The article paraphrases him as saying the paper leans heavily on two
  other AI-generated papers and on a new theory developed for other papers in the batch. It summarises Sutherland's checks:
  ERH passes, several abc versions pass, and one statement first failed Comparator over a supporting lemma (the
  `MinimalFourTermException` file fixed on 2026-12-15). It notes these checks cover only the Lean statements. This is
  an impression, not a review or a dispute, and the article reports no peer review of the manuscript.

## Open questions

- The abc and ERH Lean proofs are now independently checked (`replicated`). Still open: do the formal statements say
  what the conjectures say (expert statement review), and do the manuscripts, including the unformalized Vojta and
  Zilber–Pink results, hold up? A credible error in a statement would make this `disputed`.
- Alpöge's own proofs, still unreleased, and whether OpenAI's statements match his.
- Who the co-author is, and what the "right definition" is.
- Overlap with Scholze et al. on "absolute shtuki" and with Mochizuki's IUT, if any.
- Whether the Lean statements actually say what the post claims (see the Yang–Mills story, 2026-10-26-openai-yang-mills-existence-construction, where the Lean statement turned out narrower than the headline).

## Log

- 2026-12-10: logged from the owner's link. Read the post via fxtwitter and confirmed that the archive and homepage
  load. Read four news reports (Vibe Math Lab, MLQ.ai, i10x, ForkLog) and Raw Story. Nacionale and technology.org
  returned 403. No proofs exist yet, so verification is `claim`.
- 2026-12-11: daily scout: found by claude. Added Quanta; still statements only, verification unchanged.
- 2026-12-12: owner sent a post (kimmonismus) about OpenAI's 12-paper batch. Read openai/math history.md,
  CONTENTS.md, the 383/384 scope pages, comparator configs and solution entry modules, plus MLQ.ai and Chip Dispatch.
  Same claims as Alpöge's, so merged here (as with the 4D Poincaré story). Public proofs: `claim` → `documented`.
- 2026-12-12: daily scout: found by claude and agy (agy and claude each as two candidates, ERH and abc). Read PR #8
  and Rubinstein's independent ERH check. ERH is now independently machine-checked, but the story's headline (abc)
  is not, so verification stays `documented`. A Daily AI Brief piece citing Scientific American says outside
  mathematicians found bugs "that may be easily fixable" in some proofs; its update is dated 13 December and names no
  one, so it is not used.
- 2026-12-14: daily scout. Found by claude (Alpöge's claim, plus the OpenAI batch, which is logged in the Schanuel
  story) and codex (abc). Quanta's editor's note of 2026-12-14 says OpenAI's 12 results "overlap with the results
  announced by Levent Alpöge on December 7". It also says OpenAI claims abc and an extended Riemann hypothesis for all
  number fields, and that the community "has just begun" checking. There is no new independent check of abc, Vojta
  or Zilber–Pink, so verification is unchanged.
- 2026-12-15: daily scout. Found by claude (the whole OpenAI batch, rank 1) and by agy (ERH, rank 1; abc, rank 4).
  Read Sutherland's MIT ERH and abc check pages and Rubinstein's Waterloo summary. All four abc challenges and both ERH
  challenges pass every independent check, so verification moves `documented` → `replicated` for the headline Lean
  statements. Statement fidelity and the unformalized results remain open. Claude's news sources (CellCog,
  madrobot.blog) were not added: they are secondary blogs, and the check pages are the primary evidence.
- 2026-12-17: daily scout. Found by claude (the whole OpenAI batch, rank 1) and agy (ERH rank 1, abc rank 2). Reread
  Sutherland's abc page (updated 2026-12-15 14:23 UTC, all four pass after the challenge-file fix). Added The Decoder's
  2026-12-13 article with Abhishek Saha's reaction to the ERH manuscript. Verification unchanged.
