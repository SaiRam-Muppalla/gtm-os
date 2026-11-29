---
id: mutual-action-plan
title: Mutual action plan
kind: template
use_when: "Align buyer and seller on dated steps from evaluation to decision, signature and go-live, co-created with the champion."
inputs: [target-decision-date, committee-map, meddpicc-gaps, proposal]
outputs: [mutual-action-plan-document]
related: [meddpicc, proposal, buying-committee-mapping, sales-execution]
notion_ids: []
---

# Mutual action plan

## Purpose
A shared, dated checklist of what each side does to reach a decision and a successful start. It reveals gaps early (missing economic buyer, legal steps) and keeps the deal honest.

## Fields
| Field | Type | Rule |
|---|---|---|
| goal | text | Target decision date and go-live date from the buyer |
| success_criteria | list | Agreed measurable outcomes |
| steps | table | id, step, owner (named person, buyer or seller), due date, dependency, completion test, status |
| decision_process | list | Approvals in order: who, what they need, when |
| paper_process | list | Security, legal, procurement, finance steps and durations |
| risks | list | Open risks with owner |
| check_in | text | Cadence and next date |
| version | text | Date and who updated |

## Completion rules
- Built backwards from the buyer's date; both sides' steps included.
- Every step has a named owner and a completion test.
- The economic buyer's step is explicit with a date.
- The champion has reviewed it; changes are logged.
- Slippage over 3 working days triggers a check-in and a forecast update.
- A human approves before it is shared.

## Blank
```markdown
# Mutual action plan: <buyer> and <seller> | v<n> | <date>
Goal: decision by <date>, go-live by <date>
Success criteria:
| # | Step | Owner | Due | Depends on | Done when | Status |
Decision process:
Paper process:
Risks:
Check-in cadence:
```

## Worked example
Illustrative (fictional "Harborline Foods"):
```markdown
Goal: decision by 2027-01-22, go-live 2027-02-09
| 1 | Working session with plant managers | A. Rao and seller closer | 2026-12-12 | none | Notes agreed | Planned |
| 2 | Share proposal v1 | seller | 2026-12-15 | 1 | Sent and acknowledged | Planned |
| 3 | Review with operations and finance | A. Rao | 2027-01-08 | 2 | Questions list returned | Planned |
| 4 | Legal review of terms | buyer legal | 2027-01-15 | 3 | Redlines returned | Planned |
| 5 | Signature | economic buyer | 2027-01-22 | 4 | Signed contract | Planned |
```
Fictional content.

## AI fill prompt
```
Build a mutual action plan working backwards from the target decision date. Include buyer-side steps (approvals, security, legal, procurement) from the notes, and seller-side steps. Each step: named owner, due date, dependency, completion test. Do not invent buyer steps; where unknown add "to confirm with champion". Output the markdown table and a list of open questions.
```
