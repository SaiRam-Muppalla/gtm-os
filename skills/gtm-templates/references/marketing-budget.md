---
id: marketing-budget
title: Marketing budget and forecast
kind: template
use_when: Recording a budget allocation with fixed and discretionary spend, contingency, reallocation triggers and a range forecast.
inputs: [total budget, fixed costs, ranked opportunities, cost-per-outcome ranges, period, budget_model JSON]
outputs: [budget document at 40_strategy/gtm-strategy__budget.md, model at 40_strategy/gtm-strategy__budget-model.json]
related: [gtm-strategy, prioritization-matrices, resource-allocation, scenario-planning, marketing-strategy]
notion_ids: [MCK-TM-009]
---

# Marketing budget and forecast

## Purpose
Show where the money goes, why, what it is expected to produce as a range, what is held back, and when budget moves. Numbers come from the script output (`gtm-strategy/references/playbooks.md` PB4), never hand arithmetic.

## Fields
| Field | Type | Rule |
|---|---|---|
| Period and currency | text | Dates and currency code |
| Total budget | number | Client-stated; note if flexible |
| Fixed costs | table | Name, amount, commitment end date |
| Discretionary budget | number | Total minus fixed; computed |
| Contingency reserve | number and rate | Default 10 percent of discretionary; held out of lines |
| Allocation lines | table | Line, horizon, amount, share of discretionary, rationale, floor, evidence type |
| Forecast | table | Per line: outcome, low, base, high, assumptions; totals as ranges |
| Scenarios | table | Minus 20 and plus 20 percent budget (defaults), what is cut or added first |
| Reallocation triggers | table | Condition, check date, action, approval |
| Assumption share | number | Share of spend resting on assumption-based cost-per-outcome |
| Review dates | list | Day 30, day 45, day 75, day 90 or period end |
| Reconciliation | check | fixed + lines + contingency = total; `reconciles: true` |

## Completion rules
- Lines sum exactly to discretionary minus contingency. Show the check.
- Every line has a rationale and an evidence label (historical or assumption).
- Forecasts are ranges; if history is missing, say so and keep the line as a test with a cap.
- Strategically necessary lines have a floor above zero.
- Triggers and the contingency release rule are set before spend. Contingency release above the pre-approved band needs approval.
- No benchmark is used unless the client supplied it or it carries a source, year and `(re-verify before use)`.

## Blank
```markdown
# Budget: <company>, <period>, <currency>
Total: | Fixed: | Discretionary: | Contingency: | Reconciles: yes/no
## Fixed costs
| Item | Amount | Ends |
## Allocation
| Line | Horizon | Amount | Share of discretionary | Rationale | Floor | Evidence |
## Forecast (ranges)
| Line | Outcome | Low | Base | High | Key assumption |
## Scenarios
| Scenario | Total | Cut first | Add first | Forecast range change |
## Reallocation triggers
| Condition | Check date | Action | Approval |
## Review dates
## Assumptions and data gaps
```

## Worked example
Illustrative (fictional "Larkspur Ledger", invented figures, currency units arbitrary): total 100,000; fixed 15,000 (tools and a part-time contractor); discretionary 85,000; contingency 8,500; lines total 76,500. Lines: partner referrals (historical cost per qualified lead range supplied), product trial onboarding (assumption range, test, capped), niche content series (floor only). Forecast shown as low to high qualified leads; the share of spend resting on assumptions reported. Trigger: release up to half the reserve to the line whose cost per lead beats its low case for 3 weeks.

## AI fill prompt
```
Complete the budget template for {{company}}. Ask for total, period, currency and fixed costs; compute discretionary and contingency with code. Ask for historical spend and results per line; where none exist, say so and use a labelled assumption range. Build the input JSON and run the budget script from gtm-strategy/references/playbooks.md. Paste only script-computed totals. Verify reconciles: true for base and both scenarios. Write rationale per line, forecast ranges, scenarios, triggers set before spend, review dates. Do not invent cost-per-outcome figures or benchmarks.
```
