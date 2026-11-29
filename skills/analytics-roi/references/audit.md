# Audit: GTM analytics and ROI (department 09)

Provenance: MCK-AU-009 (15 diagnostic questions, risk indicators, five maturity levels, findings format). Rescored 0 to 4, regrouped into eight dimensions, evidence tests and automation added. Read by `gtm-diagnostic`.

## Scope
Assess measurement, attribution, unit economics, forecasting and reporting. Not in scope: channel execution quality (`demand-generation`, `campaigns-launches`), CRM process and tooling (`gtm-operations` audit). Time box: 1 to 3 hours of agent work for a standard client. Evidence beats statements: where only self-report exists, mark the score "self-reported" and cap it at 2 unless a file confirms it.

## Dimensions

| ID | Dimension | What good looks like | Evidence to request or test | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|---|
| D1 | Definitions and KPI governance | One written definition per core KPI, versioned, used by all teams and tools | Metric dictionary; recompute last period's marketing-sourced pipeline from raw data and compare to what was reported | No definitions; teams disagree on terms | Some terms defined verbally | Written for some KPIs; not followed or versioned | Dictionary exists, mostly followed, change log partial | Versioned dictionary; changes restate history; recompute matches reported within tolerance |
| D2 | Data quality and reconciliation | Spend reconciles to ledger; source fields complete; defects logged | Spend by channel vs invoices; share of new customers with source; duplicate check; UTM coverage | Cannot trace figures to source | Platform-reported only | Ad hoc reconciliation, gaps unknown | Regular reconciliation, defects known and listed | Automated checks, tolerance met, defect log with owners |
| D3 | KPI tree and scorecard | Every reported KPI traces to one objective; owner and cadence per node | Current KPI list; scorecard; map to tree | Long list, no structure | Activity metrics lead the report | Scorecard exists, not linked to objective | Tree exists; orphans retired; owners named | Tree and scorecard drive reviews; leading indicators validated with lag |
| D4 | Unit economics and ROI | CAC (blended and paid), payback, LTV, LTV:CAC, contribution margin computed on a stated basis | Last unit-economics workbook; check basis and denominator | Not computed | Marketing ROI as platform ROAS only | CAC computed, program-only or blended only | CAC fully loaded, payback and LTV computed, basis stated | By segment and cohort, sensitivity, used in budget decisions |
| D5 | Attribution and testing | Model chosen deliberately, bias named, second view present, tests run | Attribution documentation; self-reported field; list of past tests and their decisions | None or unknown platform default | Last-click by default | Model chosen but no comparator | Primary plus comparator, self-reported capture | Triangulated; incrementality test or MMM calibrates; test results changed a budget |
| D6 | Forecasting and scenarios | Range forecast, back-tested, accuracy tracked, scenarios with triggers | Last 4 forecasts vs actuals; method notes | No forecast | Single number from gut feel | Single number from pipeline sum | Stage-weighted with calibrated probabilities, accuracy tracked | Cohort model plus scenarios, triggers monitored, naive baseline beaten |
| D7 | Reporting cadence and decision use | Scheduled reports, internal review before executive report, decisions traceable to reports | Last three reports; meeting notes; time from period close to trusted view | Ad hoc on request | Irregular, inconsistent metrics | Regular, manual, over two weeks to produce | Cadence fixed, review step exists, within a week | Dashboard-fed, claim-proof map, decisions logged, leadership trusts numbers |
| D8 | Ownership, tooling and automation | Named owner with capacity; stack fit for volume; routine reporting automated | Org chart; tool list; time spent on manual reporting | No owner | Owner is part-time and unsupported | Owner exists, heavy manual work | Owner resourced, partial automation | Automated pipeline with tests, humans review exceptions only |

## Red flags
- Marketing-sourced revenue differs materially when recalculated by two people.
- Channel-reported conversions sum to more than total conversions.
- Attribution model never chosen; platform default inherited.
- Leadership overrides or ignores marketing numbers.
- Reporting takes more than two weeks after period close.
- No driver hypothesis from a past review was ever tested.
- CAC shown without sales cost, or divided by paid spend only while using blended customers.
- LTV shown without churn basis, margin or cap.
- Forecast never scored against actuals.
- KPI definitions or targets changed mid-period without restating.
- Dashboard and executive report show different numbers for the same KPI.
- Agent- or tool-generated numbers published without a human or reproducible check.

## Maturity levels
Overall level = the lowest dimension score among D1, D2 and D7, then capped one level above the mean of the other dimensions (foundations constrain everything).

| Level | Name | Rule |
|---|---|---|
| 1 | Ad hoc | Any of D1, D2, D7 at 0 or 1 |
| 2 | Developing | D1, D2, D7 all at 2 or more |
| 3 | Established | D1, D2, D7 all at 3; at least four others at 2 or more |
| 4 | Advanced | All dimensions at 3 or more; D4 and D5 at 3 or more with tests run |
| 5 | Leading | All dimensions at 4, with decisions logged against forecasts and tests |

## Findings format
For each finding (ordered High first):
```markdown
### F-<n> <one-sentence finding>
- Dimension and score: D<k>, <0-4> (verified | self-reported)
- Evidence: <file/row/quote and where found>
- Commercial risk if unaddressed: <specific consequence; label "client estimate" or "agent estimate", no invented figures>
- Priority: High | Medium | Low (risk x likelihood x ease of fix)
- Fix: <action, owner role, date, procedure reference>
- Verification: <how we will know it worked>
```

## 30/60/90 roadmap skeleton
- Days 1 to 30: freeze definitions; write dictionary; reconcile last two periods of spend; log defects; add required self-reported source field and UTM policy; compute CAC and payback on a stated basis; draft the scorecard.
- Days 31 to 60: KPI tree agreed; attribution choice documented with comparator; first forecast committed with back-test; pilot the internal review plus one executive report; dashboard spec signed off.
- Days 61 to 90: first incrementality test or sequential pause run to read-out; cadence formalised with owners and dates; automate recurring pulls and checks; schedule the next audit (default 6 months).

## AI audit prompt
```
You are the analytics-roi auditor. Inputs: data inventory, last 3 reports, KPI list, spend and CRM exports. Task: score D1 to D8 on 0 to 4 using the anchors in references/audit.md. Rules: (1) A score requires cited evidence (file, field, example). Self-reported statements without a file cap at 2 and are marked self-reported. (2) Recompute at least one headline KPI (marketing-sourced pipeline or CAC) from raw data and compare with the reported value; record the gap. (3) Check each red flag explicitly: present, absent, or not testable. (4) Compute the maturity level with the stated rule. (5) Write findings in the findings format, High first, max 10 findings; every High has an owner role and date. (6) Build the 30/60/90 plan from the High and Medium findings only. (7) Never invent evidence, financial risk figures or benchmarks. Output: a scores table, red-flag table, maturity level with reasoning, findings, roadmap, and list of evidence you could not obtain.
```
