---
title: Strategy-level KPIs
---

# KPIs: GTM Strategy & Growth Planning

Source mapping: MCK-DB-005 (seven KPIs, formulas, cadence, executive summary, management actions), extended with budget, forecast, cadence and assumption KPIs. These sit above channel metrics; channel KPIs live in `analytics-roi` and the channel skills. Link every KPI to the objective it serves in `70_measurement/gtm-strategy__objective-kpi-tree.md` (`gtm-frameworks/references/kpi-tree.md`). Store each as a `kpi` object (`gtm-os/references/schemas/kpi.schema.json`).

Threshold convention (defaults): Green at or above target; Amber from 80 to under 100 percent of target; Red below 80 percent of target (reverse for cost metrics). Replace with client thresholds when given. Absolute targets always come from the client's baselines, never from external benchmarks.

## KPI definitions
| # | KPI | Formula | Data source | Cadence | Direction |
|---|---|---|---|---|---|
| 1 | Strategic objective attainment | objectives on track or achieved ÷ total objectives × 100 | Objective status in the KPI tree, owner updates | Monthly | Higher |
| 2 | Pipeline from target segment | pipeline value from beachhead ÷ total pipeline value × 100 | CRM pipeline tagged by segment (`connector:crm`) | Monthly | Higher until target share reached |
| 3 | Growth opportunity conversion | "pursue now" opportunities with a measured result ÷ total "pursue now" × 100 | Opportunity register | Quarterly (and at day 45) | Higher |
| 4 | Budget-to-priority alignment | spend on high-priority lines ÷ total discretionary spend × 100 | Budget file plus actual spend tagged by priority | Monthly | Higher |
| 5 | CAC (target segment) | acquisition spend ÷ new customers acquired | Finance and CRM | Monthly, read over a rolling quarter | Lower |
| 6 | Customer retention rate | (customers at end − new customers in period) ÷ customers at start × 100 | CRM or billing | Monthly, read over a rolling quarter | Higher |
| 7 | 90-day sprint goal attainment | actual at day 90 ÷ stated goal × 100 (use the low, base, high goal range) | Sprint tracker | Weekly during sprint; formal at day 90 | Higher |
| 8 | Budget variance | (actual spend − planned spend to date) ÷ planned spend to date × 100, per line and total | Budget model vs finance actuals | Weekly in sprint | Near zero; flag beyond plus or minus 10 points (default) |
| 9 | Forecast accuracy | 1 − abs(actual − forecast base) ÷ forecast base; also "actual inside low-high range: yes or no" | Budget model vs outcomes | At day 45 and day 90 | Inside range |
| 10 | Horizon split | spend per horizon ÷ discretionary spend × 100 | Budget model tags | Quarterly | Deliberate; compare to plan |
| 11 | Milestone on-time rate | milestones done by due date ÷ milestones due × 100 | Sprint tracker | Weekly | Higher |
| 12 | Contingency use | contingency released ÷ contingency reserve × 100, with the lines that received it | Decision log | At day 45 and day 90 | Released only by trigger |
| 13 | Assumption verification rate | assumptions verified or retired ÷ assumptions due for check × 100 | Assumptions register | Monthly | Higher |
| 14 | Hypothesis resolution | hypotheses moved to supported, refuted or refined ÷ hypotheses open past their test date | Hypothesis log | Monthly | Higher |
| 15 | Customer acquisition payback | CAC ÷ (average monthly gross margin per new customer); needs margin data | Finance | Quarterly | Lower |

Rules:
- Compute with `[CODE]` from raw counts; store numerator, denominator, period and source with every value.
- If the denominator is zero or the baseline is missing, report `n/a (no baseline)`, not zero. A KPI without a baseline triggers a data-collection task, not a conclusion.
- Retention formula assumes new customers are counted at period end; state any deviation.
- Small samples: show counts beside every rate; do not call a trend on fewer than 3 data points (default).
- Pipeline from target segment can be gamed by tagging; spot-check 10 records per month for correct tags (default).

## Thresholds and actions
| KPI | Trigger | Action |
|---|---|---|
| Objective attainment | Red for 2 consecutive months | Separate "objective unrealistic" from "execution behind": check baselines and capacity; re-forecast or add resource; log decision |
| Pipeline from target segment | Below target for 2 months | Audit activity and spend by segment against `beachhead.md` and the budget file; re-point spend or revisit the beachhead hypothesis |
| Growth opportunity conversion | Amber or Red at day 45 | Check capacity versus selected items; cut scope; do not add new items |
| Budget-to-priority alignment | Below target | Compare actuals to plan by line; find drift source (unplanned work, habit); correct or re-approve plan |
| CAC rising for 2 periods | Rising | Check channel mix, targeting, and conversion; re-run P6 with retention and expansion lenses |
| Retention falling | Falling | Treat as priority: route to `conversion-retention`; shift opportunity weighting toward existing customers |
| Sprint attainment | Under the low goal at day 45 trajectory | Midpoint reallocation or goal re-baseline with evidence; never silently change the goal |
| Budget variance | Beyond the band | Pause new commitments in that line; explain; apply reallocation rules |
| Forecast accuracy | Actual outside range | Update the cost-per-outcome ranges; mark the assumption refuted in the register |
| Milestone on-time rate | Low for 2 weeks | Reduce scope or add owner capacity; do not extend the sprint |

## Interpretation rules
- Read KPIs together: rising pipeline from the target segment with falling retention means winning in the right segment while losing existing customers.
- Never declare the strategy "working" from one KPI.
- Leading KPIs (activation, qualified conversations, partner-sourced opportunities) come first in weekly reviews; lagging KPIs (revenue, win rate, retention) are read monthly and quarterly.
- Separate signal from noise: use rolling periods for CAC and retention.

## Dashboard spec (`70_measurement/gtm-strategy__dashboard.md`)
Sections, in order: Overall status (on track, mixed, off track, with the reason); Top three movements since last report; Biggest risk; Recommended action (one or two, with approval needed or not); KPI table (value, target range, status, trend, numerator and denominator); Budget table (planned, actual, variance, contingency position); Sprint table (initiative, RAG, leading KPI, next decision); Assumptions due. Use `dataviz` conventions if charts are rendered; label sample data as Illustrative.

## Example (Illustrative, invented figures for format only)
| KPI | Start | Now | Target | Status |
|---|---|---|---|---|
| Objective attainment | 0 | 2 of 4 on track | 3 of 4 | Amber |
| Pipeline from target segment | 30 | 41 | 50 | Amber |
| Budget-to-priority alignment | 55 | 72 | 80 | Amber |
