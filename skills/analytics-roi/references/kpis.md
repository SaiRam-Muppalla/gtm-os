# KPI library, metric dictionary, variance method, dashboard spec

Source provenance: MCK-DB-001 (dashboard KPIs and formulas), MCK-TM-010 (scorecard rules), MCK-FR-020 (KPI tree). Everything else is added.

## 1. Definitions that must be fixed before any report (default definitions; override and version)

| Term | Default definition | Common trap |
|---|---|---|
| Lead | A person or account record with a contact route and a captured source | Counting form fills from bots or employees |
| Qualified lead (MQL) | Lead that meets the agreed ICP-fit AND intent threshold (`gtm-frameworks/references/icp-fit-scoring.md`) | Threshold changed mid-quarter |
| Sales-accepted lead | MQL that sales accepted within the SLA | No rejection reason captured |
| Opportunity | Qualified deal with amount, stage, close date and owner created in the CRM | Creating opportunities to hit targets |
| Pipeline created | Sum of amount of opportunities created in the period | Mixing created with open pipeline |
| Marketing-sourced | Opportunity whose first qualifying touch is a marketing programme (state the rule) | Different from marketing-influenced |
| Marketing-influenced | Opportunity with any marketing touch before close | Reported as if sourced |
| New customer | First closed-won (or first paid) in the period for an account with no prior active contract | Counting renewals or expansions |
| Total GTM spend | Media + agency + tools + content production + events + (for fully loaded) salaries and commissions of marketing and sales | Excluding people cost |
| Program spend | Media, agency, events, content, tools only | Presented as fully loaded |
| Revenue | Recognised or booked per client finance policy; state which | Mixing bookings with recognised |

## 2. KPI catalogue (formula, source, cadence, threshold, action)

Thresholds are defaults `(default)`; replace with client targets. Status rule: favourable or within 5 percent of target on track; 5 to 15 percent unfavourable at risk; beyond 15 percent unfavourable off track (from MCK-TM-010; override per KPI and state the override).

| KPI | Formula | Source | Cadence | Trigger and action |
|---|---|---|---|---|
| Total GTM spend | sum of spend lines | ledger | weekly | Over plan by more than 5 percent: confirm intent or cut |
| Marketing-sourced pipeline | sum(amount) of marketing-sourced opps created | CRM | weekly | At risk: review lead volume then lead-to-opp rate |
| Marketing-sourced revenue | sum(closed-won amount) marketing-sourced | CRM | monthly | See P5 |
| ROMS | marketing-sourced revenue / total marketing spend | CRM, ledger | monthly | Falling 2 consecutive periods: run P5 now (from MCK-DB-001) |
| MER (marketing efficiency ratio) | total new revenue / total marketing spend (no attribution needed) | finance | monthly | Use when attribution is disputed |
| Cost per qualified lead (CPQL) | lead-gen spend / qualified leads | ledger, CRM | weekly | Single channel up sharply: attribution check before cutting (P6) |
| Lead-to-opportunity rate | opps created / qualified leads (cohort basis, same lead cohort) | CRM | weekly | Falling with flat volume: lead quality or sales follow-up |
| Opportunity-to-win rate | closed-won / (won + lost) for opps created in a cohort | CRM | monthly | Compare by source and segment |
| Lead-to-customer rate | new customers / qualified leads (cohort) | CRM | monthly | Lagged by sales cycle; read on cohorts |
| Blended CAC / paid CAC | see `unit-economics.md` | ledger, CRM | monthly | Rising with flat conversion: review pricing, offer, mix |
| CAC payback (months) | see `unit-economics.md` | finance | monthly | Above client ceiling: stop scaling spend |
| LTV:CAC | see `unit-economics.md` | finance | quarterly | Below 1 means each customer loses money; fix before scaling |
| Channel efficiency index | channel CPQL / blended CPQL | ledger, CRM | weekly | Above 1.5 (default) for 2 periods: review channel |
| Pipeline coverage | open pipeline for the target period / remaining target | CRM | weekly | Below 3 (default; calibrate to historic win rate) |
| Speed to lead | median minutes from lead creation to first human touch | CRM, email | weekly | Above SLA: operations fix (`gtm-operations`) |
| Sales velocity | opps x win rate x average deal size / sales cycle days | CRM | monthly | Pick the weakest of four terms (value driver tree) |
| Net revenue retention | (start MRR + expansion - contraction - churn) / start MRR | billing | monthly | Below 1 means base is shrinking |
| Gross revenue retention | (start MRR - contraction - churn) / start MRR | billing | monthly | Early warning for LTV |
| Forecast accuracy | 1 - WAPE of forecast vs actual (see `forecasting.md`) | forecast log | quarterly | Bias persistent in one direction: recalibrate |
| Data freshness / reconciliation gap | days since last refresh; spend gap vs ledger | pipelines | weekly | Gap above tolerance: freeze reporting (P2) |

Ratios shown as a ratio (4.4) or a multiple, not as a percent, unless stated.

## 3. Leading vs lagging
A leading indicator must move before the KPI it predicts and have a measured lag. Test: compute the lagged correlation over at least 8 periods (default) before promoting a metric to leading. Without that, call it "candidate leading indicator".

## 4. Metric dictionary entry (one per KPI; conforms to `gtm-os/references/schemas/kpi.schema.json`, extra fields go in notes)

```yaml
id: KPI-007
name: Cost per qualified lead
definition: lead-gen spend divided by qualified leads created in period
formula: spend_lead_gen / count(mql)
numerator: {field: spend.amount, filter: spend_type in [media, agency, events, content]}
denominator: {field: leads.id, filter: mql_flag = true, date: mql_date}
unit: currency per lead
grain: channel x month
source_systems: [ledger, crm]
owner_role: Demand Generation Lead
cadence: weekly
target: {value: null, status: "no target set"}
version: 1.0
effective_from: YYYY-MM-DD
change_log: []
known_issues: []
```

## 5. Variance decomposition (use in P5)

Outcome = product of drivers. Revenue = sessions x conversion x average order value. Pipeline = leads x lead-to-opp x average deal.
- Two-period multiplicative decomposition, exact and additive: for driver i with values a_i (prior) and b_i (current), share_i = ln(b_i / a_i) / ln(Outcome_b / Outcome_a), applied to the absolute change. Use when all drivers are positive and the outcome changed.
- If the outcome change is near zero, report driver changes only; do not compute shares (division blow-up).
- Mix versus rate by channel: total efficiency change = sum over channels of (change in share x prior efficiency) [mix] + (current share x change in efficiency) [rate]. Report both; a rate problem and a mix problem need different fixes.
- Adjust for known one-offs only with a stated basis (prior-year same-period pattern or client-supplied figure); otherwise note qualitatively.
- Noise guard: treat a movement as signal only if outside the typical range of the last 8 periods (default: beyond two standard deviations, or beyond the largest of the last 8 absolute moves when fewer than 8 periods exist). Otherwise label "within normal variation".

```python
import math
def share_of_change(prior: dict, current: dict):
    """prior/current: driver -> value (all > 0). Returns driver -> share of ln-change of the product."""
    p = math.prod(prior.values()); c = math.prod(current.values())
    if abs(c - p) < 1e-12: return None
    total = math.log(c / p)
    return {k: math.log(current[k] / prior[k]) / total for k in prior}
```

## 6. Scorecard rules
Use `gtm-templates/references/kpi-scorecard.md`. Rules: definitions come from the dictionary; actual from verified data; "no target set" if none; status by the rule in section 2; commentary mandatory for at risk and off track; use 3-period trend before calling a trend; show cohort-based conversions with the cohort date.

## 7. Dashboard spec (write this, then build only if authorised)

```markdown
# Dashboard spec: <name> v<n>
Purpose / decision supported:
Audiences and views: Executive (monthly, 8 to 12 tiles) | Channel owner (weekly) | Analyst (drill)
Data model: sources -> staging -> modelled tables (list tables, grain, keys, refresh time, lineage)
Tiles: for each: KPI ID, definition link, value, vs target, vs prior, 3-period sparkline, status, owner
Charts (max 3 to 4 on executive view): chart type, axes, filter, takeaway sentence
Filters: period, channel, segment, region; default = last full month
Alerts: KPI, rule, recipient role, channel, quiet hours
Freshness and reconciliation banner: last refresh, spend gap vs ledger
Access and privacy: roles, personal-data fields excluded, retention
Build options: (a) spreadsheet, (b) BI tool free tier, (c) warehouse + BI; recommendation and reason
Acceptance tests: each tile equals the scorecard value for the test period
```

Chart rules: one message per chart; a trend uses a line with a target line; a mix uses a stacked bar; rank uses a sorted bar; label units; start bars at zero; show n for ratios built on small counts.

## 8. Executive KPI set (default 8 to 12)
Pick from: marketing-sourced pipeline, pipeline coverage, ROMS or MER, blended CAC, CAC payback, lead-to-opp rate, win rate, sales velocity, NRR, forecast accuracy, one leading indicator per strategic KPI. Retire any metric that does not trace to the top objective (follower counts, impressions as headlines).
