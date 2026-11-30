# Phases 0–6: entry, steps, artifacts, gates

Load the section for the phase you are in. SKILL.md gives the procedure; this file gives the detail, templates and gate checklists. All paths are inside `workspace/<engagement-slug>/`.

## 0. Phase map

| Phase | Goal | Typical elapsed time (default) | Key artifacts | Exit gate | Mode |
|---|---|---|---|---|---|
| 0 Intake and scoping | Agree what winning means and the rules | 1–2 days | charter, question round | EG0 | CONSULT |
| 1 Diagnose | Find what limits the objective | 3–10 days | issue tree, hypothesis tracker, data request, diagnostic, diagnosis memo | EG1 | CONSULT |
| 2 Design | Choose the strategy and prove it is worth it | 2–5 days | options and decision memo, business case | EG2 | CONSULT |
| 3 Plan | Turn the choice into owned, dated work | 1–3 days | workplan, approval plan | EG3 | CONSULT |
| 4 Execute | Build and run the assets in weekly sprints | the horizon | sprint plans and reviews, assets, logs | EG4 per sprint | EXECUTE |
| 5 Measure and iterate | Read results; scale, fix or kill | fortnightly, overlapping 4 | scorecard, steerco updates, decisions | EG5 per steerco | CONSULT + EXECUTE |
| 6 Handover or retainer | Make the engine run without the original team | 2–5 days | runbooks, retro, handover note | EG6 | EXECUTE |

Elapsed time is bounded by client response time. Agent work inside each phase is usually shorter. Never wait idle: while blocked on the client, do the research and drafting that does not depend on the answer.

## 1. Phase 0: Intake and scoping

### 1.1 Recover before asking
Read, in order: `10_context/client-profile.md` (never overwrite; else `profiles/<client>.md`; else draft it from `profiles/_template.md`, no approval needed), any existing `workspace/<slug>/`, `00_engagement/decisions.md`, `00_engagement/approvals.md`, `00_engagement/status.md`, prior skill outputs. Write down: confirmed facts, assumptions, stale items (older than their refresh window), open items, past failures. Never ask the client for anything these hold.

### 1.2 Point task or engagement
Apply `engagement-lifecycle/references/workstream-routing.md` §1. A point task gets a five-line mini-charter in `00_engagement/brief.md` (objective, deliverable, skill, approver, deadline) and goes straight to its skill. Everything else runs the full lifecycle.

### 1.3 Success metrics rules
- One primary outcome metric (lagging; for example qualified pipeline value, new ARR, net revenue retention).
- Two to four leading metrics that move within the sprint cadence (for example meetings held with ICP accounts, reply rate on approved sequences).
- One or two guardrails (for example opportunity-to-close rate does not fall; unsubscribe or complaint counts stay under the client's threshold).
- Each metric: definition, baseline (or "unknown: measure in week 1"), target, date, data source, owner.
- Targets come from the client or are derived from the client's revenue goal with shown maths. If neither exists, run the low/base/high sensitivity table (`demand-generation` P4) and label any target "scenario, assumption A-n, confirm at EG2". Never stop for a missing target.

### 1.4 Constraints checklist
Budget (cash and client hours per week) · horizon · channels allowed and forbidden · account tiers (free or paid; free tiers only; agents never propose paid features, `gtm-os/references/protocols/platform-safety.md`) · brand, voice and legal rules · data access and personal-data handling · applicable privacy and anti-spam rules (ask the client which apply; never assume compliance) · tools and connectors available · anything the client must never be associated with.

### 1.5 Stakeholders and decision rights
List roles, not private names, unless the client supplies names for internal use. Name one approver for contact, publish and spend. Record decision rights:

| Decision | Decides | Consulted | Informed |
|---|---|---|---|
| Scope and objective | Sponsor | Approver | Team |
| Strategy option | Sponsor | Approver, engagement lead | Team |
| Exact contact lists and message text | Approver | Engagement lead | Sponsor |
| Publishing | Approver | Engagement lead | Sponsor |
| Spend | Budget owner | Approver | Sponsor |

### 1.6 The question round (one round per gate, numbered, recommended answers)
Rules:
1. Ask only what changes outcome, authorization, cost, audience, safety or reversibility. Find facts yourself. Skills append candidates to `00_engagement/question-queue.md`; only you ask.
2. At most 10 questions at intake, 7 at an approval gate (default). One merged round includes the quick-scan questions: take the top items by impact times uncertainty that the profile does not answer; the rest become E0 "not asked" in the data request. Order by impact.
3. Scope and authorization questions carry a recommended answer worded so "yes" accepts it. Diagnostic fact questions carry "Recommended: not sure"; "all yes" never lifts such an item above E0.
4. State the default action if there is no reply: proceed on the recommended answers for research and analysis only; never for contact, publishing or spend.
5. Never send a second round for things you could have asked in the first. A later round is allowed only when new information creates the question.
6. A vague ask stops after the question round, the provisional quick-scan and one proposed next step, until answers arrive or the no-reply date passes.

Template (`00_engagement/engagement-lifecycle__question-round.md`):
```
To set this up I need <n> answers. Reply "all yes" to accept every recommendation, or correct by number.
1. Objective. Recommended: "<outcome metric> from <baseline> to <target> by <date>". Yes?
2. Approver for every contact, publish and spend. Recommended: "<role>". Yes?
3. Budget. Recommended: "<cash> and <hours/week> of your team's time". Yes?
4. Horizon. Recommended: "<n> weeks, steerco every 2 weeks". Yes?
5. Channels. Recommended: "<allowed>; not <excluded>; free tiers only". Yes?
6. Data access. Recommended: "read-only export of <system> for <period>". Yes?
...
If I hear nothing by <date>, I will start research and analysis on these recommendations. Nothing goes to anyone outside your team without your explicit yes.
```

### 1.7 Workspace
Copy `gtm-os/assets/workspace/` to `workspace/<slug>/`. Initialize `00_engagement/state.json` (schema `gtm-os/references/schemas/engagement-state.schema.json`) with phase 0 and gate EG0 open. Create `00_engagement/question-queue.md` from the template. Write the charter (`gtm-templates/references/engagement-charter.md`) to `00_engagement/engagement-lifecycle__charter.md` and a short pointer in `00_engagement/brief.md`. Record every assumption in `00_engagement/assumptions.md` (schema `gtm-os/references/schemas/assumption.schema.json`).

### EG0 checklist
- [ ] Prior context recovered and listed; no question asks for something already known.
- [ ] Engagement type chosen with its reason.
- [ ] Charter complete: every field filled or marked as a labeled assumption.
- [ ] One primary metric, leading metrics and guardrails, each with baseline or "measure in week 1".
- [ ] One approver named for contact, publish and spend.
- [ ] Question round sent once; the client confirmed or the no-reply default applies (research only).

## 2. Phase 1: Diagnose

### 2.1 Steps
1. Write the key question in the charter (`engagement-lifecycle/references/issue-tree-and-hypotheses.md` §1).
2. Build the issue tree (§2–4) to `30_analysis/engagement-lifecycle__issue-tree.md`.
3. Write 3–7 hypotheses into `30_analysis/engagement-lifecycle__hypothesis-tracker.md` (template `gtm-templates/references/hypothesis-tracker.md`).
4. Send one data request (2.2).
5. Run `gtm-diagnostic`: quick-scan always; full mode on the candidate departments when the engagement type requires it (`engagement-lifecycle/references/workstream-routing.md` §4).
6. Test each hypothesis through its routed skill in CONSULT mode (`engagement-lifecycle/references/workstream-routing.md` §3). Parallelize independent analyses (`[SUBAGENT:<role>]`).
7. Record verdicts (`engagement-lifecycle/references/issue-tree-and-hypotheses.md` §7).
8. Write the diagnosis memo, answer-first (2.3).
9. `[SUBAGENT:qa-red-team]` on the memo's load-bearing claims.

### 2.2 Data request (`20_research/engagement-lifecycle__data-request.md`)
```
| # | Item | Why (hypothesis) | Format | Period | Priority | Needed by |
| 1 | CRM opportunity export: stage, dates, amount, source, owner role | H1, H3 | CSV | last 4 quarters | Must | <date> |
If you cannot share an item, say so. I will proceed with a labeled assumption and show where it matters.
```
Merge the diagnostic's data request into this one list. One request per phase.

### 2.3 Diagnosis memo (`30_analysis/engagement-lifecycle__diagnosis-memo.md`)
Governing thought (1–2 sentences) → SCQA (`gtm-frameworks/references/pyramid-principle.md`) → 3–5 key findings, each with evidence and label → binding constraints (from `gtm-diagnostic`) → implications for the objective → what is still unknown and how it will be resolved. At most 2 pages.

### EG1 checklist
- [ ] Every hypothesis is Supported, Refuted, Inconclusive (with a decision on more data or parking) or Parked, with evidence references.
- [ ] Binding constraints named by `gtm-diagnostic`, or the reason it was skipped is logged.
- [ ] The memo passes the so-what test on every finding.
- [ ] QA red-team pass logged; no unsourced number.

## 3. Phase 2: Design

### 3.1 Options
- Three options (default; minimum 2, maximum 4), plus the status quo as the reference case (not counted).
- Each option is a distinct strategic choice, not a bundle of tactics. Test: two options must differ in who is targeted, what is offered, or how the market is reached.
- Include one focused option (narrowest viable bet) and one ambitious option.
- Describe each: what we do, what we stop, target segment, channels, investment, time to first signal, key risks, and "what must be true" (the conditions under which it is the best choice).

### 3.2 Scoring (defaults; record any change in `00_engagement/decisions.md`)

| Criterion | Weight | 1 | 3 | 5 |
|---|---|---|---|---|
| Impact on the primary metric | 30 | marginal | meaningful | step change |
| Confidence (evidence behind it) | 20 | assumption only | some client data | tested or strong client data |
| Time to first signal | 15 | > 90 days | 30–90 days | < 30 days |
| Cost (cash) | 15 | over budget | within budget | well within budget |
| Capability fit (team, tools, agent roles) | 10 | needs new capability | partial | ready now |
| Risk (brand, legal, reversibility) | 10 | high, one-way | moderate | low, two-way |

Steps: score with a one-line reason per cell; compute weighted totals with `[CODE]`; run a sensitivity test (shift each weight by ±10 points, renormalize); if the winner changes, say so and name the criterion it hinges on. Then run the "what must be true" test on the winner: find the hardest condition to believe and name the cheapest test for it.

### 3.3 Recommendation
Write a decision memo (`gtm-templates/references/decision-memo.md`) to `40_strategy/engagement-lifecycle__options-and-recommendation.md`. Lead with the recommendation and its so-what. Ask "Delegate the option choice to the engagement lead, reviewed at the readout? Recommended: yes" in the next question round. If the client says "you decide", take the recommended option and log it as a delegated decision in `00_engagement/decisions.md`. With no reply: draft Phase 3 for the recommended option (status `drafted`), mark the EG2 exception `blocked`, and put both in the next ask.

### 3.4 Business case (`40_strategy/engagement-lifecycle__business-case.md` + model file)
1. Build a value driver tree from the primary metric down to controllable inputs (`gtm-frameworks/references/value-driver-tree.md`).
2. Inputs table: input, value, unit, source type (client data, sourced third-party with year and `(re-verify before use)`, or labeled assumption), owner.
3. Model low, base and high scenarios (`gtm-frameworks/references/scenario-planning.md`) with `[CODE]`; save the script or CSV as `40_strategy/engagement-lifecycle__business-case-model.py` or `.csv`.
4. Outputs: incremental pipeline and revenue, cost (cash and team hours), CAC and payback where relevant, time to break even.
5. State the break-even condition: "This pays back if <driver> reaches <value> by <date>."
6. Show the top three drivers by sensitivity.
7. Title it "model, not a forecast". Never present the base case as a promise.

### EG2 checklist
- [ ] At least 2 genuinely distinct options plus the status quo, scored with reasons.
- [ ] Sensitivity test run and reported.
- [ ] Business case inputs are all sourced or labeled assumptions; model file saved.
- [ ] The approver chose an option (or delegated, logged) in `00_engagement/decisions.md`, or EG2 is `blocked` with Phase 3 drafted for the recommended option.

## 4. Phase 3: Plan

### 4.1 Steps
1. Split the chosen option into 3–5 workstreams (default). Map each to skills and owner roles (`engagement-lifecycle/references/workstream-routing.md` §4–5).
2. For each workstream: objective, deliverables (paths), dependencies, human counterpart, entry and exit criteria, kill criteria, approvals needed.
3. Build the 10/30/60/90 timeline:
   - Day 10, first proof: one real asset shipped or one real signal read (for example the first approved sequence live, or the first post sprint published).
   - Day 30, foundation: the prerequisite assets exist and are in use (ICP, positioning, tracking).
   - Day 60, engine running: every workstream live; first leading-metric reads against target.
   - Day 90, results: lagging metric read; scale, iterate or kill per workstream; re-score via `gtm-diagnostic` P9.
   This is the one scheme (day 10/30/60/90) used by the workplan, the GTM plan and the diagnostic roadmap.
4. Mark the critical path and the WIP limit: at most 3 workstreams active at once (default), and the client-hours budget per week.
5. Write the approval plan: every contact, publish and spend action expected per sprint, grouped so the approver sees one consolidated ask per sprint (default).
6. Write `40_strategy/engagement-lifecycle__workplan.md` (`gtm-templates/references/workplan.md`).

### 4.2 Integrated GTM plan (full engagements; `40_strategy/engagement-lifecycle__gtm-plan.md`)
Inputs in full: `gtm-strategy` P9 (the 90-day plan) and the `gtm-diagnostic` roadmap; also the decision memo and the business case. Do not restate them; integrate and reconcile. Section skeleton, answer-first, at most 4 pages:
1. Governing thought (1–2 sentences) and the decisions needed from the approver.
2. Diagnosis: binding constraints and the evidence behind them (Proven, Inferred or Unknown).
3. Choice: the chosen option, what we stop, and why it beat the alternatives.
4. Economics: base case with low/high range, break-even condition, top three sensitivities (labelled "model, not a forecast").
5. 90-day plan: workstreams, owners, milestones at day 10/30/60/90, kill criteria.
6. Approval plan and risks.
7. Decisions needed: each with a recommended answer and a date.

### EG3 checklist
- [ ] Every workstream maps to named skills and an owner role, with dated milestones at 10/30/60/90.
- [ ] Every workstream has exit and kill criteria.
- [ ] The approval plan lists action classes, expected volumes and timing.
- [ ] Full engagements: `engagement-lifecycle__gtm-plan.md` exists and its 90-day section matches the workplan.
- [ ] `[APPROVAL]` the approver approved the workplan; approval scope recorded in `00_engagement/approvals.md`.

## 5. Phase 4: Execute (weekly sprints)
1. Sprint planning (day 1): pick backlog items from the workplan within the WIP limit and client-hours budget; write the sprint goal (`engagement-lifecycle/references/cadence-and-governance.md` §3).
2. Build: run each skill in EXECUTE mode; for multi-role work use `multi-agent-team` (separation of duties: whoever writes does not approve or QA).
3. QA: `qa-red-team` checks every client-facing or external asset before it reaches the approver.
4. Approval: one consolidated ask with the exact list and exact text (`gtm-os/references/protocols/autonomy-and-approvals.md`).
5. Execute approved actions only: serialize sends, publishes and spends; verify each on screen or in the system; stop on any limit, error or unexpected dialog.
6. Log every action append-only in `60_execution/*.jsonl` (schema `gtm-os/references/schemas/outreach-log.schema.json` for outreach); update `00_engagement/status.md` with precise status words.
7. Sprint review (last day): what shipped, what was learned, metric reads, blockers, next sprint.

### EG4 checklist (per sprint)
- [ ] The sprint goal was met, or the miss is explained with a recovery action.
- [ ] Every external action was approved, executed one at a time, verified and logged.
- [ ] Status words in reports match the logs (no "sent" without a logged, verified send).

## 6. Phase 5: Measure and iterate
1. Keep the KPI scorecard current (`gtm-templates/references/kpi-scorecard.md`, maintained by `analytics-roi`) in `70_measurement/`.
2. Minimum read before judging a leading metric (defaults): outbound, 100 verified sends or 2 weeks, whichever is later; content, 8 posts; campaigns and experiments, the sample size pre-registered in the experiment brief (`gtm-frameworks/references/experiment-design.md`).
3. Decide per workstream at each steerco:

| Read (against target, after the minimum read) | Decision | Action |
|---|---|---|
| ≥ 1.0× target for 2 consecutive reads, guardrails hold | Scale | Raise volume or scope within the approval scope; ask for new approval if scope grows. |
| 0.5–0.99× target, a credible fix hypothesis exists | Iterate | One change at a time; log the hypothesis; re-read next cycle. |
| < 0.5× target after 2 reads, or no credible fix | Kill | Stop, reallocate capacity, record the learning. |
| A guardrail breached | Pause | Stop the action now; investigate; resume only with a new approval. |
| Below minimum read | Hold | Keep running; no conclusion. |

4. Write the steerco update fortnightly (`gtm-templates/references/steerco-update.md`) to `70_measurement/engagement-lifecycle__steerco-<YYYY-MM-DD>.md`.
5. Update hypothesis verdicts; if a core hypothesis behind the chosen option is refuted, return to Phase 2 with a decision memo.

### EG5 checklist
- [ ] Every decision cites a metric read that passed the minimum read rule.
- [ ] Every kill and scale decision is logged with its reason.

## 7. Phase 6: Handover or retainer
1. Write one runbook per running motion (`90_retro/engagement-lifecycle__runbook-<motion>.md`): purpose; cadence; owner; inputs and their paths; numbered steps with skills and tool hints; QA checks; approval points; metrics and thresholds; failure modes and recovery; stop conditions.
2. Fresh-agent dry run: give one runbook to a new agent with no engagement history and ask it to run one cycle in draft mode (no external actions). Fix every step it could not follow.
3. Retro (`90_retro/engagement-lifecycle__retro.md`): objective versus result; what worked; what failed and why; corrections received; rules to promote (`gtm-os/references/protocols/learning-loop.md`); proposed skill changes (each tested against the repository's fixed eval suite in the repo-root evals folder before shipping).
4. Close-out: final report in Objective / Completed / Results / Quality / Remaining / Next form; list of access and connectors to revoke; open items with owners; set `00_engagement/state.json` to closed.
5. Retainer instead of close-out: keep the weekly sprint and fortnightly steerco; re-score monthly with `gtm-diagnostic` P9 on the constraint departments; re-plan quarterly from Phase 2.

### EG6 checklist
- [ ] Every running motion has a runbook that passed the fresh-agent dry run.
- [ ] Retro written; corrections logged with scope.
- [ ] Access revocation list delivered; final report uses precise status words.

## 8. Compressing phases by engagement type
Phases never disappear; they shrink. Phase 0 and EG3 approval are never skipped.

| Type | Phase 1 depth | Phase 2 depth | First execution by |
|---|---|---|---|
| Full GTM build | full diagnostic | full options and business case | Day 10 |
| Launch | quick-scan on 03, 04, 07 | positioning and launch-mode options | Day 10 |
| Pipeline rescue | quick-scan plus funnel analysis | 2 options, light case | Day 5 |
| Repositioning | full on 02, 03, 04 | 3 positioning options with tests | Day 15 |
| Market entry | full on 02; go/no-go criteria | entry-mode options, full case | after go decision |
| Ops scale-up | full on 09, 10 | operating-model options | Day 10 |
| LinkedIn growth | past-performance analysis | pillar and cadence options | Day 3 |
| Outbound program | ICP check and list feasibility | 2 sequence strategies | Day 7 |

## 9. Going back a phase
- Objective, budget or horizon changes: Phase 0 change control (`engagement-lifecycle/references/cadence-and-governance.md` §9).
- A core hypothesis is refuted during execution: Phase 2 decision memo.
- A workstream is killed: Phase 3 re-plan of capacity.
- Record every re-entry in `00_engagement/decisions.md` with its trigger.
