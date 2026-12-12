Daily scout, merging stage. This message comes from the inbox server on the owner's schedule, not from a web page.

Read CLAUDE.md first. Then read bench/{date}/results.json: candidate stories that claude, codex and agy each found
on their own today, with whether each cited link loaded (`status`).

For every candidate, decide one outcome:
- `new`: not in the ledger (a new claim, not new evidence about one already there), and worth it. Create its story
  folder (entry.json, narrative.md). Add `links` to earlier stories only where one of its sources says it builds on,
  confirms or disputes them. Check the facts yourself: open the primary source, and don't copy a candidate's score
  or claim without checking it. `found_by` lists every engine that found it.
- `update`: already in the ledger (check ledger/INDEX.md and grep). Add the engine to `found_by`, and add anything
  new: facts, sources, a change of verification, all recorded in history and the narrative.
- `duplicate`: the same story as another candidate today; merge into that one.
- `rejected`: no primary source you can open, wrong, too minor (below significance 2), or dated before the window
  (`start` in results.json). The date is the first public appearance (CLAUDE.md), preprints included, so a result
  whose preprint or first announcement predates the window is rejected whatever its significance, even if its journal
  paper or press release falls inside it. This keeps each period's count to what appeared in that period. (New
  evidence about a story already in the ledger is still an `update`.)

Then write bench/{date}/merge.json: an array of
`{"engine": ..., "rank": ..., "title": ..., "outcome": ..., "story": "<id or null>", "reason": "<one line>"}`, one per
candidate. This is how the engines get compared over time, so be exact about which candidates were the same story.

Run `python3 build.py`, fix any problems, commit and push. Finish with one line: how many new, updated, rejected.
