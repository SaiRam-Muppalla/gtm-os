---
id: discovery-call-notes
title: Discovery call notes
kind: template
use_when: "Prepare for and record a discovery call so evidence is tagged and MEDDPICC gaps and next steps are explicit."
inputs: [account-brief, call-recording-or-human-notes, meddpicc-scorecard]
outputs: [call-prep-sheet, call-notes, follow-up-actions]
related: [meddpicc, buying-committee-mapping, sales-execution, account-plan]
notion_ids: []
---

# Discovery call notes

## Purpose
A two-part record: prep before the call (hypotheses, questions, outcome) and notes after (tagged evidence, gaps, next step). The human leads the call; the agent prepares and records.

## Fields
| Field | Type | Rule |
|---|---|---|
| meeting | text | Date, attendees (names and roles), duration |
| consent_to_record | enum | yes/no/not recorded; follow law and client policy |
| outcome_goal | text | Decision plus dated next step |
| hypotheses | list | Pain, impact, urgency; each with confirm or refute test |
| priority_questions | list | 5 to 8, mapped to MEDDPICC elements |
| tagged_notes | list | Each line tagged Quoted, Stated, Inferred, Unknown |
| numbers | table | Metric, baseline, target, unit, source tag |
| meddpicc_update | table | Element, score, evidence ref |
| objections | list | Phrase, type, response, status |
| commitments | table | Who, what, by when |
| next_step | text | Dated, owner; agreed by the prospect |
| risks | list | Ranked |

## Completion rules
- Quoted lines are verbatim and in quotation marks.
- Numbers keep units and the tag of origin.
- Inferred items are never copied into proposals as facts.
- Next step has a date and an owner on both sides.
- No sensitive personal data beyond need.

## Blank
```markdown
# Discovery: <account> | <date> | Attendees: <names, roles>
Recording consent: <yes|no|n/a>
## Prep
Outcome goal:
Hypotheses (confirm/refute test):
Priority questions (MEDDPICC element):
Do not discuss without approval: price, terms, roadmap promises
## Notes
- [Quoted] "..."
- [Stated] ...
- [Inferred] ...
- [Unknown] ...
## Numbers
| Metric | Baseline | Target | Unit | Tag |
## MEDDPICC update
| Element | Score | Evidence ref | Gap action |
## Objections
## Commitments
| Who | What | By |
## Next step (agreed): <what, who, date>
## Risks
```

## Worked example
Illustrative (fictional "Harborline Foods"):
```markdown
# Discovery: Harborline Foods | 2026-12-05 | Attendees: A. Rao (Head of Operations), closer
## Notes
- [Quoted] "New supervisors take about a quarter before they run a line alone."
- [Stated] Second plant opened in October.
- [Inferred] Ramp time may link to early attrition.
- [Unknown] Who approves training spend.
## Numbers
| Supervisor ramp | about 13 weeks | target unknown | weeks | Stated |
## Next step: working session with plant managers, 2026-12-12, owner: closer
```
Fictional content.

## AI fill prompt
```
From the transcript or notes provided, fill the discovery notes template. Tag each line Quoted, Stated, Inferred or Unknown; keep Quoted verbatim. Extract numbers with units. Update MEDDPICC scores only from tagged evidence (Inferred caps at 1). List the top three gaps with actions. Do not invent anything that is not in the transcript.
```
