# Cadence and governance

Load at the end of Phase 3 to set the rhythm, and every day of Phases 4–6. The cadence exists to keep the client's attention cost low and every claim checkable. Status words follow `gtm-os/references/protocols/status-and-reporting.md`; approvals follow `gtm-os/references/protocols/autonomy-and-approvals.md`.

## 1. Cadence (defaults)

| Rhythm | Artifact | Path | Audience | Client time |
|---|---|---|---|---|
| Daily | Stand-up | append to `60_execution/engagement-lifecycle__standups.jsonl`; latest copy in `00_engagement/status.md` | Engagement lead; client only if a decision or blocker is in it | 0–2 min |
| Weekly (sprint end) | Sprint review + next sprint plan | `70_measurement/engagement-lifecycle__sprint-<nn>.md` | Approver | 10 min |
| Weekly (sprint start) | Consolidated approval request | `00_engagement/approvals.md` (request section) | Approver | 5–15 min |
| Fortnightly | Steerco update | `70_measurement/engagement-lifecycle__steerco-<YYYY-MM-DD>.md` | Sponsor, approver | 15–30 min |
| Monthly (retainer) | Re-score of constraint departments | `30_analysis/gtm-diagnostic__rescore-<YYYY-MM-DD>.md` | Sponsor | 15 min |
| Quarterly (retainer) | Re-plan from Phase 2 | `40_strategy/engagement-lifecycle__workplan.md` (new version) | Sponsor | 60 min |
| Every 40 tool calls (default) | Checkpoint | `00_engagement/status.md` | Internal | 0 |

Change the cadence only through change control (§9).

## 2. Daily stand-up artifact
One JSON line per day appended to the stand-up log, rendered into `00_engagement/status.md`:

```json
{"date": "YYYY-MM-DD", "sprint": 3, "phase": 4,
 "done": ["<item> — status: sent/verified, evidence: <path>"],
 "findings": ["<new fact or metric read, with label Proven/Inferred/Unknown>"],
 "gaps": ["<missing input or data>"],
 "risks": ["<risk, RAID id>"],
 "confidence": "High | Medium | Low, one reason",
 "next": ["<item, owner role, due>"],
 "approvals_pending": ["<request id, what, since when>"],
 "blockers_for_client": ["<one consolidated question, or empty>"]}
```

Rules:
1. `done` uses precise status words: drafted, QA-passed, approved, attempted, sent, verified. Never "done" for an attempt.
2. Every `done` item cites the evidence path or log line.
3. Message the client only if `blockers_for_client` or `approvals_pending` is non-empty, and then in one message.
4. If nothing changed, write one line saying so; do not pad.

## 3. Weekly sprint

Planning (sprint start):
```
Sprint <nn> (<start>–<end>) · goal: <one outcome sentence>
Capacity: agent roles active <list>; client hours available <n>
Backlog pulled: <item | workstream | skill | owner role | output path | done-definition>
WIP check: active workstreams <n> (limit 3)
Approvals this sprint: <action class, expected volume, needed by>
```

Review (sprint end), answer-first:
```
Sprint <nn> review · goal met: yes | partly | no — <one-line reason>
Shipped: <item, status word, evidence path>
Metric reads: <metric | baseline | target | actual | minimum read reached? | label>
Learned: <hypothesis id → verdict change>
Blockers and risks: <RAID ids>
Next sprint goal: <sentence>
Decisions needed: <numbered, each with a recommended answer>
```

## 4. Fortnightly steerco update
Use `gtm-templates/references/steerco-update.md`. Rules:
1. First line: overall RAG and the governing thought (what the sponsor most needs to know).
2. Second block: decisions needed, each with a recommendation, deadline and consequence of delay.
3. KPI table straight from the scorecard; every number labeled with its source; no metric changes definition between steercos without a logged decision.
4. At most one page in the main body; detail in an appendix.
5. Each workstream gets a scale / iterate / kill / hold / pause recommendation using `engagement-lifecycle/references/phases.md` §6.

## 5. RAG definitions

| RAG | Meaning (per workstream or overall) |
|---|---|
| Green | On track for the next milestone; leading metrics at or above 1.0× target after the minimum read; no open High risk. |
| Amber | Milestone at risk by up to one sprint, or leading metric 0.5–0.99× target, or a High risk with a mitigation in progress. |
| Red | Milestone will slip by more than one sprint, or leading metric below 0.5× target after 2 reads, or a blocker needs the sponsor. |
| Grey | Not started or below the minimum read; no judgment possible. |

Never report Green without a metric read or milestone evidence.

## 6. Decision log (`00_engagement/decisions.md`)
One entry per decision, append-only:
```
D-<nnn> | <YYYY-MM-DD> | Decision: <what> | Options considered: <list> | Chosen by: <role> (delegated? yes/no) | Basis: <evidence paths> | Reversible: one-way | two-way | Revisit when: <trigger or date>
```
Log: option choices, scope changes, weight or target overrides, threshold changes, contradictions resolved, kill and scale calls.

## 7. RAID log (`00_engagement/engagement-lifecycle__raid.md`)

| ID | Type | Description | Owner role | Impact (H/M/L) | Likelihood (H/M/L) | Mitigation or response | Status | Review date |
|---|---|---|---|---|---|---|---|---|

Types: Risk (might happen), Assumption (believed but unproven; mirror in `00_engagement/assumptions.md`), Issue (happening now), Dependency (needed from someone else). Review the High items at every sprint review; surface the top 5 in the steerco.

## 8. Approvals governance
1. One consolidated approval request per sprint (default), listing exact items: the list of people or accounts, the exact text, the exact schedule, the exact spend. Urgent single requests are allowed only for time-critical items, and say why.
2. Record every approval in `00_engagement/approvals.md`: request id, scope (what exactly is approved), approver role, date, expiry (default 14 days, stated once in `gtm-os/references/protocols/autonomy-and-approvals.md` §4; a shorter window may be set per request). Package path: `50_assets/<skill>__approval-package-AP-<nnn>.md` with the per-item table (item ID, rendered text, chars, SHA-256).
3. An approval covers only its listed items, in this engagement. Never carry it to new items, new text, a new sprint or another client.
4. Agents never propose paid or premium features. On an unprompted user request, ask a separate single-question confirmation; a bundled yes never counts (`gtm-os/references/protocols/platform-safety.md`).
5. Rejected or edited items: log the correction with its scope; promote it to a standing rule on the second occurrence (`gtm-os/references/protocols/learning-loop.md`).

## 9. Change control
Trigger: any change to objective, metrics, scope, budget, horizon, channels, approver or cadence.
1. Write a change request in `00_engagement/decisions.md`: what changes, why, impact on timeline, cost, metrics and risk, and the recommended answer.
2. `[APPROVAL]` from the sponsor or approver as the charter's decision rights say.
3. Update the charter version, workplan and `00_engagement/state.json`; note the change in the next steerco.
Do not let scope grow silently. Work outside the charter is either change-controlled or parked as a recommendation.

## 10. Escalation
| Situation | Escalate to | When |
|---|---|---|
| Blocker the agent cannot resolve after trying a legitimate alternative | Approver, one consolidated question | Same day |
| Platform limit, warning, CAPTCHA or login wall | Approver; stop the affected action | Immediately |
| Guardrail metric breached | Approver; pause the action | Immediately |
| Contradiction between client materials | Approver: which one wins | Before using either |
| Two failed recovery rounds on the same problem | Approver with the failure record (`gtm-os/references/protocols/failure-recovery.md`) | After the second round |

## 11. Governance failure modes

| Symptom | Likely cause | Recovery |
|---|---|---|
| The client is messaged several times a day | No batching | One stand-up message only when a decision or blocker exists; one approval request per sprint. |
| Status says "sent" but the log has no verified entry | Status inflation | Reconcile status to logs before every report; correct the report. |
| Steerco is a list of activities | No answer-first discipline | Rewrite: RAG, governing thought, decisions, then KPIs. |
| Metrics change between steercos | Definitions not governed | Restore the original; log any change as a decision. |
| Approval reused for new items | Scope not recorded | Re-request; record scope and expiry. |
| Silent scope creep | No change control | Raise a change request or park the work. |
