# Campaign KPIs (campaign ROI scorecard)

Load at P10-P11. Output rows conform to `gtm-os/references/schemas/kpi.schema.json`. Every figure carries: period, source, attribution method, and whether observed or modelled. No thresholds below are benchmarks; targets come from the client's own history or an agreed baseline.

## Definitions and formulas
| KPI | Formula | Source | Cadence | Notes |
|---|---|---|---|---|
| Spend | Sum of approved spend by channel and campaign | Platform exports, finance | Weekly | Reconcile to invoices monthly |
| Impressions, clicks | Raw counts | Platform | Weekly | Platform-defined; do not compare across platforms unthinkingly |
| CTR | Clicks / impressions | Platform | Weekly | Read with conversion rate |
| Conversion rate | Conversions / visitors or recipients | Analytics | Weekly | Define the denominator explicitly |
| Cost per lead (CPL) | Spend / qualifying leads | Platform + CRM | Weekly | Qualifying defined by sales criteria |
| Cost per qualified opportunity | Spend / opportunities created | CRM | Monthly | Prefer to CPL for B2B |
| CAC (campaign) | Spend / new customers acquired | CRM, billing | Monthly or close-out | Include agreed share of production and tool costs; state which |
| ROAS | Attributed revenue / spend | Analytics, billing | Weekly in campaign, monthly always-on | State attribution method |
| Marketing efficiency | Attributed revenue / total marketing cost | Finance | Quarterly | Includes people costs if the client chooses |
| Payback period | CAC / (monthly gross margin per customer) | Billing, finance | Quarterly | Needs margin input |
| Channel contribution | Channel conversions (or revenue) / campaign total | Analytics | Close-out | Under last-touch it overstates capture channels; also show assisted if available |
| Incremental lift | (Treated rate - holdout rate) / holdout rate | Experiment | Per test | Only from a valid holdout or geo test |
| Test velocity | Experiments completed with a decision / quarter | Experiment log | Quarterly | Counts inconclusive results |
| Organic search health | Clicks, impressions, non-brand clicks, indexed pages, share of URLs passing Core Web Vitals | Search Console, field data | Weekly or monthly | Report ranges and trends, not single days |
| AI-search presence and citation rate | Prompts naming or citing the brand / prompts run (see `seo-geo.md`) | Prompt audit log | Monthly | Report with prompt count, repeats and dates |
| Plan adherence | Actual spend / planned spend by phase | Plan vs actuals | Weekly | Variance needs a stated decision |
| Time to launch variance | Actual - planned dates | Plan | Close-out | Feeds lead-time defaults |

## Attribution rules
1. State the method next to every revenue or conversion figure (first touch, last touch, data-driven platform model, position-based, marketing-mix or incrementality). Never compare across methods.
2. Platform-reported conversions are claims; reconcile with analytics and CRM and report the gap.
3. For B2B with long cycles, report leading indicators in-campaign and revenue at later checkpoints; do not conclude on revenue before the sales cycle has passed.
4. Where privacy, consent or tracking loss hides conversions, report observed and estimated separately and label the estimate method.

## Interpretation and actions
| Pattern | Likely meaning | Action |
|---|---|---|
| High ROAS, low spend | Efficient but possibly capped (small audience) | Test higher spend within approval; watch marginal cost |
| High CTR, low conversion rate | Message-to-landing mismatch | Route to `conversion-retention` CRO; do not retarget first |
| Low CTR, high conversion rate | Narrow but right audience or weak hook | Test hooks; keep targeting |
| CPL good, qualified rate poor | Optimising to wrong event | Change event or add qualification; guardrail |
| One channel dominates last-touch | Capture channel getting credit for demand made elsewhere | Check assisted data; run a holdout before cutting others |
| Spend ahead of plan, results behind | Pacing or targeting issue | Pause or throttle by the decision rule |
| Persistent miss over several periods | Structural problem | Re-run P6; do not keep trimming |

## Executive summary format
```markdown
Period: <dates>   Attribution: <method>   Data status: <observed|modelled>
Headline: <one sentence vs the primary metric target>
Spend vs plan: <actual / planned by phase; variance reason>
Best and weakest channel: <name, one metric explaining each>
Tests: <decision and learning>
Guardrails: <status>
Action taken or recommended (owner, date):
Unknowns and data gaps:
```
