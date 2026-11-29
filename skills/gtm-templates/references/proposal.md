---
id: proposal
title: Proposal
kind: template
use_when: "Draft a buyer-facing proposal after discovery and solution validation, for human approval before sending."
inputs: [discovery-notes, meddpicc-scorecard, value-case, price-book, approved-proof]
outputs: [proposal-document]
related: [value-based-pricing, meddpicc, mutual-action-plan, sales-execution]
notion_ids: []
---

# Proposal

## Purpose
A short, buyer-centred document that restates the problem and agreed success criteria, recommends a scoped solution, shows the value case and options, and defines next steps. All prices and terms stay `PENDING HUMAN APPROVAL` until the approver signs.

## Fields
| Field | Type | Rule |
|---|---|---|
| executive_summary | text | Under 200 words: problem, impact (their numbers), solution, outcome, investment range, next step |
| situation | text | Their words; Quoted lines marked |
| success_criteria | list | Agreed with the buyer; measurable |
| scope | table | In scope, out of scope, assumptions, client responsibilities |
| plan | table | Phase, activities, dates, owners |
| value_case | table | Driver, formula, inputs with source, conservative/base/optimistic |
| options | table | 2 or 3 options; scope, outcome, price (pending), term |
| terms | text | Validity, payment, change control; pending approval |
| risks | table | Risk, mitigation |
| proof | list | Approved references only; placeholder if none |
| next_steps | table | Step, owner, date (links to the mutual action plan) |
| approval | block | Approver, id, date |

## Completion rules
- Every number is sourced (buyer, price book, public with date) or labelled assumption.
- No claim without approved proof; no competitor disparagement.
- Price and terms are inside authority or escalated; approval id attached before sending.
- Version number and date; never overwrite a sent version.
- Spelling of names and organizations verified.

## Blank
```markdown
# Proposal: <buyer> | Version <n> | <date> | Valid until <date>
Prepared for: <name, role> | Prepared by: <human owner>
## Summary
## Our understanding (Quoted lines marked)
## Success criteria
## Recommended solution and scope
| In scope | Out of scope | Assumptions | Client responsibilities |
## Plan and milestones
## Value case (conservative shown; base and upside in appendix)
## Options
| Option | Scope | Outcome | Investment (PENDING HUMAN APPROVAL) | Term |
## Terms (PENDING HUMAN APPROVAL)
## Risks and mitigation
## Proof
## Next steps (see mutual action plan)
Approval: <name> | <id> | <date>
```

## Worked example
Illustrative (fictional "Harborline Foods"; the figure placeholders are intentional):
```markdown
# Proposal: Harborline Foods | v1 | 2026-12-15 | Valid until 2027-01-15
## Summary
Supervisors take about 13 weeks to run a line alone (Quoted, discovery 2026-12-05). We propose a 6-week on-site ramp programme at the new plant to shorten that. Investment range: [PENDING HUMAN APPROVAL]. Next step: review with the Head of Operations on [date].
## Options
| A: Core | one plant, cohort of [n] | ramp target [to be agreed] | [PENDING] | 6 weeks |
| B: Extended | two plants | as A plus follow-up | [PENDING] | 10 weeks |
```
Fictional content.

## AI fill prompt
```
Draft the proposal from the discovery notes, value model and price book provided. Keep the summary under 200 words. Quote buyer words only where they appear in the notes. Use conservative value numbers. Mark all prices and terms PENDING HUMAN APPROVAL and do not invent any. Use only approved proof; otherwise insert [PLACEHOLDER: proof]. List any missing inputs as questions at the end.
```
