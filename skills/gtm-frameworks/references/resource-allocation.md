---
id: resource-allocation
title: Resource allocation analysis (budget, time, headcount vs impact)
kind: framework
use_when: Decide where to add, reduce or hold budget, effort or headcount across GTM activities by comparing resource committed with impact produced, subject to constraints and capacity.
inputs: [activities and channels, resource per activity, impact evidence, constraints, capacity data, growth plan]
outputs: [allocation table, over- and under-resourced list, staged reallocation, measurement gaps, capacity implications]
related: [seven-s, root-cause-analysis, value-driver-tree, scenario-planning, analytics-roi, marketing-budget]
notion_ids: [MCK-FR-019]
---

# Resource allocation analysis

## Purpose
Make the distribution of money, time and people visible and deliberate. Origin: operations, portfolio management and impact-effort prioritisation practice; not a consulting-firm method.

## When not to use
- A specific recurring process failure: `root-cause-analysis`.
- Whole-model coherence: `seven-s`.
- Choosing growth opportunities: `growth-opportunity-mapping` or `prioritization-matrices`.
- Impact data does not exist at all: first fix measurement (`analytics-roi`) or run on labelled judgement with a "directional only" stamp.

## Inputs
1. Activities and channels in scope (content, paid, events, email, outbound, partnerships, brand, tooling, operations).
2. For each: budget, hours per week, headcount, over the same period.
3. For each: impact in tracked terms (pipeline, customers, CAC, payback, retention) from `analytics-roi`, or a labelled qualitative judgement.
4. Constraints: contracts, minimum viable spend, ramp-up and ramp-down lag, non-movable headcount, strategic must-haves (compliance, brand).
5. Growth plan and capacity (from `gtm-operations` P5).

## Procedure
1. List every activity receiving resource; include internal work (reporting, admin) as activities.
2. Record resource committed as share of total in each currency (money, hours, heads); use the same period for all.
3. Record impact on a common basis: marginal or average return (pipeline or gross profit per unit of spend or hour); mark Measured, Judgement, or Unmeasured. Unmeasured is not low value.
4. Plot resource share against impact share; compute a proportionality ratio = impact share / resource share (use only where impact is Measured; sample size shown).
5. Classify: over-resourced (ratio well below 1 with enough sample), under-resourced (ratio well above 1 and not saturated), proportionate, unmeasured. Check saturation: does marginal return fall as spend rises (response curve from tests or MMM)? Average return is not marginal return.
6. Ask whether any low-impact activity is kept deliberately; keep it labelled strategic, with a review date.
7. Apply constraints and ramp lags; compute feasible moves.
8. Propose a staged reallocation: what, how much, over what time (default no more than one quarter of an activity's budget per cycle), with a rollback trigger and the metric that confirms it.
9. For headcount, run capacity (`gtm-operations/references/governance.md` section 7): decision order remove, simplify, automate, reassign, hire.
10. List measurement gaps with the cheapest way to start measuring; schedule re-run each quarter or budget cycle.

## Output schema
```markdown
# Resource allocation: <scope> (<period>)
| Activity | Budget share | Hours share | Headcount | Impact metric | Impact share | Ratio | Evidence (Measured/Judgement/Unmeasured, n) | Constraint | Class |
Over-resourced: activity, reasoning, feasible move
Under-resourced: activity, reasoning, saturation check
Recommended reallocation: from, to, amount, timing, rollback trigger, confirming metric
Capacity implications:
Measurement gaps: activity, proposed measure, owner
Assumptions and strategic holds:
```

## Interpretation rules
- Output is a hypothesis for reallocation, not an instruction; weak or qualitative impact data means "directional".
- Compare activities over equal periods and lags (channel with 90-day cycle vs one with 7-day).
- Brand and long-cycle investments need a different test (holdout, lift) before a cut.
- Reallocate gradually; re-measure before the next move.

## Failure modes
- Treating unmeasured as low value.
- Immediate wholesale reallocation.
- Ignoring contracts and ramp lags.
- Comparing unequal periods.
- Using average return where saturation applies.
- One-off analysis, never repeated.

## AI execution prompt
```
You are running a resource allocation analysis (operations and portfolio method; not a consulting-firm method). Ask for activities, resource per activity (money, hours, heads) over one common period, impact evidence (or labelled judgement), constraints and ramp lags. Then: (1) build the allocation table with shares; (2) mark each impact as Measured, Judgement or Unmeasured with sample size; (3) compute impact share / resource share only for Measured rows; (4) classify over-resourced, under-resourced, proportionate, unmeasured, checking saturation; (5) ask if any low-impact activity is held on purpose and record it; (6) apply constraints; (7) propose a staged reallocation (what, how much, when, rollback trigger, confirming metric; default no more than one quarter of any activity's budget per cycle); (8) list measurement gaps with a cheap way to close each. Never invent figures; use only user-supplied numbers or labelled ranges the user agreed to. Output: Allocation Summary, Over-Resourced, Under-Resourced, Recommended Reallocation, Measurement Gaps.
```
