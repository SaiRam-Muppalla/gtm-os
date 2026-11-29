---
id: scenario-planning
title: Scenario planning
kind: framework
use_when: Stress-test a GTM budget, forecast or target set against 3 to 4 distinct futures and separate no-regrets actions from contingent bets with monitoring triggers.
inputs: [planning question and horizon, baseline spend and funnel data, critical uncertainties, leading indicators]
outputs: [named scenarios, per-scenario forecast table, no-regrets and contingent actions, trigger and monitoring plan]
related: [value-driver-tree, kpi-tree, hypothesis-driven, three-horizons, analytics-roi]
notion_ids: [MCK-FR-017]
---

# Scenario planning

## Purpose
Replace a single fragile forecast with a few internally consistent futures, so the plan holds up under uncertainty and leadership knows what to commit to now, what to hold as option value, and which signals decide. Origin: general corporate planning practice (Shell planning in the early 1970s, building on earlier scenario work); not a consulting-firm method.

## When not to use
- The uncertainty is a parameter you can estimate with data: use a sensitivity table on the driver model.
- Best case vs worst case of one model: that is sensitivity analysis, not scenarios.
- No decision depends on the answer.
- The team cannot name leading indicators (fix measurement first).

## Inputs
1. Planning question and horizon (for example "budget and channel mix for the next two quarters").
2. Baseline: spend, channel mix, funnel rates, capacity, current forecast (from `analytics-roi` P8).
3. Candidate uncertainties (demand, competitor action, platform or privacy change, cost inflation, sales capacity, regulation, a key account or partner).
4. Any early indicators and their data sources.

## Procedure
1. Fix the decision: what choice will this inform and by when.
2. List uncertainties; keep the 2 or 3 that are both highly uncertain and high impact. Cut the rest to assumptions. Push back on more than 3.
3. Give each uncertainty 2 or 3 distinct states.
4. Combine into 3 to 4 named scenarios; drop incoherent combinations; keep one labelled Base. Write 2 to 4 sentences per scenario, a story not a number.
5. Translate each scenario into driver settings (conversion, CPQL change, cycle length, churn, capacity, win rate) with a reason from the narrative, using `value-driver-tree`. Do not scale a base forecast by a flat multiplier.
6. Run the model per scenario: pipeline, revenue, spend needed, efficiency (CAC, payback). Use `[CODE]`; keep the model file.
7. Find no-regrets actions (positive or acceptable in all scenarios) and contingent actions (only in one). Add cost of waiting and cost of being wrong.
8. Define 2 to 4 leading indicators with numeric triggers, data source, owner, check cadence (default monthly), and the pre-agreed response when a trigger fires.
9. Stage commitments: commit now only to no-regrets; release contingent spend on trigger.
10. Review cadence and next date; record the scenarios in `70_measurement/analytics-roi__scenarios.md`.

## Output schema
```markdown
# Scenarios: <question> (<horizon>)
Decision and date:
| Scenario | Story (2-4 sentences) | Uncertainty states | Key driver settings |
Forecast table: | Scenario | Pipeline | Revenue | Spend | CAC | Payback | Notes |
No-regrets actions: action, why robust, cost, owner, date
Contingent actions: scenario, action, trigger, release amount, owner
Leading indicators: indicator, source, trigger threshold, cadence, owner, response
Assumptions (labelled) and what would invalidate the scenario set
Next review:
```

## Interpretation rules
- Scenarios are not probabilities; assign weights only with a statistical basis, and say so.
- If asked for one budget number, give the Base labelled as such with the range beside it.
- A scenario that changes no decision is dropped or merged.
- A trigger must be observable before the money is spent; otherwise it is hindsight.
- Confirm that no-regrets are truly robust by testing them against each scenario table.

## Failure modes
- More than 4 scenarios; unmanageable.
- Treating Base as the real forecast and the rest as decoration.
- High/low versions of one model sold as scenarios.
- Triggers without thresholds or owners.
- Skipping the no-regrets vs contingent split.
- Scenario narratives disconnected from driver settings.

## AI execution prompt
```
You are running a scenario planning exercise. Origin note if asked: general corporate planning practice, not a consulting-firm method. Inputs: question <q>, horizon <h>, baseline files <paths>. Steps: (1) restate the decision and date; (2) propose candidate uncertainties, then select at most 3 with a one-line reason each; (3) define states; (4) form 3 to 4 coherent, named scenarios (one Base) with 2 to 4 sentence stories; (5) set driver settings per scenario with the narrative reason and run the driver model with code, never a flat multiplier; (6) output the per-scenario forecast table; (7) list no-regrets and contingent actions and test each against every scenario; (8) define 2 to 4 leading indicators with numeric triggers, sources, owners, cadence and responses; (9) list assumptions and what would invalidate the set. Never output one blended forecast. If a single number is demanded, give Base plus the range. Label inferences as Inferred.
```
