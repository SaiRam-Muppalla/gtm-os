---
id: kpi-tree
title: KPI and performance tree
kind: framework
use_when: Build or rationalise a metric hierarchy so every reported KPI traces to one top-level objective, has an owner and cadence, and has leading indicators.
inputs: [top-level objective, current metric list, lagging vs leading classification, stakeholder uses of each metric]
outputs: [KPI tree with owners and cadences, retire list, tracking-gap list, executive KPI set]
related: [value-driver-tree, funnel-analysis, analytics-roi, kpi-scorecard]
notion_ids: [MCK-FR-020]
---

# KPI and performance tree

## Purpose
Organise strategic, operational and leading indicators into one hierarchy so reporting shows what matters, early warnings exist, and unreferenced metrics are retired. A value driver tree explains the arithmetic of one financial outcome; a KPI tree governs the whole metric set.

## When not to use
- To decompose a single financial formula: use `value-driver-tree`.
- When there is no agreed objective: set it first (`gtm-strategy`).
- To pick tests or experiments: use `experiment-design`.

## Inputs
1. One top-level objective (for example profitable, predictable pipeline growth). If two compete, build two trees.
2. Current KPI list (dashboards, decks, scorecards) with source and consumer for each.
3. Data availability per metric and definitions in the metric dictionary (`analytics-roi` P2).
4. Audience needs (CEO, CFO, board, team).

## Procedure
1. Confirm the objective and write it as a measurable statement with a time frame.
2. Choose 2 to 4 strategic KPIs that directly indicate progress; one must be a commercial outcome and one an efficiency or quality measure (for example pipeline value and CAC payback).
3. Under each, add the operational KPIs the team controls (volume, conversion, cost, speed, quality); each must have a formula in the dictionary.
4. Add leading indicators (earlier signals). Prove each: compute a lagged correlation over at least 8 periods or mark "candidate".
5. Map every existing metric: KEEP (traces to a node), MOVE (belongs lower), RETIRE (no node), and list GAPS (nodes without a metric).
6. Assign an owner role to every node; cadence by level (strategic monthly or quarterly, operational weekly, leading daily or weekly).
7. Define thresholds and the response when a node turns at risk; link to playbooks.
8. Cap the executive set at 8 to 12 KPIs (default); everything else is drill-down.
9. Define review triggers: strategy change, new channel, definition change, annual health check.
10. Feed the scorecard (`kpi-scorecard`) and dashboard spec.

## Output schema
```markdown
# KPI tree: <objective>
- Objective: <statement>
  - Strategic KPI: <name> [ID] owner, cadence, target, definition link
    - Operational KPI: ... owner, cadence
      - Leading indicator: ... lag evidence (n periods, correlation) | candidate
Retire list: metric, reason
Tracking gaps: node, missing metric, source, effort, owner
Executive set: 8 to 12 KPI IDs
Review triggers and next review date
```

## Interpretation rules
- Read top-down for alignment and bottom-up for early warning.
- A leading indicator that moves with, not before, the KPI is operational, not leading.
- Activity metrics (impressions, followers) appear only as supporting evidence under a commercial KPI.
- A node with an owner but no data source is a tracking gap, not a green light.

## Failure modes
- A tree that lists every metric ever used.
- Ownership assigned only at the top.
- Leading indicators asserted, not tested.
- Never retiring metrics.
- Tree built once, never revisited.
- Definitions differing between tree and dashboard.

## AI execution prompt
```
You are building a KPI and performance tree. Inputs: objective <text>, current metrics <paths>, dictionary <path>. Steps: (1) confirm one objective; (2) select 2 to 4 strategic KPIs with the logic linking each to the objective; (3) add owned operational KPIs; (4) add leading indicators, testing lag with code where history exists, else mark candidate; (5) map each existing metric to a node or RETIRE; (6) list tracking gaps; (7) assign owner roles and cadence per node; (8) propose thresholds; (9) cap the executive set at 12. Never invent current values; write "data not available". Mark new metrics as NEW. Output nested markdown with owner and cadence at every node plus retire and gap lists.
```
