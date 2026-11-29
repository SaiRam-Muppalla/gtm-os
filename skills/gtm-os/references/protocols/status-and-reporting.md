# Status and reporting

The status vocabulary, how items move through it, and how agents report to the orchestrator and the client. Version 1.0.0.

## 1. Status vocabulary (ordered)
Use these tokens verbatim in files, schemas, logs and reports. Note the capitalization of `QA-passed`.

| # | Token | Definition | Evidence required to enter |
|---|---|---|---|
| 1 | `identified` | Exists as a candidate: an account, person, idea, brief, task | A record with its origin (search string, list, request) |
| 2 | `researched` | Evidence gathered and recorded | At least one source in the record |
| 3 | `qualified` | Passed hard disqualifiers and scored at or above the threshold; tier set | Score with reasons; disqualifier checks recorded |
| 4 | `drafted` | An asset or plan is prepared (message, post, deliverable, model) | The artifact file exists at its data-room path |
| 5 | `QA-passed` | An independent evaluation returned pass | Evaluation ID with `verdict: pass` (`qa-red-team`) |
| 6 | `approved` | The approver said yes to this exact item | Approval ID plus text SHA-256 in `approvals.md` |
| 7 | `attempted` | The external action was started; outcome not confirmed | Log line written at the attempt |
| 8 | `sent` | The platform accepted the action: sent, published, scheduled or written | On-screen state or receipt recorded in the log |
| 9 | `verified` | An independent check confirms it persisted as intended | Re-read of the platform record (sent-invitations page, scheduled-post extract with hash match, sent folder, API read-back) |
| 10 | `replied` | The recipient or audience responded | Reply or outcome logged (`outcome` field) |
| 11 | `completed` | Nothing more is owed on this item in this engagement | Final log line or closed work item; follow-up set or not needed |

Outcomes such as accepted, meeting booked, opportunity created, declined or opted out go in the log's `outcome` field, not in `status`.

## 2. Exceptions
An item that stops moving keeps the last status it reached and adds an `exception`:

| Exception | Use when | Example |
|---|---|---|
| `on_hold` | Paused by decision | Segment paused pending a red-team review |
| `blocked` | Waiting on a named dependency | Approval not yet given; login expired |
| `failed` | An attempt did not succeed | `status: attempted`, `exception: failed`, plus `error` |
| `skipped` | Deliberately not executed | Re-verification at send time failed |
| `disqualified` | Removed by a hard rule or below threshold | Already connected; suppressed; score under the tier floor |
| `cancelled` | Withdrawn by decision | Invite withdrawn with approval |

Count exceptions under their own token in `counts_by_status`.

## 3. Transition rules
1. Move forward one stage at a time. Never skip to a later stage without the evidence each skipped stage requires.
2. `approved` requires `QA-passed`. `sent` requires `approved` for any approval-class action (`autonomy-and-approvals.md`).
3. `verified` requires a second, independent read of the platform record. The confirmation seen at send time supports `sent`, not `verified`.
4. Never claim an attempt as a success. An action without confirmation stays `attempted`.
5. Any edit to an item's text after `QA-passed` returns it to `drafted`.
6. Moving backward is allowed when evidence is invalidated (role changed, claim contradicted). Log why.

## 4. Where each vocabulary applies
| Thing | Field | Values |
|---|---|---|
| Work items, accounts, prospects, messages, content items, KPIs, opportunities, log lines | `status` | §1 tokens |
| Stopped items | `exception` | §2 tokens |
| Gates (EG0-EG6, G0-G7) | gate `status` | open, passed, failed, waived, blocked, not_applicable |
| Approvals | approval `status` | requested, granted, denied, expired, revoked, consumed |
| Assumptions | `validation_status` | open, validating, validated, invalidated, retired |
| Evaluations | `verdict` / `action` | pass, fail / accept, revise, block |
| Agent returns | stand-up status | DONE, DONE_WITH_CONCERNS, NEEDS_CONTEXT, BLOCKED (`handoff-contract.md`) |
| Sales pipeline | opportunity `stage` | per `sales-execution/references/pipeline-stages.md` |

## 5. Counting and wording rules
- Report counts per status from the logs and files, computed with `[CODE]`. Never estimate counts.
- Keep stages separate: "39 approved, 22 sent, 18 verified, 4 attempted with errors" is correct; "22 done" is not.
- Results are outcomes (sent, verified, replied, meetings, opportunities). Effort (searches run, hours, drafts written) is not a result.
- Use "attempted" for anything not confirmed. Use "drafted" for anything not QA-passed.
- Never write "all", "every", "fully", "complete" or a full-coverage percentage unless the count proves it.
- Name blockers with the exact message or error seen.

## 6. Operational report
Use after every work session or gate, and in `00_engagement/status.md`. Lead with what changed.

```
Objective: <the objective, metric and date, one line>
Completed: <what moved, with counts by status and artifact paths>
Results: <outcomes only: sent, verified, replied, meetings, opportunities, decisions made>
Quality: <QA verdicts, verification checks run, known defects, evidence labels on key claims>
Remaining: <open items with status, blockers with what unblocks them>
Next: <next 1-3 actions, owner, date; any approval needed, asked once>
```
Rules: short lines; no praise, hype, restated instructions or corporate filler; numbers match the logs.

## 7. Stand-up (agent to orchestrator, internal)
Six lines, after every task or gate:
```
Done: <what was produced, with paths>
Findings: <the 1-3 facts that matter, with labels>
Gaps: <what is missing or Unknown>
Risks: <what could make this wrong>
Confidence: high | medium | low, with the reason
Next: <recommended next step>
```
Precede it with the return status line from `handoff-contract.md` §4.

## 8. Research and consulting outputs
Lead with the answer: recommendation, then the three to five supporting findings with evidence labels, then options and trade-offs, then risks and next actions with owners and dates (`gtm-frameworks/references/pyramid-principle.md`). End with open questions.

## 9. Cadence (defaults)
| Context | Report |
|---|---|
| Single task | One operational report at delivery |
| Workstream | A stand-up per gate; an operational report per session |
| Full engagement | Weekly operational report; a steering update per `engagement-lifecycle` |
| Execution sprint | A count update after every batch of 10 actions or at a stop condition |
Tell the client only meaningful progress, decisions and blockers.

## 10. Banned in reports
"Successfully", "seamlessly", "robust", "I have completed everything", "should be working", unverified "done", invented percentages, and progress claims without counts.
