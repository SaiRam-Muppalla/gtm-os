# Heatmap, binding constraints and prioritization

Load after all department scores exist (`30_analysis/gtm-diagnostic__scores.json`). This file turns scores into a 10-department heatmap, picks the 1–3 binding constraints, ranks findings and builds the 10/30/60/90 roadmap.

## 1. The revenue path

Departments sit on one chain. A weak link upstream caps everything downstream.

```
FOUNDATION                      ENGINE                         CONVERSION        ENABLERS (span the chain)
01 Strategy → 02 Market → 03 Customer → 04 Positioning → 05 Content / 06 Demand / 07 Campaigns → 08 Conversion & retention
                                                                                                09 Analytics & ROI · 10 Operations
```

Path order for ties and display: 01, 02, 03, 04, 05, 06, 07, 08, 09, 10.

## 2. Mapping non-department skills onto heatmap rows

The heatmap has 10 rows. Fold the sales-led and channel skills into the row they feed:

| Skill | Heatmap row | Why |
|---|---|---|
| `account-research-prospecting`, `outbound-sequences`, `linkedin-prospecting`, `partner-channel-gtm` | 06 Demand | They create pipeline. |
| `linkedin-content-engine`, `linkedin-presence` | 05 Content | They build attention and authority. |
| `sales-execution` | 08 Conversion | Discovery, qualification and closing convert pipeline. |

When the client's motion is sales-led, add the relevant quick-scan items (QS-15, QS-19) to rows 06 and 08 in full mode as extra dimensions, weighted 1.

## 3. Heatmap format

Write `30_analysis/gtm-diagnostic__heatmap.md` with this table, rows in path order:

| Dept | Score D | Band | Confidence | Weakest dimension (score) | Target | Gap | Impact weight W | Constraint score CS | Rank |
|---|---|---|---|---|---|---|---|---|---|
| 01 GTM strategy | 2.0 | M3 Established | Medium | Budget tied to priorities (1) | 3 | 1.0 | 0.6 | 0.6 | 5 |

Add a `Dept rule` column when any department file's own maturity rule capped `D` (`gtm-diagnostic/references/scoring-model.md` §6 step 4).

Rules:
1. Show provisional scores in square brackets, unscored departments as `unscored`.
2. Under the table write two lines: `GTM index: x.x (impact-weighted)` and `Revenue-path floor: x.x (dept NN)`.
3. Under that, list "Claims to verify": every dimension whose `claimed_level` exceeds `assessed`.
4. Optional rendered heatmap `[CODE]`: an HTML or PNG grid (departments × dimensions or departments × score, confidence). Use one sequential hue from light (0) to dark (4); grey with diagonal hatching for unscored; print the number in every cell; never encode meaning by color alone. Save to `30_analysis/gtm-diagnostic__heatmap.html` or `.png`.

## 4. Impact weights by engagement objective (defaults)

W says how much each department moves the engagement's primary metric. Pick the column from the charter's objective. For a blended objective, average the two columns.

| Dept | New-logo pipeline | Launch | Retention / expansion | Efficiency (CAC, payback) | Market entry | Scale operations |
|---|---|---|---|---|---|---|
| 01 | 0.6 | 0.7 | 0.5 | 0.7 | 0.9 | 0.7 |
| 02 | 0.4 | 0.6 | 0.3 | 0.4 | 1.0 | 0.3 |
| 03 | 0.9 | 0.9 | 0.8 | 0.8 | 0.9 | 0.5 |
| 04 | 0.8 | 1.0 | 0.6 | 0.6 | 0.8 | 0.4 |
| 05 | 0.6 | 0.7 | 0.4 | 0.5 | 0.5 | 0.3 |
| 06 | 1.0 | 0.8 | 0.3 | 0.9 | 0.7 | 0.5 |
| 07 | 0.7 | 0.9 | 0.4 | 0.7 | 0.6 | 0.4 |
| 08 | 0.7 | 0.6 | 1.0 | 0.8 | 0.5 | 0.5 |
| 09 | 0.6 | 0.5 | 0.6 | 1.0 | 0.6 | 0.8 |
| 10 | 0.4 | 0.4 | 0.4 | 0.6 | 0.4 | 1.0 |

These are judgment defaults, not measured values. Say so in the readout, and override them when the client's own data (for example a funnel showing where deals die) points elsewhere. Log overrides in `00_engagement/decisions.md`.

## 5. Binding-constraint algorithm

1. For each department with a score (provisional included): `Gap = max(0, Target − D)`.
2. Upstream multiplier `U`: 1.25 if the department is in the foundation (01, 02, 03, 04) and `D < 2.0`, otherwise 1.0 (default). Reason: engine work built on an undefined ICP or position does not hold.
3. Constraint score: `CS = W × Gap × U`. Compute with `[CODE]` and save the table.
4. Rank by CS, descending. Ties go to the department earlier in path order.
5. Select: #1 always (if CS > 0). Add #2 and #3 only if their CS ≥ 0.6 × CS of #1 (default). Never more than 3.
6. Symptom-or-cause test for each selected department. Ask: "If this department reached target within 90 days and nothing else changed, would the objective's lead metric move?" If the honest answer is no because another department blocks it, the blocker is the constraint: swap it in and record why.
7. Funnel cross-check (when the client has stage data): find the stage with the largest shortfall against the client's own target or trailing baseline (never an external benchmark unless sourced and marked `(re-verify before use)`). If it points to a different department than #1, decide whether it is a symptom of #1 (for example low opportunity conversion caused by a weak ICP) and write the reasoning. If it stays unexplained, lower confidence one step and add a hypothesis to the engagement's hypothesis tracker.
8. Measurement blind spot: if 09 has `D < 1.5`, label every performance-based finding in other departments `Inferred` at best, and put the instrumentation needed for the constraint's lead metric into Day 1–30, whether or not 09 is itself selected.
9. Confidence gate: if a selected constraint has Low confidence, its first roadmap action is evidence collection, time-boxed to 5 working days (default), before any fix is committed.
10. Write `30_analysis/gtm-diagnostic__constraints.md`: for each constraint, the department, CS and its inputs, the weakest dimensions, the evidence, the symptom-or-cause reasoning, the funnel cross-check, confidence, and the "so what" in the client's commercial terms.

## 6. Findings

### 6.1 Format (one block per finding; superset of every department's findings format)

```
F-<nn> | Dept <NN> <name> | Dimension: <name> | Score: <assessed> (claimed <n> if higher) | Evidence: <grade>, <refs>
Finding: <one sentence, observable fact or pattern; no adjectives without evidence>
Label: Proven | Inferred | Unknown
So what: <consequence for the objective, in the client's terms; numbers only from client data, labeled>
Action: <verb + object> via <skill> <procedure> | Owner: <agent role> + <client role> | Effort: S | M | L
Impact: 3 | 2 | 1   Urgency: 3 | 2 | 1   Priority: High | Medium | Low
Verify or kill: <the observation that would show this finding is wrong, or the fix did not work>
```

Keep any extra fields the department `<dept>/references/audit.md` findings format requires, appended after these.

### 6.2 Scoring

- Impact: 3 if the finding sits in a binding-constraint department or blocks one; 2 if it sits on the revenue path elsewhere; 1 otherwise.
- Urgency: 3 if harm is happening now or a dated event is within 30 days (launch, renewal cycle, budget lock); 2 if within the quarter; 1 later.
- Priority = Impact × Urgency: High ≥ 6, Medium 3–4, Low ≤ 2.
- Within a band, order by effort: S before M before L.
- Main readout: at most 12 findings (default). Everything else goes in an appendix.
- Every High finding must have Label Proven or Inferred. An Unknown can be High only as an evidence action ("verify X").

### 6.3 Writing rules

- One finding, one fact pattern. Split compound findings.
- State the evidence, not the virtue: "No MQL definition shared with sales (E3: CRM has no lifecycle field)", not "lead management is immature".
- No generic advice. Every action names a skill and a procedure in this repo, an owner role and an output.

## 7. 10/30/60/90 roadmap construction

Rules:
1. Maximum 3 concurrent workstreams (default). Sequence the rest.
2. Days 1–10 (day 10, first proof): one real asset shipped or one real signal read on constraint #1 (the instrumentation for the objective's lead metric is the usual first proof). Days 11–30 (day 30, foundation): constraint #1's first fix (the smallest change that moves its weakest dimension one level); instrumentation for the objective's lead metric; evidence collection for any Low-confidence constraint; quick wins only if Effort S and they do not compete for the same owner.
3. Days 31–60 (day 60, engine running): embed #1 (owner, cadence, template in use); start #2 and #3; first measured read of the lead metric.
4. Days 61–90 (day 90, results): re-score the constraint departments (P9 in `gtm-diagnostic`); scale, iterate or kill each workstream against its success measure; set the next quarter's constraints.
5. One scheme only: day 10/30/60/90, the same as the workplan and the integrated GTM plan (`engagement-lifecycle/references/phases.md` §4.1). In full engagements this roadmap is an input to `40_strategy/engagement-lifecycle__gtm-plan.md`.
6. Every item names the skill and procedure, the owner role, the output path and a success measure with a date.

Skeleton (`40_strategy/gtm-diagnostic__findings-and-roadmap.md`, roadmap section):

```
## 10/30/60/90 roadmap
| Window | Action | Finding | Skill / procedure | Owner (agent + client) | Output path | Success measure (by date) | Gate |
| Days 1–10 / 11–30 | ... | F-01 | customer-research (ICP validation) | customer-insights-analyst + Head of Sales | 40_strategy/... | ICP checked against <n> won and <n> lost accounts by <date> | ICP dimension re-scored ≥ 2 |
| Days 31–60 | ... |
| Days 61–90 | Re-score constraint departments | all | gtm-diagnostic P9 | engagement lead | 30_analysis/gtm-diagnostic__rescore-<date>.md | Constraint D ≥ target − 0.5 | Steerco decision: scale / iterate / kill |
```

## 8. Readout (answer-first)

Structure `40_strategy/gtm-diagnostic__findings-and-roadmap.md` as:
1. Governing thought, at most 2 sentences: "Your GTM is constrained by <constraint>. Fixing <weakest dimension> first unlocks <objective lead metric>, because <reason>."
2. Heatmap (compact) plus GTM index and revenue-path floor.
3. The 1–3 binding constraints with their so-what.
4. Top findings (at most 12), High first.
5. 10/30/60/90 roadmap.
6. Claims to verify and the data request.
7. Method note: scale, evidence caps, weights used, scorer and inter-rater result, "assessed from evidence supplied, not an independent certification".

Use `engagement-lifecycle/references/answer-first-writing.md` for style.

## 9. Failure modes

| Symptom | Likely cause | Recovery |
|---|---|---|
| Constraint is always 09 or 10 | Enablers scored harshly; objective weights ignored | Use the objective column; apply the symptom-or-cause test; treat 09 instrumentation as Day 1–30 work, not the constraint, unless it ranks top on CS. |
| Five "top priorities" | Selection rule skipped | Apply the 0.6 × CS rule; cap at 3. |
| Constraint picked from scores alone while funnel data says otherwise | Cross-check skipped | Run step 7; explain or swap. |
| Roadmap lists every finding | No capacity rule | Max 3 workstreams; push the rest to the next quarter. |
| External benchmark used to set a gap | Invented or unsourced number | Remove it; use the client's own target or baseline. |
| Findings read as generic best practice | No evidence reference | Rewrite with the evidence grade and reference; delete findings that have none. |
