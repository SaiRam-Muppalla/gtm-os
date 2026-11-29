# Conversion, retention and expansion KPIs

Load at P1, P8, P10. Output rows conform to `gtm-os/references/schemas/kpi.schema.json`. Thresholds below are decision rules, not benchmarks; targets come from the client's own baseline. Every value is reported with period, source, sample size, and cohort or source cut.

## Definitions and formulas
| KPI | Formula | Data source | Cadence |
|---|---|---|---|
| Stage conversion rate | Completions at stage / entries to stage | Analytics, CRM | Weekly |
| Overall funnel conversion | Product of stage conversion rates | Analytics | Weekly |
| Activation rate | Users reaching the activation event within N days / signups in cohort | Product events | Weekly by cohort |
| Time to first value | Median time from signup to first value event (also report spread) | Product events | Weekly |
| CAC | Acquisition spend (state inclusions) / new customers | Finance, CRM | Weekly (leading), monthly |
| CAC payback (months) | CAC / (monthly revenue per customer x gross margin) | Finance, billing | Quarterly |
| Customer retention rate | Customers active at end who were active at start / customers active at start | Billing, CRM | Monthly |
| Logo churn | 1 - customer retention rate | Same | Monthly |
| Gross revenue retention (GRR) | (Starting revenue - contraction - churned revenue) / starting revenue | Billing | Monthly |
| Net revenue retention (NRR) | (Starting revenue + expansion - contraction - churned revenue) / starting revenue | Billing | Monthly, cohort-based |
| Expansion rate | Expansion revenue / starting revenue | Billing | Monthly |
| Upsell or cross-sell revenue rate | Upsell and cross-sell revenue / total existing-customer revenue | Billing | Monthly |
| Renewal rate | Renewed / up for renewal (count and revenue) | CRM, billing | Monthly |
| Repeat purchase rate | Customers with 2 or more purchases in period / purchasing customers | Orders | Monthly |
| Involuntary churn recovery | Failed payments recovered / failed payments | Billing | Monthly |
| CLV (simple) | Average revenue per customer per period x expected lifespan (periods) | Billing | Quarterly |
| CLV (margin-adjusted) | Average revenue per period x gross margin x expected lifespan | Billing, finance | Quarterly |
| Cohort retention | Share of a cohort active at age k | Product, billing | Monthly |
| AOV or average deal value | Revenue / orders (or deals) | Orders, CRM | Monthly |
| Health score precision and recall | At-risk flagged who churned / flagged; churned who were flagged / churned | Backtest | Monthly |
| Test velocity and win rate | Tests concluded with a decision; share shipped | Experiment log | Quarterly |
| Guardrail status | Guardrail metric vs limit at each review point | Experiment log | Per test |

Lifespan estimation: use observed survival, not 1/churn, when cohorts are mature; label the method; CLV is an estimate and is reported as a range (low, mid, high assumptions listed). Never present approximate CLV as precise.

## Read together (not in isolation)
| Pattern | Meaning | Action |
|---|---|---|
| Conversion up, retention or renewal down for two periods | Funnel may be admitting poorer-fit customers | Cohort-by-source review; journey and offer review (P9); adjust or add qualification |
| CAC up with CLV flat or down | Unit economics deteriorating | Review channel mix and qualification before more spend; route to `analytics-roi` |
| CAC up, CLV up, payback sound | Likely acceptable | Monitor payback |
| Retention outside normal range for two consecutive periods | Lifecycle or product issue | Review lifecycle programme (P6) and churn diagnosis (P5) |
| Activation rate falls | Onboarding or traffic mix change | Check source mix; run journey and onboarding review (P2, P4) |
| NRR below gross retention plus expected expansion | Expansion not landing | Review expansion signals and plays (P8) |
| GRR falling with NRR flat | Expansion masking churn | Investigate churn first; do not scale expansion messaging |
| Expansion rate up with complaints or downgrades up | Prompting too hard or before value | Pause plays; tighten signals |
| Small cohort moves | Noise | Wait for three periods; label directional |

Trend rule: a shift counts only after at least two to three consecutive periods, because retention and CLV are sensitive to season and cohort effects.

## Reporting cadence
Weekly: funnel conversion, CAC, activation, active experiments. Monthly: retention, churn, GRR, NRR, renewal, expansion, CLV estimate review. Quarterly: joint conversion-and-retention review (P9), payback, health-score backtest, test programme review.

## Executive summary format
```markdown
Period: <dates>   Data status: <observed|estimated>   Sample sizes noted where below 30
Headline: <one sentence on the joint direction of conversion and retention>
Conversion: <stage rate, previous, three-period trend>   Notable change:
Retention and value: <retention, GRR, NRR, CLV range; previous; trend>   Notable change:
Combined read: <healthy or trade-off risk, with evidence>
Experiments: <decisions and guardrail status>
Recommended action this period (owner, date):
Unknowns:
```

## Calculation helpers ([CODE])
```python
def nrr(start, expansion, contraction, churned): return (start + expansion - contraction - churned) / start
def grr(start, contraction, churned): return (start - contraction - churned) / start
def clv(arpa, gross_margin, lifespan_periods): return arpa * gross_margin * lifespan_periods
def payback_months(cac, monthly_rev_per_customer, gross_margin): return cac / (monthly_rev_per_customer * gross_margin)
```
