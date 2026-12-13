# How Cogniboom measures scientific and technological progress

**Protocol as of December 13, 2026** · [Reader guide](about.html) · [Ledger](data/index.json) · [Baseline](data/baseline.json) · [Scout audit](data/audit.csv)

Cogniboom asks whether important advances are becoming more frequent and where AI contributes. Its unit is a **distinct public claim**. One paper can contain several advances, and many papers can supply evidence for one advance.

The ledger is a curated sample. It can show how many qualifying claims we recorded for a period. It cannot tell us how many we missed, how much research effort they took or what would have happened without AI.

## From discovery to publication

1. **Search.** The [daily job](server.py) runs installed scouts (Claude, Codex and Antigravity) separately with the [same brief](bench.md). Each works without the ledger, earlier runs or other nominations. They can still share search infrastructure, training data and sources. Each ranks up to ten candidates across all domains and kinds. The usual start is seven days before the end date. Both endpoints count, so a run can span eight calendar dates. Use the recorded bounds.
2. **Screen.** The [merger](scout.md), normally Claude, checks primary sources, dates and existing stories. Each nomination receives a decision of new, update, duplicate or rejected. New scout entries need an accessible primary source, a first public date in the window and at least S4. Wrong claims, minor results and older first disclosures are grounds for rejection. New evidence on an existing story can still update it. The editor applies the anchors independently of the numerical average. The editor sees nominations and grades.
3. **Handle owner leads.** The owner can submit links immediately and without a date restriction. The editor seeks the underlying work, independent checks and criticism. A lead lacking a primary source can enter as a claim with the missing evidence explained. A later scout find adds attribution to the same record.
4. **Maintain one record.** A journal publication following a preprint, replication, correction or retraction normally revises the existing claim. A distinct subsequent result can receive its own entry. A sourced link on the later story records whether it builds on, confirms or disputes the earlier one. The site derives reverse links. A shared topic alone is insufficient.
5. **Publish.** The server checks and locally archives sources, then [validates and indexes](build.py) the records. A working URL says nothing about the truth of the claim. Invalid records are reported and left out of the index. Each story folder holds structured facts and a narrative explaining evidence, uncertainties and revisions.

## Editorial judgments

Each story has one domain and one kind. A discovery adds knowledge, a capability demonstrates performance, a release makes something usable, a milestone enables later work, adoption measures uptake and a signal records statements, forecasts or policy. The site's Breakthroughs filter combines discoveries and capabilities.

### Significance

Assume the result holds. Compare the advance over prior work with anchors **within the same kind**. The editor records the closest comparison in `significance_note`. Prestige, coverage, AI involvement and certainty should not raise the score.

| Score | Discovery or capability | Release | Milestone | Adoption | Signal |
|---|---|---|---|---|---|
| S10 | CRISPR-Cas9, AlphaFold 2 or a Millennium Prize problem | Original iPhone or ChatGPT | First humans on the Moon | Internet reaches half of humanity | — |
| S8 | Famous open problem such as smooth 4D Poincaré | First approved gene therapy or a new frontier model class | First black hole image | GLP-1 drugs reach tens of millions | Government reshapes policy in response to a capability |
| S6 | Field-leading result for years | Major tool or dataset for one field | Flagship observatory’s first light | Industry-wide standard | Frontier lab formally changes its risk assessment |
| S4 | Subfield-leading result | Notable product update | Significant mission or trial step | Documented early uptake | Notable statement or forecast |
| S2 | Solid incremental result | Routine release | Routine step | — | Routine commentary |

A dash means no reference example is defined. S1 covers minor observations. S3, S5, S7 and S9 require a reason the lower anchor is clearly exceeded and the higher one is out of reach. Resolve uncertainty downward. Scores give an ordering. The chart's arithmetic mean describes the mix of grades and assumes equal spacing for display. Prefer counts above several fixed thresholds to summed scores or ratios of scores.

### Evidence, maturity and AI contribution

- **Verification** progresses from claim (source assertion) to corroborated (independent confirmation or action), documented (public paper, data or code), reviewed (peer review) and replicated (independent reproduction or formal checking, or deployment measurement). Disputed and retracted sit outside the ladder. A documented claim can still be wrong. The default chart includes all verification states. A threshold such as `v:reviewed` excludes disputed and retracted entries.
- **Readiness** goes from research through prototype and available to adoption in a niche, field, mainstream or globally. Signals and milestones use null.
- **AI role** is unknown if evidence is silent, none for explicit non-use, tool for routine assistance, major for a central contribution and autonomous when AI did most of the work. The narrative should identify the contribution and source. A story about AI need not be AI-led.

## What the charts count

For a period and fixed filters, count distinct story IDs whose **first public date** falls in the period. A preprint counts even if a journal paper attracts attention much later. The site uses current ratings, so corrections and later evidence can change earlier bars. `logged` records entry into the ledger and `updated` records subsequent editorial changes. Neither measures the exact time a reader could first load the story.

**AI-led share** divides the count graded major or autonomous by all matching stories, including unknown. An empty period has no defined share. Report the unknown fraction alongside the share. Three AI-led and four unknown out of ten give 30% recorded AI-led and 40% unknown. If all four unknowns qualified, the share would be 70%. This sensitivity check assumes the known labels are correct. It is not a confidence interval or an estimate of time saved.

The default is all kinds, all dates, S6+. Structured filters affect charts and list. Domain cards omit the domain filter. Selecting a bar, typing free text or restricting to unseen items affects the list only. Free text ranks stories by cosine similarity plus 0.1 per matching query term longer than two characters, with shared-term ranking as fallback. A match score is a ranking aid, not a probability. For reproducible counts use structured fields.

## Reproduce a comparison

Record the Git revision, date bounds, unit, kinds, threshold, verification states and discovery channel. Use equal, complete periods. Allow the same delay for late finds in each period. Keep domains separate when their composition changes. Repeat at S4, S6 and S8 and with a stricter evidence filter.

This example matches the structured query `by:scout s>=4 after:2026-12-10 before:2026-12-13`. The start is inclusive and the end exclusive. It is a short worked example, too small for trend inference.

```sh
git rev-parse HEAD
python3 - <<'PY'
import json
from pathlib import Path

stories = json.loads(Path("data/index.json").read_text())
rows = {e["id"]: e for e in stories
        if "2026-12-10" <= e["date"] < "2026-12-13"
        and "owner" not in e["found_by"] and e["significance"] >= 4}
n = len(rows)
led = sum(e["ai_role"] in {"major", "autonomous"} for e in rows.values())
unknown = sum(e["ai_role"] == "unknown" for e in rows.values())
print(n, led, unknown, led / n if n else None)
PY
```

On the December 13 migration snapshot this returns four stories, one AI-led and three unknown. The recorded share is 25%. Later edits can change these numbers.

`by:scout` excludes every owner-tagged record. `by:owner` includes joint finds. Individual engine filters overlap. To count all scout finds including joint finds, join each [run](bench/)’s results.json and merge.json on engine and rank, discard rejected and null IDs, then deduplicate by story ID across runs. Use the run files for who found something on a given day because current `found_by` accumulates over time.

### Choose the right snapshot

| Question | Record to use |
|---|---|
| What do we think today about an earlier period? | [Current index](data/index.json), grouped by date |
| What did we record at first valid build? | [Frozen baseline](data/baseline.json), keyed by ID. Exclude legacy rows for initial-rating studies. |
| What was visible at a past cutoff? | Read the index at the chosen historical Git revision. Deployment can lag a commit. |
| How did judgments change after 90 days? | Compare the baseline with the revision at each story's 90-day cutoff after logging. Exclude younger cohorts and report missing IDs. |

Baseline lag is the difference in calendar days between first disclosure and logging. Separate backfills and owner leads when interpreting it. Preserve baseline.json across builds. A fresh reconstruction from current entries would erase initial judgments.

## Auditing selection and agreement

Run `python3 build.py` to regenerate [audit.csv](data/audit.csv) from saved decisions. [Audit code](audit.py) produces one row per engine and window.

| Columns | Interpretation |
|---|---|
| start, end, engine, scale, seconds | Inclusive dates, scout, original scale maximum and elapsed agent time |
| candidates, full | Raw nominations and whether all ten slots were filled. Zero may indicate a failed run. |
| s6_plus, s8_plus, fifth_pick | Raw counts reaching each threshold and the score at rank five if present. Includes rejections. Scores use ten-point units. |
| stories, shared, split_s6 | Distinct accepted IDs, those another scout also found, and shared IDs with scores on both sides of S6. Keep each engine’s highest-ranked nomination per ID. |

For one engine, divide shared by stories to describe overlap and split_s6 by shared to describe threshold disagreement. Leave zero denominators undefined. Summing across engines counts shared stories repeatedly. Agreement on shared picks says little about results everyone missed. At the ten-pick ceiling, a stronger fifth pick can indicate a stronger selected set while the volume of unseen work remains unknown.

Every 30 completed ten-point windows the regular merger reviews the two halves using `python3 audit.py --review`. Watch for changing engines, runtimes, full slots, disagreement and logging delay. Daily windows overlap. Compare nonoverlapping windows for separate date samples. Search results and model versions can change, so saved nominations support replay of calculations but rerunning a search may yield different results.

## Similarity and duplicate checks

The build encodes each title, summary, kind and domain with a pinned quantized MiniLM model.
The browser encodes only free-text queries. Similar and Story tree use precomputed vectors.
The tree shows one step at a time across all stories, regardless of active filters. Solid branches
represent cited connections. Up to four additional dashed branches show cosine similarity of
at least 0.38. This display cutoff was chosen by inspecting examples. It has no statistical interpretation.

After blind nomination, the merger sees up to three nearby records per candidate. An owner lead can
be checked the same way. These suggestions supplement source and name searches. A match requires
the same underlying claim. No score triggers an automatic merge or link. Retrieval can change which
earlier records an editor finds, so monitor duplicate decisions across this change.

## Independent experiments

The [experiment protocol](experiments/README.md) keeps both pilots separate from editorial selection.

- **Feed discovery.** A local Python collector polls two separate panels every 15 minutes (the original five feeds and five additional lab sources), ranks titles by a fixed vocabulary and compares both each panel’s full pool and its own ten picks with scout citations. Use only observations available before scout start for timing. Exclude startup and retrospective windows. Matching URLs or DOIs can miss different coverage of one result or match a background citation. Unmatched items have unknown relevance.
- **Rating consistency.** A partially masked exercise compares new grades with earlier scout grades on eight shared cases. Report exact agreement, mean absolute difference and agreement at S6. The pilot author had seen ledger context. This checks consistency on a selected sample. Predictive validity would require following later outcomes.

## Comparability breaks

- **December 10, 2026.** Daily scouting began. Earlier coverage is sparse. The first pilot used an incompatible rubric and is excluded from the score audit.
- **December 12.** The scout window became strict for older first disclosures, including preprints. Some previous backfills were removed. Owner leads remain unrestricted.
- **December 13.** The old S1–S5 anchors became S2, S4, S6, S8 and S10. The default moved from S3+ to S6+. Raw historical records retain original units. Legacy “none” labels became unknown. Baseline legacy rows capture migration-day judgments. The independent pilots began. Claude was restored as default merger after a brief configuration change to Codex.

A rise in recorded breakthroughs can reflect broader discovery, changing disclosure, shifting editorial standards or real progress. Stronger evidence for acceleration would include consistent changes across stable samples, domains and thresholds. Attributing a change to AI also requires a credible comparison with what would have happened without it.

- **December 13, semantic search.** Added local suggestions for duplicate checks and a separate comparison of feed headlines with nominations. Existing URL overlap definitions remain unchanged.
