---
id: tam-sam-som
title: TAM / SAM / SOM market sizing (bottom-up first, triangulated)
kind: framework
use_when: Quantify market size and obtainable revenue to set targets, justify investment or compare segments, with explicit formulas, a variance check and a confidence label per number.
inputs: [product-and-scope, geography, segment-definition, price-or-acv, account-universe-source, top-down-source, current-position, horizon]
outputs: [sizing-model, triangulation-table, assumptions-log, confidence-labels]
related: [issue-trees, five-forces, competitive-benchmarking, market-research, market-intelligence, scenario-planning]
notion_ids: [MCK-FR-006, MCK-AG-004]
---
# TAM / SAM / SOM market sizing

## Purpose
Produce three nested revenue figures (TAM, SAM, SOM) as ranges, built bottom-up from countable accounts, cross-checked top-down, with the variance shown and every number labeled by confidence. TAM is a ceiling, SAM is the reachable field, SOM is the only planning number.

## When not to use
- Pre-problem-validation ideas with no defined buyer. Run `customer-research` first.
- When the decision does not depend on size (for example a mandatory compliance build).
- Never use a single top-down analyst figure as the answer.

## Inputs
| Input | Rule |
|---|---|
| Unit of sale | Per account per year (ACV), per seat, per usage unit. State it. |
| Segment definition | Firmographic filters that a list can implement (industry code, size band, geography, tech or trigger). |
| Account count source | A named dataset or a countable proxy (see `market-intelligence/references/source-playbook.md`). |
| Price evidence | Own price list, competitor pricing pages, or quotes. Label the source. |
| Horizon | Annual run-rate at year 1 and year 3 (default). |

## Procedure
1. Define the unit and segment so a spreadsheet filter can reproduce it. Write the issue tree root (`issue-trees.md`).
2. **Bottom-up (primary).** Use these formulas, each factor a range (low, base, high):
   - `Accounts_total` = count of accounts matching the segment in scope.
   - `TAM = Accounts_total x ACV_potential` (every matching account buys at full potential ACV).
   - `SAM = Accounts_total x Reach_fit x ACV_realistic`. `Reach_fit` = share of accounts you can serve now (language, compliance, channel, integration, minimum size). Exclude each group with a stated reason.
   - `SOM_year_n = SAM_accounts x Penetration_n x ACV_realistic`. Build `Penetration_n` from capacity, not a round percent: `Penetration_n = (Qualified opps worked_n x Win rate x (1 - DoNothing_share - BuildInHouse_share)) / SAM_accounts`, where opps worked = sales or marketing capacity x conversion funnel, and Win rate is the rate against vendors among opps that decide to buy. Cross-check against analogous share data.
   - Express as `Accounts x Penetration x ACV` throughout so each factor can be challenged.
3. **Top-down (check).** Start from a sourced industry revenue or spend figure, then apply filters (geography, segment share, budget line share). Record each filter and its source.
4. **Triangulate.** `Variance = (Top-down - Bottom-up) / Bottom-up`. Variance threshold (default): within +/-30% is acceptable; beyond +/-30%, find the driver (definition mismatch, scope, price, double counting, stale source), fix it, and report both. Never average away a gap. Publish the bottom-up as headline unless its inputs are rated Low and the top-down is rated High.
5. **Confidence label per number** (see Interpretation rules). Show the label next to each figure.
6. **Sensitivity.** Vary each factor low/high with the others at base. Rank by swing. List the top 3 as "assumptions to validate" with the cheapest test for each.
7. **Scenarios.** Present SOM as low/base/high. Label base "planning case", not forecast.
8. Build the model with `[CODE]` (see `market-intelligence/SKILL.md` P2 for the spec). Save the model and the assumptions log (`assumption` schema).

## Output schema
```markdown
## Sizing: <product> / <segment> / <geography> / <date>
Unit: ... Horizon: ...
| Metric | Low | Base | High | Formula | Confidence | Source / basis |
|---|---|---|---|---|---|---|
| Accounts_total | | | | count of ... | | |
| ACV_potential | | | | | | |
| TAM | | | | Accounts_total x ACV_potential | | |
| Reach_fit | | | | | | |
| SAM | | | | Accounts_total x Reach_fit x ACV_realistic | | |
| Penetration_y1 / y3 | | | | (opps x win x (1-DN-BIH))/SAM accts | | |
| SOM y1 / y3 | | | | SAM accts x Penetration x ACV | | |
Triangulation: bottom-up TAM X; top-down TAM Y; variance Z%; driver: ...
Assumptions to validate (top 3 by sensitivity): ...
```

## Interpretation rules
- Confidence labels: **High** = counted from a primary or official source in the last 12 months and reproducible. **Medium** = modeled from two or more sourced inputs or a source over 12 months old. **Low** = analogy, single estimate or analyst figure without method. **Unknown** = no basis; do not fill with a guess, list as a gap.
- SOM is capacity-constrained. If SOM implies more deals than the sales team can work, cut SOM, not the capacity assumption.
- Report ranges rounded to two significant figures. Never present a base case as a promise.
- A TAM-only pitch statement ("a $X billion market") is not a sizing. Reject it.
- Do not subtract "do nothing" and in-house build from SAM silently. Treat them as competitors that win a share of opportunities: apply them in the Penetration formula, each with its own assumption.

## Failure modes
| Symptom | Cause | Recovery |
|---|---|---|
| Top-down and bottom-up differ by more than 3x | Different definitions of buyer or spend | Reconcile definitions; size both on the same unit |
| SOM equals a round percent of SAM | Default capture rate | Rebuild from capacity and funnel |
| Source figure has no method or date | Analyst teaser or repost | Downgrade to Low; trace to the original or drop |
| Accounts count from a vendor database with duplicates | Subsidiaries, branches counted as accounts | Dedupe by parent entity; document the rule |
| Price taken from list price only | Discounting ignored | Use realized ACV from deals or a stated discount range |

## AI execution prompt
```text
Size the market for {product} in {segment}, {geography}, horizon {horizon}. Use bottom-up first: Accounts_total x Reach_fit x ACV_realistic, and SOM = SAM accounts x Penetration x ACV where Penetration is built from (qualified opportunities worked x win rate x (1 - do-nothing share - build-in-house share))/SAM accounts. Every factor is a low/base/high range with a confidence label (High/Medium/Low/Unknown) and a source or stated assumption. Then run a top-down check from sourced figures, compute variance = (top-down - bottom-up)/bottom-up, and if beyond +/-30% find and state the driver. Model "do nothing" and "build in-house" as competitors with their own rates. Run a one-at-a-time sensitivity and list the 3 assumptions to validate with the cheapest test each. Never invent a statistic or a source: use Unknown and name the dataset that would resolve it. Output the table in the output schema and the assumptions log.
```
