# Anthropic's OSS Scanner: 594 open-source projects enrolled, and maintainers patched 21,337 AI-reported issues in two months

## What happened

On 2026-12-22, Anthropic published "OSS Scanner: Early results and updates". A same-day correction changed the median
time to fix to 6.6 days (it was first given as 6.4).

OSS Scanner is a "free, opt-in tool that uses our most capable models to find vulnerabilities in open-source projects
and suggest patches". It is self-service and sends batched reports to maintainers. The post's chart puts the launch on
2026-10-08, with the first reports sent on 2026-10-15.

- **Enrolment:** 594 projects.
- **Reports and patches:** by 2026-12-15 the scanner had sent 85,077 reports. Maintainers had patched 21,337
  scanner-reported issues, about 25% of all reports.
- **Severity mix of reports:** 2% critical, 13% high, 40% medium, 25% low and 21% "other bugs", which includes
  hardening suggestions.
- **High or critical findings:** 4,378 of 12,253 (36%) had been patched.
- **Expert audit:** findings were checked against Anthropic's coordinated-disclosure (CVD) bar by "the external experts
  who vet our CVD findings".

  | Sample | Met the CVD bar |
  |---|---|
  | 97 critical/high findings before launch | 88% |
  | 100 recent critical/high findings, early December | 99 |
  | 49 medium findings | 46 (94%) |
  | 51 low findings | 39 (76%) |

  The post says the rest "were mostly ordinary bugs, hardening suggestions, or issues with too little security impact".
- **Severity accuracy:** for 186 confirmed findings, the scanner's severity rating matched the reviewers' in 78% of
  cases. In 38 of the 40 mismatches it was one level off.
- **Maintainer feedback:** in comments on about 1,600 advisories across 76 projects, "maintainers reported that 3.5% of
  findings weren't bugs".

## Why it matters

These numbers show what happens to AI-generated vulnerability findings in practice. Tens of thousands were acted on by
the people who maintain the code. That measures uptake, not just how many findings a model can produce.

## Evidence

- Anthropic's post (read 2026-12-27) is the only source. It notes two limits itself:
  - the patch rate reflects projects that chose to enrol;
  - the reviewers could see the scanner's ratings, which may have influenced their judgments.
- The reviewers were contracted by Anthropic, and no third party has audited the counts, so the verification is `claim`.
- `ai_role: major`: per the post, the findings and suggested patches come from Anthropic's models. Maintainers decide
  what to patch.

## Open questions

- An independent tally, for example from CVE records or the projects' own changelogs, would corroborate the counts.
- How many patched issues were real security vulnerabilities rather than ordinary bugs?
- How many reports went unanswered, and how much maintainer time did triage take?

## Log

- 2026-12-27: daily scout (bench 2026-12-27). Found by codex (rank 2). Read the Anthropic post. No earlier OSS Scanner
  story is in the ledger. The October launch predates the window and is not logged separately. Scored at the S4
  adoption anchor rather than codex's S5.
