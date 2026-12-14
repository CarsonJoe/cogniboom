# Independent experiments · 2026-12-13

## Feed panel v1

The user timer polls two NASA feeds, Nature, Nature Communications and OpenAI every 15 minutes.
Five endpoints represent four publishers. The ranking uses no model. A separate post-merge similarity check uses MiniLM. Neither sends notifications or supplies scout input.
Run `python3 experiments/feeds.py report` for the latest 30 comparisons.
The local database and prospective daily results live in ignored .experiments/. Back these up with the machine.
Inspect errors in the polls table. A missing feed can lower overlap even when the ranking works.

To install on a fresh clone at ~/cogniboom, from the repository root run

    systemctl --user link "$PWD/experiments/cogniboom-feeds.service"
    systemctl --user enable --now "$PWD/experiments/cogniboom-feeds.timer"

Stop with `systemctl --user disable --now cogniboom-feeds.timer`. The collector requires curl and Python 3.10+.

For each run, use distinct feed URLs with publisher dates in the same inclusive date range.
Rank by distinct matches to the fixed title vocabulary in feeds.py, then the stored publisher date string and identity, all descending. Date strings may have different precision and time zones.
Use the first ten. Do not tune this rule on test results. Publisher dates can differ from first disclosure.
Match any candidate citation by normalized URL or Nature DOI. Separate coverage from selection.

- Each engine pair gives nominations with a matching citation / nominations submitted.
- Each by_source pair gives matched URLs / distinct URLs in that feed. Sources can overlap.
- matched_urls and shortlist_matches count URLs cited by any scout, including rejected nominations.
- accepted_matches and shortlist_accepted count distinct accepted story IDs with a matching citation.
- hours_before_start is per matched URL from first observed poll to scout start. It cannot estimate publication delay.
- Prospective runs only use observations available at scout start. Freeze results after merge.
  Historical snapshots change as feeds arrive. They cannot measure speed. The first week has partial coverage.
  Initial backlogs can contain old posts. Exclude startup windows when assessing timeliness.

On Dec 13 the retrospective Dec 10/11/12 snapshots had 93/96/96 eligible URLs,
3/3/1 matched URLs, 1/3/1 accepted story matches and 0/1/1 accepted matches in the top ten.
These overlapping windows are a plumbing check. A citation can be background material and independent
reports can use different URLs. Unmatched items have unknown relevance. After 30 full prospective runs,
compare shortlist yield to all URLs, inspect missing feeds and sample unmatched items before changing editorial policy.

## Laboratory panel v1 · December 13, 2026

The same timer separately monitors Anthropic News and Research, Google DeepMind, Google Research and
Microsoft Research. Run `python3 experiments/feeds.py report --labs` for this panel. The original
panel still includes OpenAI. Each panel has its own ten picks, cutoff and frozen report
(`YYYY-MM-DD.labs.json` for labs). Compare them separately. A scout story can match both.

Anthropic supplies dated article metadata in its news and research pages. We read JSON without
executing page scripts and use section and publisher slug as a matching key. A layout change
may interrupt collection. Check the polls table for empty results and errors. The other labs use RSS.
The initial poll includes older items. Exclude the first partial windows when comparing speed.

## Rating exercise v1

Run `python3 experiments/calibrate.py` in isolation and save a JSON mapping of case IDs to integer S1–10
grades before inspecting `pilot.json` or calling `python3 experiments/calibrate.py answers.json`.
Use the fixed significance anchors and assume each result as stated. No outside lookup.
The exercise takes the first nomination per engine per accepted ID over Dec 11–12, retaining IDs shared
by two or more engines. The alphabetically first engine supplies the summary. Some institution names are
masked. Cases may still be recognizable and a merged ID may cover different aspects of a result.
Legacy scores are doubled. Average over judges within each case, then equally across cases.

The initial Codex pass scored 4/8 exact and 8/8 on S6+, mean absolute gap 0.625.
The author had seen ledger context. Three differences were intermediate odd scores unavailable
on the old scale. The two-point difference was a cryptography disclosure framed as a signal.
These scores measure consistency with earlier judgments. They cannot validate future impact.
Use a fresh context and unseen cases for an independent replication. No scheduled model runs.

## Semantic comparisons · December 13, 2026

After a prospective comparison freezes, the next poll saves a separate local
`DATE.semantic.json` or `DATE.labs.semantic.json` beside the exact-match result. Each nomination
gets its nearest eligible feed headline, cosine and whether the nomination cited that item.
There is no minimum score here. Even unrelated items have a nearest neighbor. Validate pairs by
reading both claims before estimating agreement. Never add these pairs to exact-match totals.

Run `python3 experiments/retrieval.py` with the local model and Git history to repeat the
Dec 12 editor lookup test. Against 37 pre-merge stories at d29a102, 22 of 23 nominations
for existing stories ranked the eventual ID first and all 23 placed it among the first three.
There were 12 distinct targets. New and rejected nominations were excluded. This measures
retrieval of known matches in a small retrospective sample, not false merges or precision.
