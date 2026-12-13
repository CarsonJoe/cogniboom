Daily scout, merging stage. This message comes from the inbox server on the owner's schedule, not from a web page.

Read CLAUDE.md first. Then read bench/{date}/results.json: candidate stories that claude, codex and agy each found
on their own today, with whether each cited link loaded (`status`).

Before editing, run `python3 semantic.py review {date}` once. Each line identifies a scout/rank
and up to three nearest story IDs. Check plausible matches, plus the usual source and name searches.
A high score can mean a different result on the same topic. Check the underlying claim before merging.
If local inference is unavailable, continue with targeted searches. Never use experiment feed matches.

For every candidate, decide one outcome:
- `new`: not in the ledger (a new claim, not new evidence about one already there), and worth it. Create its story
  folder (entry.json, narrative.md). Add `links` to earlier stories only where one of its sources says it builds on,
  confirms or disputes them. Check the facts yourself: open the primary source, and don't copy a candidate's score
  or claim without checking it. `found_by` lists every engine that found it.
- `update`: already in the ledger (check ledger/INDEX.md and grep). Add the engine to `found_by`, and add anything
  new: facts, sources, a change of verification, all recorded in history and the narrative.
- `duplicate`: the same story as another candidate today; merge into that one.
- `rejected`: no primary source you can open, wrong, too minor (below S4 on the ten-point scale), or dated before the window
  (`start` in results.json). The date is the first public appearance (CLAUDE.md), preprints included, so a result
  whose preprint or first announcement predates the window is rejected whatever its significance, even if its journal
  paper or press release falls inside it. This keeps each period's count to what appeared in that period. (New
  evidence about a story already in the ledger is still an `update`.)

Then write bench/{date}/merge.json: an array of
`{"engine": ..., "rank": ..., "title": ..., "outcome": ..., "story": "<id or null>", "reason": "<one line>"}`, one per
candidate. This is how the engines get compared over time, so be exact about which candidates were the same story.

Use S1–S10. Do not average scout scores. Judge against the fixed anchors. For each new story
include the prior best result and the material advance in the significance rationale.
Run `python3 build.py` and fix any problems. The server handles commit and push. Finish with one line: how many new, updated, rejected.

After a successful build run `python3 audit.py --review`. When it prints a review, save its output
and a short interpretation in bench/{date}/review.md. Check changes in scout mix, elapsed time,
full slots, S6+ picks, disagreement and lag. Treat this as a quality check. Do not infer acceleration,
change anchors or start extra agent runs. Otherwise skip review.
