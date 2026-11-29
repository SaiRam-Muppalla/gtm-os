---
id: kpi-scorecard
title: GTM KPI scorecard
kind: template
use_when: Report KPIs for a period against target and prior period with consistent definitions, status flags and driver commentary.
inputs: [reporting period, KPI list from the KPI tree, definitions from the metric dictionary, targets, verified actuals, prior-period actuals, directions]
outputs: [populated scorecard table, status counts, commentary for at-risk and off-track KPIs]
related: [kpi-tree, value-driver-tree, executive-report, analytics-roi]
notion_ids: [MCK-TM-010, MCK-DB-001]
---

# GTM KPI scorecard

## Purpose
One recurring table that shows, per KPI, the definition, owner, target, actual, variance to target, prior period, variance to prior, status and a driver comment. It is populated by `analytics-roi` P10, feeds the executive report, and must match the dashboard.

## Fields

| Field | Type | Rule |
|---|---|---|
| Period | text | One period for the whole table (for example 2026-03 or 2026-Q1); state the comparison basis (previous period, same period last year) |
| KPI ID | text | Matches the metric dictionary ID |
| KPI name | text | From the dictionary; unchanged between periods unless version-bumped |
| Definition | text | One line; link to dictionary version |
| Direction | enum | `higher-better` or `lower-better`; required for status logic |
| Owner | role | Accountable role, not a name |
| Target | number or "no target set" | Never blank, never invented |
| Actual | number | From reconciled data; unit stated |
| Variance to target | number and relative | Actual minus target; relative = (actual minus target) / target |
| Prior period actual | number | Same definition; restated if definition changed |
| Variance to prior | number and relative | Actual minus prior; relative on prior |
| Status | enum | on track, at risk, off track, or "no target" |
| Evidence label | enum | Proven (reconciled), Inferred, Unknown |
| Commentary | text | 1 to 2 sentences; mandatory for at risk and off track; driver labelled Proven, Inferred or Unknown |
| N / sample note | text | Required when a ratio rests on a small count |

## Completion rules
1. Confirm one period; all figures from the same cut-off date; note the data freeze date.
2. Take KPIs from the KPI tree executive set (max 12 default). A KPI not in the tree is not added.
3. Definitions come from the dictionary and stay fixed; a change needs a version note and a restated prior period.
4. Target: use the agreed value or "no target set". Status for such rows is "no target" and they are excluded from status counts.
5. Variance formulas: abs = actual - target; rel = (actual - target) / target. Same for prior. For rates stored as percentages, report the difference in percentage points and the relative change separately.
6. Status default rule (override per KPI and state it): adverse variance means unfavourable by direction. Favourable or within 5 percent of target: on track. Unfavourable between 5 and 15 percent: at risk. Unfavourable beyond 15 percent: off track. Exactly on a boundary takes the milder status (default).
7. Commentary: name the driver and its label; if unknown, write "driver not yet identified" rather than guess; point to the performance review section.
8. Add the trend: status over the last 3 periods (for example G, G, A). Treat a single movement inside the normal range (see `analytics-roi/references/kpis.md` section 5) as noise.
9. Reconcile: scorecard values equal the dashboard and the executive report; mismatch blocks release.
10. Order KPIs by the tree (strategic first), not alphabetically.

Status function (`[CODE]`):
```python
def status(actual, target, direction, on=0.05, risk=0.15):
    if target in (None, 0): return "no target"
    rel = (actual - target) / target
    adverse = -rel if direction == "higher-better" else rel
    if adverse <= on: return "on track"
    return "at risk" if adverse <= risk else "off track"
```

## Blank
```markdown
# KPI scorecard: <period> (comparison: <basis>; data frozen <date>)
| KPI ID | KPI | Definition (v) | Dir | Owner | Target | Actual | Var to target | Prior | Var to prior | Status | Trend (3 periods) | Label | Commentary |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |
Counts: on track <n> | at risk <n> | off track <n> | no target <n>
Definition changes this period: <none | list with version>
Data issues: <link to data-quality log>
```

## Worked example
Illustrative only: fictional company "Fernbridge Analytics", period 2026-03, comparison previous month, invented values.

| KPI ID | KPI | Dir | Owner | Target | Actual | Var to target | Prior | Var to prior | Status | Commentary |
|---|---|---|---|---|---|---|---|---|---|---|
| K-01 | Marketing-sourced pipeline created | higher-better | Head of Marketing | 420,000 | 398,500 | -21,500 (-5.1 percent) | 385,000 | +13,500 (+3.5 percent) | at risk | Short of target, ahead of prior month; webinar-sourced opportunities rose (Inferred; cohort check pending). |
| K-02 | Cost per qualified lead | lower-better | Demand Generation Lead | 42 | 51 | +9 (+21.4 percent) | 44 | +7 (+15.9 percent) | off track | Paid search cost per click up while qualified-lead volume flat (Inferred; auction data supplied by channel owner). |
| K-03 | Lead-to-opportunity rate | higher-better | Revenue Operations | 0.22 | 0.21 | -0.01 (-4.5 percent) | 0.20 | +0.01 (+5.0 percent) | on track | Within normal variation of the last 8 months. |
| K-04 | CAC payback (months, fully loaded) | lower-better | Finance Partner | 12.0 | 13.2 | +1.2 (+10.0 percent) | 12.8 | +0.4 (+3.1 percent) | at risk | Driven by K-02; sample 41 new customers (Proven count, churn Low sample). |
Counts: on track 1 | at risk 2 | off track 1.

## AI fill prompt
```
You are populating the GTM KPI scorecard. Inputs: period, KPI tree executive set, dictionary, targets, actuals and prior actuals from reconciled files. Rules: do not invent any value; mark missing as "not available" and stop on unreconciled data. Compute variances and statuses with code using the default rule (5 and 15 percent, direction-aware) unless the user set others. Write commentary only for at-risk and off-track rows, name the driver with a Proven, Inferred or Unknown label, and say "driver not yet identified" when unknown. Add the 3-period trend and the status counts. Output the table in the Blank format exactly, then list data issues and definition changes.
```
