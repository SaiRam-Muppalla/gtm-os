# Demand generation KPIs

Source: MCK-DB-002 (Lead Generation and Pipeline Dashboard), upgraded with creation indicators, speed-to-lead, coverage and cohort rules. No external benchmarks are given: thresholds are relative to the client's own history unless the client supplies targets. Metric entries conform to `gtm-os/references/schemas/kpi.schema.json`.

## 1. Definitions and formulas
Use cohort basis (by lead-created date) for conversion rates; period basis for spend and volumes. State which.

| KPI | Definition | Formula | Source | Cadence |
|---|---|---|---|---|
| Leads | Records created with consent or hand-raise in period, deduplicated | count | CRM | Weekly |
| MQLs | Leads meeting the MQL rule | count | CRM | Weekly |
| SALs | MQLs accepted by sales | count | CRM | Weekly |
| SQLs | Qualified in conversation | count | CRM | Weekly |
| Opportunities | Opportunities created from SQLs | count and value | CRM | Weekly (count), monthly (value) |
| Lead to MQL | Share of cohort leads that become MQL | MQLs / Leads | CRM | Monthly |
| MQL to SAL (acceptance rate) | Accepted share | SALs / MQLs | CRM | Weekly |
| SAL to SQL | Qualified share | SQLs / SALs | CRM | Monthly |
| SQL to opportunity | | Opps / SQLs | CRM | Monthly, rolling quarter |
| Opportunity to won (win rate) | | Won / Opps (cohort, mature only) | CRM | Quarterly |
| Cost per lead (CPL) | | Spend / Leads | Finance, CRM | Weekly |
| Cost per MQL | | Spend / MQLs | | Monthly |
| Cost per qualified lead (CPQL) | Cost of an SQL | Spend / SQLs | | Monthly |
| Cost per opportunity | | Spend / Opps | | Monthly |
| Pipeline created | Opportunity value created in period from marketing-sourced and influenced leads (state which) | sum | CRM | Monthly |
| Pipeline coverage | Open pipeline against target | Open pipeline value / remaining target | CRM | Monthly |
| Pipeline per spend | | Pipeline created / Spend | | Monthly |
| Speed to lead | Time from capture to first human touch | median and 90th percentile by tier | CRM timestamps | Weekly |
| SLA compliance | Share of leads touched within SLA | on-time / total | CRM | Weekly |
| SAL decision time | Capture to accept or reject | median | CRM | Weekly |
| Rejection mix | SAL rejections by reason | count by reason | CRM | Monthly |
| Nurture reply and meeting rate | per track | replies / sends; meetings / sends | Email tool, CRM | Monthly |
| Score separation | Conversion by tier | SQL rate per tier with intervals | CRM | Quarterly |

### Creation indicators (leading; no last-click)
| Indicator | Definition | Source | Cadence |
|---|---|---|---|
| Branded search volume trend | Brand-term impressions or clicks | Search Console, ad platform | Monthly |
| Direct and referral traffic trend | Excluding paid | Analytics | Monthly |
| ICP engagement | Saves, forwards, replies, event attendance among ICP accounts | Platform exports, event tool | Monthly |
| Self-reported attribution mix | Coded free-text answers | Forms, call notes | Monthly |
| Warm-inbound share | Inbound leads that cite content, community, or recommendation | Coded answers | Monthly |
| AI-answer mentions | Prompt-audit presence count out of runs | `content-thought-leadership/references/ai-search-visibility.md` | Quarterly |

## 2. Required input data
Leads, MQLs, SALs, SQLs, opportunities by channel, campaign and period; spend by channel; opportunity value and count; capture and first-touch timestamps; owner; reason codes; self-reported attribution; closed outcomes. If a field is missing, mark the KPI Unknown, never estimate.

## 3. Rules of reading
1. Read CPL with CPQL; low CPL with low SQL rate is cheap volume, not necessarily a good channel.
2. Cohort the rates; do not divide this month's SQLs by this month's leads when the lag is long.
3. Exclude immature cohorts from win rate.
4. Apply intervals when a stage has under about 100 entrants; do not call a trend from two points.
5. Never judge a creation channel by last-click CPL.
6. Pair every volume metric with a quality metric.
7. Attribution: report sourced, influenced and self-reported views side by side; do not collapse them.

## 4. Thresholds and actions (relative; set targets after a 4 to 6 week baseline)
| Signal | Trigger (default) | Action |
|---|---|---|
| CPQL rises for 2 consecutive periods in a channel | Rise beyond the client's own variance band | Diagnose stage and segment first; then reallocate if the cause is channel-specific |
| MQL to SAL falls sharply | Drop beyond variance band or rejection reason concentrated | Review scoring rules and the top rejection reason; adjust fit gate |
| Speed-to-lead median above SLA | Two consecutive weeks | Escalate to sales leadership; check routing and alerts |
| SAL decision time above 1 business day | Two consecutive weeks | Escalate; auto-reassign |
| Score separation weak | Tier conversions overlap within intervals | Recalibrate scoring (`lead-scoring.md`) |
| Capture metrics up, pipeline down for 2 periods | Creation indicators also down | Restore creation inputs; review split |
| Pipeline coverage below plan | Coverage under the ratio implied by win rate | Re-run target model; add test or capacity; consider the audit |
| Pipeline short for 2 consecutive quarters | Material miss | Run `references/audit.md` |
| Creation indicators rising, pipeline flat | Within one sales cycle | Wait; check the cycle length before cutting |

## 5. Reporting format (monthly, to leadership)
1. Headline: leads, MQLs, SQLs, opportunities and pipeline created vs plan, with the target arithmetic reference.
2. Biggest movement and the channel or stage it relates to.
3. Efficiency: blended CPQL and cost per opportunity vs plan or prior period.
4. Creation view: indicators and self-reported attribution mix.
5. Risks: any channel or stage with a sustained decline across 2 or more periods; SLA breaches.
6. One recommended action with owner and date.
Illustrative data table (fictional; not benchmarks):
| Channel | Leads | MQLs | SQLs | Spend | CPL | CPQL |
|---|---|---|---|---|---|---|
| Paid search | 420 | 150 | 48 | 12,600 | 30.00 | 262.50 |
| Organic content | 310 | 95 | 22 | 2,800 | 9.03 | 127.27 |
| Outbound | 180 | 60 | 19 | 5,400 | 30.00 | 284.21 |
| Total | 910 | 305 | 89 | 20,800 | 22.86 | 233.71 |
Read: organic has the lowest CPQL here, but check SQL to opportunity and pipeline value before scaling; paid search and outbound have equal CPL but differ in SQL yield.

## 6. Computation (`[CODE]`)
```python
def kpis(ch):  # ch: dict with leads, mqls, sals, sqls, opps, spend, pipeline
    d = lambda a, b: (a / b) if b else None
    return {"lead_to_mql": d(ch["mqls"], ch["leads"]), "mql_to_sal": d(ch["sals"], ch["mqls"]),
            "sal_to_sql": d(ch["sqls"], ch["sals"]), "sql_to_opp": d(ch["opps"], ch["sqls"]),
            "cpl": d(ch["spend"], ch["leads"]), "cpql": d(ch["spend"], ch["sqls"]),
            "cost_per_opp": d(ch["spend"], ch["opps"]), "pipeline_per_spend": d(ch["pipeline"], ch["spend"])}
```
