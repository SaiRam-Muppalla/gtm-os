---
id: experiment-brief
title: Experiment brief
kind: template
use_when: Hand one test (message, creative, page, offer, channel, lifecycle step) to whoever sets it up, with the decision rule fixed before launch.
inputs: [decision, hypothesis, metric, baseline, volume, guardrails]
outputs: [approved brief, launch checklist, result record]
related: [experiment-design, campaign-plan, lifecycle-program, conversion-retention, campaigns-launches]
notion_ids: [MCK-WF-018, MCK-WF-014]
---

# Experiment brief

## Purpose
A one-page contract for a single experiment: what changes, what is measured, how many users and weeks it needs, what result triggers what action, and what must not break. Saved to `60_execution/<skill>__experiment-brief-<EXP-ID>.md`; the result appends to `70_measurement/experiment-log.jsonl`.

## Fields
| Field | Type | Rule |
|---|---|---|
| exp_id, owner, skill | text | `EXP-<yyyy>-<nn>` |
| decision | text | The choice this test informs |
| hypothesis | text | If we change X for segment S, metric M moves by at least MDE, because mechanism (with evidence source) |
| design, unit | enum, enum | A/B, A/B/n, holdout, geo, pilot; user, account, session, geo |
| control, variants | text | Exactly what differs; list everything that must stay identical |
| primary_metric | formula | Numerator, denominator, window, data source |
| baseline | number + window + source | Measured, not guessed |
| alpha, power | numbers | Defaults 0.05, 0.80 |
| mde_relative, n_per_arm, weekly_volume, weeks | numbers | From `[CODE]` in `gtm-frameworks/references/experiment-design.md` |
| guardrails | list | Metric, limit, check cadence |
| decision_rule | text | Ship / keep / inconclusive, written before launch |
| ice_or_pie_score | numbers | Priority score with the rubric used |
| launch_checks | checklist | Tracking verified, split verified, SRM check, no overlap, approvals |
| start, end, readout_date | dates | End fixed; no early stop unless sequential method pre-registered |
| approvals | list | Who approved live traffic exposure and any spend |
| result | block | Counts per arm, effect, interval, SRM p, guardrails, decision, learning, next |

## Completion rules
- Do not mark `approved` until the decision rule and guardrail limits are filled.
- Missing baseline means status `needs baseline`; schedule a measurement week.
- The brief is immutable after launch except for the result block; changes create a new `exp_id`.

## Blank
```markdown
# EXP-____  Owner:   Status: drafted
Decision: | Hypothesis: | Mechanism evidence:
Design/unit: | Control: | Variant(s): | Identical across arms:
Primary metric: | Baseline (value, window, source):
alpha 0.05 | power 0.80 | MDE: | n/arm: | weekly volume: | weeks:
Guardrails (metric, limit):
Decision rule: ship if ___; keep control if ___; inconclusive if ___ (action: ___)
Priority score (ICE or PIE): 
Launch checks: [ ] tracking [ ] split [ ] SRM [ ] no overlap [ ] approval
Dates: start | end | readout
RESULT: counts | effect + interval | SRM p | guardrails | decision | learning | next test
```

## Worked example
Illustrative (fictional "Harbor Fitness App"): Decision: replace the paywall headline or keep. Hypothesis: "If the paywall headline names the outcome the user chose at onboarding, paid conversion from paywall views rises by at least a relative tenth, because users who see their own goal reflected hesitate less (source: five support-ticket themes, file attached)." Design A/B by user. Baseline: measured over the last four full weeks (value supplied by analytics). Guardrails: 30-day refund rate and 14-day retention, limits set by the client. Rule: ship if the interval excludes zero, lift at least the MDE, no guardrail breach; inconclusive means keep control and test a stronger headline next. Required weeks computed by `[CODE]` once weekly paywall views are supplied.

## AI fill prompt
```text
Create an experiment brief from the idea at <path>. Pull baseline and weekly volume from the data files at <paths>; if absent, set status "needs baseline" and specify the query to run. Run the sample-size script from experiment-design and paste the outputs. Write the decision rule and guardrail limits before anything else is final. Do not launch; request approval for live-traffic exposure via [APPROVAL].
```
