---
id: steerco-update
title: Fortnightly steerco update
kind: template
use_when: Every two weeks during Phases 4–5 of an engagement, to give the sponsor the state of play, the decisions needed and the scale/iterate/kill calls on one page.
inputs: [workplan, KPI scorecard, sprint reviews, hypothesis tracker, RAID log, approvals register]
outputs: [steerco memo, decisions requested, workstream recommendations, approvals requested]
related: [engagement-lifecycle, workplan, kpi-scorecard, decision-memo, executive-report, pyramid-principle]
notion_ids: []
---

## Purpose
A one-page, answer-first memo that tells the sponsor in the first two lines whether the engagement is on track and what they must decide. It reports results, not effort; every number is sourced and labeled; every workstream gets a recommendation.

## Fields

| Field | Type | Rule |
|---|---|---|
| Date and period | string | YYYY-MM-DD; the two sprints covered. |
| Overall RAG | enum | Green, Amber, Red, Grey per `engagement-lifecycle/references/cadence-and-governance.md` §5. Never Green without evidence. |
| Governing thought | sentence | At most 25 words: the one thing the sponsor must know. |
| Decisions needed | list | Numbered; recommended answer, deadline, consequence of delay. Or "None". |
| Milestones | table | Planned versus actual against the workplan's 10/30/60/90 milestones. |
| KPIs | table | From the scorecard: metric, baseline, target, actual, trend, minimum read reached, source, label. |
| Workstream calls | table | Workstream, RAG, recommendation (scale, iterate, kill, hold, pause), reason with the metric read. |
| Learned | list | Hypothesis IDs whose verdict changed, with evidence. |
| Risks and issues | table | Top 5 from the RAID log with mitigation and owner role. |
| Next fortnight | list | The 3–5 outcomes planned, with workstream. |
| Approvals requested | list | Exact items, or a pointer to the consolidated request. |
| Appendix | text | Detail, method, data tables. |

## Completion rules
1. Write the governing thought last, then put it first.
2. Every number has unit, period, source and label: `(self-reported)`, `(model, base case)` or a system source. No third-party benchmarks unless sourced with year and `(re-verify before use)`.
3. Report status with protocol words only. Reconcile every "sent", "published" or "live" against `60_execution/` logs before sending.
4. A workstream below its minimum read is Grey with "hold"; no judgment.
5. Recommendations follow the decision table in `engagement-lifecycle/references/phases.md` §6; any deviation is explained.
6. Metric definitions do not change between steercos without a logged decision.
7. Main body at most one page; everything else in the appendix.

## Blank
```markdown
# Steerco <YYYY-MM-DD>: <governing thought as an action title>
Period: sprints <n>–<n> · Overall: <RAG>

## Decisions needed
1. <Decision> — Recommended: <answer>. Deadline: <date>. If delayed: <consequence>.

## Milestones
| Milestone | Planned | Actual / forecast | Status word | RAG |

## KPIs
| Metric | Baseline | Target | Actual | Trend | Min read? | Source | Label |

## Workstreams
| WS | RAG | Recommendation | Reason (metric read) |

## What we learned
- H<n>: <old verdict> → <new verdict>, evidence <path>

## Risks and issues
| ID | Description | Impact | Mitigation | Owner role |

## Next fortnight
- <outcome> (WS<n>)

## Approvals requested
- <exact items or pointer to request id>

## Appendix
```

## Worked example
Illustrative. "Quenby Analytics" is fictional; every figure is invented.

```markdown
# Steerco 2026-12-16: Tier A outbound works; open-deal acceleration needs a decision on pricing approvals
Period: sprints 1–2 · Overall: Amber

## Decisions needed
1. Allow account executives to offer the existing annual-prepay discount on stalled stage-3 deals — Recommended: yes, for deals over 30 days in stage. Deadline: 2026-12-18. If delayed: 6 deals stay stalled into January.

## KPIs
| Metric | Baseline | Target | Actual | Trend | Min read? | Source | Label |
| Qualified opps/week | 2 (self-reported) | 5 | 3 | up | yes | CRM 2026-12-15 | Proven |
| Tier A meetings held/week | 3 | 8 | 5 | up | yes | CRM 2026-12-15 | Proven |

## Workstreams
| WS | RAG | Recommendation | Reason |
| WS2 Tier A pipeline | Green | Scale | Reply rate at 1.1× target for 2 reads; ICP-fit guardrail holds |
| WS3 Open-deal acceleration | Amber | Iterate | Stage-3 conversion at 0.6× target; fix hypothesis H5 (pricing approval delay) |
```

## AI fill prompt
```text
Write the steerco update for {client} covering {period}.
Inputs: workplan {workplan_path}; KPI scorecard {scorecard_path}; sprint reviews {sprint_paths}; hypothesis tracker {tracker_path}; RAID log {raid_path}; approvals register {approvals_path}; execution logs {log_paths}.
Rules:
- First line: overall RAG and a governing thought of at most 25 words. Then decisions needed, each with a recommended answer, deadline and consequence of delay.
- Use only numbers present in the inputs; give each its source and label. If a number is missing, write "not available" and say why.
- Reconcile every completed action against the execution logs; use protocol status words only.
- Give every workstream a recommendation (scale, iterate, kill, hold, pause) using the decision table in engagement-lifecycle/references/phases.md section 6, with the metric read that justifies it.
- Main body at most one page; move detail to the appendix. US spelling, no hype.
```
