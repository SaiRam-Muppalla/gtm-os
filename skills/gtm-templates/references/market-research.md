---
id: market-research
title: Market research record
kind: template
use_when: Record a market sizing and trend study in a form that can be reviewed, challenged, refreshed and handed to the next skill.
inputs: [scope, objective, sizing-model, sources, trend-register]
outputs: [market-research-record]
related: [tam-sam-som, pestle, five-forces, competitive-analysis, market-intelligence]
notion_ids: [MCK-TM-002]
---
# Market research record

## Purpose
Single record of one market study: scope, decision, sizing (bottom-up and top-down with variance), assumptions, sources with grades, trends, confidence and refresh date. Save as `20_research/market-intelligence__market-research.md`. Pair with the model file `30_analysis/market-intelligence__sizing-model.json`.

## Fields
| Field | Type | Rule |
|---|---|---|
| title, date | string, ISO date | Date of last data pull, not of writing. |
| decision_supported | string | One decision and decider. Reject "general interest". |
| scope | object: industry, geography, segment, unit_of_sale, horizon | Filter definition must be reproducible from a list. |
| tam, sam, som_y1, som_y3 | object: low, base, high, currency, formula, confidence | Range required. Formula in words and numbers. Confidence in High, Medium, Low, Unknown. |
| top_down_check | object: figure, source, filters, variance_pct, driver | Variance = (top-down - bottom-up)/bottom-up. If beyond +/-30% (default), driver required. |
| alternatives_share | object: do_nothing, build_in_house, vendor | Estimated share each with assumption ID. |
| assumptions | list of {id, statement, value, source, confidence, swing_rank, cheapest_test} | Numbered. Top 3 by swing flagged. |
| sources | list of {id, name, url, publisher, date, grade, accessed} | Grade by `market-intelligence/references/source-playbook.md` hierarchy (S1 to S6). |
| trends | list of {pestle_category, factor, direction, speed, certainty, source_id, action} | From `gtm-frameworks/references/pestle.md`. |
| structure | object: five_forces_summary | Optional. |
| overall_confidence | enum High / Medium / Low | Lowest-rated load-bearing number caps it. |
| next_steps | list | Each with owner and date. |
| review_date | date | Default 6 months; 3 months in fast-moving categories. |

## Completion rules
1. Fill scope, decision and unit of sale first.
2. Never leave a range blank; write Unknown and the source that would resolve it.
3. Every number links to an assumption ID or a source ID.
4. Mark general knowledge not retrieved this session as "unverified general observation".
5. Run the quality gate in `market-intelligence/SKILL.md` before handing off.

## Blank
```markdown
# Market research record: <title> (<date of last data pull>)
Decision supported / decider:
Scope: industry | geography | segment | unit of sale | horizon
| Metric | Low | Base | High | Formula | Confidence | Assumption/Source IDs |
| TAM | | | | | | |
| SAM | | | | | | |
| SOM y1 | | | | | | |
| SOM y3 | | | | | | |
Top-down check: figure | source | filters | variance | driver
Alternatives share: do nothing | build in-house | vendors
Assumptions: ID | statement | value | source | confidence | swing rank | cheapest test
Sources: ID | name | URL | publisher | date | grade | accessed
Trends: category | factor | direction | speed | certainty | source | action
Overall confidence: | Next steps (owner, date): | Review date:
```

## Worked example
Illustrative. Fictional company "Brightline Ledgers" sells invoice automation to accounting firms.
- Decision: whether to fund a second sales hire for firms with 10 to 50 staff; decider: CEO.
- Scope: one fictional country "Eastmark", firms 10 to 50 staff, unit = annual contract per firm, horizon 3 years.
- TAM base: 9,000 firms x 4,800 = 43.2 million (Accounts: Medium, from a fictional professional-body register; ACV: High, own contracts). SAM base: 9,000 x 0.6 reach fit x 4,800 = 25.9 million (Reach fit: Low, analogy). SOM y1 base: 270 qualified opps worked x 0.15 win rate x 0.60 (1 minus 0.35 do nothing minus 0.05 build in-house) = 24 firms; 24 x 4,800 = 0.12 million (Medium).
- Top-down check: fictional analyst spend figure filtered to the band gives 31 million SAM; variance +20%, within threshold; driver: analyst includes firms under 10 staff.
- Alternatives: do nothing 35 (assumption A4, Low), build in-house 5, vendors 60.
- Overall confidence: Low, because reach fit rests on analogy. Next step: 20 firm survey, owner analyst, due in 2 weeks. Review date: 6 months.

## AI fill prompt
```text
Complete the market research record for {scope} supporting {decision}. Use the sizing model at {model_path}. For each number give low/base/high, formula, confidence and source or assumption ID. Add the top-down check with variance and driver, alternatives share (do nothing, build in-house, vendors), the assumption log with top 3 by swing and cheapest test, graded sources with accessed dates, a PESTLE-tagged trend table with actions, overall confidence, owned next steps and a review date. Write Unknown rather than guessing. Mark any figure not retrieved this session as unverified.
```
