---
title: GTM strategy and growth planning audit
---

# Audit: GTM Strategy & Growth Planning

Source mapping: MCK-AU-001 (10 diagnostic questions, evidence list, maturity scale, findings format, roadmap), extended with motion, beachhead, KPI-tree and scenario dimensions. Read by `gtm-diagnostic`.

## Scope
Assesses whether the company has a current written GTM strategy that is specific, evidence-based, followed in practice, funded by priority, and reviewed on a cadence. Covers: strategy document, segment and beachhead choice, motion choice, objectives and KPIs, growth backlog, budget allocation, planning cadence, assumptions and risk handling. Excludes execution quality of individual channels (audited by the owning department skills).
Evidence rule: score only from artifacts or quoted decision-maker statements. Informal statements score at most 2 unless corroborated by an artifact. Self-reported scores are labelled `self-assessed`. If no evidence exists for a dimension, record `UNSCORED` and list the evidence request; never guess.

## Dimensions
Scale 0 to 4. 0 Absent, 1 Ad hoc, 2 Documented but not followed, 3 Followed and reviewed, 4 Used to make trade-offs and improved from learning.

| # | Dimension | What good looks like | Evidence | 0–4 scoring anchors |
|---|---|---|---|---|
| 1 | Written strategy | Current document with goals, target segment, positioning, objectives, priorities, stops; reviewed within the last 6 months | Strategy file, version history, review notes | 0 none; 1 notes or slides without decisions; 2 document older than 12 months or no stops; 3 current, complete, reviewed; 4 also cited in recent decisions |
| 2 | Shared understanding | Two people independently state target segment, reason and positioning consistently | Two short interviews or Slack/email statements | 0 cannot state; 1 conflicting answers; 2 same segment, different reasons; 3 consistent; 4 consistent across sales, marketing and product |
| 3 | Segment and beachhead choice | MECE segment structure; chosen beachhead with scored alternatives and rejected reasons | Segment file, scoring sheet, win/loss data | 0 "everyone"; 1 preference only; 2 chosen with no alternatives; 3 scored vs alternatives with evidence; 4 re-tested with outcomes and sensitivity |
| 4 | Motion fit | Primary motion matches ACV, time-to-value, buyer complexity, assets; switch trigger exists | Motion memo, pricing, funnel data | 0 none; 1 default by habit; 2 stated, no rationale; 3 rationale with five drivers; 4 switch trigger tested against data |
| 5 | Objectives and KPI tree | 3 to 5 measurable objectives with baseline, range target, owner; tree links goals to leading KPIs | KPI tree, scorecard | 0 none; 1 ambitions only; 2 metrics without baselines; 3 baselines, owners, sources; 4 tree used weekly, leading KPIs predict outcomes |
| 6 | Traceability | Marketing activity traces to a stated priority; unplanned work is visible | Activity list vs priorities | 0 no link; 1 anecdotal; 2 partial; 3 most activity mapped; 4 unmapped work is stopped or approved |
| 7 | Growth backlog | Ranked list across new, existing, retention, expansion; scored consistently; pursue, test, park | Backlog file | 0 none; 1 idea list; 2 unscored; 3 scored on one basis, all four lenses; 4 re-ranked each quarter with results |
| 8 | Budget allocation | Fixed vs discretionary, priority-weighted allocation, contingency, triggers, forecast ranges | Budget file, spend actuals | 0 none; 1 prior-year copy; 2 allocation without rationale or forecast; 3 weighted, reconciled, ranged forecast; 4 reallocated per triggers with logged decisions |
| 9 | Assumptions and risk | Assumptions registered, verified, dated; risks have early-warning signals | Register, risk log | 0 implicit; 1 mentioned in text; 2 listed once; 3 listed with owners and checks; 4 retired or confirmed by evidence and fed into updates |
| 10 | Planning cadence | Weekly sprint reviews, a midpoint review, quarterly re-plan, strategy refresh annual | Meeting notes, tracker history | 0 none; 1 reactive; 2 planned, skipped often; 3 held on schedule; 4 produces reallocations and stops |
| 11 | Scenario thinking | Forecasts as ranges; at least one down and one up scenario; named drivers | Forecast file | 0 none; 1 single target; 2 single forecast; 3 range plus scenarios; 4 scenarios drove a decision |

Score = average of scored dimensions; report the count of `UNSCORED`.

## Red flags
- No written strategy, or the only version is older than 18 months with no interim review.
- Two people state different target segments or objectives.
- Objectives are activities or ambitions with no baseline.
- Budget structure unchanged for several periods despite changed results.
- Growth pursued without comparison to alternatives; backlog contains only new-customer acquisition.
- No named evidence for the current target segment.
- Forecasts are single numbers with no assumptions shown.
- Sprint or planning reviews exist on the calendar but no decisions come out of them.
- More than three initiatives in flight with no capacity check.
- The strategy document contains numbers with no source or label.

## Maturity levels
| Level | Average (scored dimensions) | Description |
|---|---|---|
| 1 Ad hoc | below 1.0 | Reactive; decisions from instinct and precedent |
| 2 Developing | 1.0 to under 2.0 | Some documents exist; loosely followed |
| 3 Established | 2.0 to under 3.0 | Written strategy and plan inform most decisions; cadence irregular |
| 4 Advanced | 3.0 to under 3.6 | Documented, followed, reviewed on a defined cadence |
| 5 Leading | 3.6 and above, and no dimension below 3 | Trade-offs and learning loops drive each planning cycle |
Cap: if dimension 1 or 5 scores 0, cap the level at 2 regardless of average.

## Findings format
Table sorted by risk (high first) then score (low first):
| # | Finding | Dimension | Evidence (path or quote) | Score | Label (Proven, Inferred, Unknown) | Risk (H, M, L) | Corrective action | Skill or procedure | Owner | Due |
Write each finding as claim, evidence, consequence, action. Never convert `UNSCORED` into a finding of failure; convert it into an evidence request.

## 30/60/90 roadmap skeleton
- Days 1 to 30: complete the audit; fix the 2 or 3 highest-risk gaps that block everything else (usually written strategy, KPI baselines, assumptions register); start missing research.
- Days 31 to 60: run the owning procedures: `gtm-strategy` P2 to P7 for strategy gaps, P6 for backlog gaps, P8 for budget gaps; sign off the documents.
- Days 61 to 90: start a sprint (P9, P10), install the weekly and midpoint cadence, re-score the 3 weakest dimensions, record the delta.
Corrective routing: no strategy: P1 to P7; unranked growth ideas: P6; budget by precedent: P8; no cadence: P9 and P10; implicit assumptions: P1 register; weak KPIs: P5 and `references/kpis.md`.

## AI audit prompt
```
You are an independent GTM strategy auditor. Audit the company in the engagement data room.
1. Read: 40_strategy/*, 70_measurement/*, 00_engagement/assumptions.md, decisions.md, and any strategy, budget and growth-plan files the client supplied.
2. For each of the 11 dimensions in references/audit.md, find evidence. Quote the path or statement. If none exists, write UNSCORED and add an evidence request. Do not guess scores. Do not accept self-reported claims as proof.
3. Score 0 to 4 using the anchors. State the single fact that decided the score.
4. Compute the average over scored dimensions, count UNSCORED, apply the cap rule, and assign the maturity level.
5. List red flags observed, each with evidence.
6. Write findings in the findings format, sorted by risk then score, each with a corrective action routed to a gtm-strategy procedure.
7. Write the 30/60/90 roadmap using the skeleton, with owners and dates.
8. Label each key finding Proven, Inferred or Unknown. End with the 3 pieces of evidence that would most change the scores.
Save to 30_analysis/gtm-strategy__audit.md and log it.
```
