---
id: account-plan
title: Account plan
kind: template
use_when: "Plan the pursuit of one Tier 1 account or a strategic customer: situation, committee, hypotheses, actions and risks."
inputs: [account-brief, buying-committee-map, opportunity-record, offer]
outputs: [account-plan-document]
related: [buying-committee-mapping, meddpicc, account-research-prospecting, sales-execution, mutual-action-plan]
notion_ids: []
---

# Account plan

## Purpose
One document per priority account that aligns research, committee, value hypothesis, actions and risks, and that a human owner can review in 10 minutes.

## Fields
| Field | Type | Rule |
|---|---|---|
| account | text | Legal name and trading name; domain |
| owner | text | Named human owner |
| tier | enum 1/2/3 | From scoring |
| objective | text | Revenue or relationship objective with date; no invented figures |
| why_now | text | Dated signals with source URLs |
| situation | text | 5 lines max; each fact sourced and tagged Proven/Inferred/Unknown |
| priorities_and_pains | list | Their words where available; source each |
| committee | table | person, role in deal, stance, evidence, next action |
| value_hypothesis | text | Outcome, metric, mechanism; mark as hypothesis |
| competition_alternatives | list | Incumbent, in-house, do-nothing |
| plays | table | action, channel, owner, date, success test |
| risks | table | risk, likelihood, impact, mitigation |
| unknowns_to_discover | list | Become discovery questions |
| meddpicc_summary | table | Element, score, gap action |
| commercial_notes | text | Pricing and terms marked PENDING HUMAN APPROVAL |
| review_date | date | Default every 14 days |

## Completion rules
- Every fact has a source or is labelled Unknown or Inferred.
- No price or commitment stated; commercial section carries the approval marker.
- At least four committee roles for Tier 1; gaps listed.
- Each play has an owner, a date and a test of success.
- Personal data limited to business roles.

## Blank
```markdown
# Account plan: <account>
Owner: <human> | Tier: <1|2|3> | Updated: <date> | Review: <date>
## Objective
## Why now (signals)
| Signal | Date | Source |
## Situation (Proven / Inferred / Unknown)
## Priorities and pains
## Buying committee
| Person | Title | Deal role | Stance | Evidence | Next action |
## Value hypothesis
## Competition and alternatives
## Plays
| Action | Channel | Owner | Date | Success test |
## MEDDPICC summary
| Element | Score 0-3 | Evidence | Gap action |
## Risks
| Risk | Likelihood | Impact | Mitigation |
## Unknowns to discover
## Commercial notes (PENDING HUMAN APPROVAL)
```

## Worked example
Illustrative (fictional company "Harborline Foods"):
```markdown
# Account plan: Harborline Foods
Owner: <closer> | Tier: 1 | Updated: 2026-11-29 | Review: 2026-12-13
## Objective
Qualified opportunity at stage 2 by 2026-12-31 (target value TBD from discovery).
## Why now
| New head of operations named | 2026-10-20 | company newsroom (Illustrative URL) |
## Situation
- Opened a second plant this quarter (Proven: newsroom). Hiring shift supervisors in three locations (Proven: careers page). Training approach unknown (Unknown).
## Buying committee
| A. Rao | Head of Operations | Economic buyer (hypothesis) | Unknown | newsroom | Intro via partner |
## Value hypothesis
Faster supervisor ramp reduces first-90-day attrition (hypothesis; baseline unknown).
## Plays
| Email with plant-ramp observation | Email | Agent draft, human approve | 2026-12-02 | Reply |
```
All names and facts above are fictional.

## AI fill prompt
```
Fill the account plan template for <account> using only the brief and committee map provided. Tag every statement Proven, Inferred or Unknown and cite source URLs. Do not state prices. For missing items write Unknown and add a discovery question. Propose at most 6 plays with owner role, date and success test. Output the markdown.
```
