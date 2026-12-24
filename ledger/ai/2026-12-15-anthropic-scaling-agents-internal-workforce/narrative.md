# Anthropic reports ~43,000 internal Claude agents running at once and Claude leading 26% of its AI R&D

## What happened

On 2026-12-15 the Anthropic Institute published a technical report, "Evidence from scaling agents at Anthropic". Zhengdong Wang wrote it, with research direction from Marina Favaro and Jack Clark. It comes with a full PDF and a one-page summary. Anthropic reports these internal measurements:

- **Agents vs staff:** By October 2026 Anthropic's most-used internal agent platform had "about 43,000 agents running at any one time", up from about 30,000 in August. Anthropic had about 5,300 employees. Hours of agent work rose 500-fold relative to fall 2025, with only an on-trend rise in headcount. The median research-team employee ran a daily peak of about 10 agents in October, up from about 3 in March. The top 10% ran at least 50, up from 7.
- **Share of R&D:** "Claude led 26% of our AI R&D" in August, up from under 1% in February.
- **Teams:** The share of agents working in teams of 10 or more rose from 1% in March to 72% in October. Figure 3 suggests 38% were in teams of 100 or more by October. A team is the set of agents working on the same project at the same time.
- **Communication:** In March, 97% of public-channel messages were to or from a person. In October, 99.3% were to or from an agent (Figure 4). The agent-to-agent share went from 3% to 88%.
- **Work volume and task length:** Agents did "roughly 200 times as much work in October as in March". In Figure 8, October's agents matched March's whole monthly volume in 3.8 hours (195×). The share of agent output tokens spent on tasks a person would need at least a workweek for rose from about 4% to about 70%.
- **Team scaling:** Anthropic defines a team scaling factor λ, where a team k times larger is k^λ times faster. Across 14 internal tests λ ranged from 0.38 to 0.91. A 100-agent team reached 95% of its final score about 10 times faster than a 10-agent team, using about 1.14 times the output tokens. At the 50% threshold the speedup was about 4× and the token cost about 2.5×. The report also gives examples outside AI R&D: antibody design, microscope observation and open-ended gene-function research.
- **Pace:** Claude "has improved more than twice as quickly since late 2025 as in the years before", measured on an Epoch-ECI-based index (AECI). The chart labels internal models up to "Model 7". The report links the 2026-12-10 Risk Report update for this claim.
- **Other figures:** Agents author over 90% of merged changes (from earlier Anthropic work). The median coding agent merged its first change about 3 days after starting, against about 16 days for a 2025 new hire. About 75% of agent code changes, and 85% of people's, were still largely in place a month later.
- **Two feedback loops:** The report describes "Model self-improvement" and "Agent team self-improvement".

**Follow-up report (2026-12-21).** Anthropic published "How AI is changing AI research", which extends the same
measurements to late November 2026 (read verbatim for the first ~40k characters; authors not seen in that part):
- The share of AI R&D work at automation level 4 or above (AI executes, humans supervise) reached 51% by late
  November, from under 1% in February and 26% in August (the 26% is this story's original figure). No workstream has
  reached AL5. By task type in October: Analyze 78%, Build 74%, Communicate 70%, Run 64%, Design 32%, Decide 14%.
  By area in October: 58% of model development and 37% of risk mitigation work were at AL4+.
- The median researcher's agent spend grew about 100x since January (60x–350x depending on price assumptions);
  lines changed per contributor reached about 150x (caption: 146x) the 2021–2024 average in November; core training
  teams launched about 6x as many runs per week as the 2025 average; median completed work per workstream grew about
  9x from January to October; 96.4% of merged changes were authored by internal agents on 2026-11-30.
- Staff time January–October: risk mitigation +191%, model development +37%.
- Anthropic says it is "taking steps to pace the development of our own models", including "delaying our next major
  pretraining run", primarily for weight security and alignment, and an experimental trial period before applying new
  frontier models to capabilities research; it backs "a speed limit on recursive self-improvement". (The related
  research-assistance block is the 2026-12-18 story.)

## Why it matters

This is the most detailed measurement any frontier lab has published of AI agents doing its own R&D work. It puts numbers (26% of AI R&D led by Claude, a 200× rise in work volume over seven months) on the automated-AI-R&D concern behind Anthropic's 2026-12-10 Risk Report update. The team-scaling results suggest that adding agents mainly buys speed, at a small extra token cost.

## Evidence

- **Anthropic Institute report (primary).** All the figures above come from this report. Methodology: Claude Sonnet 5.5 rated task length and difficulty on about 20,000 sampled sessions per month, taking the median of several estimates. Agent hours are session time, with idle time over 30 minutes excluded. The authors give these caveats: time estimates are "an imperfect measure of how useful the work is"; message and code volume "almost certainly overstates" productivity (one agent team made 61,435 permission requests in a day); and it is hard to prove how much agents caused the acceleration, because models, software and team sizes all changed at once. No dataset was found.
- **X post by @choblin29 (the owner's lead).** It repeats the report's numbers accurately but cites no source.
- **Anthropic research post "How AI is changing AI research" (2026-12-21, primary).** The updated AL4+ share, spend,
  code, run and merged-change figures and the pacing statement above. Also Anthropic's own measurements.
- No independent check or expert reaction was found yet. Secondary outlets only repeat Anthropic's figures.
- ai_role: Anthropic says Claude led 26% of its AI R&D, and agents author over 90% of merged code. The measured activity is AI agents doing the work, so this is `major`.

## Open questions

- Will Anthropic release the underlying data, or will outsiders (METR, Epoch) reproduce the team-scaling factors? The report links METR's Q4 2026 swarm experiments, which could serve as a comparison.
- How is "led" defined for the 26% R&D share, and how robust is it?
- Do other labs report comparable internal agent usage?

## Log

- 2026-12-15: owner lead (X post by @choblin29, no source cited). Traced it to the Anthropic Institute report, read it, and checked every number in the post against it. All appear in the report or its figures. The full PDF (assets.claude.com) was not opened, so it is not cited. Not linked to the 2026-12-10 Risk Report story: the report cites the risk report only as the source of the capability-pace claim and does not say it builds on it.
- 2026-12-23: daily scout (agy rank 9) found Anthropic's 2026-12-21 "How AI is changing AI research". It updates the
  same automated-R&D share series (26% in August → 51% by late November), so it is new evidence for this story, not
  a new one. Added as a source; significance unchanged (still one company's internal uptake).
