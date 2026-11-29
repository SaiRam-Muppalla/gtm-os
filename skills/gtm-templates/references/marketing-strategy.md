---
id: marketing-strategy
title: Marketing and GTM strategy document
kind: template
use_when: Recording a complete GTM strategy for a planning period, covering goals, segments, beachhead, motion, positioning, objectives, priorities, risks.
inputs: [business goals, segment structure, beachhead decision, motion selection, positioning, KPI tree, backlog, assumptions]
outputs: [signed strategy document at 40_strategy/gtm-strategy__strategy-document.md]
related: [gtm-strategy, mece, hypothesis-driven, kpi-tree, marketing-budget, positioning, icp]
notion_ids: [MCK-TM-001]
---

# Marketing and GTM strategy document

## Purpose
Single reference for what the company will do in the planning period, why, and what it will not do. Filled by `gtm-strategy` P7. Fill fields in order; later fields depend on earlier ones. Never leave a field blank: write a labelled assumption or `Unknown` plus the data request.

## Fields
| Field | Type | Rule |
|---|---|---|
| Summary (answer first) | 5 to 8 lines | Recommendation, three reasons, what we will not do, the single biggest risk |
| Business overview | text | What it sells, to whom, how it earns; client-stated |
| Planning horizon and dates | text | Start, end, review dates |
| Business goals | list, 1 to 3 | Measurable; client-stated; each has an ID (BG1...) |
| Evidence base | table | Source, date, label (Proven, Inferred, Unknown) |
| Segment structure | tree | MECE; overlap and gap tests passed |
| Beachhead segment | text + table | Chosen segment, scores, rejected alternatives with reasons |
| GTM motion | text | Primary, runner-up, switch trigger, five drivers |
| Positioning | one sentence per segment | For [segment], [company] is the [category] that [benefit], unlike [alternative], because [reason to believe]; from `positioning-messaging` or labelled DRAFT |
| Objectives | table, 3 to 5 | Outcome, metric, baseline, range target, date, owner, goal ID |
| KPI tree link | path | `70_measurement/gtm-strategy__objective-kpi-tree.md` |
| Growth priorities | table | Horizon, lens, score, decision (pursue, test, park) |
| Focus, maintain, stop, will-not-do | four lists | At least one stop and one will-not-do |
| Budget summary | table | Total, fixed, discretionary, contingency; link to budget file |
| 90-day plan link | path | `40_strategy/gtm-strategy__90-day-plan.md` |
| Assumptions | table | ID, statement, owner, verification task, due |
| Risks | table | Risk, early-warning signal, owner, response |
| Open questions | 3 to 5 | Each with who decides and by when |
| Decision log and sign-off | table | Decision, date, approver, status |

## Completion rules
- Every objective maps to a goal ID; every priority maps to an objective.
- Every number is client-supplied, computed, or labelled `ASSUMPTION`; no unsourced benchmarks.
- Positioning is one sentence per segment; objectives are outcomes, not activities.
- State the planned review date and the evidence that would trigger an earlier review.
- Mark `DRAFT-LOW-EVIDENCE` if the evidence base lacks market or customer research.

## Blank
```markdown
# GTM strategy: <company>, <horizon>
Status: drafted | Approved by <name> on <date>
## Summary
## Business overview
## Planning horizon and dates
## Business goals
| ID | Goal | Metric | Target | Source |
## Evidence base
| Source | Date | Label |
## Segment structure
## Beachhead segment
| Segment | Score | Evidence | Decision (chosen or rejected, reason) |
## GTM motion
Primary: | Runner-up: | Switch trigger: | Drivers: ACV, time-to-value, buyers, assets, cycle vs runway
## Positioning
## Objectives
| ID | Goal ID | Outcome | Metric and formula | Baseline | Target (low/base/high) | Date | Owner |
## KPI tree link
## Growth priorities
## Focus / Maintain / Stop / Will not do
## Budget summary
## 90-day plan link
## Assumptions
| ID | Statement | Owner | Verify by | Due |
## Risks
| Risk | Early-warning signal | Owner | Response |
## Open questions
## Decision log and sign-off
```

## Worked example
Illustrative (fictional company "Larkspur Ledger", invented):
- Summary: Win finance leads at 20 to 100 person logistics firms through a product-led trial with assisted onboarding. Reasons: documented pain at month-end close, trial time-to-value inside one day, no sales hire affordable. Will not do: enterprise outbound, paid brand campaigns. Biggest risk: activation depends on one integration.
- Goals: BG1 grow ARR to a client-set target [placeholder]; BG2 reduce churn.
- Beachhead: logistics finance leads scored above retail and construction on pain and reachability; construction rejected: no reachable list.
- Motion: product-led primary, sales-assist runner-up; switch if activation stays under the floor for 6 weeks.
- Objective O1 (BG1): trial-to-paid in the segment from [baseline placeholder] to a range by day 90, owner Head of Growth.
- Stop: generic webinars. Will-not-do: custom builds for single prospects.

## AI fill prompt
```
Fill the GTM strategy template for {{company}} from the artifacts in 30_analysis, 40_strategy and 70_measurement. Go field by field in order. For each field, quote the source artifact; if none exists, write Unknown with the data request or a labelled ASSUMPTION with a verification task. Do not invent figures, benchmarks, competitors or traction. At the end, check: every objective maps to a goal; every priority maps to an objective; at least one stop and one will-not-do exist; summary stands alone. List 3 to 5 open questions.
```
