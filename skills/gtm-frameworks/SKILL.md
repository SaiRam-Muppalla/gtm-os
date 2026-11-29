---
name: gtm-frameworks
description: >-
  Library of executable GTM and consulting method cards (MECE, issue trees, hypotheses, TAM/SAM/SOM, Five Forces, PESTLE, JTBD, SWOT, journey mapping, funnel analysis, experiment design, value driver and KPI trees, scenario planning, 7S, root cause, resource allocation, ICP fit and intent scoring, MEDDPICC, buying committee mapping, value-based pricing, pyramid principle). Load a card when a skill names it or when a problem needs structured analysis; each card has a procedure, output schema and copy-ready prompt.
metadata:
  version: "1.0.0"
  modes: "consult, execute"
---

# GTM framework library

Mission: Give every skill the same rigorous, executable methods. Load only the card you need.

## How to use
1. Pick a card by the decision it informs (the `use_when` column).
2. Gather the card's inputs. If one is missing, ask or label an assumption, per `gtm-os/references/protocols/evidence-and-claims.md`.
3. Run the card's Procedure step by step and fill its Output schema exactly.
4. Apply its Interpretation rules and check its Failure modes before using the result.
5. To delegate, pass the card's AI execution prompt to a subagent along with the inputs and the output path.

## Index (27)
| id | Title | Use when | Related |
|---|---|---|---|
| `buying-committee-mapping` | Buying committee mapping | Identify who is involved in a B2B purchase decision, their roles, stances and influence, and plan multi-threaded engagement. | meddpicc, icp-fit-scoring, account-research-prospecting, sales-execution, buyer-persona |
| `competitive-benchmarking` | Competitive benchmarking | Compare your offer against a defined competitor set on weighted, buyer-relevant dimensions with evidence grades, to drive positioning, pricing and product decisions. | five-forces, swot, jobs-to-be-done, competitive-analysis, market-intelligence |
| `customer-journey-mapping` | Customer journey mapping (evidence-labelled, metric-linked) | Find where in one segment's relationship with the company conversion, activation, retention or expansion is lost, and what to fix first. | experiment-design, funnel-analysis, jobs-to-be-done, conversion-retention, customer-research, lifecycle-program |
| `experiment-design` | Experiment design (hypothesis, power, decision rule, guardrails) | Decide whether a change to a message, creative, page, offer, channel or targeting works before committing budget or rolling out. | customer-journey-mapping, funnel-analysis, conversion-retention, campaigns-launches, experiment-brief, hypothesis-driven |
| `five-forces` | Five Forces market structure | Judge how structurally attractive a market is, explain pricing and margin pressure, or test whether a segment is worth entering. | pestle, competitive-benchmarking, tam-sam-som, issue-trees, market-intelligence |
| `funnel-analysis` | Funnel analysis (stage conversion diagnosis) | Pipeline or lead volume is below target and you must find which stage, channel or segment is losing the most output before choosing a fix. | demand-generation, conversion-retention, analytics-roi, kpi-tree, root-cause-analysis, experiment-design, intent-signal-scoring, customer-journey-mapping |
| `growth-opportunity-mapping` | Growth opportunity mapping | A complete, unranked list of growth options is needed before prioritization, with special attention to retention and expansion. | three-horizons, prioritization-matrices, mece, kpi-tree, gtm-strategy |
| `hypothesis-driven` | Hypothesis-driven problem solving | A decision or diagnosis is needed under time pressure and analysis must be aimed at the evidence that could change the answer. | mece, issue-trees, experiment-design, prioritization-matrices, gtm-strategy |
| `icp-fit-scoring` | ICP fit scoring | Decide how well an account or person matches the ideal customer profile and assign a fit score and tier before spending research or outreach effort. | intent-signal-scoring, buying-committee-mapping, account-research-prospecting, icp, customer-research |
| `intent-signal-scoring` | Intent signal scoring | Decide how strongly and how recently an account shows buying intent and combine it with ICP fit to prioritise who to contact now. | icp-fit-scoring, account-research-prospecting, outbound-sequences, funnel-analysis |
| `issue-trees` | Issue trees | A question is too broad to research directly and must be split into independently answerable sub-questions before any data is gathered. | mece, hypothesis-driven, tam-sam-som, five-forces, pestle, competitive-benchmarking, market-intelligence |
| `jobs-to-be-done` | Jobs-to-be-Done (JTBD) | Decide what customers are really trying to achieve, why they switch, and which segments share a job, before writing an ICP, positioning or product priorities. | customer-research, positioning-messaging, icp-fit-scoring, customer-journey-mapping, buyer-persona, icp |
| `kpi-tree` | KPI and performance tree | Build or rationalise a metric hierarchy so every reported KPI traces to one top-level objective, has an owner and cadence, and has leading indicators. | value-driver-tree, funnel-analysis, analytics-roi, kpi-scorecard |
| `mece` | MECE problem structuring | A broad GTM question (where to grow, why a metric moved, which segments exist) must be split into non-overlapping, complete branches before analysis. | hypothesis-driven, issue-trees, growth-opportunity-mapping, prioritization-matrices, gtm-strategy |
| `meddpicc` | MEDDPICC qualification | Qualify a B2B opportunity with evidence, expose gaps, and decide stage progression and forecast category. | buying-committee-mapping, value-based-pricing, sales-execution, discovery-call-notes, mutual-action-plan |
| `pestle` | PESTLE external scan | Scan political, economic, social, technological, legal and environmental forces to find the few external shifts that change demand, cost, risk or timing for a GTM decision. | five-forces, scenario-planning, issue-trees, tam-sam-som, market-intelligence |
| `prioritization-matrices` | Strategic prioritization matrices | There are more options (opportunities, segments, initiatives, budget requests) than capacity, and the choice must be transparent and repeatable. | growth-opportunity-mapping, three-horizons, mece, resource-allocation, scenario-planning, gtm-strategy |
| `pyramid-principle` | Pyramid principle (answer-first, SCQA, MECE grouping, so-what test) | Structuring any recommendation, memo, readout or steerco update so the decision-maker gets the answer first and can check the logic underneath it. | mece, issue-trees, hypothesis-driven, engagement-lifecycle, decision-memo, steerco-update, executive-report |
| `resource-allocation` | Resource allocation analysis (budget, time, headcount vs impact) | Decide where to add, reduce or hold budget, effort or headcount across GTM activities by comparing resource committed with impact produced, subject to constraints and capacity. | seven-s, root-cause-analysis, value-driver-tree, scenario-planning, analytics-roi, marketing-budget |
| `root-cause-analysis` | Root cause analysis (5 whys and fishbone) | A specific operational problem recurs and the fix must target the cause that stops recurrence, not the visible symptom. | seven-s, resource-allocation, hypothesis-driven, issue-trees, gtm-operations |
| `scenario-planning` | Scenario planning | Stress-test a GTM budget, forecast or target set against 3 to 4 distinct futures and separate no-regrets actions from contingent bets with monitoring triggers. | value-driver-tree, kpi-tree, hypothesis-driven, three-horizons, analytics-roi |
| `seven-s` | 7S alignment check for a GTM operating model | Check whether strategy, structure, systems, shared values, staff, skills and style of a GTM function reinforce each other, before or after a change such as growth, a new tool or a restructure. | root-cause-analysis, resource-allocation, gtm-operations, mece |
| `swot` | SWOT analysis (input to positioning) | Take an honest inventory of internal strengths and weaknesses and external opportunities and threats to find candidate points of difference, before drafting positioning or reviewing messaging. | positioning-messaging, market-intelligence, mece, competitive-benchmarking, five-forces, pestle, positioning |
| `tam-sam-som` | TAM / SAM / SOM market sizing (bottom-up first, triangulated) | Quantify market size and obtainable revenue to set targets, justify investment or compare segments, with explicit formulas, a variance check and a confidence label per number. | issue-trees, five-forces, competitive-benchmarking, market-research, market-intelligence, scenario-planning |
| `three-horizons` | Three horizons of growth | A growth plan or budget must balance defending proven revenue, building emerging bets and seeding uncertain options. | growth-opportunity-mapping, prioritization-matrices, resource-allocation, scenario-planning, gtm-strategy |
| `value-based-pricing` | Value-based pricing | Set or defend a deal-level price from the value delivered to the buyer rather than from cost or competitor price alone, within guardrails that require human approval. | meddpicc, proposal, mutual-action-plan, sales-execution, pricing-strategy |
| `value-driver-tree` | Value driver tree | Decide which driver to improve first by decomposing a commercial outcome (pipeline, revenue, CAC, LTV) into owned, measurable drivers and ranking them by leverage, gap and feasibility. | kpi-tree, funnel-analysis, scenario-planning, resource-allocation, analytics-roi |

Files live in `references/<id>.md`. This index is generated by `scripts/build_indexes.py`, so don't edit it by hand.
