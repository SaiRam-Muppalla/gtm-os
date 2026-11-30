---
name: gtm-diagnostic
description: >-
  Runs a cross-department GTM maturity audit. Scores all 10 GTM departments on
  one evidence-capped 0–4 scale, builds a maturity heatmap, picks the 1–3
  binding constraints on the revenue path weighted by impact, and outputs
  prioritized findings with a 10/30/60/90-day roadmap. Offers a 20-minute
  quick-scan (25 questions, pre-filled from known context) and a full mode that
  reads each department's audit.md. Use when a client wants a GTM audit, health
  check, maturity baseline or re-score, when an engagement needs its Phase 1
  diagnosis, or when an ask is too vague to scope. Triggers: "audit our GTM",
  "GTM health check", "what is holding back growth", "where should we focus",
  "diagnose our marketing and sales", "maturity assessment", "fix our GTM",
  "re-score after 90 days".
metadata:
  version: "1.0.0"
  modes: "consult, execute"
---

# GTM Diagnostic

Find the 1–3 constraints that most limit the client's revenue engine, prove them with graded evidence, and hand over a sequenced 10/30/60/90 fix.

## Use when
- A client asks what is wrong with their GTM, or where to focus first.
- `engagement-lifecycle` reaches Phase 1 (Diagnose) and needs a baseline.
- An ask is ambiguous ("fix our GTM") and a quick-scan is the fastest way to scope it.
- A running engagement or retainer reaches day 90, or a monthly re-score is due.

## Do not use when
- The client wants one specific deliverable (an ICP, a sequence, a post sprint): route to that skill (`customer-research`, `outbound-sequences`, `linkedin-content-engine`) and skip the audit.
- Only one department needs a deep audit and the constraint is already agreed: run that department skill's own audit procedure with its `<dept>/references/audit.md`.
- The question is a single metric investigation (why did CAC rise): use `analytics-roi`.
- The client needs a full engagement plan: start in `engagement-lifecycle`, which calls this skill.

## Inputs

| Input | Required | Source | If missing |
|---|---|---|---|
| Client profile: stage, business model, motion, ICP summary | Yes | profile | Create via `engagement-lifecycle` P1. Standalone: append stage and objective to `00_engagement/question-queue.md` and ask in one round with recommended answers (scope questions only). |
| Engagement objective (primary metric) | Yes | prior-artifact:00_engagement/engagement-lifecycle__charter.md | Ask once. Recommended: "new-logo pipeline". Record as a labeled assumption. |
| Departments in scope | No | prior-artifact:00_engagement/engagement-lifecycle__charter.md | Default: all 10. |
| Depth (quick-scan or full) | No | ask | Default: quick-scan first, then full on the constraint candidates plus 09. |
| Department audit files | Yes (full mode) | prior-artifact:`<dept>/references/audit.md` (repo files, listed in P4) | Score that department from its quick-scan items, confidence Low, log an open issue. |
| Evidence: strategy docs, CRM exports, dashboards, reports, campaign plans | Yes (full mode) | connector:crm, connector:drive, connector:sheets, ask | Put it in the data request; score the dimension unscored (E0). |
| Funnel stage data | No | connector:crm, ask | Skip the funnel cross-check and say so. |
| Public footprint: website, public LinkedIn pages, job ads, reviews | No | research | Skip the outside-in pass and say so. |
| Client self-scores | No | ask | Skip calibration. |
| Prior diagnostic | No | prior-artifact:30_analysis/gtm-diagnostic__scores.json | Treat this run as the first baseline. |

## Modes
- **CONSULT (default).** Diagnose and recommend: scope, evidence, scores, heatmap, binding constraints, findings, 10/30/60/90 roadmap, readout.
- **EXECUTE.** Triggered when the client says "run it" or the engagement plan includes the diagnostic as a workstream. Builds the working assets: the evidence register, the scored JSON, the rendered heatmap, the consolidated data request sent to the client contact, the roadmap loaded into `engagement-lifecycle`'s workplan, and the re-score scheduled (after approval).
- **Depth.** QUICK-SCAN (about 20 minutes, 25 questions, confidence Low) or FULL (every dimension of every in-scope department's `<dept>/references/audit.md`, evidence-graded). Default: QUICK-SCAN, then FULL on the candidates.

## Procedures

### P1. Scope the diagnostic
**Goal:** fix depth, departments, the objective weights column and stage targets before any scoring.
**Steps:**
1. RECOVER: read `10_context/client-profile.md` (primary copy; never overwrite), the charter, `00_engagement/decisions.md` and any prior `30_analysis/gtm-diagnostic__*` files `[LOG]`.
2. Pick the impact-weight column from the charter objective (`references/heatmap-and-prioritization.md` §4). If none, `[ASK]` once with "new-logo pipeline" as the recommended answer.
3. Pick the stage S1–S4 and the targets (`references/scoring-model.md` §9). Apply objective overrides and log them.
4. Pick depth: QUICK-SCAN when no prior diagnostic exists or the ask is ambiguous; FULL for departments the charter names, or the quick-scan candidates plus 09.
5. List the in-scope departments. Mark N/A only with a charter reason.
**Artifact:** `30_analysis/gtm-diagnostic__scope.md`
**Gate:** objective column, stage, targets, depth and department list are written; every N/A cites a charter decision.

### P2. Pre-fill and outside-in scan
**Goal:** answer everything answerable without asking the client.
**Steps:**
1. Mine the profile, data room and prior artifacts for answers to quick-scan items and audit dimensions.
2. Outside-in, read-only: `[WEB_FETCH]` the website (home, product, pricing, about, careers); `[WEB_SEARCH]` the company, its named competitors and recent news; read public company pages and job ads. Use `[BROWSER]` only in an existing signed-in session the client authorized. Never contact anyone, fill forms, create accounts or use paid data tools.
3. Record each observation with its URL and access date as E2 (`references/scoring-model.md` §2).
**Artifact:** `30_analysis/gtm-diagnostic__evidence-register.md`
**Gate:** every entry has a source and date; no private individual is named (use roles); nothing is graded E3 unless inspected in this session.

### P3. Quick-scan
**Goal:** a provisional heatmap and up to 3 constraint candidates in about 20 minutes.
**Steps:** run `references/quick-scan.md` §1–3: pre-fill, queue the unanswered items, one numbered `[ASK]` round merged with the lifecycle question round (top items by impact times uncertainty; the rest are E0 "not asked"), grade, cap, score, heatmap, candidates. Fact questions get no recommended answer ("Recommended: not sure").
**Artifact:** `30_analysis/gtm-diagnostic__quick-scan.md`
**Gate:** all 25 items answered or marked E0; the title says "provisional, self-reported, confidence Low"; at most 3 candidates; a recommended full-mode scope is stated.

### P4. Full audit
**Goal:** evidence-graded scores for every dimension of every in-scope department.
**Steps:**
1. Load each in-scope department file. Use the `## Dimensions` table (dimension, what good looks like, evidence, 0–4 anchors, any weights), `## Red flags`, `## Maturity levels` (the department's own roll-up and cap rules, applied in P5) and `## Findings format`:

   | Dept | File | Evidence reviewer `[SUBAGENT:<role>]` |
   |---|---|---|
   | 01 | `gtm-strategy/references/audit.md` | gtm-strategist |
   | 02 | `market-intelligence/references/audit.md` | market-intel-analyst |
   | 03 | `customer-research/references/audit.md` | customer-insights-analyst |
   | 04 | `positioning-messaging/references/audit.md` | gtm-strategist |
   | 05 | `content-thought-leadership/references/audit.md` | content-strategist |
   | 06 | `demand-generation/references/audit.md` | revops-analyst |
   | 07 | `campaigns-launches/references/audit.md` | content-strategist |
   | 08 | `conversion-retention/references/audit.md` | sales-strategist |
   | 09 | `analytics-roi/references/audit.md` | revops-analyst |
   | 10 | `gtm-operations/references/audit.md` | revops-analyst |

2. Merge every department's evidence column into one numbered data request, deduplicated, each item tied to its dimension and marked "needed for score above N". Send it in one round `[ASK]`.
3. Reviewers may run in parallel; each returns the evidence found and a proposed score with rationale. The engagement lead finalizes every score, using `references/scoring-model.md` §3, so one standard applies across departments.
4. Apply the evidence caps. Record `claimed_level` where a cap bites. Record triggered red flags.
5. Inter-rater check `[SUBAGENT:qa-red-team]` (`references/scoring-model.md` §5). Reconcile disagreements greater than 1 level against the anchor text.
6. If a department file is missing or lacks the required sections, fall back to its quick-scan items and log an open issue.
**Artifact:** `30_analysis/gtm-diagnostic__scores.json`
**Gate:** every in-scope dimension is scored or unscored with a reason; no score exceeds its cap; every rationale cites anchor wording and an evidence reference; the inter-rater check is logged.

### P5. Aggregate and build the heatmap
**Goal:** reproducible department scores and a 10-row heatmap.
**Steps:**
1. `[CODE]` compute the department mean, weakest dimension, floor-rule score `D`, the department file's own maturity rule (the stricter wins), coverage and confidence (`references/scoring-model.md` §6). Save the script or formulas beside the output.
2. Build the heatmap table and the two headline lines (GTM index and revenue-path floor), plus "Claims to verify" (`references/heatmap-and-prioritization.md` §3).
3. Optional: render the heatmap as HTML or PNG `[CODE]`.
**Artifact:** `30_analysis/gtm-diagnostic__heatmap.md` (+ `.html` or `.png`)
**Gate:** the arithmetic re-runs to the same numbers; provisional scores are bracketed; the index never appears without the floor.

### P6. Select the binding constraints
**Goal:** 1–3 constraints, the weakest links on the revenue path weighted by impact.
**Steps:** run `references/heatmap-and-prioritization.md` §5: gap, upstream multiplier, CS, rank, the 0.6 × CS selection rule, the symptom-or-cause test, the funnel cross-check, the measurement blind-spot rule and the confidence gate.
**Artifact:** `30_analysis/gtm-diagnostic__constraints.md`
**Gate:** 1–3 constraints, each with CS inputs, weakest dimensions, evidence, symptom-or-cause reasoning, a funnel cross-check (or "no funnel data"), confidence and a so-what; any Low-confidence constraint starts with an evidence action.

### P7. Findings and 10/30/60/90 roadmap
**Goal:** prioritized, evidenced findings and a sequenced roadmap a steerco can approve.
**Steps:**
1. Draft findings in the format of `references/heatmap-and-prioritization.md` §6.1. Score impact and urgency. At most 12 in the main readout.
2. Build the roadmap (§7): at most 3 concurrent workstreams; Day 1–30 starts with constraint #1 and instrumentation.
3. Write 3–7 testable hypotheses from the constraints for the engagement's hypothesis tracker (`gtm-templates/references/hypothesis-tracker.md`). In full engagements the roadmap is an input to `40_strategy/engagement-lifecycle__gtm-plan.md`; use the day 10/30/60/90 scheme.
4. Write the readout answer-first (§8) using `engagement-lifecycle/references/answer-first-writing.md`.
**Artifact:** `40_strategy/gtm-diagnostic__findings-and-roadmap.md`
**Gate:** every finding has an evidence reference, a Proven/Inferred/Unknown label and an action that names a skill and an owner role; every roadmap item has an output path and a dated success measure.

### P8. Red-team and deliver
**Goal:** no unsupported claim reaches the client.
**Steps:**
1. `[SUBAGENT:qa-red-team]`: attack the constraint selection and the top 5 findings; check every score against its cap and every number against its source (`gtm-os/references/protocols/evidence-and-claims.md`).
2. Fix or drop what fails. Re-run P5–P7 if a score changed.
3. Deliver the readout. Report status with the protocol vocabulary (`gtm-os/references/protocols/status-and-reporting.md`): drafted, QA-passed (then approved when the approver releases it).
**Artifact:** `30_analysis/gtm-diagnostic__qa.json` (schema `gtm-os/references/schemas/evaluation.schema.json`)
**Gate:** QA verdict is pass; zero unsourced numbers; every self-reported figure is labeled.

### P9. Re-score
**Goal:** measure movement at day 90 (or monthly on a retainer) and reset the constraints.
**Steps:**
1. Re-run P4 on the constraint departments and any department where the plan changed something, with the same anchors, caps and scorer rules.
2. Compute deltas only for dimensions scored in both runs. Add columns `prior D`, `new D`, `Δ` to the heatmap.
3. Check each roadmap success measure: met, partly met or missed, with evidence.
4. Re-run P6 for the next quarter's constraints. Explain every regression.
**Artifact:** `30_analysis/gtm-diagnostic__rescore-<YYYY-MM-DD>.md`
**Gate:** same evidence rules as the baseline; no delta for a dimension unscored in either run; regressions explained.

## Deliverables

| Artifact | Path | Template | Schema |
|---|---|---|---|
| Scope | `30_analysis/gtm-diagnostic__scope.md` | inline (P1) | — |
| Evidence register | `30_analysis/gtm-diagnostic__evidence-register.md` | inline (P2) | — |
| Quick-scan | `30_analysis/gtm-diagnostic__quick-scan.md` | `references/quick-scan.md` §3 | — |
| Dimension scores | `30_analysis/gtm-diagnostic__scores.json` | `references/scoring-model.md` §10 | inline (scoring-model §10) |
| Heatmap | `30_analysis/gtm-diagnostic__heatmap.md` | `references/heatmap-and-prioritization.md` §3 | — |
| Binding constraints | `30_analysis/gtm-diagnostic__constraints.md` | heatmap-and-prioritization §5 | — |
| Findings and roadmap | `40_strategy/gtm-diagnostic__findings-and-roadmap.md` | heatmap-and-prioritization §6–8 | — |
| Hypotheses (handed on) | `30_analysis/engagement-lifecycle__hypothesis-tracker.md` | `gtm-templates/references/hypothesis-tracker.md` | — |
| QA record | `30_analysis/gtm-diagnostic__qa.json` | — | `gtm-os/references/schemas/evaluation.schema.json` |
| Re-score | `30_analysis/gtm-diagnostic__rescore-<YYYY-MM-DD>.md` | P9 | — |

## Quality gate
Pass rule: every item true. Any false: revise before delivery.
- [ ] Every score is on the 0–4 scale and ≤ its evidence cap; capped claims show `claimed_level`.
- [ ] Unknown is unscored, never 0; every N/A cites a charter decision.
- [ ] Department scores use the floor rule and each department file's own maturity rule (the stricter wins); the arithmetic is saved and reproducible.
- [ ] The heatmap shows confidence per department; quick-scan results say "provisional, confidence Low".
- [ ] 1–3 binding constraints, selected by the algorithm, each passing the symptom-or-cause test.
- [ ] No external benchmark, statistic or "industry average" appears without source, year and `(re-verify before use)`.
- [ ] Every finding has evidence, a label, a so-what and an action naming a skill and an owner role.
- [ ] Roadmap: at most 3 concurrent workstreams; every item has an output path and a dated success measure.
- [ ] Readout leads with the answer; it is at most 12 findings long in the main body.
- [ ] QA red-team pass recorded; status words follow the protocol.

## Approval gates
Follow `gtm-os/references/protocols/autonomy-and-approvals.md`. `[APPROVAL]` is needed before:
- Contacting anyone other than the requesting client contact (interviewing the client's sales team, customers or partners).
- Connecting to or exporting from client systems (CRM, analytics, drive), and any use of personal data inside them.
- Sharing the readout beyond the named approver.
- Creating calendar events or reminders on shared calendars for the re-score.
- Using any paid data source or tool: never proposed by an agent; only on an unprompted user request plus a separate single-question confirmation (`gtm-os/references/protocols/platform-safety.md`).

## Failure modes

| Symptom | Likely cause | Recovery |
|---|---|---|
| Generic findings ("improve alignment") | Scored from impressions, not evidence | Every finding needs an evidence reference; delete findings without one. |
| Invented benchmarks or market numbers | Filling gaps from memory | Remove; use client baselines; label self-reported figures. |
| All departments score 2–3 | Anchors skimmed | Re-score with observable tests; take the lower level when torn. |
| Unknown recorded as 0 | Silence treated as absence | Mark unscored; add to the data request. |
| Ten priorities | Selection rule ignored | Apply the 0.6 × CS rule; cap at 3. |
| Constraint is a symptom | Symptom-or-cause test skipped | Run it; swap in the upstream blocker. |
| Client asked twice for the same evidence | No pre-fill; per-department requests | P2 pre-fill; one merged data request. |
| Quick-scan sold as a certified audit | Labels dropped | Restore "provisional, self-reported, confidence Low". |
| Department `<dept>/references/audit.md` missing or malformed | Upstream lane gap | Fall back to quick-scan items; confidence Low; log an open issue. |
| Claimed interviews or data pulls that did not happen | Status inflation | Report precise status; list what was not done. |

## Handoffs
- `engagement-lifecycle` (Phase 1 to Phase 2; an input to the integrated GTM plan): `30_analysis/gtm-diagnostic__constraints.md`, `40_strategy/gtm-diagnostic__findings-and-roadmap.md`, the hypotheses added to `30_analysis/engagement-lifecycle__hypothesis-tracker.md`.
- Department skills named in the roadmap: their department's rows from `30_analysis/gtm-diagnostic__scores.json` and the findings that cite them.
- `analytics-roi`: the instrumentation items for the constraint's lead metric.
- `qa-red-team`: the evidence register and scores for the inter-rater and claim checks.
- Handoff format: `gtm-os/references/protocols/handoff-contract.md`.

## References
- `references/scoring-model.md`: load before scoring anything; the 0–4 scale, evidence caps, aggregation, targets, record format.
- `references/heatmap-and-prioritization.md`: load at P5–P7; revenue path, impact weights, constraint algorithm, findings and roadmap rules.
- `references/quick-scan.md`: load at P3; the 25 questions and the quick-scan output.
- `gtm-frameworks/references/root-cause-analysis.md`: load when a constraint's cause is disputed.
- `gtm-frameworks/references/funnel-analysis.md`: load for the funnel cross-check.
- `gtm-frameworks/references/kpi-tree.md`: load when choosing the lead metric to instrument.
- `engagement-lifecycle/references/answer-first-writing.md`: load before writing the readout.
