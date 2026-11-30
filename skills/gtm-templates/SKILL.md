---
name: gtm-templates
description: >-
  Library of output templates for GTM deliverables: engagement charter, workplan, steerco update, decision memo, hypothesis tracker, marketing strategy, budget, market research, competitive analysis, ICP, persona, positioning, messaging architecture, content calendar, lead funnel, campaign plan, experiment brief, lifecycle program, KPI scorecard, executive report, account plan, discovery notes, proposal, mutual action plan, outbound sequence, battlecard, LinkedIn post brief and connection note. Load when producing that deliverable.
metadata:
  version: "1.0.0"
  modes: "consult, execute"
---

# GTM template library

Mission: Every deliverable has one canonical shape, so outputs are consistent, comparable and machine-checkable.

## How to use
1. Use the template the producing skill names. Don't invent a new shape.
2. Fill every field by its rule. Mark unknowns `TODO:` along with the question that resolves them, and never invent values.
3. Keep the worked examples as illustrations only. Never copy their numbers.
4. Save the result at the path the producing skill's Deliverables table names (default `<skill>__<template-id>.md` only when the skill names none).

## Index (28)
| id | Title | Use when | Related |
|---|---|---|---|
| `account-plan` | Account plan | Plan the pursuit of one Tier 1 account or a strategic customer: situation, committee, hypotheses, actions and risks. | buying-committee-mapping, meddpicc, account-research-prospecting, sales-execution, mutual-action-plan |
| `battlecard` | Battlecard | Prepare the human closer and agent drafts to compete against a named alternative with accurate, sourced comparisons. | competitive-analysis, competitive-benchmarking, objection-handling, sales-execution |
| `buyer-persona` | Buyer persona card (committee role) | Document one buying-committee role so copy, outbound and sales know their decision rights, metrics, objections and language. | customer-research, buying-committee-mapping, icp, messaging-architecture, jobs-to-be-done |
| `campaign-plan` | Campaign plan | Record one bounded multi-channel campaign or launch in a single standard document that briefs every channel from one source. | campaigns-launches, experiment-brief, messaging-architecture, content-calendar, kpi-scorecard |
| `competitive-analysis` | Competitive analysis record | Record a competitor benchmark, monitoring plan and change log so the analysis can be compared across cycles. | competitive-benchmarking, five-forces, swot, market-research, market-intelligence |
| `connection-note` | LinkedIn connection note | Draft, QA and record one personalised LinkedIn connection note (200 characters) so it can be approved and sent by a human, one at a time. | linkedin-prospecting, outbound-sequences, account-research-prospecting, icp, messaging-architecture |
| `content-calendar` | Content calendar (editorial operations record) | A content strategy or POV plan is approved and every piece must be tracked from idea to performance review with owners, dates, repurposing and distribution. | content-thought-leadership, linkedin-content-engine, campaigns-launches, lead-funnel |
| `decision-memo` | Decision memo (options, scored trade-offs, recommendation) | Whenever the client must choose between strategic options, approve a change of direction, or decide scale versus kill; mandatory in Phase 2 of an engagement. | engagement-lifecycle, pyramid-principle, prioritization-matrices, scenario-planning, value-driver-tree, steerco-update |
| `discovery-call-notes` | Discovery call notes | Prepare for and record a discovery call so evidence is tagged and MEDDPICC gaps and next steps are explicit. | meddpicc, buying-committee-mapping, sales-execution, account-plan |
| `engagement-charter` | Engagement charter | Phase 0 of every GTM engagement, to fix the objective, metrics, scope, constraints, approver and rules before diagnosis starts. | engagement-lifecycle, workplan, hypothesis-tracker, steerco-update, decision-memo, gtm-diagnostic |
| `executive-report` | Executive GTM report | Convert detailed performance analysis into a short, commercially framed report with a clear narrative, minimal evidence and an explicit ask for an executive or board audience. | kpi-scorecard, steerco-update, decision-memo, pyramid-principle, analytics-roi |
| `experiment-brief` | Experiment brief | Hand one test (message, creative, page, offer, channel, lifecycle step) to whoever sets it up, with the decision rule fixed before launch. | experiment-design, campaign-plan, lifecycle-program, conversion-retention, campaigns-launches |
| `hypothesis-tracker` | Hypothesis tracker | Phase 1 of an engagement and every later phase, to record the 3–7 testable hypotheses, their pre-set thresholds, the analysis that tests each, and their verdicts. | engagement-lifecycle, hypothesis-driven, issue-trees, mece, gtm-diagnostic, decision-memo |
| `icp` | Ideal customer profile (evidence-weighted) | Record the validated ICP as one canonical, machine-usable file that scoring, prospecting, outbound and messaging all read. | customer-research, icp-fit-scoring, buying-committee-mapping, intent-signal-scoring, jobs-to-be-done, buyer-persona |
| `kpi-scorecard` | GTM KPI scorecard | Report KPIs for a period against target and prior period with consistent definitions, status flags and driver commentary. | kpi-tree, value-driver-tree, executive-report, analytics-roi |
| `lead-funnel` | Lead funnel specification (one funnel per record) | A lead capture-to-handoff funnel is designed, rebuilt or handed over, and its definitions, scoring, SLAs and expected rates must be recorded in one place. | demand-generation, lead-scoring, funnel-analysis, conversion-retention, content-calendar, intent-signal-scoring |
| `lifecycle-program` | Lifecycle program | Record the stage structure, triggers, messages, transitions and measures of a lifecycle communication programme for one segment. | conversion-retention, customer-journey-mapping, experiment-brief, campaign-plan, outbound-sequences |
| `linkedin-post-brief` | LinkedIn post brief | Brief one LinkedIn post (text, image or carousel) so two independent writers and a judge can draft it from the same facts and the approver can check it. | linkedin-content-engine, linkedin-presence, content-calendar, experiment-brief, content-thought-leadership |
| `market-research` | Market research record | Record a market sizing and trend study in a form that can be reviewed, challenged, refreshed and handed to the next skill. | tam-sam-som, pestle, five-forces, competitive-analysis, market-intelligence |
| `marketing-budget` | Marketing budget and forecast | Recording a budget allocation with fixed and discretionary spend, contingency, reallocation triggers and a range forecast. | gtm-strategy, prioritization-matrices, resource-allocation, scenario-planning, marketing-strategy |
| `marketing-strategy` | Marketing and GTM strategy document | Recording a complete GTM strategy for a planning period, covering goals, segments, beachhead, motion, positioning, objectives, priorities, risks. | gtm-strategy, mece, hypothesis-driven, kpi-tree, marketing-budget, positioning, icp |
| `messaging-architecture` | Messaging architecture and matrix | Turn approved positioning into a master narrative, 3 to 5 pillars, proof, and a pillar to persona to proof to objection matrix that all channels reuse. | positioning-messaging, positioning, buyer-persona, outbound-sequence, linkedin-post-brief, battlecard |
| `mutual-action-plan` | Mutual action plan | Align buyer and seller on dated steps from evaluation to decision, signature and go-live, co-created with the champion. | meddpicc, proposal, buying-committee-mapping, sales-execution |
| `outbound-sequence` | Outbound sequence | Specify a multi-touch, multi-channel outreach cadence for one segment, with copy, exit rules, tests and compliance basis, for QA and approval. | outbound-sequences, account-research-prospecting, connection-note, experiment-brief |
| `positioning` | Positioning record | Record approved positioning in one canonical file that messaging, sales and content read, built from competitive alternatives, unique capabilities, value, best-fit customers and category. | positioning-messaging, messaging-architecture, swot, icp, competitive-benchmarking, battlecard |
| `proposal` | Proposal | Draft a buyer-facing proposal after discovery and solution validation, for human approval before sending. | value-based-pricing, meddpicc, mutual-action-plan, sales-execution |
| `steerco-update` | Fortnightly steerco update | Every two weeks during Phases 4–5 of an engagement, to give the sponsor the state of play, the decisions needed and the scale/iterate/kill calls on one page. | engagement-lifecycle, workplan, kpi-scorecard, decision-memo, executive-report, pyramid-principle |
| `workplan` | Engagement workplan (workstreams, owners, 10/30/60/90 timeline, gates) | Phase 3 of a GTM engagement, to turn the chosen strategy option into owned, dated, gated workstreams the approver signs once. | engagement-lifecycle, engagement-charter, decision-memo, steerco-update, multi-agent-team, kpi-scorecard |

Files live in `references/<id>.md`. This index is generated by `scripts/build_indexes.py`, so don't edit it by hand.
