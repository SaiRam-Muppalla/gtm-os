---
name: gtm-operations
description: >-
  Designs, diagnoses and scales the GTM operating model: process maps and intake, RACI and approvals, RevOps stack selection and integration, CRM data hygiene and definitions governance, capacity planning, resource allocation, and agentic automation with human-in-the-loop gates. Runs root cause analysis and the 7S consistency check, audits operations maturity, and builds the working assets (intake spec, RACI file, field dictionary, automation register, runbooks). Use when GTM work is slow, inconsistent, duplicated or breaking as the team grows, when choosing or connecting tools, when deciding which tasks AI agents should run, or before a scaling step. Department 10 (GTM Operations and Scaling).
metadata:
  version: "1.0.0"
  department: "10"
  modes: "consult, execute"
---

# GTM Operations and Scaling

Mission: make GTM run repeatably at the next scale: clear ownership, clean data, a right-sized stack, safe automation, and capacity matched to the plan.

## Use when
- Requests, approvals, handoffs or reporting are slow, duplicated, dropped or inconsistent.
- The team, budget, channels or markets are about to grow, or already grew without an operating review.
- Tools are overlapping, unintegrated, or being chosen; CRM data is unreliable; lifecycle stages or lead handoff are disputed.
- The client wants AI agents to take over recurring GTM tasks safely.
- A recurring operational problem needs a root cause.

## Do not use when
- The question is what to measure or ROI: use `analytics-roi` (this skill supplies the data plumbing and owners).
- The question is strategy, segment or budget choice: use `gtm-strategy`.
- Writing sequences, campaigns or content: use `outbound-sequences`, `campaigns-launches`, `content-thought-leadership`.
- Setting up the engagement's own team and gates: use `multi-agent-team`.
- Pure maturity scoring across all departments: use `gtm-diagnostic` (it reads `references/audit.md`).

## Inputs

| Input | Required | Source | If missing |
|---|---|---|---|
| The specific pain point(s), each with one recent concrete example | Yes | ask | Ask. Do not diagnose a generalised complaint ("things are slow"). |
| Team structure: roles, headcount, reporting lines, contractors | Yes | ask / profile | Ask. Never infer headcount. |
| How core work flows today (campaign, lead handling, content, reporting) | Yes | ask | Ask for the real flow, not the intended one; mark undocumented steps as such. |
| Tools in use, owners, cost, integrations, data flows | Yes | ask / connector:crm | Ask for a tool list; inventory what can be seen in the CRM. |
| Growth plan for 6 to 18 months (headcount, budget, channels, markets) | For scaling | ask | Assume flat and label; ask before any scaling design. |
| Budget and its current split | For allocation | prior-artifact:`40_strategy/` / ask | Ask; use shares if amounts are withheld. |
| Governance and compliance constraints (brand, legal, privacy, regulated claims) | Yes | ask | Ask; default to strictest known rule and label assumption. |
| Previous fix attempts and outcomes | Yes | ask | Ask; without it, root cause may repeat a failed fix. |
| Appetite for change (small fix vs restructure) | No | ask | Default: smallest change that removes the root cause. |
| Client profile | Yes | profile | `profiles/_template.md` fields; ask for gaps. |

## Modes
- **CONSULT** (default): map, diagnose, design, recommend, sequence. Output is a plan with trade-offs.
- **EXECUTE** (trigger: client approved a design, or data/system access is authorised): build the working assets in `60_execution/` and `50_assets/` (intake form spec, RACI file, field dictionary, automation register, runbooks, capacity model) and, with approval, configure systems. All system changes are `[APPROVAL]` items.

Principle (from the operating system): simplest fix first. Order of preference: remove the step, clarify ownership, document the process, adjust a field or rule, configure an existing tool, integrate, add a tool, add a role. Each added structure states its friction cost.

## Procedures

### P1 Intake and current-state map
**Goal:** An accurate picture of how GTM work actually runs, with pain points anchored to examples.
**Steps:**
1. `[ASK]` one numbered round (recommended answer each): pain points with examples; org; tools; growth plan; constraints; previous fixes; appetite.
2. Map each core flow as a numbered sequence: step, actor role, tool, input, output, handoff, approval, elapsed time. Cover at minimum: request intake, campaign or content production, lead capture to handoff, opportunity to close hand-off to onboarding, reporting.
3. Mark steps as documented, informal, or undocumented. Mark single-person dependencies and missing fallbacks.
4. Measure where possible from system timestamps (`[CODE]`): request to delivery time, lead response time, approval time, rework count. State "not measurable" otherwise.
**Artifact:** `30_analysis/gtm-operations__current-state.md`
**Gate:** Every pain point has an example and a located step; every flow has an actor per step.

### P2 Operations audit
**Goal:** Maturity level and prioritised findings.
**Steps:** Run `references/audit.md` across dimensions O1 to O8 with evidence; apply red flags; compute maturity (lowest dimension caps overall); write findings; 30/60/90 roadmap. Self-reported scores capped unless a file or system view confirms.
**Artifact:** `30_analysis/gtm-operations__audit.md`
**Gate:** Every score cites evidence; every High finding names owner and date.

### P3 Root cause analysis
**Goal:** The cause that, if removed, stops recurrence.
**Steps:**
1. Select the top problems by frequency x cost from P1/P2 (default: top 3).
2. For each, run `gtm-frameworks/references/root-cause-analysis.md` on a specific instance: why-chain of at least five whys, fishbone categories where causes are plural, check against previous fix attempts, a recurrence test.
3. Reject causes that blame a person or restate the symptom.
4. Validate with a second instance or system data (`[CODE]` query/timestamps) before declaring a root cause Proven; else Inferred.
**Artifact:** `30_analysis/gtm-operations__root-causes.md`
**Gate:** Each root cause is process, information, tool, incentive or ownership related and has a falsifiable "if fixed, then" prediction.

### P4 Operating-model consistency check
**Goal:** Fixes that do not create new misalignment.
**Steps:** Run `gtm-frameworks/references/seven-s.md` on the current model and each proposed change; record pairwise tensions; choose the minimum change; re-check against all seven elements. Present "style" findings as operating behaviour, not personality.
**Artifact:** `30_analysis/gtm-operations__seven-s.md`
**Gate:** All seven elements assessed; each recommended change names the element it changes and shows no new tension.

### P5 Resource allocation and capacity planning
**Goal:** Effort, budget and headcount proportional to impact and to the plan.
**Steps:**
1. Allocation: run `gtm-frameworks/references/resource-allocation.md` with impact evidence from `analytics-roi` (unit economics, channel efficiency). Unmeasured activities are flagged "unmeasured", not "low value".
2. Capacity: `[CODE]` run the capacity model in `references/governance.md` section 7: workload drivers (leads, requests, accounts, meetings, content pieces) x time per unit vs available hours at a utilisation ceiling (default 0.75). Produce utilisation by role now and at plan volume.
3. Identify the first bottleneck role and the hire-vs-automate-vs-simplify decision order.
4. Stage changes against growth milestones, not calendar dates alone.
**Artifact:** `30_analysis/gtm-operations__capacity-and-allocation.md` (+ model file `...capacity-model.json`)
**Gate:** Every role utilisation is traceable to a volume and a time-per-unit; assumptions logged.

### P6 Operating model and RACI design
**Goal:** One accountable owner per outcome; documented approvals; scalable structure.
**Steps:** Use `references/governance.md` sections 1 to 4. Define roles, decision rights (one A per activity), approval tiers with SLAs and fallback approvers, intake rules, service levels between marketing, sales and customer success, and meeting rhythm. Design for the target size from the growth plan; add a layer only where P1 to P5 show the need.
**Artifact:** `40_strategy/gtm-operations__operating-model.md`, `40_strategy/gtm-operations__raci.md`
**Gate:** No activity without exactly one Accountable; every approval has a backup; every added layer has its stated cost.

### P7 RevOps stack selection and integration architecture
**Goal:** A right-sized tool stack and a data-flow design with one source of truth per object.
**Steps:** Use `references/revops-stack.md`: inventory; map capabilities to needs; score build/keep/consolidate/replace/add; choose integration pattern per flow; define system of record per object and field; write the integration spec and failure handling. No tool purchase or paid tier without `[APPROVAL]` (platform-safety rules).
**Artifact:** `40_strategy/gtm-operations__stack-and-integration.md`
**Gate:** Every object has one system of record; every integration has owner, direction, trigger, error handling and test; cost shown.

### P8 Data hygiene and definitions governance
**Goal:** CRM and marketing data that supports reporting, routing and automation.
**Steps:** Use `references/governance.md` sections 5 to 6: field dictionary with owners and validation, lifecycle stage definitions with entry/exit criteria and SLAs, source-field rules, duplicate and merge rules, enrichment policy, consent and retention, change control (request, review, test, release, log). Align metric definitions with `analytics-roi` (`70_measurement/analytics-roi__metric-dictionary.md` is the master for metrics; this step masters fields and stages).
**Artifact:** `50_assets/gtm-operations__field-dictionary.md`, `50_assets/gtm-operations__lifecycle-and-sla.md`
**Gate:** Dry-run a duplicate and a missing-source scenario through the rules; both are handled as written.

### P9 Agentic automation design
**Goal:** The right GTM tasks run by AI agents, under explicit gates.
**Steps:** Use `references/automation-and-agents.md`: inventory tasks; score each for automation fit and risk; assign autonomy tier (A0 to A4); define human-in-the-loop gates, kill switches, logs and evaluation; pilot one workflow before scaling. Anything that contacts people, spends or writes to production is gated.
**Artifact:** `40_strategy/gtm-operations__automation-register.md`
**Gate:** Every automation has task, trigger, tier, gate, owner, log location, rollback and a test result.

### P10 Scaling roadmap
**Goal:** A phased plan that keeps pace with growth.
**Steps:** Follow Playbook A in `references/playbooks.md` (Playbook E for teams under about 8): baseline, future-state model, target operating model, sequencing against growth milestones, onboarding, monitoring. Include the first-to-break process named by the team and by the data.
**Artifact:** `40_strategy/gtm-operations__scaling-roadmap.md`
**Gate:** Each change has an owner, a growth-linked trigger, and a metric that proves it worked.

### P11 Improvement record and review
**Goal:** Close the loop; avoid repeating failed fixes.
**Steps:** Per Playbook B (WF-020 stages 6 to 9; stage table in `references/playbooks.md`): concrete solution design, validation with the people who do the work, implementation plan with named owners and dates, review date no later than 90 days with the original problem's own measure. If not improved, treat the root cause as disproven and return to P3.
**Artifact:** `90_retro/gtm-operations__improvement-record.md`
**Gate:** Review date and success criterion set before implementation, not after.

### P12 EXECUTE: build and run the operating assets
**Goal:** Working assets live, not described.
**Steps:**
1. Build, from approved designs: intake form and queue spec (fields, routing, SLAs); RACI file; approval matrix; field dictionary; lifecycle and SLA sheet; runbooks (one page each) for the two or three highest-volume processes; onboarding checklist; automation register; capacity model file.
2. Where connectors are authorised `[CONNECTOR:crm|notion|sheets]`, create the objects (board, sheet, form) from the specs; each system write is logged in `60_execution/gtm-operations__changes.jsonl` with before/after and rollback.
3. `[CODE]` measure the baseline for the success metric before go-live and again at review.
4. Run a dry run with synthetic records; fix failures; then `[APPROVAL]` for go-live.
**Artifact:** `60_execution/gtm-operations__changes.jsonl`, `50_assets/gtm-operations__runbooks.md`
**Gate:** Dry run passes; baseline captured; rollback tested for each system change.

## Deliverables

| Artifact | Path | Template | Schema |
|---|---|---|---|
| Current-state map | `30_analysis/gtm-operations__current-state.md` | n/a | n/a |
| Operations audit | `30_analysis/gtm-operations__audit.md` | n/a | none (`evaluation` is for `qa-red-team` only) |
| Root causes | `30_analysis/gtm-operations__root-causes.md` | n/a | n/a |
| 7S check | `30_analysis/gtm-operations__seven-s.md` | n/a | n/a |
| Capacity and allocation | `30_analysis/gtm-operations__capacity-and-allocation.md` | `gtm-templates/references/marketing-budget.md` | none |
| Operating model and RACI | `40_strategy/gtm-operations__operating-model.md`, `...__raci.md` | n/a | n/a |
| Stack and integration spec | `40_strategy/gtm-operations__stack-and-integration.md` | n/a | n/a |
| Field dictionary and lifecycle/SLA | `50_assets/gtm-operations__field-dictionary.md`, `...__lifecycle-and-sla.md` | n/a | `kpi` (for metric fields) |
| Automation register | `40_strategy/gtm-operations__automation-register.md` | n/a | n/a |
| Scaling roadmap | `40_strategy/gtm-operations__scaling-roadmap.md` | `gtm-templates/references/workplan.md` | n/a |
| Runbooks | `50_assets/gtm-operations__runbooks.md` | n/a | n/a |
| Change log | `60_execution/gtm-operations__changes.jsonl` | n/a | n/a |
| Improvement record | `90_retro/gtm-operations__improvement-record.md` | n/a | n/a |

## Quality gate
All items must be true; if any is false, revise before delivery.
- [ ] Every pain point is anchored to a concrete instance and a located process step.
- [ ] Root causes go past the second why, are not people-blame, and carry a testable prediction.
- [ ] Each recommendation traces to a pain point or root cause; the simplest viable fix is chosen first.
- [ ] Trade-offs and added friction stated for every added process, tool, role or approval layer.
- [ ] 7S check covers all seven elements and the proposed change introduces no new tension.
- [ ] Resourcing claims derive from volumes and time-per-unit; assumptions labelled; no invented headcount, tool names or costs.
- [ ] One system of record per object; integrations have owners and error handling.
- [ ] Every automation has a tier, a human gate where required, a log and a rollback.
- [ ] Nothing was sent, published, purchased or changed in a client system without an approval entry.
- [ ] Success metric with baseline and review date set.
- [ ] `qa-red-team` reviewed the P3 root causes and the P9 gating decisions.

## Approval gates
Per `gtm-os/references/protocols/autonomy-and-approvals.md`, explicit human approval is required to:
- Change any system of record (CRM fields, lifecycle rules, routing, integrations, permissions, enrichment) or delete or merge records in bulk.
- Buy, upgrade or connect a tool, or use any paid or premium tier or credit-based feature.
- Turn on any automation that contacts people, publishes, spends, or writes to production; raise any automation's autonomy tier.
- Change approval authority, roles, reporting lines or SLAs that affect named people.
- Share personal or sensitive data with a new tool or model, or change consent and retention rules.
- Go live with a new process company-wide (pilot first).

## Failure modes

| Symptom | Likely cause | Recovery |
|---|---|---|
| Recommending a new tool or hire first | Skipped simplest-fix order | Re-run P3 and P5; show why process, ownership or configuration fix is insufficient |
| Generic best practice ("improve communication") | No root cause, no concrete mechanism | Name the specific mechanism, owner and date; return to P3 |
| Root cause is a person's behaviour | Stopped at a symptom | Ask what process, information or incentive allowed it; continue the why-chain |
| Invented headcount, tool, cost or cycle time | Missing input filled by default | Mark "not provided"; ask in one round; use ranges only with consent |
| Fix repeats a failed earlier attempt | Previous fixes not collected | Reload fix history; treat that cause as disproven |
| Tool sprawl rebuilt by new integrations | Integration without system-of-record decision | P7 steps for system of record before any connection |
| Automation sends wrong or duplicate contact | Missing gate, dedupe or kill switch | Pause; apply A-tier rules in `automation-and-agents.md`; add idempotency key and rate limit |
| Everything marked high priority | No scoring | Score impact x urgency x ease; limit High to 3 (default) |
| RACI with several Accountables | Consensus-seeking | One A per activity; others R, C or I |
| Governance too heavy | Approval layers added by habit | Show cost per layer; tier approvals by risk, auto-approve low risk |
| Resource shift disrupts ramping channels | Immediate reallocation | Stage over 2 quarters (default), keep rollback |
| Capacity model contradicts team experience | Wrong time-per-unit or hidden work | Time-study a week of real work; re-run; log the delta |

## Handoffs
- To `analytics-roi`: field dictionary and source rules, tracking-gap fixes shipped, KPI owners, dashboard build tasks (`50_assets/gtm-operations__field-dictionary.md`).
- To `sales-execution`: lead handoff SLA, lifecycle definitions, routing rules (`50_assets/gtm-operations__lifecycle-and-sla.md`).
- To `demand-generation`, `campaigns-launches`, `content-thought-leadership`: intake process, approval matrix, runbooks.
- To `outbound-sequences` and `linkedin-prospecting`: automation register entries governing contact tools and approval gates.
- To `gtm-strategy`: allocation findings and capacity constraints (`30_analysis/gtm-operations__capacity-and-allocation.md`).
- To `multi-agent-team`: automation tiers and gates to encode in team RACI and briefs.
- To `gtm-diagnostic`: `references/audit.md` scores.
- To `qa-red-team`: root causes and automation gating decisions for review.

## References
- `references/playbooks.md`: Load for P10, P11, P12 programmes (scaling, improvement workflow, stack consolidation, agent rollout).
- `references/audit.md`: Load for P2; also read by `gtm-diagnostic`.
- `references/governance.md`: Load for P5, P6, P8: RACI, approvals, SLAs, definitions, data hygiene, capacity model.
- `references/revops-stack.md`: Load for P7.
- `references/automation-and-agents.md`: Load for P9.
- `references/role-prompts.md`: Load when delegating (maps to `agents/revops-analyst.md` and `agents/gtm-strategist.md`).
- `gtm-frameworks/references/root-cause-analysis.md`, `seven-s.md`, `resource-allocation.md`: Load in P3, P4, P5.
