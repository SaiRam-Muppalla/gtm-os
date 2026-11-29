# Playbooks: analytics and ROI (department 09)

Source map: Playbook B = MCK-PB-011. Playbook C folds MCK-WF-016 (7 stages) and MCK-WF-019 (8 stages). Playbooks A, D, E are added. Agent roles are in `references/role-prompts.md`; "Agent" below means that role as a sub-agent or an internal workflow step. Human owners are roles at the client.

Time boxes are defaults `(default)`; scale to data volume.

## Playbook A: Measurement foundation (4 to 6 weeks)
Objective: trusted definitions, reconciled data, a computable unit-economics baseline.
Use when: P13 audit scores D1 or D2 below 2, or the client has no scorecard.

| Phase | Weeks | Steps | Owner | Gate |
|---|---|---|---|---|
| A1 Discover | 1 | P1: data inventory; recompute one headline KPI from raw data; list tracking gaps | Analytics agent; client RevOps or finance contact | Inventory complete; headline recompute gap recorded |
| A2 Define | 1 to 2 | P2: dictionary of core KPIs; decisions on lead, qualified, sourced, new customer, spend, revenue basis; `[APPROVAL]` on definitions | Analytics agent; CMO/CFO sign-off | Definitions signed off; version 1.0 frozen |
| A3 Clean | 2 to 3 | Reconcile spend to ledger; fix source fields; dedupe; log defects; required source field live (via `gtm-operations`) | Analytics agent; RevOps | Reconciliation within tolerance |
| A4 Compute | 3 to 4 | P4 unit economics on stated basis; P3 KPI tree and scorecard v1 | Analytics agent | Baseline CAC, payback, LTV:CAC with labels |
| A5 Spec | 4 to 6 | P10 dashboard spec; schedule pulls; define alerts | Analytics agent; RevOps | Spec acceptance tests written |
Success metrics: reconciliation gap within tolerance; share of new customers with a source field; time from period close to trusted numbers; number of KPIs with a dictionary entry.
Failure points: skipping sign-off on definitions; computing LTV before churn data is clean; building the dashboard before definitions; hiding defects rather than logging them.
Kill criterion: if spend cannot be reconciled after two attempts, stop and escalate: report "unreconciled" and run only MER-type metrics that do not depend on channel spend.

## Playbook B: Executive reporting cadence (10 weeks; from MCK-PB-011)
Prerequisite: one cycle of data exists (even imperfect); a named reporting owner; agreed top commercial priorities.

| Weeks | Steps (source step numbers in brackets) | Gate |
|---|---|---|
| 1 to 2 | Audit current reporting: who gets what, when, format, duplicates [1]; define audiences and needs [2] | Audience matrix complete |
| 3 to 4 | KPI tree (P3) [3]; reporting calendar worked backwards from each executive date, with data-freeze and review deadlines [4] | Calendar with owners and dates |
| 5 to 6 | Build internal review (Playbook C stages 1 to 7) [5]; executive workflow [6]; templates and dashboard spec [7] | One dry run on last period's data |
| 7 to 8 | Pilot a live cycle; collect audience feedback in a 15-minute call [8] | Feedback logged |
| 9 to 10 | Refine KPI set, length and format [9]; formalise cadence document [10]; schedule annual health check [11] | `analytics-roi__cadence.md` approved |

Default cadence: weekly operating metrics (spend, CPQL, speed to lead, pipeline created); monthly executive one-pager plus scorecard; quarterly deep review before board dates with scenarios.
Resource: reporting owner at roughly one fifth to one quarter of a working week (source guidance), less when P10 is automated.
Success metrics: reports on time (share of cycles meeting deadline); KPI set stable (changes only with a logged reason); fewer ad hoc requests; executives quote the numbers in decisions.
Failure points: building around what marketing finds easy to report; KPI creep; treating the pilot as final; reporting activity metrics as outcomes; owner capacity too low.

## Playbook C: Performance review to executive report (each cycle; from MCK-WF-016 and MCK-WF-019)

Internal review (WF-016), 7 stages:
1. Collect and reconcile (P2) [Decision: if data does not reconcile, pause or record an accepted limitation].
2. Headline calculation vs target and prior period.
3. Driver analysis with confidence labels [Decision: driver with Unknown label and high stakes triggers P6 or P7].
4. Risk and watch list with numeric thresholds (parallel with 3).
5. Recommendations: 3 to 5, ranked impact over effort.
6. Challenge: `[SUBAGENT:qa-red-team]` attacks the claims; stakeholder questions collected; strengthen evidence or lower confidence.
7. Finalise; condensed summary of 3 to 5 sentences plus recommendations.

Executive report (WF-019), 8 stages:
1. Audience and purpose (decision or information only).
2. Headline distillation: at most 5 points [Decision: more than 5 essential means cut or appendix].
3. Commercial framing: revenue, cost, margin, risk.
4. Narrative: position, change, response.
5. Visuals: at most 3 to 4, each with takeaway.
6. Recommendation and ask [Decision: ask lacks evidence means run P5 first or soften].
7. Pre-empt the audience's known questions [Decision: no good answer yet means state the gap or delay].
8. Finalise to the right length; claim-proof map.

Timeline: internal review T+3 working days after data freeze; executive report T+5. Keep the dashboard and report on one data model.
Triggers for an unscheduled review: ROMS falls for 2 consecutive periods (source rule), CAC payback crosses the client ceiling, forecast bias same sign for 3 periods, reconciliation gap above tolerance.
Success metrics: time from close to report; recommendations actioned; claims challenged successfully (fewer over time).

## Playbook D: ROI proof and budget reallocation (6 to 10 weeks)
Objective: decide where the next unit of spend goes, with evidence that survives a CFO challenge.
Use when: budget decision due; spend growing without reallocation; channels disputing credit.

| Phase | Steps | Gate |
|---|---|---|
| D1 Baseline | P4 unit economics by channel and segment; P5 mix vs rate decomposition | Channel CAC with sample labels |
| D2 Attribution | P6 with comparator and self-reported capture | Flagged model-dependent channels listed |
| D3 Proof | P7 test for the 1 to 2 highest-stakes flagged channels; run via `conversion-retention` or `campaigns-launches` | Decision rule written before launch; read-out within planned window |
| D4 Allocate | `gtm-frameworks/references/resource-allocation.md` using test-calibrated returns; apply constraints (contracts, ramp time); stage the move (default: shift no more than one quarter of a channel's budget per cycle) | Reallocation plan with trigger and rollback |
| D5 Stress | P9 scenarios on the new allocation | No-regrets vs contingent list |
| D6 Decide | Decision memo (`gtm-templates/references/decision-memo.md`); `[APPROVAL]` | Client decision logged |
Success: marginal return per currency unit improves on the stated metric over the next 2 periods; test-calibrated allocation retained.
Failure points: cutting on last-touch evidence; reallocating all at once; treating unmeasured brand spend as zero value; ignoring ramp lag.

## Playbook E: Forecasting rhythm (quarterly, with monthly refresh)
1. Month start: refresh opportunity export; run P8; commit forecast file.
2. Mid-month: compare pace to forecast; update leading indicators for scenario triggers.
3. Month end: score the forecast (WAPE, bias); log the cause of misses by driver (stage probabilities, creation volume, slippage).
4. Quarter start: re-calibrate stage probabilities and cohort curves; re-run scenarios; update the board view.
Gate: accuracy log current; any bias persisting 3 periods triggers a recalibration task.
Failure points: overwriting old forecasts; ignoring slippage; the sales team's forecast and the analytics forecast diverging without reconciliation (reconcile weekly and record the gap).

## Playbook F: Agent-run reporting automation (4 to 6 weeks, after A and B)
Goal: routine pulls, checks and draft commentary run automatically; humans review exceptions and approve sends.
Steps: (1) list each recurring report step; (2) classify with the gating table in `gtm-operations/references/automation-and-agents.md`; (3) schedule data pulls via authorised `[CONNECTOR:sheets|crm]`; (4) automate P2 checks and fail the run on breach; (5) generate scorecard and draft commentary with `[CODE]`; (6) human reviews numbers and commentary; (7) `[APPROVAL]` to send; (8) log runs.
Gate: a deliberate bad input (duplicate rows) is caught by the checks in a dry run.
Failure points: unattended publishing; checks that warn but never block; commentary written before numbers are verified.
