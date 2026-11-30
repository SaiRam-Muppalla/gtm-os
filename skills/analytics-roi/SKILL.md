---
name: analytics-roi
description: >-
  Measures GTM performance and return: defines KPIs and metric definitions, computes unit economics (CAC, payback, LTV, LTV:CAC, contribution margin) from client data files, chooses an attribution approach, designs incrementality tests, forecasts pipeline, plans scenarios, builds the KPI scorecard and dashboard spec, and writes the executive report. Use when asked to measure marketing or GTM ROI, build a scorecard or dashboard, explain why performance moved, pick an attribution model, forecast pipeline or revenue, stress-test a budget, audit measurement maturity, or report to a board or CEO. Department 09 (GTM Analytics and ROI).
metadata:
  version: "1.0.0"
  department: "09"
  modes: "consult, execute"
---

# GTM Analytics and ROI

Mission: give the client one trusted, reconciled, decision-ready view of what GTM spend produces, why it moved, and what to do next, and keep that view current.

## Use when
- The client asks "is GTM working", "what is our CAC/payback/ROI", "which channel drives revenue", "build a scorecard/dashboard", "write the board/CEO update", "forecast pipeline", "stress-test the budget".
- A performance review or reporting cadence is due, or a KPI moved and nobody can say why.
- Measurement maturity needs an audit (also invoked by `gtm-diagnostic`).

## Do not use when
- The task is to run experiments or CRO tests: use `conversion-retention` (this skill only designs measurement-grade holdouts and reads results).
- The task is budget strategy or growth-opportunity choice: use `gtm-strategy` (this skill supplies the evidence).
- The task is CRM, tooling, process, RACI or automation design: use `gtm-operations`.
- Campaign set-up and ad-platform optimisation: use `campaigns-launches`.
- The client has no data at all and wants a plan: run P1, then hand off to `gtm-strategy`; do not fabricate baselines.

## Inputs

| Input | Required | Source | If missing |
|---|---|---|---|
| Decision the analysis supports (budget shift, board update, forecast, audit) | Yes | ask | Ask. Do not start analysis without it. |
| Reporting period and comparison period | Yes | ask | Default: last full month vs prior month and same month last year; label as assumption. |
| Spend by channel and period, reconciled to invoices/ledger | Yes | connector:sheets / prior-artifact:`10_context/inputs/` | Ask. If only platform-reported spend exists, proceed and flag "unreconciled" on every output. |
| Funnel data: leads, qualified leads, opportunities, closed-won, with source and dates | Yes | connector:crm | Ask for export. If absent, restrict to spend/traffic metrics and say so. |
| Customer and revenue data: new customers, ARPA/ACV, gross margin, churn/retention | For unit economics | connector:crm / ask | Compute CAC and ROMS only; mark LTV, payback "not computable" with the missing field named. |
| Targets/budget per KPI | No | ask | Mark "no target set". Never invent a target. |
| Attribution in use and journey length | For attribution | ask | Assume "platform default, never reviewed" and recommend P6. |
| Known external factors (seasonality, pricing change, launches, outages) | No | ask | Note "none supplied". |
| Audience for the output (board, CEO, CFO, team) | For reporting | ask / profile | Default CEO plus CFO; label as assumption. |
| Client profile | Yes | profile | `profiles/_template.md` fields; ask for gaps. |

## Modes
- **CONSULT** (default when the client has no data room or asks "what should we measure"): diagnose measurement, define KPIs and definitions, recommend attribution and forecasting methods, produce a plan.
- **EXECUTE** (trigger: client data files exist in `10_context/inputs/` or a connector is authorised): run the [CODE] procedures, compute metrics, build the scorecard, dashboard spec and report. EXECUTE always runs P2 (data checks) first. Publishing or sending any report is an `[APPROVAL]` action.

## Procedures

### P1 Intake and measurement baseline
**Goal:** Know the decision, the data that exists, and how trusted it is.
**Steps:**
1. `[ASK]` one numbered round (recommended answer each): decision supported; periods; data sources; audience; current KPI list; current attribution; who owns reporting.
2. Inventory every data source: system, owner, fields, refresh, known gaps. Classify each as `touchpoint-level`, `channel-summary`, or `platform-reported-only`.
3. Read `references/audit.md` Dimensions D1 to D8 and give a provisional 0 to 4 score per dimension with the evidence seen so far.
4. Log assumptions to `00_engagement/assumptions.md` using the assumption schema (`gtm-os/references/schemas/assumption.schema.json`).
**Artifact:** `70_measurement/analytics-roi__data-inventory.md`
**Gate:** Every KPI the client wants has a named source system, or is listed as a "tracking gap".

### P2 Data hygiene and definitions governance
**Goal:** One definition per metric, reconciled data, documented known defects.
**Steps:**
1. Build the metric dictionary (`references/kpis.md` section Metric dictionary): name, formula, numerator, denominator, unit, grain, source, owner, inclusion/exclusion rules, version, change log. Resolve every term in `references/kpis.md` section Definitions that must be fixed (qualified lead, marketing-sourced, new customer, pipeline, spend).
2. `[CODE]` run the hygiene checks in `references/unit-economics.md` section Data checks: duplicates, null sources, impossible dates (close before create), negative or zero values, currency mix, UTM coverage, channel sums vs reported totals, spend vs invoices.
3. Record each defect: field, count, rows affected, effect on metrics, fix owner. Flag; never silently repair. If a repair is applied (dedupe, null to "unknown"), record the rule.
4. Freeze definitions: a change needs a version bump and a restated prior period.
**Artifact:** `70_measurement/analytics-roi__metric-dictionary.md`, `70_measurement/analytics-roi__data-quality-log.md`
**Gate:** Channel figures reconcile to totals within the tolerance in `references/kpis.md` (default tolerance: 1 percent of total spend, 0 unexplained rows); every defect has an owner or an accepted-limitation note.

### P3 KPI tree and scorecard design
**Goal:** Every reported metric traces to one top-level objective; the rest is retired.
**Steps:**
1. Fix one top-level objective (for example profitable pipeline growth). If two compete, build two trees.
2. Build the tree with `gtm-frameworks/references/kpi-tree.md`: 2 to 4 strategic KPIs, operational KPIs, leading indicators, owner role and cadence per node.
3. Build the value driver tree for the top commercial outcome with `gtm-frameworks/references/value-driver-tree.md` and rank drivers by leverage times gap times feasibility.
4. Map the client's existing metrics onto the tree. Mark retire, keep, new, gap.
5. Set KPI thresholds using `references/kpis.md` (default status rule is in the scorecard template).
**Artifact:** `70_measurement/analytics-roi__kpi-tree.md`
**Gate:** No orphan metric; every node has owner, cadence, definition ID; at most 12 KPIs on the executive scorecard (default).

### P4 Unit economics (EXECUTE with [CODE])
**Goal:** Computed CAC (blended and paid), payback, LTV, LTV:CAC, contribution margin, by segment/channel where data allows.
**Steps:**
1. Confirm P2 gate passed. Load `references/unit-economics.md`; choose the variant (subscription, transactional, services) and state it.
2. `[CODE]` run the calculator spec in `references/unit-economics.md` on files in `10_context/inputs/`. Save the script as `70_measurement/analytics-roi__unit-economics-calc.py` and the output as JSON plus a markdown table.
3. Show CAC in two bases: program-only and fully loaded. Show blended and paid separately. State which headline is used and why.
4. Run sensitivity: churn plus or minus a defined step, margin plus or minus a defined step, CAC plus or minus a defined step (defaults in the reference).
5. Label each metric Proven (computed from reconciled data), Inferred (assumption-dependent), or Unknown (missing input), per `gtm-os/references/protocols/evidence-and-claims.md`.
**Artifact:** `70_measurement/analytics-roi__unit-economics.md` and `.json`
**Gate:** Every number reproduces from the script; every assumption listed; no metric computed from fewer observations than the minimum in the reference without a "low sample" label.

### P5 Performance review (variance and driver analysis)
**Goal:** What happened vs target and vs prior period, why, and what to change.
**Steps:**
1. Reconcile (P2 gate). Compute headline: spend, output (leads, pipeline, revenue), efficiency (ROMS or CAC), each vs target and vs prior period, absolute and relative.
2. `[CODE]` decompose the change in the top outcome with the multiplicative or log-share method in `references/kpis.md` section Variance decomposition; separate volume, rate and mix effects by channel.
3. Diagnose the funnel stage that moved (`gtm-frameworks/references/funnel-analysis.md`).
4. For the top 2 to 3 movements, state the driver with a label: Proven (data shows it directly), Inferred (consistent, untested), Unknown (needs a test). Never write causal language for Inferred or Unknown drivers.
5. Build a risk/watch list: each item with current value, trend, and the threshold that escalates it.
6. Draft 3 to 5 recommendations ranked by impact over effort, each with expected effect range, owner role, date, and how it will be verified.
7. Run a challenge pass (`[SUBAGENT:qa-red-team]`): which claim would a CFO attack, and what evidence closes it.
**Artifact:** `70_measurement/analytics-roi__performance-review.md`
**Gate:** Headline at most 6 sentences; every driver labelled; every watch item has a numeric threshold; recommendations are specific, ranked and owned.

### P6 Attribution selection and analysis
**Goal:** A deliberately chosen, bias-labelled attribution view, triangulated with at least one independent view.
**Steps:**
1. Read `references/attribution.md`. Classify data level and journey length; apply the selection rules; state the model and its known bias before any result.
2. `[CODE]` score the same data under the chosen model and at least one alternative (default: last-touch, position-based 40/20/40, plus self-reported if collected). Output the rank-change table.
3. Flag channels whose credit changes materially across models (default: rank moves 2 or more places or credit moves more than one third of its value). These are not safe to cut or scale on attribution alone.
4. Propose the independent check (self-reported source, holdout, MMM) for each flagged channel.
5. Recommend tracking fixes (UTM policy, CRM source fields, offline capture).
**Artifact:** `70_measurement/analytics-roi__attribution.md`
**Gate:** Model named with bias; sensitivity table present; no output phrased as causal proof; budget actions split into "safe now" and "test first".

### P7 Incrementality test design
**Goal:** A test plan that can falsify a channel's claimed contribution.
**Steps:**
1. Select the design with the decision table in `references/attribution.md` section Incrementality: audience holdout, geo holdout, conversion lift, budget pause, or switchback.
2. Specify: hypothesis, unit of randomisation, treatment/control, duration, primary metric, minimum detectable effect, sample or spend needed (`gtm-frameworks/references/experiment-design.md`), contamination risks, decision rule, kill criterion.
3. Pre-register the decision rule in `00_engagement/decisions.md` before launch.
4. Hand execution to `conversion-retention` or `campaigns-launches`; reading results returns here (P5).
**Artifact:** `70_measurement/analytics-roi__test-design.md`
**Gate:** Decision rule written before data arrives; the test can come out against the channel.
**Stop:** Budget or traffic too small to detect the stated effect: say so, use self-reported attribution and sequential pauses instead.

### P8 Pipeline forecasting
**Goal:** A forecast with a range, an accuracy record, and named assumptions.
**Steps:**
1. Read `references/forecasting.md`. Pick the method by data volume: stage-weighted (default for under 12 months history), cohort/lag (default with 12 or more months), scenario overlay always.
2. `[CODE]` build the forecast from the opportunity export; back-test on the last 2 to 4 closed periods; report bias and WAPE.
3. Produce base, downside, upside by changing named drivers, not by multiplying the base.
4. Commit the forecast and log it; score it next period (forecast vs actual).
**Artifact:** `70_measurement/analytics-roi__forecast.md` and `.json`
**Gate:** Back-test exists; range shown, not a single number; forecast file is versioned and immutable once committed.

### P9 Scenario planning and budget stress test
**Goal:** Robust plan across plausible futures: no-regrets vs contingent actions, with triggers.
**Steps:** Run `gtm-frameworks/references/scenario-planning.md` on the plan under test (budget or targets), using P8 outputs as the base. Add leading indicators with numeric triggers and a review date.
**Artifact:** `70_measurement/analytics-roi__scenarios.md`
**Gate:** 3 to 4 scenarios (default), no blended single forecast, each trigger has threshold, source and owner.

### P10 KPI scorecard and dashboard spec (EXECUTE)
**Goal:** The recurring scorecard populated, and a build-ready dashboard spec.
**Steps:**
1. `[CODE]` populate `gtm-templates/references/kpi-scorecard.md` from P4 to P5 outputs: variance, status flags, commentary for every at-risk or off-track row.
2. Write the dashboard spec using `references/kpis.md` section Dashboard spec: audience views, tiles, charts, filters, refresh, data lineage, definitions link, alert rules, access.
3. If a build tool is connected `[CONNECTOR:sheets]`, create the sheet from the spec; the BI tool choice is a recommendation, not an action (see `gtm-operations` P7).
4. Keep the dashboard and the executive report on one data model; one number, one source.
**Artifact:** `70_measurement/analytics-roi__kpi-scorecard.md`, `70_measurement/analytics-roi__dashboard-spec.md`
**Gate:** Scorecard figures equal the P4 to P5 outputs to the stated rounding; every KPI links to a dictionary ID.

### P11 Executive report (EXECUTE)
**Goal:** A decision-focused report an executive can act on in minutes.
**Steps:**
1. Define audience, time budget, decision or ask (WF-019 stage 1). If informational only, say so.
2. Distil to at most 5 headline points, each in commercial terms (revenue, cost, margin, risk), activity metrics only as support.
3. Build narrative: position, what changed and why, what we do. Select at most 3 to 4 visuals, each with a one-line takeaway. Render charts with `[CODE]`; check them visually.
4. Follow `gtm-templates/references/executive-report.md`. Pre-empt the audience's known questions.
5. Run the claim-proof map: each sentence with a number points to a file and cell.
6. `[APPROVAL]` before sending or publishing.
**Artifact:** `70_measurement/analytics-roi__executive-report.md`
**Gate:** Claim-proof map complete; at most 5 headlines; ask stated or "no decision requested"; QA pass by `qa-red-team`.

### P12 Reporting cadence
**Goal:** A repeatable rhythm so reporting is never ad hoc.
**Steps:** Audit current reporting; define audiences; set calendar working backwards from each executive date; define the internal review that precedes every report; pilot one cycle; refine; formalise; schedule an annual health check. Detail in `references/playbooks.md` Playbook B.
**Artifact:** `70_measurement/analytics-roi__cadence.md`
**Gate:** Each report has an owner, deadline, data-freeze date and review step.

### P13 Measurement audit
**Goal:** Maturity level, prioritised findings, 30/60/90 plan.
**Steps:** Run `references/audit.md` with evidence, score 0 to 4 per dimension, apply the red-flag list, set the maturity level (lowest dimension caps it), write findings in the findings format. Scores come from evidence seen, not self-assessment alone; mark self-reported items as such.
**Artifact:** `70_measurement/analytics-roi__audit.md`
**Gate:** Every score cites evidence; every High finding has an owner and date.

## Deliverables

| Artifact | Path | Template | Schema |
|---|---|---|---|
| Data inventory | `70_measurement/analytics-roi__data-inventory.md` | n/a | n/a |
| Metric dictionary and data-quality log | `70_measurement/analytics-roi__metric-dictionary.md`, `...__data-quality-log.md` | n/a | `kpi` |
| KPI tree | `70_measurement/analytics-roi__kpi-tree.md` | `gtm-frameworks/references/kpi-tree.md` | `kpi` |
| Unit economics (script, md, json) | `70_measurement/analytics-roi__unit-economics.*` | n/a | `kpi` |
| Performance review | `70_measurement/analytics-roi__performance-review.md` | n/a | n/a |
| Attribution analysis | `70_measurement/analytics-roi__attribution.md` | n/a | n/a |
| Test design | `70_measurement/analytics-roi__test-design.md` | `gtm-templates/references/experiment-brief.md` | n/a |
| Forecast | `70_measurement/analytics-roi__forecast.*` | n/a | none (forecasts are not sales opportunities) |
| Scenarios | `70_measurement/analytics-roi__scenarios.md` | n/a | none (log assumptions in `00_engagement/assumptions.md`) |
| KPI scorecard | `70_measurement/analytics-roi__kpi-scorecard.md` | `gtm-templates/references/kpi-scorecard.md` | `kpi` |
| Dashboard spec | `70_measurement/analytics-roi__dashboard-spec.md` | n/a | `kpi` |
| Executive report | `70_measurement/analytics-roi__executive-report.md` | `gtm-templates/references/executive-report.md` | n/a |
| Cadence | `70_measurement/analytics-roi__cadence.md` | `gtm-templates/references/steerco-update.md` | n/a |
| Measurement audit | `70_measurement/analytics-roi__audit.md` | n/a | none (`evaluation` is for `qa-red-team` only) |

## Quality gate
All items must be true; if any is false, revise before delivery.
- [ ] Every figure traces to a client file, a script output or a labelled assumption.
- [ ] Data reconciled; every inconsistency flagged, none silently resolved.
- [ ] Each metric used has a dictionary entry; definitions unchanged or version-bumped.
- [ ] Unit economics show basis (program-only vs fully loaded; blended vs paid) and sample size.
- [ ] Every driver labelled Proven, Inferred or Unknown; no causal language for the last two.
- [ ] Attribution output names model and bias, includes a sensitivity view, and is not presented as proof.
- [ ] Forecast is a range with a back-test and named assumptions.
- [ ] Activity metrics are separated from commercial outcomes.
- [ ] Recommendations are ranked, owned, dated and testable.
- [ ] No third-party statistic without source, year and "(re-verify before use)".
- [ ] No fabricated target, benchmark, client name or traction number.
- [ ] Independent QA (`qa-red-team`) reviewed the headline claims for P5, P11 and any budget-moving recommendation.

## Approval gates
Per `gtm-os/references/protocols/autonomy-and-approvals.md`, an explicit human yes is required to:
- Send or publish any report to executives, investors or the board.
- Change a live definition, target or attribution model that other teams rely on (restating history).
- Move budget or pause a channel on the basis of this analysis.
- Launch a holdout or pause test that withholds spend or audience.
- Write to a client system of record (CRM fields, BI models), or connect a new data source holding personal data.
- Use any paid analytics, BI or attribution tool or tier.

## Failure modes

| Symptom | Likely cause | Recovery |
|---|---|---|
| Channel totals do not match the ledger | Platform-reported spend, currency or tax mismatch, duplicate imports | Stop at P2; reconcile to invoices; if impossible, label "unreconciled" and widen tolerance in writing |
| CAC looks excellent | Organic and brand customers in the denominator with paid-only spend, or sales cost omitted | Show blended and paid CAC separately; show fully loaded basis |
| LTV is huge | Churn from a young cohort, no lifetime cap, revenue not margin | Cap lifetime (default 5 years), use gross margin, use cohort churn, label Inferred |
| Agent invents a benchmark or target | Pressure to give context | Use "no target set"; cite benchmarks only with source, year, re-verify tag |
| Attribution declared "the answer" | Model output read as causation | Add bias statement, sensitivity table and a test recommendation |
| Generic recommendation ("optimise the funnel") | Skipped driver analysis | Return to P5 step 2 to 4; name the stage, the channel and the lever |
| Forecast is one number | Missing scenario overlay | P8 step 3; produce range and drivers |
| Small sample yields precise-looking ratios | Under 30 closed deals or under 3 cohorts | Show counts next to every ratio; label low sample; prefer ranges |
| Definitions drift between reports | No dictionary or no version control | P2; restate prior periods when definitions change |
| Report is a data dump | No audience or ask defined | P11 step 1; cut to 5 headlines |
| Everything labelled "likely" | Avoiding commitment | Force a verdict per driver; list the test that would upgrade it |
| Dashboard disagrees with the report | Two data models | P10 step 4; single source, rebuild report from dashboard export |

## Handoffs
- To `gtm-strategy`: unit economics, channel efficiency, scenario outputs (`70_measurement/analytics-roi__unit-economics.json`, `__scenarios.md`) for budget choices (`gtm-templates/references/marketing-budget.md`).
- To `demand-generation` and `campaigns-launches`: channel efficiency table, flagged test candidates, tracking fixes.
- To `conversion-retention`: test designs, retention and cohort tables (`__test-design.md`).
- To `gtm-operations`: metric dictionary, tracking-gap list, dashboard spec for build, owners for each KPI.
- To `sales-execution`: pipeline forecast and stage conversion tables.
- To `gtm-diagnostic`: `references/audit.md` scores.
- To `engagement-lifecycle`: `__executive-report.md` for the steering update.
- To `qa-red-team`: P5, P6, P11 drafts for independent claim verification.

## References
- `references/playbooks.md`: Load for the full programmes: measurement foundation, reporting cadence, ROI proof, forecasting rhythm.
- `references/audit.md`: Load for P1 scoring and P13; also read by `gtm-diagnostic`.
- `references/kpis.md`: Load for P2, P3, P5, P10: definitions, formulas, thresholds, dictionary and dashboard spec.
- `references/unit-economics.md`: Load for P4: exact formulas, variants, data checks, calculator spec and reference code.
- `references/attribution.md`: Load for P6, P7: model options, selection rules, incrementality, lightweight MMM.
- `references/forecasting.md`: Load for P8, P9: stage-weighted, cohort, scenario, accuracy tracking.
- `references/role-prompts.md`: Load when delegating to a sub-agent.
- `gtm-frameworks/references/value-driver-tree.md`, `kpi-tree.md`, `scenario-planning.md`: Load in P3, P9.
- `gtm-templates/references/kpi-scorecard.md`, `executive-report.md`: Load in P10, P11.
