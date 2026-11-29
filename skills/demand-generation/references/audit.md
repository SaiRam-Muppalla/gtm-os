# Demand generation audit

Sources: MCK-AU-006, upgraded. Differences from the source: evidence-based scoring on a 0 to 4 scale (the agent reads CRM exports and artifacts rather than relying on self-scores); added dimensions for creation vs capture, signals and dark social, scoring, and speed-to-lead.

## Scope
Assess the full demand engine: definitions and targets, creation and capture balance, signals and attribution, scoring and routing, funnel design, nurture, handoff and SLAs, measurement and learning. Read only. Evidence: CRM export (two or more full periods with source, stage dates and outcomes), definition documents, funnel specs, calendars, form and landing page review, routing and SLA logs, dashboards, sales feedback (reason-coded rejections or interviews), spend by channel. Unknown scores are excluded from the average and listed as findings.

## Dimensions
Anchors: 0 absent, 1 ad hoc, 2 defined but inconsistent, 3 consistent, 4 consistent and improved from evidence.
| # | Dimension | What good looks like | Evidence | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|---|
| D1 | Definitions and agreement | Written lead, MQL, SAL, SQL as CRM-observable rules signed by sales | Definition doc, CRM field logic | None | Verbal, differs by person | Written, not used | Used in CRM; sales signed | Recalibrated from reason-coded feedback |
| D2 | Targets from revenue | Pipeline and lead targets derived from revenue, ACV, win rate, stage rates, with capacity check | Target model | No target | Arbitrary target | Derived once, stale | Derived with ranges and capacity | Updated each quarter; forecast accuracy tracked |
| D3 | Creation and capture balance | Channels classified; creation indicators tracked; split reviewed | Channel list, indicators, budget | Capture only or unknown | Unclassified mix | Some classification | Split justified with leading indicators | Split adjusted from evidence |
| D4 | Signals and attribution | First-party signals captured; self-reported attribution coded; dark social considered | Tracking spec, form fields, coded answers | None | UTMs only | Some signals, no coding | Signals scored; attribution views reported side by side | Attribution gap used to steer investment |
| D5 | Scoring and routing | Versioned fit x intent x engagement model; hand-raiser bypass; capacity-sized tiers | Model file, routing config | None | Gut feel | Points without decay or fit gate | Validated, versioned, reviewed by sales | Recalibrated on outcomes with intervals |
| D6 | Funnel design and capture | Documented funnels: offer matches intent; justified fields; consent; qualification rules | Funnel specs, form review | None | Generic form | Specs exist, gaps | Complete specs, tested | Offer and field tests drive iteration |
| D7 | Nurture | Intent-based tracks, exit and re-entry rules, reply-based measurement | Tracks, sequences, results | None | One-off blasts | Tracks without exits | Tracks run, measured by reply and meeting | Tracks tuned from segment results |
| D8 | Handoff and speed | SLA defined, measured, escalated; SAL decisions reason-coded; feedback loop | Timestamps, SLA report, rejection mix | None | Assumed | Defined, unmeasured | Measured and mostly met | Escalation works; trend improves |
| D9 | Measurement and diagnosis | Dashboard by channel with quality and cost; stage analysis with intervals; monthly review | Dashboard, diagnosis docs | Volume only | Leads and CPL | Stage rates, no intervals | Monthly review; CPQL by channel | One change per cycle; decisions logged |
| D10 | Capacity and cadence | Plan fits team and sales capacity; funnel count limited; hold periods respected | Plan, capacity table, change log | None | Overloaded | Aware, still over | Within capacity | Capacity data drives planning |

Weight D1, D5, D8 and D9 at 1.5 when the problem is lead quality; weight D2, D3, D4 at 1.5 when the problem is volume or pipeline; otherwise 1.0. State the weights.

## Red flags
- No shared MQL or SQL definition.
- Lead target without a revenue derivation or sales capacity check.
- Pipeline target treated as revenue.
- Capture metrics improving while pipeline falls, and creation inputs reduced.
- Qualification depends on whoever reads the lead.
- Follow-up time untracked or above SLA.
- Reporting on lead volume or CPL only.
- Hand-raisers scored below thresholds and left unworked.
- Conclusions from tiny samples; benchmarks from other companies used as targets.
- More than three funnels launched at once; funnels edited weekly.
- Unconsented or scraped contact data in use.
- Paid spend running without working tracking.

## Maturity levels
| Average (0 to 4) | Level | Meaning |
|---|---|---|
| 0.0 to 0.9 | Ad hoc | Reactive; no definitions or measurement |
| 1.0 to 1.9 | Developing | Some definitions and channels; campaign-led; irregular review |
| 2.0 to 2.9 | Established | Agreed definitions, recurring plan, monthly review |
| 3.0 to 3.5 | Advanced | Documented funnels, scored leads, stage analysis, CPQL by channel |
| 3.6 to 4.0 | Leading | Continuously improving, stable volume and quality, creation and capture balanced by evidence |
Cap at Developing if D1 is 1 or lower, regardless of the average.

## Findings format
```markdown
| ID | Dimension | Score (0-4/Unknown) | Finding | Evidence (path/date) | Impact if unaddressed | Fix | Effort | Priority | Owner | Label (Proven/Inferred/Unknown) |
```
Order by impact then effort. Add a one-paragraph recommendation for the top 3.

## 30/60/90 roadmap skeleton
- Days 0 to 30: agree and document MQL, SAL, SQL and SLAs with sales; derive the target from revenue with ranges and capacity; stand up tracking for source, stage dates, first touch and self-reported attribution; classify channels create vs capture.
- Days 31 to 60: draft and review the scoring model; document each active funnel in `lead-funnel.md`; build the 12-week plan; start measuring SLAs; begin weekly reject review.
- Days 61 to 90: launch dashboards; first funnel diagnosis with intervals; one focused fix; first monthly review with scale or stop decisions; re-score this audit.
Each item has owner, due date, success check.

## AI audit prompt
```
Audit the client's demand generation. Request the CRM export and documents listed under Evidence; do not accept self-scores. Score D1-D10 from 0-4 with cited evidence, mark Unknown where evidence is missing, compute the weighted average with stated weights, apply the cap rule, map to a maturity level. List red flags. Run the funnel analysis (gtm-frameworks/references/funnel-analysis.md) with code on the cohort data. Produce findings in the table format, sorted by impact then effort, label each Proven/Inferred/Unknown, then a 30/60/90 roadmap. Do not invent volumes, rates or benchmarks. Save to 30_analysis/demand-generation__audit.md.
```
