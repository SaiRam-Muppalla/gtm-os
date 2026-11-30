---
name: gtm-strategy
description: >-
  Builds a go-to-market strategy and growth plan: segment structure, beachhead choice, GTM motion selection, positioning hand-off, objectives linked to a KPI tree, ranked growth opportunities, a 90-day growth sprint, and a budget allocation with scenario ranges. Produces the strategy document, 90-day plan and budget model as files. Use when a company has no written GTM or marketing strategy, starts a planning period, must pick a segment or motion, needs a ranked growth backlog, a quarterly plan, a budget split, or a strategy audit. Triggers: "GTM strategy", "marketing strategy", "growth plan", "90-day plan", "growth sprint", "budget allocation", "which segment first", "sales-led or product-led".
metadata:
  version: "1.0.0"
  department: "01"
  modes: "consult, execute"
---

# GTM Strategy & Growth Planning

Mission: turn business goals and evidence into one written, falsifiable GTM strategy, then into a funded 90-day plan, and keep both honest with a weekly cadence.

## Use when
- No written GTM/marketing strategy exists, it is older than 12 months (default), or goals, market or product changed materially.
- A planning period (quarter, year) starts and someone must choose segments, motion, objectives, priorities, budget.
- A growth backlog exists but is unranked, or growth is only new-customer acquisition.
- A 90-day sprint must be planned, run or closed out.
- Budget must be split across channels or initiatives with a forecast.
- A strategy and growth-planning audit is requested.

## Do not use when
| Need | Route to |
|---|---|
| Market sizing, competitor mapping, trend scans | `market-intelligence` |
| ICP, personas, interviews, jobs-to-be-done | `customer-research` |
| Positioning statement, messaging architecture | `positioning-messaging` |
| Content engine or calendar | `content-thought-leadership` |
| Pipeline generation tactics | `demand-generation` |
| A single campaign or launch | `campaigns-launches` |
| Conversion, onboarding, retention programs | `conversion-retention` |
| KPI dashboards, attribution, ROI models | `analytics-roi` |
| Org, RevOps, tooling, process | `gtm-operations` |
| Partner or channel program design | `partner-channel-gtm` |
| Cross-department maturity audit | `gtm-diagnostic` (reads `references/audit.md` here) |

## Inputs
| Input | Required | Source | If missing |
|---|---|---|---|
| Business description: offer, buyer, how it earns | Yes | profile | `[ASK]`; stop if still absent |
| Business goals and planning horizon (12 months default) | Yes | ask | `[ASK]`; stop. Do not proceed to P2 without goals |
| Baseline numbers: revenue, customers, pipeline by segment, win rate, CAC, retention | Yes for quantified targets | prior-artifact:`70_measurement/` or connector:crm | Mark each missing baseline `Unknown`; set the first 2 weeks of the plan to establish it |
| Market and competitor evidence | Yes | prior-artifact:`20_research/market-intelligence__*.md` | Run `market-intelligence` first, or proceed on labelled assumptions with the strategy flagged `DRAFT-LOW-EVIDENCE` |
| ICP and customer evidence | Yes | prior-artifact:`40_strategy/customer-research__icp.md`, `20_research/customer-research__*.md` | Same as above via `customer-research` |
| Budget (total or range) and fixed commitments | For P8 | ask | Ask for range; if none, build three budget tiers and mark `ASSUMPTION` |
| Team capacity (people, hours/week) | For P9 | ask | Assume the smallest realistic team; label it |
| Risk appetite (safe, balanced, aggressive) | No | ask | Assume balanced; label it |
| Existing strategy, positioning, sales data | No | connector:drive or ask | Proceed without; note in `assumptions.md` |
| Approval authority (who signs off) | Yes | ask | Ask once in the intake round |

Ask all missing inputs in one numbered round, each with a recommended answer worded so "yes" accepts it (`gtm-os/references/protocols/autonomy-and-approvals.md`). Never invent baselines, market sizes, benchmarks or competitor facts (`gtm-os/references/protocols/evidence-and-claims.md`).

## Modes
- **CONSULT** (default when the client asks a question, wants options, or evidence is thin): diagnose, structure, give 2 to 3 options with trade-offs, recommend one, outline the plan. Output is analysis and recommendation in the chat plus files in `30_analysis/` and `40_strategy/`.
- **EXECUTE** (triggered by "build", "write the strategy", "make the plan", "do it", or after the client accepts a CONSULT recommendation): produce the files named in Deliverables, run `[CODE]` for all arithmetic, update `state.json`, `[LOG]` each step. Execution here is planning and document production only. Anything that spends, contacts people or publishes goes through `[APPROVAL]`.
- If unsure, run CONSULT through P5 first, then ask once whether to EXECUTE P6 to P10.

## Procedures

### P1. Recover context and set the evidence base
**Goal:** one confirmed objective, constraints and an assumptions register before any analysis.
**Steps:**
1. `[LOG]` start. Read `00_engagement/` (brief, decisions, assumptions) and `10_context/client-profile.md` or the profile; list prior artifacts in `20_research/`, `30_analysis/`, `40_strategy/`, `70_measurement/`.
2. Write the objective chain: Objective, Context, Constraints, Success criteria, Resources.
3. For each baseline metric record value, date, source, label (Proven, Inferred, Unknown). Use `evidence-and-claims.md` labels.
4. If market or customer research is absent, call `[SUBAGENT:market-intel-analyst]` and `[SUBAGENT:customer-insights-analyst]` or hand off (see Handoffs). Do not fill the gap from memory.
5. Open the assumptions register (`assumption` schema): id, statement, why needed, owner, how to verify, due date.
**Artifact:** `30_analysis/gtm-strategy__context-and-baseline.md`; `00_engagement/assumptions.md` updated.
**Gate:** goals, horizon and sign-off authority are stated by the client; every baseline is labelled; unknowns are listed, not filled.

### P2. Structure the problem (MECE) and state the lead hypothesis
**Goal:** a complete, non-overlapping option space and one falsifiable hypothesis.
**Steps:**
1. Write the decision as one question, e.g. "Which segment, motion and offer give the best qualified revenue within the horizon?"
2. Build the segment structure with `gtm-frameworks/references/mece.md`. Cut on one attribute per level (firmographic, need, behavior). Run the overlap test and the gap test with 5 real or labelled-illustrative items each.
3. State the lead hypothesis with `gtm-frameworks/references/hypothesis-driven.md`: "We win fastest in segment X via motion Y because Z." List what must be true, the evidence that would kill it, and the cheapest test.
4. Open a hypothesis log row per claim with status (open, supported, refuted, refined).
**Artifact:** `30_analysis/gtm-strategy__segment-structure.md`, `30_analysis/gtm-strategy__hypothesis-log.md`.
**Gate:** each segment has exactly one home for every sample item; 3 to 5 top-level branches; hypothesis contains a kill criterion.

### P3. Choose the beachhead segment
**Goal:** one primary segment (optionally one secondary), chosen on evidence, with rejected alternatives and reasons.
**Steps:**
1. Shortlist up to 5 segments from P2. Score each 1 to 5 on the weights below (default), with the evidence cited per score and `Unknown` scored 2 with a flag:
   | Criterion | Weight (default) |
   |---|---|
   | Pain intensity and urgency (active trigger exists) | 25 |
   | Willingness and ability to pay | 20 |
   | Reachability (known channels, can name 50 accounts) | 15 |
   | Winnable share (competitive gap, product fit today) | 20 |
   | Sales-cycle fit to runway | 10 |
   | Referral and reference potential | 10 |
2. Compute weighted scores with `[CODE]`. Use `gtm-frameworks/references/prioritization-matrices.md` (weighted scoring, sensitivity check: re-run with each weight moved by 10 points; flag a rank change).
3. Apply gates before ranking: a segment fails if no named reachable accounts exist, if payers cannot be identified, or if the product cannot serve the core use case now.
4. Pick the top segment only if its lead over second place is at least 10 weighted points (default) or sensitivity holds; otherwise choose a 4 to 6 week discovery test and state its kill criterion.
5. Record rejected segments with a one-line reason. Hand the chosen segment to `customer-research` for ICP depth and `positioning-messaging` for the positioning statement.
**Artifact:** `40_strategy/gtm-strategy__beachhead.md`.
**Gate:** chosen segment beats at least one named alternative on cited evidence; sensitivity check recorded; ICP and positioning hand-off listed.

### P4. Select the GTM motion
**Goal:** one primary motion (and at most one secondary), chosen by decision rules, not preference.
**Steps:**
1. Collect the five drivers: average contract value (ACV), product time-to-value without human help, buyer count and complexity, existing distribution assets (partners, community, audience), and sales-cycle length versus runway.
2. Apply the decision table (defaults; override only with a written reason in `decisions.md`):
   | Motion | Choose when | Reject when |
   |---|---|---|
   | Sales-led | ACV is high, multiple stakeholders, implementation or security review needed, value needs explaining | Cannot fund a sales hire or founder-led selling for a full cycle |
   | Product-led | Self-serve time-to-value inside one session, low ACV, individual buyer can buy, product works unassisted | Setup needs services, data integration or approvals |
   | Partner-led | Partners already own the buyer relationship, product complements theirs, partner can resell or refer without heavy enablement | No identified partner who benefits within 2 quarters; you cannot support partners |
   | Community-led | Buyers learn from peers, a credible niche audience or practitioner base exists or the founder has standing, long-horizon tolerance | Need revenue inside 90 days with no existing audience |
   | Hybrid | Two motions each pass their "choose when" test for different segments or stages (e.g. product-led entry plus sales-led expansion) | Team cannot staff both; pick one primary and sequence the other |
3. Score each motion 1 to 5 on fit, capacity to execute, time to first revenue and cost to test. Record the winner, runner-up and the trigger that would switch motions (e.g. "if self-serve activation stays under the kill threshold for 6 weeks, move to assisted onboarding").
4. State the motion's operating consequences: who sells, what the conversion path is, which channels follow (`demand-generation`, `outbound-sequences`, `partner-channel-gtm`, `sales-execution`).
**Artifact:** `40_strategy/gtm-strategy__motion-selection.md`.
**Gate:** all five drivers are filled or flagged; a runner-up and a switch trigger are recorded; the motion is consistent with the budget and capacity inputs.

### P5. Set objectives and link them to a KPI tree
**Goal:** 3 to 5 objectives, each tied to a business goal, each decomposed into measurable drivers.
**Steps:**
1. Write each objective as outcome, metric, baseline, target range, date, owner. No activity verbs ("build brand") as objectives.
2. Build the tree with `gtm-frameworks/references/kpi-tree.md`: business goal, then objective, then lagging KPI, then leading KPIs (inputs the team controls), then data source and cadence. Use `references/kpis.md` definitions for strategy-level KPIs.
3. Set targets as ranges (low, base, high) with the basis; a target without a baseline is marked "establish in weeks 1 to 2".
4. Check traceability: every objective maps to one business goal; every leading KPI maps to one objective; no orphans.
5. Validate each KPI object against `gtm-os/references/schemas/kpi.schema.json`.
**Artifact:** `70_measurement/gtm-strategy__objective-kpi-tree.md` and `.json`.
**Gate:** traceability check has zero orphans; two reviewers would measure each objective identically (state the formula and source).

### P6. Map, score and rank growth opportunities
**Goal:** a ranked backlog split into pursue now, test small, park.
**Steps:**
1. Generate opportunities with `gtm-frameworks/references/growth-opportunity-mapping.md` across all four lenses; require at least 2 per lens or a written reason a lens is thin. Do not rank during generation.
2. Place each in Horizon 1, 2 or 3 with `gtm-frameworks/references/three-horizons.md`; write the promotion evidence for H2 and H3 items.
3. Score with `gtm-frameworks/references/prioritization-matrices.md`: impact, effort, confidence, risk, each 1 to 5 with a cited basis. Use ICE-style `impact × confidence ÷ effort` as the default sort, then apply risk appetite and capacity as filters (not folded into the score).
4. Classify: Pursue now (top items fitting capacity), Test small (high impact, low confidence), Park (low score or missing capability). Record dependencies and missing capabilities.
5. Check balance: at least one retention or expansion item unless justified; horizon split recorded against the default guide (H1 majority, H2 and H3 each at least one funded test).
6. Record each growth idea in the `.json` with fields id, lens, statement, evidence, impact, effort, confidence (not the sales `opportunity` schema).
**Artifact:** `40_strategy/gtm-strategy__growth-opportunities.md` and `.json`.
**Gate:** every item has impact, effort, confidence, risk, dependency on the same scale; top 3 explained in plain language; data gaps listed.

### P7. Compile the strategy document (EXECUTE)
**Goal:** one coherent strategy file using `gtm-templates/references/marketing-strategy.md`.
**Steps:**
1. Copy the template skeleton; fill fields in order: overview, horizon, goals, segment structure, beachhead, motion, positioning (from `positioning-messaging` or a labelled draft), objectives and KPI tree link, priorities (focus, maintain, stop, will-not-do), assumptions, risks with early-warning signals, open questions (3 to 5), decision log, review dates.
2. Add the one-page summary at the top: the answer first (Pyramid style: recommendation, three supporting reasons, what we will not do).
3. Run the Quality gate. Where evidence is thin, mark the document `DRAFT-LOW-EVIDENCE` and list the evidence needed.
4. `[APPROVAL]` Client sign-off before the strategy is called final or circulated externally.
**Artifact:** `40_strategy/gtm-strategy__strategy-document.md`.
**Gate:** the summary stands alone; every section traces to a P1 to P6 artifact; no unlabelled number.

### P8. Allocate budget and forecast with ranges (EXECUTE)
**Goal:** a reconciled budget model with fixed vs discretionary spend, contingency, reallocation triggers and a scenario range.
**Steps:**
1. Fix the money structure: total budget minus fixed costs equals discretionary; hold a contingency reserve (default 10 percent of discretionary, 5 to 15 percent range by uncertainty) out of allocation.
2. List competing lines (channels, segments, initiatives). Tag each with horizon, priority (1 to 5, from P6 and P3), expected return (1 to 5), a minimum floor for strategically necessary items, evidence type (historical or assumption).
3. Cost-per-outcome: use client history. Where none exists, ask for a range, or use a labelled assumption pair (low, high) and mark the line "test budget". Never use unsourced benchmarks.
4. Run the script in `references/playbooks.md` (section "Budget model script") with `[CODE]`. It allocates floors first, then weight by priority × expected return with a per-line cap (default 40 percent), forecasts outcomes as low, base, high, builds the minus 20 and plus 20 percent scenarios, and asserts that fixed + lines + contingency equals total.
5. Write reallocation triggers (see `references/playbooks.md` "Reallocation rules") and the review dates (day 30, day 45 midpoint, day 90).
6. Use `gtm-frameworks/references/scenario-planning.md` conventions: report ranges and name what moves the range. State which lines are cut first and added first.
7. Render with `gtm-templates/references/marketing-budget.md`.
**Artifact:** `40_strategy/gtm-strategy__budget-model.json` (script output), `40_strategy/gtm-strategy__budget.md`.
**Gate:** script reports `reconciles: true` for base and both scenarios; every line has a rationale; forecasts are ranges with assumptions visible; reserve and triggers defined before spend.
**Approval:** `[APPROVAL]` before any spend commitment.

### P9. Build the 90-day growth plan (EXECUTE)
In a full engagement this plan is an input to `40_strategy/engagement-lifecycle__gtm-plan.md` (the single integrated plan, day 10/30/60/90 milestones). Align milestone days to that scheme and hand it to `engagement-lifecycle`.
**Goal:** a capacity-realistic sprint plan with owners, dates, KPIs, cadence and contingencies.
**Steps:**
1. State the 90-day goal as a measurable outcome that moves one P5 lagging KPI; baseline and target as ranges.
2. Select opportunities from the P6 "pursue now" list that fit capacity: capacity check = sum of estimated owner-hours per week versus available hours; keep total committed at or below 80 percent of available (default). Maximum 3 initiatives (default); list everything else as excluded with reason.
3. Break each into milestones by phase (see `references/playbooks.md` "90-day sprint calendar"): days 1 to 7 set-up and tracking, 8 to 44 execute one, day 45 midpoint, 46 to 83 execute two, 84 to 90 consolidate and decide. Each milestone: owner (human or agent role), date, evidence of completion.
4. Define leading KPIs per initiative with weekly targets, kill criteria and scale criteria (decided now, not at day 90).
5. Write the cadence (P10), contingency per top risk, and the dependency list (approvals, data access, assets).
6. Build the plan as a table and as a tracker file with one row per milestone and per weekly KPI.
7. `[APPROVAL]` plan sign-off before day 1.
**Artifact:** `40_strategy/gtm-strategy__90-day-plan.md`, `60_execution/gtm-strategy__sprint-tracker.jsonl` (append-only; first rows are the planned milestones).
**Gate:** every milestone has owner and date; every KPI has baseline or an "establish by week 2" note; committed hours at or below the capacity cap; kill and scale criteria exist for each initiative.

### P10. Run the sprint cadence
**Goal:** weekly decisions, not weekly status.
**Steps:**
1. Weekly (default same weekday): refresh KPIs from sources; update tracker; classify each initiative Green, Amber, Red by the rules in `references/playbooks.md`; run the decision menu: continue, fix, reallocate, stop.
2. Apply reallocation triggers. Any move above the pre-approved band needs `[APPROVAL]`.
3. Day 45 midpoint: re-score the backlog with new evidence, re-forecast ranges, decide reallocation of the contingency reserve, update the hypothesis log.
4. Days 84 to 90: no new initiatives; consolidate results; write the close-out with continue, scale or stop per initiative, lessons, next sprint candidates.
5. `[LOG]` every decision with reason; propose a learning-loop entry (`gtm-os/references/protocols/learning-loop.md`) for any repeated correction.
**Artifact:** `70_measurement/gtm-strategy__weekly-review-<yyyy-mm-dd>.md`, `70_measurement/gtm-strategy__dashboard.md`, `90_retro/gtm-strategy__sprint-closeout.md`.
**Gate:** one weekly review file per week; midpoint review exists; close-out lists a decision per initiative with evidence.

### P11. Audit strategy health
**Goal:** a scored diagnosis of strategy and planning practice.
**Steps:** run `references/audit.md` (AI audit prompt) against the real artifacts; score 0 to 4 per dimension with cited evidence; unscored where no evidence; write findings and a 30/60/90 roadmap.
**Artifact:** `30_analysis/gtm-strategy__audit.md`.
**Gate:** each score cites an artifact path or a quoted client statement; no dimension scored without evidence.

## Deliverables
| Artifact | Path | Template | Schema |
|---|---|---|---|
| Context and baseline | `30_analysis/gtm-strategy__context-and-baseline.md` | none | none (assumptions go to `00_engagement/assumptions.md`, `assumption`) |
| Segment structure | `30_analysis/gtm-strategy__segment-structure.md` | `gtm-frameworks/references/mece.md` output schema | none |
| Hypothesis log | `30_analysis/gtm-strategy__hypothesis-log.md` | `gtm-templates/references/hypothesis-tracker.md` | assumption |
| Beachhead decision | `40_strategy/gtm-strategy__beachhead.md` | none (see P3) | none |
| Motion selection | `40_strategy/gtm-strategy__motion-selection.md` | none (see P4) | none |
| Objective and KPI tree | `70_measurement/gtm-strategy__objective-kpi-tree.md` and `.json` | `gtm-frameworks/references/kpi-tree.md` | kpi |
| Growth opportunities | `40_strategy/gtm-strategy__growth-opportunities.md` and `.json` | `gtm-frameworks/references/growth-opportunity-mapping.md` | none (growth ideas are not sales opportunities) |
| Strategy document | `40_strategy/gtm-strategy__strategy-document.md` | `gtm-templates/references/marketing-strategy.md` | none |
| Budget model | `40_strategy/gtm-strategy__budget-model.json`, `gtm-strategy__budget.md` | `gtm-templates/references/marketing-budget.md` | none |
| 90-day plan and tracker | `40_strategy/gtm-strategy__90-day-plan.md`, `60_execution/gtm-strategy__sprint-tracker.jsonl` | none (see P9) | kpi |
| Weekly review and dashboard | `70_measurement/gtm-strategy__weekly-review-<date>.md`, `gtm-strategy__dashboard.md` | none | kpi |
| Sprint close-out | `90_retro/gtm-strategy__sprint-closeout.md` | none | none |
| Audit | `30_analysis/gtm-strategy__audit.md` | none | none (`evaluation` is for `qa-red-team` only) |

## Quality gate
All must be true; if any is false, revise before delivery (`gtm-os/references/protocols/quality-gates.md`).
- [ ] Goals, horizon and sign-off authority are client-stated; objectives each map to one business goal.
- [ ] Segment structure passes the overlap and gap tests; beachhead beats a named alternative on cited evidence.
- [ ] Motion choice cites the five drivers, names a runner-up and a switch trigger.
- [ ] Every KPI has formula, source, baseline (or "establish by week 2"), range target and owner; KPI tree has no orphans.
- [ ] Opportunities cover all four lenses; scoring basis is identical across items; stops and will-not-do items are explicit.
- [ ] Every number is client-supplied, computed by `[CODE]`, or labelled `ASSUMPTION`; no unsourced benchmark; no point forecast without a range.
- [ ] Budget reconciles to the unit (script shows `reconciles: true`); fixed, discretionary and contingency are shown separately; triggers set before spend.
- [ ] 90-day plan fits the capacity cap, has at most 3 initiatives, owner and date per milestone, and kill and scale criteria.
- [ ] Assumptions, risks (with early-warning signals) and 3 to 5 open questions are listed.
- [ ] Status words follow `status-and-reporting.md`; nothing marked executed that was only drafted.
- [ ] Independent check by `[SUBAGENT:qa-red-team]` on load-bearing claims for any strategy document delivered as final.

## Approval gates
`[APPROVAL]` required before: declaring a strategy final or sharing it outside the client team; committing or releasing budget, including contingency release above the pre-approved band; starting the 90-day sprint; any outreach, publishing or paid activity that the plan triggers (hand off to the owning skill, which holds its own gate); any use of a paid or premium platform feature (needs a second, separate confirmation); changing the beachhead or motion mid-sprint.

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Generic strategy that fits any company | Skipped client facts; templated filler | Re-run P1; require a client-specific fact in every section; cut any sentence that survives a company-name swap |
| Invented baselines, market sizes or benchmarks | Pressure to quantify | Replace with `Unknown` or a labelled assumption; schedule the data pull |
| Option overload (10 priorities) | No capacity filter | Enforce 3 initiatives, 3 to 5 objectives; move the rest to Park |
| Unfalsifiable objectives or hypotheses | Ambition language, no kill criterion | Rewrite with metric, baseline, date and a "fails if" line |
| Everything ranked high | Scores not anchored | Re-score with anchor examples; force at least one 1 or 2 per criterion |
| Beachhead = "everyone in the industry" | Segment cut not MECE or too broad | Re-cut on need or trigger; require 50 nameable accounts |
| Motion picked by founder preference | Skipped driver table | Fill the five drivers; compare to rule table; record override reason |
| Budget does not sum | Manual arithmetic, rounding | Re-run the script; never hand-edit totals |
| Point forecast presented as certain | No ranges | Show low, base, high and the assumption that moves each |
| Plan abandoned by week 4 | Cadence not calendared; too many initiatives | Reduce initiatives; calendar the review; make the midpoint a real decision |
| New initiative added mid-sprint | Shiny-object pressure | Park it in the backlog; swap only if an existing initiative is stopped, with `[APPROVAL]` |
| Strategy and dashboard disagree | KPI definitions drifted | Re-baseline from `references/kpis.md`; log the change in `decisions.md` |
| Sub-agent reports "done" without artifacts | Unverified hand-off | Open the file; check against the Gate; downgrade status if unmet |

## Handoffs
| To | Pass |
|---|---|
| `market-intelligence` | Open questions on segment size, competitor set, trends: `30_analysis/gtm-strategy__segment-structure.md`, `hypothesis-log.md` |
| `customer-research` | Beachhead segment: `40_strategy/gtm-strategy__beachhead.md` (needs ICP, personas, interviews) |
| `positioning-messaging` | Beachhead, alternatives, motion: `beachhead.md`, `motion-selection.md` |
| `demand-generation`, `outbound-sequences`, `partner-channel-gtm`, `sales-execution` | Motion, objectives, budget lines for their channel: `motion-selection.md`, `budget-model.json`, `90-day-plan.md` |
| `campaigns-launches`, `content-thought-leadership` | 90-day plan milestones and budget lines for their workstream |
| `analytics-roi` | `objective-kpi-tree.json`, `dashboard.md` to wire data sources and attribution |
| `gtm-operations` | Cadence, tracker, owners: `90-day-plan.md`, `sprint-tracker.jsonl` |
| `qa-red-team` | Strategy document and budget model for claim verification |
| `gtm-diagnostic` | `references/audit.md` scores |

## References
- `references/playbooks.md`: load for P7 to P10 detail: strategy-from-scratch, 90-day sprint calendar, motion playbooks, budget model script, reallocation rules.
- `references/audit.md`: load for P11 and when `gtm-diagnostic` runs.
- `references/kpis.md`: load for P5 and P10 (KPI definitions, formulas, thresholds, actions).
- `references/role-prompts.md`: load when delegating to a sub-agent for strategy, growth, budget, sprint or red-team roles.
- Frameworks: `gtm-frameworks/references/{mece,hypothesis-driven,three-horizons,prioritization-matrices,growth-opportunity-mapping,kpi-tree,scenario-planning,resource-allocation,pyramid-principle}.md`.
- Templates: `gtm-templates/references/{marketing-strategy,marketing-budget,hypothesis-tracker,icp,positioning,kpi-scorecard}.md`.
