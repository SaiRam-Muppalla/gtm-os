---
id: three-horizons
title: Three horizons of growth
kind: framework
use_when: A growth plan or budget must balance defending proven revenue, building emerging bets and seeding uncertain options.
inputs: [current revenue sources, initiatives underway, early ideas, risk appetite, stage and runway]
outputs: [horizon map, promotion and demotion criteria, resource split with rationale, review date]
related: [growth-opportunity-mapping, prioritization-matrices, resource-allocation, scenario-planning, gtm-strategy]
notion_ids: [MCK-FR-005]
---

# Three horizons of growth

## Purpose
Classify growth activity by certainty and time to payoff so the plan is deliberate about the split between near-term proven revenue (Horizon 1), emerging opportunities with a credible but unproven path (Horizon 2), and early options with high uncertainty (Horizon 3). It stops plans from defaulting to Horizon 1 by inertia and stops Horizon 3 ideas from starving the core.

## When not to use
- As a fixed budget ratio. The split is a planning lens, not a rule.
- Pre-revenue company with a single bet: use `hypothesis-driven` and a discovery sprint instead.
- To rank items inside a horizon: use `prioritization-matrices`.

## Inputs
| Input | Required | If missing |
|---|---|---|
| Current revenue sources: products, channels, segments, with a rough contribution | Yes | Ask; mark contribution Unknown |
| Initiatives underway, with evidence of traction | Yes | Ask for evidence; classify by evidence, not enthusiasm |
| Early ideas and bets | Yes | Run `growth-opportunity-mapping` to generate them |
| Risk appetite and runway | Yes | Assume balanced; label |

## Procedure
1. List every revenue source and classify Horizon 1 only if it has repeatable results in the client's own data.
2. Classify as Horizon 2 any initiative with early real signal (paying or committed users, a pilot) but not yet repeatable.
3. Classify as Horizon 3 any idea with no market signal yet or one that needs a new capability, segment or product.
4. Write the promotion evidence for each H2 and H3 item: the specific, measurable signal that moves it down a horizon (e.g. "3 paying pilots at target price with no discount", "activation above the agreed floor for 4 weeks"). Write the demotion or stop criterion, too.
5. Record the current split of budget and team time per horizon from actuals, not intentions.
6. Set the planned split. Default guide by stage (override with a reason): early-stage with one product, H1 as the large majority with one funded H2 test and at most one H3 probe; established growth stage, more weight to H2; mature stable stage, a visible H2 and H3 portfolio. No fixed percentages are prescribed.
7. Check protection: confirm H1 targets stay funded to their floors before H2 and H3 funding is approved.
8. Set the review date (default each quarter) and the owner of each H2 and H3 item. Move items by evidence only.

## Output schema
```markdown
| Horizon | Item | Evidence of traction | Revenue contribution (or Unknown) | Owner | Promotion evidence | Stop criterion |
Current split (actuals): H1 <amount, share>, H2 <...>, H3 <...>  [source]
Planned split: H1 <...>, H2 <...>, H3 <...>  Rationale: <...>
Balance assessment: <deliberate? starved core? unfunded future?>
Review date: <date>
```

## Interpretation rules
- The signal is deliberateness, not the ratio.
- An H2 or H3 item with no promotion evidence defined is not a bet; it is a hope. Define it or drop it.
- If H1 is flat or declining, fix H1 before funding more H3.
- "Early stage" does not mean "low value"; rank value separately.
- Do not state horizon revenue figures without client data.

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Everything labelled H1 | Wishful classification | Require repeatable evidence for H1 |
| H3 never reviewed | No review date | Calendar the review; auto-flag stale items |
| H1 starved for H3 ideas | Overweighting novelty | Reinstate H1 floors before approving H3 |
| Same idea listed in two horizons | Overlapping items | Split by scope or merge |
| No H2 items at all | Missing pipeline of bets | Generate with `growth-opportunity-mapping`; state if none is realistic |
| Split invented | No actuals | Derive from spend and time logs; mark Unknown if absent |

## AI execution prompt
```
Apply the three horizons model. Business: {{DESCRIPTION}}. Revenue sources: {{SOURCES_WITH_EVIDENCE}}. Initiatives and ideas: {{LIST}}. Risk appetite and runway: {{INFO}}.
1. Classify each item H1 (repeatable in the data), H2 (early real signal, not repeatable) or H3 (no market signal yet). Ask for evidence when unclear; do not guess.
2. For each H2 and H3 item: the measurable promotion evidence, the stop criterion, an owner.
3. Report the current split from actuals (or Unknown) and propose a planned split with rationale. Protect H1 floors first.
4. Give an honest assessment of the balance for this stage. Do not invent revenue figures.
5. Output the table and set a review date.
```
