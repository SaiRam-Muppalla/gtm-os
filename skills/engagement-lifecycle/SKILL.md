---
name: engagement-lifecycle
description: >-
  Runs any GTM ask as a consulting engagement in which the agent is both
  consultant and worker. Covers intake and an engagement charter, diagnosis
  with issue trees and 3–7 testable hypotheses, scored options and a business
  case with labeled assumptions, a 10/30/60/90-day workplan mapped to skills
  and agent roles, weekly execution sprints, fortnightly steerco measurement
  with scale or kill decisions, and handover runbooks. Classifies the ask (full
  GTM build, launch, pipeline rescue, repositioning, market entry, ops
  scale-up, LinkedIn growth, outbound program, or point task) and routes it
  to the right skill sequence. Use when a client asks to take over, build, fix
  or run their go-to-market, or when an ask spans several skills or needs a
  plan, owners and governance. Triggers: "fix our GTM", "build our GTM plan",
  "run our go-to-market", "we launch in six weeks", "pipeline is dry",
  "reposition us", "should we enter this market", "marketing ops are breaking",
  "grow our LinkedIn", "set up outbound".
metadata:
  version: "1.0.0"
  modes: "consult, execute"
---

# Engagement Lifecycle

Turn any GTM ask into a scoped, governed engagement and run it end to end, as consultant and worker, until the objective is met or deliberately killed.

## Use when
- A client asks to build, fix, take over or run their GTM, or any part of it with an outcome metric and a horizon.
- An ask needs more than one skill, an owner per workstream, approvals and a cadence.
- An ask is vague ("fix our GTM", "we need growth") and must be scoped before work starts.
- A running engagement needs its next phase, a steerco, a re-plan or a handover.

## Do not use when
- The ask is one deliverable with all inputs available: run it as a point task in its skill (P1 step 2 decides); for example `customer-research` for an ICP, `outbound-sequences` for a sequence.
- Only an audit is wanted: `gtm-diagnostic`.
- The question is how a multi-role team is briefed, staffed and gated inside one run: `multi-agent-team` (this skill calls it in Phase 4).
- Independent verification of a deliverable: `qa-red-team`.
- Repo-wide routing, hard rules or protocols: `gtm-os`.

## Inputs

| Input | Required | Source | If missing |
|---|---|---|---|
| Client ask, verbatim | Yes | ask | Stop: nothing to scope. |
| Client profile | Yes | profile | Use `10_context/client-profile.md` if it exists (never overwrite it). Else draft it from `profiles/_template.md` and research (no approval needed) and confirm in the question round. Promoting it to `profiles/<client>.md` needs approval. |
| Prior engagement state | No | prior-artifact:00_engagement/state.json | Treat as a new engagement. |
| Objective and primary metric | Yes | ask | Question round item 1 with a recommended answer; labeled assumption until confirmed. |
| Metric baselines | Yes | connector:crm, ask | Write "measure in week 1" and add to the data request. |
| Approver for contact, publish and spend | Yes | ask | Research and analysis proceed; stop before any external action. |
| Budget: cash and client hours per week | Yes | ask | Recommend; until confirmed assume zero cash and free tiers only. |
| Horizon | Yes | ask | Default per engagement type (`references/workstream-routing.md` §4). |
| Constraints: channels, brand and voice, compliance, platform tiers | Yes | profile, ask | Default: free tiers only, no new channels, voice rules from the profile. |
| Data access (CRM, analytics, drive) | No | connector:crm, connector:drive, connector:sheets, ask | Data request; proceed on labeled assumptions and show where they matter. |
| Stakeholders and decision rights | No | ask | Approver only; the approver is also the sponsor. |

## Modes
- **CONSULT (default for Phases 0–3 and the analysis in Phase 5).** Structure, diagnose, recommend and plan. Produces the charter, issue tree, hypothesis tracker, diagnosis memo, decision memo, business case and workplan.
- **EXECUTE (Phases 4 and 6).** Triggered by an approved workplan (gate EG3), or by an explicit "do it" on a point task. Runs each routed skill in its EXECUTE mode to build the real assets (lists, sequences, posts, models, trackers, dashboards) and performs approved actions one at a time. An approved plan does not approve individual contacts, posts or spends: each still needs its own approval.

## Procedures

### P1. Phase 0: intake, classification and charter
**Goal:** agree what winning means, the rules and the route, at the lowest cost to the client's attention.
**Steps:**
1. RECOVER: read the profile, any existing `workspace/<slug>/`, decisions, approvals, status and prior outputs (`references/phases.md` §1.1) `[LOG]`. List confirmed facts, assumptions, stale items and open items.
2. Classify with `references/workstream-routing.md` §1–2: point task, engagement-lite, full engagement or vague. A point task gets a five-line mini-charter in `00_engagement/brief.md` and goes straight to its skill; stop this procedure there. Use the route table:

   The one route table is `references/workstream-routing.md` §3 (ask pattern, type, skill sequence, first artifact); do not keep a second copy. Vague asks: `gtm-diagnostic` quick-scan, then reclassify.

3. If the ask is vague, run `gtm-diagnostic` P1–P3 (quick-scan, pre-filled from known context) and merge its questions into the one question round (step 6), then reclassify. The first deliverable for a vague ask is the question round, the provisional quick-scan and one proposed next step. Then stop until answers arrive or the no-reply date passes; do not start Phase 1 work that depends on them.
4. Create the workspace: copy `gtm-os/assets/workspace/` to `workspace/<slug>/`; initialize `00_engagement/state.json` (schema `gtm-os/references/schemas/engagement-state.schema.json`).
5. Draft the charter (`gtm-templates/references/engagement-charter.md`) from known facts, with recommended values for every unknown: objective, success metrics (`references/phases.md` §1.3), constraints (§1.4), stakeholders and approver (§1.5), budget, horizon, scope in and out, kill criteria.
6. `[ASK]` one merged question round from `00_engagement/question-queue.md` (skills append, you ask), at most 10 questions: the top items by impact times uncertainty that the profile does not answer; the rest become E0 "not asked" in the data request. Scope and authorization questions carry a recommended answer worded so "yes" accepts it; diagnostic fact questions carry "not sure". Add the no-reply default (`references/phases.md` §1.6).
7. On reply: update the charter, `00_engagement/assumptions.md` (schema `gtm-os/references/schemas/assumption.schema.json`) and `00_engagement/decisions.md`; set `00_engagement/state.json` to phase 1.
**Artifact:** `00_engagement/engagement-lifecycle__charter.md`, `00_engagement/engagement-lifecycle__question-round.md`
**Gate EG0:** every charter field is filled or a labeled assumption; one primary metric with leading metrics and guardrails; one approver named; the question round was sent once and answered, or the no-reply default applies (research and analysis only).

### P2. Phase 1: diagnose
**Goal:** find what limits the objective, with evidence, before recommending anything.
**Steps:**
1. Write the key question in the charter (`references/issue-tree-and-hypotheses.md` §1).
2. Build the issue tree: pick the tree type, split MECE, prune (§2–4).
3. Write 3–7 hypotheses with falsifiers and pre-set thresholds into the tracker (`gtm-templates/references/hypothesis-tracker.md`) (§5–6).
4. `[ASK]` one data request, merged with the diagnostic's (`references/phases.md` §2.2).
5. Run `gtm-diagnostic`: quick-scan always; full mode on the candidate departments where the engagement type calls for it (`references/phases.md` §8). Add its hypotheses to the tracker.
6. Test each hypothesis through its routed skill in CONSULT mode (`references/workstream-routing.md` §3; the hypothesis bank in `references/issue-tree-and-hypotheses.md` §8). Run independent analyses in parallel `[SUBAGENT:<role>]`; check every sub-agent's actual output before accepting it.
7. Record verdicts without moving thresholds (`references/issue-tree-and-hypotheses.md` §7).
8. Write the diagnosis memo, answer-first (`references/phases.md` §2.3, `references/answer-first-writing.md`).
9. `[SUBAGENT:qa-red-team]` attacks the memo's load-bearing claims; fix or drop what fails.
**Artifact:** `30_analysis/engagement-lifecycle__issue-tree.md`, `30_analysis/engagement-lifecycle__hypothesis-tracker.md`, `20_research/engagement-lifecycle__data-request.md`, `30_analysis/engagement-lifecycle__diagnosis-memo.md`
**Gate EG1:** every hypothesis has a verdict with evidence references or is parked with a reason; binding constraints are named (or the skip is logged); every finding passes the so-what test; QA pass logged; no unsourced number.

### P3. Phase 2: design
**Goal:** a chosen strategy with explicit trade-offs and a business case the sponsor can defend.
**Steps:**
1. Generate 3 distinct options (default; 2–4) plus the status quo as reference, including one focused and one ambitious option (`references/phases.md` §3.1).
2. Score them on the default criteria and weights with a reason per cell; compute totals and a ±10-point weight sensitivity test with `[CODE]` (§3.2).
3. Run the "what must be true" test on the leader; name the hardest condition and its cheapest test.
4. Write the recommendation as a decision memo with the so-what first (`gtm-templates/references/decision-memo.md`, `gtm-frameworks/references/pyramid-principle.md`).
5. Build the business case (§3.4): if the client gave no target, run the low/base/high sensitivity table and label any target "scenario, assumption A-n, confirm at EG2"; never stop. Value driver tree, inputs labeled client data / sourced / assumption, low-base-high scenarios in a saved model file, break-even condition, top three sensitivities. Title it "model, not a forecast".
6. `[ASK]` the approver to choose, in the next question round. Include the item "Delegate the option choice to the engagement lead, reviewed at the readout? Recommended: yes". If they delegate, take the recommendation and log it as a delegated decision. With no reply, draft Phase 3 for the recommended option (status `drafted`), mark the EG2 exception `blocked`, and put both in the next ask; never treat silence as the choice.
**Artifact:** `40_strategy/engagement-lifecycle__options-and-recommendation.md`, `40_strategy/engagement-lifecycle__business-case.md`, `40_strategy/engagement-lifecycle__business-case-model.py` (or `.csv`)
**Gate EG2:** at least 2 genuinely distinct options scored with reasons; sensitivity reported; every business-case input sourced or labeled; the choice logged in `00_engagement/decisions.md`.

### P4. Phase 3: plan
**Goal:** owned, dated, gated work that the approver signs once.
**Steps:**
1. Split the chosen option into 3–5 workstreams; map each to skills and owner roles (`references/workstream-routing.md` §4–5). The engagement lead (main session) owns the plan, gates, approvals and every external action.
2. For each workstream write objective, deliverables (paths), dependencies, client counterpart role, entry, exit and kill criteria, and approvals needed.
3. Build the 10/30/60/90 timeline: day 10 first proof, day 30 foundation in use, day 60 engine running with first reads, day 90 measured results and scale/iterate/kill (`references/phases.md` §4.1).
4. Apply the WIP limit (at most 3 active workstreams, default) and the client-hours budget; mark the critical path.
5. Write the approval plan: expected contact, publish and spend actions per sprint, batched into one request per sprint.
6. Have `analytics-roi` set up the KPI scorecard (`gtm-templates/references/kpi-scorecard.md`) for the charter's metrics in `70_measurement/`.
7. Write the workplan (`gtm-templates/references/workplan.md`).
8. Full engagements: write the integrated GTM plan (`references/phases.md` §4.2). Inputs in full: `gtm-strategy` P9 and the `gtm-diagnostic` roadmap. It uses the same day 10/30/60/90 scheme as the workplan.
9. `[APPROVAL]` of the workplan (and plan); record its scope in `00_engagement/approvals.md`.
**Artifact:** `40_strategy/engagement-lifecycle__workplan.md`, `40_strategy/engagement-lifecycle__gtm-plan.md` (full engagements)
**Gate EG3:** every workstream has skills, an owner role, dated 10/30/60/90 milestones, exit and kill criteria; the approval plan exists; the GTM plan exists (full engagements); the approver approved the workplan.

### P5. Phase 4: execute in weekly sprints
**Goal:** real assets built and approved actions run, with every claim backed by a log.
**Steps:**
1. Sprint planning: pull backlog within the WIP limit; write the sprint goal (`references/cadence-and-governance.md` §3).
2. Build through each skill's EXECUTE procedures. For multi-role work run `multi-agent-team` (separation of duties: the writer never approves or QAs their own work).
3. QA every external or client-facing asset with `qa-red-team` before the approver sees it.
4. `[APPROVAL]` one consolidated request: exact lists, exact text, exact schedule, exact spend, as package `50_assets/<skill>__approval-package-AP-<nnn>.md` (`gtm-os/references/protocols/autonomy-and-approvals.md`; expiry per §4 there). Never propose a paid or premium feature; if the user asks for one unprompted, ask a separate single-question confirmation (`gtm-os/references/protocols/platform-safety.md`).
5. Execute only approved items, one at a time; verify each on screen or in the system; stop on any limit, warning, CAPTCHA, login wall or unexpected dialog.
6. `[LOG]` every action append-only in `60_execution/*.jsonl` (outreach: `gtm-os/references/schemas/outreach-log.schema.json`); update `00_engagement/status.md` with protocol status words.
7. Sprint review (`references/cadence-and-governance.md` §3). On failure, follow `gtm-os/references/protocols/failure-recovery.md`; continue other authorized work.
**Artifact:** `70_measurement/engagement-lifecycle__sprint-<nn>.md`, assets in `50_assets/`, logs in `60_execution/`
**Gate EG4 (per sprint):** goal met or the miss explained with a recovery action; every external action approved, serialized, verified and logged; reported status matches the logs.

### P6. Phase 5: measure and iterate
**Goal:** decide, per workstream, whether to scale, iterate, kill, hold or pause, from metric reads that are big enough to mean something.
**Steps:**
1. Keep the scorecard current from source systems; label every number.
2. Apply the minimum-read rule before judging any leading metric (`references/phases.md` §6).
3. Decide with the decision table: scale at ≥ 1.0× target for 2 reads with guardrails holding; iterate at 0.5–0.99× with a credible fix; kill below 0.5× after 2 reads; pause on any guardrail breach; hold below the minimum read.
4. Write the fortnightly steerco update (`gtm-templates/references/steerco-update.md`), answer-first.
5. Update hypothesis verdicts. If a core hypothesis behind the chosen option is refuted, return to P3 with a decision memo (`references/phases.md` §9).
6. Log every scale and kill call in `00_engagement/decisions.md`.
**Artifact:** `70_measurement/engagement-lifecycle__steerco-<YYYY-MM-DD>.md`
**Gate EG5:** every decision cites a metric read that passed the minimum-read rule; every scale and kill decision is logged with its reason.

### P7. Phase 6: handover or retainer
**Goal:** the engine keeps running without the original team, and the system learns.
**Steps:**
1. Write one runbook per running motion (`references/phases.md` §7).
2. Fresh-agent dry run: a new agent with no engagement history runs one cycle of each runbook in draft mode, with no external actions. Fix every step it could not follow.
3. Write the retro; log corrections with scope and promote repeats to rules (`gtm-os/references/protocols/learning-loop.md`). Propose skill changes only with an eval plan, run against the repository's fixed eval suite (the README in the repo-root evals folder).
4. Close-out: final report (Objective / Completed / Results / Quality / Remaining / Next), access and connector revocation list, open items with owners; set `00_engagement/state.json` to closed.
5. Retainer instead: keep the weekly and fortnightly cadence, re-score monthly with `gtm-diagnostic` P9, re-plan quarterly from P3.
**Artifact:** `90_retro/engagement-lifecycle__runbook-<motion>.md`, `90_retro/engagement-lifecycle__retro.md`, `90_retro/engagement-lifecycle__handover.md`
**Gate EG6:** every running motion has a runbook that passed the dry run; retro written; revocation list delivered; final report uses precise status words.

### P8. Run the cadence and governance (continuous from P4)
**Goal:** keep the client's attention cost low and every claim checkable.
**Steps:**
1. Run the cadence (`references/cadence-and-governance.md` §1):

   | Rhythm | Artifact | Rule |
   |---|---|---|
   | Daily | Stand-up: Done / Findings / Gaps / Risks / Confidence / Next / Approvals pending | Message the client only when a decision or blocker exists. |
   | Weekly | Sprint review and next sprint plan; one consolidated approval request | Answer-first; goal met yes/partly/no. |
   | Fortnightly | Steerco memo | RAG and governing thought first; decisions with recommendations; at most one page. |
   | Monthly (retainer) | Re-score of constraint departments | `gtm-diagnostic` P9. |
   | Quarterly (retainer) | Re-plan | From P3. |

2. Keep the decision log, RAID log and approvals register (§6–8). Route every scope change through change control (§9). Escalate per §10.
3. Checkpoint `00_engagement/status.md` about every 40 tool calls; after any context loss, re-read the charter, workplan, approvals and the latest stand-up before acting.
**Artifact:** `60_execution/engagement-lifecycle__standups.jsonl`, `00_engagement/status.md`, `00_engagement/decisions.md`, `00_engagement/engagement-lifecycle__raid.md`, `00_engagement/approvals.md`
**Gate:** each artifact exists on schedule; status reconciles to logs before every report; no approval used outside its recorded scope.

## Deliverables

| Artifact | Path | Template | Schema |
|---|---|---|---|
| Engagement charter | `00_engagement/engagement-lifecycle__charter.md` | `gtm-templates/references/engagement-charter.md` | — |
| Question round | `00_engagement/engagement-lifecycle__question-round.md` | `references/phases.md` §1.6 | — |
| Engagement state | `00_engagement/state.json` | — | `gtm-os/references/schemas/engagement-state.schema.json` |
| Assumptions register | `00_engagement/assumptions.md` | — | `gtm-os/references/schemas/assumption.schema.json` |
| Issue tree | `30_analysis/engagement-lifecycle__issue-tree.md` | `references/issue-tree-and-hypotheses.md` | — |
| Hypothesis tracker | `30_analysis/engagement-lifecycle__hypothesis-tracker.md` | `gtm-templates/references/hypothesis-tracker.md` | — |
| Data request | `20_research/engagement-lifecycle__data-request.md` | `references/phases.md` §2.2 | — |
| Diagnosis memo | `30_analysis/engagement-lifecycle__diagnosis-memo.md` | `references/phases.md` §2.3 | — |
| Options and recommendation | `40_strategy/engagement-lifecycle__options-and-recommendation.md` | `gtm-templates/references/decision-memo.md` | — |
| Business case and model | `40_strategy/engagement-lifecycle__business-case.md`, `40_strategy/engagement-lifecycle__business-case-model.py` (or `.csv`) | `references/phases.md` §3.4 | `gtm-os/references/schemas/assumption.schema.json` (inputs) |
| Workplan | `40_strategy/engagement-lifecycle__workplan.md` | `gtm-templates/references/workplan.md` | — |
| Integrated GTM plan (full engagements) | `40_strategy/engagement-lifecycle__gtm-plan.md` | `references/phases.md` §4.2 | — |
| Question queue | `00_engagement/question-queue.md` | `gtm-os/assets/workspace/00_engagement/question-queue.md` | — |
| KPI scorecard (via `analytics-roi`) | `70_measurement/` | `gtm-templates/references/kpi-scorecard.md` | `gtm-os/references/schemas/kpi.schema.json` |
| Sprint reviews | `70_measurement/engagement-lifecycle__sprint-<nn>.md` | `references/cadence-and-governance.md` §3 | — |
| Steerco updates | `70_measurement/engagement-lifecycle__steerco-<YYYY-MM-DD>.md` | `gtm-templates/references/steerco-update.md` | — |
| Stand-ups | `60_execution/engagement-lifecycle__standups.jsonl` | `references/cadence-and-governance.md` §2 | — |
| RAID log | `00_engagement/engagement-lifecycle__raid.md` | `references/cadence-and-governance.md` §7 | — |
| Runbooks, retro, handover | `90_retro/engagement-lifecycle__*.md` | `references/phases.md` §7 | — |

## Quality gate
Pass rule: every item true. Any false: revise before delivery.
- [ ] Prior context was recovered; no question asked for something the data room, profile or public sources hold.
- [ ] Exactly one question round per gate, drawn from the question queue, numbered, with recommended answers on scope and authorization questions and "not sure" on fact questions; later rounds only for new information.
- [ ] The charter has one primary metric with baseline (or "measure in week 1"), target and date; one named approver.
- [ ] 3–7 hypotheses, each falsifiable with a threshold set before the data; verdicts cite evidence.
- [ ] At least 2 distinct options plus the status quo, scored with reasons and a sensitivity test.
- [ ] Business case inputs are client data, sourced (with year and `(re-verify before use)`) or labeled assumptions; the model file is saved; titled "model, not a forecast".
- [ ] Workplan: 3–5 workstreams, each with skills, owner role, 10/30/60/90 milestones, exit and kill criteria.
- [ ] No external action without a recorded approval of the exact item; no paid feature proposed by an agent.
- [ ] Every status claim matches a log line or artifact; protocol status words only.
- [ ] Client-facing writing passes `references/answer-first-writing.md` §10.

## Approval gates
Follow `gtm-os/references/protocols/autonomy-and-approvals.md`. `[APPROVAL]` is needed before:
- Starting EXECUTE work: the workplan (EG3).
- Each contact (messages, connection requests, emails, calls, calendar invites to people outside the client team): the exact list and exact text.
- Each publish (posts, website changes, announcements): the exact text and schedule.
- Each spend, purchase or subscription. Agents never propose paid or premium platform features; on an unprompted user request, a separate single-question confirmation is needed.
- Connecting to client systems or processing personal data from them.
- Writes to shared records (CRM, shared sheets, live calendars) and any deletion.
- Scope, budget, horizon or metric changes (change control).
- Sharing deliverables beyond the approver and sponsor.
An approval covers only its listed items, in this engagement, until its recorded expiry.

## Failure modes

| Symptom | Likely cause | Recovery |
|---|---|---|
| Generic GTM advice instead of a scoped plan | Skipped P1 classification and the diagnostic | Run P1; quick-scan; route to skills. |
| Full lifecycle for a one-deliverable ask | No proportionality check | Apply `references/workstream-routing.md` §1; run it as a point task. |
| Several question rounds | Questions not queued; facts not looked up first | Append to the question queue; one round per gate; find facts yourself. |
| Invented market sizes, benchmarks or results | Filling gaps from memory | Remove; use client data, sourced figures with year and `(re-verify before use)`, or labeled assumptions. |
| Hypotheses that cannot fail | No falsifier or threshold | Rewrite with `references/issue-tree-and-hypotheses.md` §5; set thresholds first. |
| Option overload (6+ options) or options that are tactic lists | No distinctness test | Cap at 4; options must differ in who, what or how. |
| Plan with no owners, dates or kill criteria | Template skipped | Rebuild with `gtm-templates/references/workplan.md`. |
| "Sent" or "launched" with no log | Status inflation | Reconcile to `60_execution/` logs; correct the report. |
| Approval reused for new items or another client | Scope not recorded | Re-request; record scope and expiry. |
| Sub-agent "success" accepted unchecked | No verification | Inspect the actual output before marking a verdict or status. |
| Work stalls waiting on the client | Blocking on one answer | Continue research and drafting that do not depend on it; one consolidated question. |
| Scope creep | No change control | Raise a change request or park as a recommendation. |
| Context lost mid-engagement | Long session | Re-read charter, workplan, approvals and the latest stand-up; restate active rules. |

## Handoffs
- `gtm-diagnostic`: charter path (objective, stage, scope); receives back constraints, findings, roadmap and hypotheses.
- Department and execution skills (per the route table): the charter, the relevant hypothesis rows, upstream artifact paths and the workstream's done-definition from the workplan.
- `multi-agent-team`: the workplan's workstream, roles, inputs and gates for a multi-role sprint.
- `qa-red-team`: the artifact path, the claims list and the rubric to apply.
- `analytics-roi`: the charter's metrics for the scorecard and steerco KPI tables.
- Handoff format and redaction: `gtm-os/references/protocols/handoff-contract.md`.

## References
- `references/phases.md`: load at the start of each phase; steps, templates and gate checklists for Phases 0–6.
- `references/issue-tree-and-hypotheses.md`: load in Phase 1; key question, tree types, MECE pruning, hypothesis rules, verdicts, hypothesis bank.
- `references/workstream-routing.md`: load in Phase 0 and Phase 3; point-task test, type classification, the full ask-to-route table, the 8 engagement-type playbooks, role mapping.
- `references/cadence-and-governance.md`: load at the end of Phase 3 and daily after; stand-up, sprint, steerco, RAG, decision and RAID logs, approvals, change control, escalation.
- `references/answer-first-writing.md`: load before any client-facing document.
- `gtm-frameworks/references/pyramid-principle.md`: load when structuring a memo or readout.
- `gtm-frameworks/references/issue-trees.md`, `gtm-frameworks/references/mece.md`, `gtm-frameworks/references/hypothesis-driven.md`: load for framework depth in Phase 1.
- `gtm-frameworks/references/value-driver-tree.md`, `gtm-frameworks/references/scenario-planning.md`: load for the business case.
- `gtm-frameworks/references/prioritization-matrices.md`: load when option scoring needs a different matrix.
- `gtm-templates/references/engagement-charter.md`, `gtm-templates/references/workplan.md`, `gtm-templates/references/steerco-update.md`, `gtm-templates/references/decision-memo.md`, `gtm-templates/references/hypothesis-tracker.md`: load when filling each artifact.
