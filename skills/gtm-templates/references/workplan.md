---
id: workplan
title: Engagement workplan (workstreams, owners, 10/30/60/90 timeline, gates)
kind: template
use_when: Phase 3 of a GTM engagement, to turn the chosen strategy option into owned, dated, gated workstreams the approver signs once.
inputs: [engagement charter, chosen option and decision memo, business case, binding constraints, skill route]
outputs: [workstream table, 10/30/60/90 timeline, gates and kill criteria, approval plan, critical path]
related: [engagement-lifecycle, engagement-charter, decision-memo, steerco-update, multi-agent-team, kpi-scorecard]
notion_ids: []
---

## Purpose
The single plan of record for execution. It says who does what (agent roles and client counterparts), in which skill, by when, what "done" looks like, when to stop, and which actions will need approval. Sprint plans pull from it; steerco updates report against it.

## Fields

| Field | Type | Rule |
|---|---|---|
| Version and approval | string | `v<n>`, date, approver role, approval id from `00_engagement/approvals.md`. |
| Workstream ID and name | string | `WS<n>`; the name is an outcome ("Tier A pipeline"), not an activity. 3–5 workstreams (default). |
| Objective | sentence | Linked to a charter metric. |
| Skills | list | Skill names in run order (`→` serial, `∥` parallel). |
| Owner role | enum | One role from `agents/` per workstream; the engagement lead owns gates and approvals. |
| Client counterpart | role | The client role who reviews and unblocks. |
| Deliverables | list | Data-room paths, `<skill-name>__<artifact>`. |
| Dependencies | list | Upstream workstreams or artifacts, with the gate they must pass first. |
| Milestones | object | Day 10 / 30 / 60 / 90, each an observable result with a date. |
| Entry criteria | list | What must be true to start. |
| Exit criteria | list | Checkable conditions for done. |
| Kill criteria | list | Pre-set conditions to stop, with the metric read that triggers them. |
| Approvals needed | list | Action class (contact, publish, spend, shared-record write), expected volume, sprint needed. |
| WIP state | enum | `active` or `queued`. At most 3 active (default). |
| Status | enum | RAG plus protocol status word for the current milestone. |

## Completion rules
1. Every workstream traces to the chosen option and at least one charter metric. Delete workstreams that do not.
2. Milestones follow the default meaning: day 10 first proof (one real asset shipped or signal read), day 30 foundation in use, day 60 engine running with first reads, day 90 measured results and a scale/iterate/kill call.
3. Kill criteria use ratios to target and the minimum-read rule, never "if it is not working".
4. The approval plan groups expected actions into one consolidated request per sprint (default).
5. Fit the plan to the client's hours budget from the charter; if it does not fit, cut scope, not quality.
6. Mark the critical path. Queue anything that would exceed the WIP limit.
7. The workplan becomes executable only after the approver's explicit yes; record the scope of that approval.

## Blank
```markdown
# Workplan: <client> — <engagement type>
Version: v1 · Date: <YYYY-MM-DD> · Approved by: <role> (approval <id>) | pending
Chosen option: <name> (decision D-<nnn>) · Horizon: <start> to <end> · WIP limit: 3

## Workstreams
| WS | Name (outcome) | Objective → metric | Skills | Owner role | Client counterpart | Deliverables | Depends on | WIP |

## Milestones and gates
| WS | Day 10 | Day 30 | Day 60 | Day 90 | Entry | Exit | Kill |

## Timeline (weeks)
| WS | W1 | W2 | W3 | W4 | W5 | W6 | W7 | W8 | W9 | W10 | W11 | W12 | W13 |
Critical path: <WS> → <WS> → ...

## Approval plan
| Sprint | Action class | Items (expected volume) | Workstream | Needed by |

## Capacity
Client hours per week available: <n> · Planned asks per week: <n>
```

## Worked example
Illustrative. "Quenby Analytics" is fictional; all figures are invented.

```markdown
# Workplan: Quenby Analytics — Pipeline rescue
Version: v1 · Date: 2026-12-03 · Approved by: VP Revenue (approval AP-002)
Chosen option: "Two-segment outbound plus open-deal acceleration" (D-004) · Horizon: 2026-12-02 to 2027-02-28

## Workstreams
| WS | Name | Objective → metric | Skills | Owner role | Client counterpart | Deliverables | Depends on | WIP |
| WS1 | Funnel truth | Locate the stage shortfall → qualified opps/week | analytics-roi | revops-analyst | Sales ops lead | 30_analysis/analytics-roi__funnel.md | — | active |
| WS2 | Tier A pipeline | Meetings with Tier A accounts | account-research-prospecting → outbound-sequences ∥ linkedin-prospecting | prospector, copywriter | Head of Sales | 20_research/..., 50_assets/... | WS1 exit | active |
| WS3 | Open-deal acceleration | Stage-2 to stage-3 conversion | sales-execution | sales-strategist | Account executives' lead | 50_assets/sales-execution__deal-plans.md | — | active |

## Milestones and gates
| WS | Day 10 | Day 30 | Day 60 | Day 90 | Kill |
| WS2 | First 40 approved touches sent and verified | 2 sequences live, reply data by tier | 8 Tier A meetings/week | Scale or kill per tier | Tier reply rate below 0.5× target after 100 delivered touches |

## Approval plan
| Sprint | Action class | Items | Workstream | Needed by |
| S1 | Contact | 40 Tier A accounts, notes and emails (exact text) | WS2 | 2026-12-08 |
```

## AI fill prompt
```text
Build the workplan for {client} from: the charter {charter_path}, the decision memo {decision_memo_path}, the business case {business_case_path}, the binding constraints {constraints_path} and the route in engagement-lifecycle/references/workstream-routing.md.
Rules:
- 3-5 workstreams, each named as an outcome, each linked to a charter metric and the chosen option.
- For each: skills in order, one owner role from agents/, the client counterpart role, deliverable paths, dependencies, day 10/30/60/90 milestones as observable results with dates, entry, exit and kill criteria (ratios to target plus the minimum-read rule).
- At most 3 workstreams active at once; queue the rest; mark the critical path.
- Write the approval plan: action class, items and expected volume, sprint, needed-by date; one consolidated request per sprint.
- Fit within the client's stated hours per week; if it does not fit, cut scope and say what was cut.
- Do not invent targets or volumes the charter and business case do not support; mark any you must assume as [ASSUMPTION].
Output in the template skeleton.
```
