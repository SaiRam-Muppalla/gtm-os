---
id: executive-report
title: Executive GTM report
kind: template
use_when: Convert detailed performance analysis into a short, commercially framed report with a clear narrative, minimal evidence and an explicit ask for an executive or board audience.
inputs: [performance review, KPI scorecard, audience and time budget, decision or ask, strategic priorities, audience's prior questions]
outputs: [executive report of one page to three pages, appendix, claim-proof map, Q&A prep]
related: [kpi-scorecard, steerco-update, decision-memo, pyramid-principle, analytics-roi]
notion_ids: [MCK-WF-019, MCK-PB-011]
---

# Executive GTM report

## Purpose
Tell an executive what matters, why, and what is being done or asked, in commercial terms and in the time they have. Detailed analysis lives in the performance review; this document distils it without losing accuracy.

## Fields

| Field | Type | Rule |
|---|---|---|
| Audience and time budget | text | Board, CEO, CFO, leadership; minutes available |
| Purpose | enum | Inform, or Decide (state the decision) |
| Bottom line | 1 to 2 sentences | Answer first (`pyramid-principle`): result vs target and prior period in commercial terms |
| Headline points | list, max 5 | Each framed as revenue, cost, margin, risk or growth; each with evidence label |
| What drove it | 1 to 2 sentences per driver | Label Proven, Inferred, Unknown; no causal wording for the latter two |
| Watching | list | Metric, trend, numeric trigger |
| Recommendation and ask | text | Exact decision, approval or resource requested, with justification and cost; or "no decision requested" |
| Visuals | max 3 to 4 | Each with a one-line takeaway and source |
| Risks and open questions | list | Honest gaps, including data limits |
| Next steps | table | Action, owner role, date |
| Appendix | optional | Detail cut from the body |
| Claim-proof map | table | Each number to file and cell |
| Status | enum | drafted, QA-passed, approved, sent (never "sent" unless delivery is confirmed) |

## Completion rules
1. Define audience, time and purpose first; calibrate length (board pack: one page; leadership: up to 3 pages; email: 200 words plus attachment).
2. Lead with the answer; at most 5 headlines; if more seem essential, cut or move to the appendix.
3. Use commercial framing: activity metrics (impressions, clicks) appear only as supporting evidence.
4. Every number appears in the claim-proof map with source file, field and the date of the data freeze; numbers equal the scorecard and dashboard.
5. State the ask plainly with its commercial justification; if evidence is insufficient, say what is needed first.
6. Pre-empt the audience's known questions with a short Q&A; where no good answer exists yet, say so and give the date it will exist.
7. No unsourced benchmarks; a third-party figure needs source, year and "(re-verify before use)".
8. Show ranges for forecasts and label the method; never a single number without its range.
9. Visuals: one message per chart; labeled units; charts rendered and inspected before delivery.
10. Independent check by `qa-red-team` before sending; sending requires `[APPROVAL]`.

## Blank
```markdown
# <Company>: GTM report, <period>
Audience: <> | Time: <min> | Purpose: Inform | Decide: <decision>
**Bottom line:** <1 to 2 sentences, commercial terms, vs target and vs prior>
## Headlines
1. <commercial statement> (Proven|Inferred) | evidence: <KPI IDs>
2.
## What drove it
- <driver> (Proven|Inferred|Unknown): <one sentence>
## Watching
- <metric>: <trend>; escalates if <numeric trigger>
## Recommendation and ask
<exact ask, justification, cost, date needed> | No decision requested
## Evidence
[Visual 1: <takeaway>] [Visual 2: <takeaway>]
## Risks and open questions
## Next steps
| Action | Owner | Date |
## Likely questions
Q: ... A: ...
## Appendix
## Claim-proof map
| Claim | Value | Source file | Field/cell | Data frozen |
```

## Worked example
Illustrative only: fictional company "Fernbridge Analytics", invented numbers and facts.

```markdown
# Fernbridge Analytics: GTM report, March 2026
Audience: CEO and CFO | Time: 10 min | Purpose: Decide: approve a 6-week paid-search holdout test
**Bottom line:** Marketing-sourced pipeline reached 398,500 against a 420,000 target (5.1 percent short, up 3.5 percent on February), but cost to acquire a qualified lead rose to 51 from a 42 target, so payback is lengthening to 13.2 months against a 12-month ceiling.
## Headlines
1. Pipeline is growing but behind plan; the gap is lead cost, not lead volume (Proven) | K-01, K-02
2. Paid search drives the cost increase; whether it also drives pipeline is not yet known because attribution differs by model (Inferred) | K-02, attribution table
3. Payback is the number to watch: 13.2 months vs 12 (Proven; 41 new customers, churn Low sample) | K-04
## What drove it
- Paid search cost per click up while volume flat (Inferred).
## Watching
- Payback: escalates if above 14 months for two periods.
## Recommendation and ask
Approve a 6-week geographic holdout on paid search (cost of withheld spend about 1 week of budget in the test regions; pre-registered decision rule attached). No other budget change requested until the read-out.
## Next steps
| Hold-out design sign-off | Head of Marketing | 2026-04-10 |
```
(The claim-proof map for this example would list each number against `70_measurement/` files.)

## AI fill prompt
```
You are writing an executive report. Inputs: performance review <path>, scorecard <path>, audience <who>, time <minutes>, decision or ask <text or none>, audience's prior questions <list>. Steps: (1) restate audience, time and purpose and set the length; (2) write the bottom line first, in commercial terms, vs target and prior period; (3) select at most 5 headline points, each with an evidence label and KPI IDs; (4) state drivers with Proven, Inferred or Unknown labels and avoid causal words for the last two; (5) list watch items with numeric triggers; (6) state the ask or "no decision requested" with justification and cost; (7) choose at most 4 visuals, render them with code and inspect each, with a one-line takeaway; (8) write likely questions and answers, noting gaps honestly; (9) build the claim-proof map and verify every number equals the scorecard; (10) set status "drafted" and request QA review. Never invent numbers, quotes or benchmarks. Do not send.
```
