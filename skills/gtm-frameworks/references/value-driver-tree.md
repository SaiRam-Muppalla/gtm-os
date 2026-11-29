---
id: value-driver-tree
title: Value driver tree
kind: framework
use_when: Decide which driver to improve first by decomposing a commercial outcome (pipeline, revenue, CAC, LTV) into owned, measurable drivers and ranking them by leverage, gap and feasibility.
inputs: [top-level outcome metric, current formula, driver data by period, owners, constraints]
outputs: [value driver tree, leverage table, ranked priority drivers, data gaps list]
related: [kpi-tree, funnel-analysis, scenario-planning, resource-allocation, analytics-roi]
notion_ids: [MCK-FR-007]
---

# Value driver tree

## Purpose
Turn a commercial outcome into a mathematical tree of drivers so the team works on the driver with the greatest payoff, not the most visible number. A tree is a model of how value is believed to be created; it is not proof of cause.

## When not to use
- The question is "which metrics should we report": use `kpi-tree`.
- No outcome formula can be written (no data, no logic): run `issue-trees` first.
- The decision is a one-off tactic with no measurable driver.
- Drivers are not independent enough to multiply (for example, volume and conversion that move together by design): use the tree for structure, and test relationships before trusting leverage.

## Inputs
1. Top-level outcome with an exact calculation (for example new revenue per month).
2. Driver values for at least the current period, and ideally 6 prior periods and targets or benchmarks (benchmarks only if sourced).
3. Which drivers the function controls and which belong to sales, product, pricing.
4. Owners and constraints (budget, capacity, contracts).

## Procedure
1. Write the outcome and its formula. Prefer multiplicative or additive identities that are true by definition (for example Revenue = Sessions x Conversion x Order value; Pipeline = Leads x Lead-to-opp rate x Average opportunity value; New customers = Opportunities x Win rate).
2. Decompose level by level. Additive splits for mix (paid + organic + referral); multiplicative splits for rates. Keep each level MECE (`mece`): drivers do not overlap and together reproduce the parent exactly. Check by recomputing the parent from the children.
3. Stop a branch when the next split would not change who acts on it, or data would not exist.
4. Populate current, prior and target values. Missing: write "data not available"; never estimate.
5. Compute leverage per driver (elasticity): the relative change in the outcome for a 10 percent relative change in the driver, others held constant. For a product of drivers, leverage equals the relative change in the driver; for additive drivers, leverage equals the driver's share of the parent times the relative change. Report the result as a relative change in the outcome.
6. Compute gap: (target or best-demonstrated internal level) vs current, relative. Best-demonstrated internal = best of the last 6 periods or best segment, not an external benchmark unless sourced.
7. Score feasibility 1 to 5 (evidence the driver can move: past movement, owner capacity, known fix).
8. Priority score = leverage x gap x feasibility, normalised across drivers (default); list the top 3 to 5. Mark that interaction effects are ignored.
9. Assign an owner role and a test to validate the assumed relationship before big budget moves.
10. Re-run when the mix of channels or products changes materially, and at least quarterly.

Leverage helper (`[CODE]`):
```python
def leverage(drivers: dict, formula, rel_change=0.10):
    base = formula(drivers); out = {}
    for k in drivers:
        d = dict(drivers); d[k] = d[k] * (1 + rel_change)
        out[k] = (formula(d) - base) / base
    return out
# example: formula = lambda d: d["leads"] * d["lead_to_opp"] * d["win_rate"] * d["acv"]
```

## Output schema
```markdown
# Value driver tree: <outcome> (<period>)
Formula: <exact>
- <Outcome>: current <v>, target <v|none>
  - <Driver A> = <sub formula>: current, prior, target, owner, data source
    - <Sub-driver A1>: current, target, leverage (10 percent change -> outcome change), gap, feasibility, score
Ranked priorities: 1..5 with reason
Data gaps: branch, missing field, how to capture
Assumptions: labelled; relationships to test: test idea per top driver
```

## Interpretation rules
- Leverage assumes other drivers stay fixed; adding traffic often lowers conversion. Treat the ranking as where to investigate first.
- High leverage with zero feasibility is a watch item, not a priority.
- A driver with little data cannot rank high on gap; flag it as a measurement priority instead.
- Rate drivers apply across the whole base; volume drivers add only incremental units: say which when comparing.
- Compare unit-economics drivers (churn, margin, payback) with acquisition drivers before pushing volume (`analytics-roi` P4).

## Failure modes
- Decomposing past the point of ownership.
- Treating the formula as causal proof.
- Filling empty branches with invented numbers.
- Ranking on leverage alone.
- Mixing periods or units across branches.
- One-off tree never updated.
- Overlapping branches that double count.

## AI execution prompt
```
You are building a value driver tree. Inputs: outcome <metric>, data files <paths>, owners <list>. Steps: (1) write the exact outcome formula; (2) decompose into MECE drivers until each is measurable and owned, verifying that children reproduce the parent; (3) fill current, prior and target values from the files, writing "data not available" for gaps (never estimate); (4) compute leverage for a 10 percent relative change in each driver with code; (5) compute gap against target or best internal level; (6) ask for or assign feasibility 1 to 5 with a one-line reason; (7) rank by leverage x gap x feasibility and list the top 3 to 5; (8) list assumptions and a validation test per top driver; (9) output the tree as nested markdown. Label every number Proven (from files) or Inferred (assumption). Do not present the ranking as a causal truth.
```
