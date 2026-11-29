---
id: prioritization-matrices
title: Strategic prioritization matrices
kind: framework
use_when: There are more options (opportunities, segments, initiatives, budget requests) than capacity, and the choice must be transparent and repeatable.
inputs: [option list, criteria with definitions, scales, weights, non-negotiables, capacity, risk appetite]
outputs: [scored table, quadrant or rank, sensitivity result, pursue/test/park decision, rationale per item]
related: [growth-opportunity-mapping, three-horizons, mece, resource-allocation, scenario-planning, gtm-strategy]
notion_ids: [MCK-FR-008]
---

# Strategic prioritization matrices

## Purpose
Compare options on explicit criteria so the choice is visible and challengeable. Three tools: (A) impact versus effort 2x2 for quick triage; (B) ICE-style score, `impact × confidence ÷ effort`, for backlog sorting; (C) weighted criteria scoring for high-stakes choices such as beachhead segment. Constraints and risk are applied as filters, not folded into scores.

## When not to use
- Fewer than 3 options or one option is mandatory: just do it and record why.
- Scores would be pure guesses with no evidence basis: gather evidence or run a test first.
- Comparing options that need different units of value with no common basis: define a common impact metric first.

## Inputs
| Input | Required | If missing |
|---|---|---|
| Option list (specific, sized or sizeable) | Yes | Generate with `growth-opportunity-mapping` |
| Definition of impact (one metric), effort (cost, time, people), confidence | Yes | Ask; default impact = expected change in qualified pipeline or revenue in the horizon; effort = person-weeks plus cash |
| Non-negotiables (compliance, contractual) | Yes | Ask; state "none" |
| Capacity and risk appetite | Yes | Assume smallest realistic team and balanced; label |

## Procedure
1. List options; each must name its metric and mechanism.
2. Fix the scales with anchors, same for every item. Default 1 to 5: Impact 1 negligible to 5 step change on the target metric; Effort 1 under 1 person-week to 5 over 3 person-months (adjust anchors to the client, write them down); Confidence 1 hunch, 2 anecdote, 3 some client data, 4 test or pilot data, 5 repeated data; Risk 1 low to 5 high (reputation, dependency, reversibility).
3. Score every item on every criterion with a one-line cited basis. Score all items on one criterion before moving to the next (prevents halo effects). Mark scores resting on assumptions.
4. Compute with `[CODE]`: ICE = impact × confidence ÷ effort. For weighted scoring: weighted score = sum(weight × score) with weights summing to 100 (default weights for segment choice are in `gtm-strategy` P3).
5. Place in quadrants (impact, effort): high/low = do first; high/high = plan with resources; low/low = fill-in; low/high = drop.
6. Apply filters in order: non-negotiables (add regardless of score, labelled "mandatory"); capability gaps (flag, do not exclude); risk appetite (safe: exclude risk 5; balanced: exclude risk 5 unless confidence at least 4; aggressive: keep with a cap on total risk-5 items); capacity (take items in rank order until committed effort reaches the cap).
7. Sensitivity: for the top 5, move each weight or score by one step in the unfavorable direction; record any rank change. Where a change flips the decision, label the choice "fragile" and name the evidence that would settle it.
8. Classify: Pursue now, Test small (high impact and confidence below 3), Park (below the cutoff or blocked), Stop (low impact and high effort).
9. Tie-break on the written rationale, then on reversibility and speed to learning.

Scoring helper (run with `[CODE]`):
```python
def ice(items):
    for i in items: i["ice"] = round(i["impact"] * i["confidence"] / i["effort"], 2)
    return sorted(items, key=lambda i: i["ice"], reverse=True)
def weighted(items, weights):  # weights: {"pain":25,...} summing to 100
    assert sum(weights.values()) == 100
    for i in items: i["score"] = sum(weights[k] * i["scores"][k] for k in weights) / 100
    return sorted(items, key=lambda i: i["score"], reverse=True)
```

## Output schema
```markdown
Scales and anchors: <table>
| Rank | Option | Impact | Effort | Confidence | Risk | Score | Quadrant | Filter result | Decision (pursue, test, park, stop) | Basis (one line each, assumption flagged) |
Sensitivity: <top 5 and fragility>
Capacity check: committed <x> of cap <y>
Mandatory items: <list>
```

## Interpretation rules
- Scores order the discussion; they do not replace judgment. Two items within one point: use the rationale.
- Never inflate a mandatory item's score; list it separately.
- A high score built on assumptions is a test candidate, not a commitment.
- Show the matrix with the cutoff line, not only the top.

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Everything scores 4 or 5 | No anchors | Add anchors; force at least one 1 or 2 per criterion |
| Different standards per item | Scored item by item | Score criterion by criterion across all items |
| Politics override scores silently | Hidden preferences | Record the override and reason in `decisions.md` |
| Risk or fit folded into impact | Muddled axes | Keep separate; apply as filters |
| Capacity ignored | Ranking only | Run the capacity check; cut at the cap |
| False precision (decimals) | Informed guesses | Round; present rank bands |
| Item remains Test forever | No exit | Set the test date, kill and scale criteria |

## AI execution prompt
```
Build a prioritization matrix. Options: {{OPTIONS}}. Impact basis: {{IMPACT_METRIC}}. Effort basis: {{EFFORT_BASIS}}. Non-negotiables: {{LIST_OR_NONE}}. Capacity: {{CAPACITY}}. Risk appetite: {{APPETITE}}.
1. Define 1 to 5 anchors for impact, effort, confidence and risk; show them.
2. Score every option criterion by criterion, each with a one-line cited basis; flag assumption-based scores. Ask for facts you lack.
3. Compute ICE (impact x confidence / effort) with code; place each option in the impact/effort quadrant.
4. Apply non-negotiables, capability flags, risk appetite and capacity as filters in that order.
5. Run a one-step sensitivity check on the top 5; label fragile choices.
6. Output the table, decisions (pursue, test, park, stop), capacity check and the rationale for the top 3 in plain language.
```
