---
id: connection-note
title: LinkedIn connection note
kind: template
use_when: Draft, QA and record one personalised LinkedIn connection note (200 characters) so it can be approved and sent by a human, one at a time.
inputs: [person, organisation, evidence, segment, offer fit, sender sign-off, character limit, variant]
outputs: [connection note, QA scores, approval record row]
related: [linkedin-prospecting, outbound-sequences, account-research-prospecting, icp, messaging-architecture]
notion_ids: []
---

# LinkedIn connection note

## Purpose
One record per note: the person, the evidence for the personal detail, the exact text, the QA scores and the approval. It is the unit the approver signs and the sender pastes. Saved as an entry in `50_assets/linkedin-prospecting__messages.json` (per `message.schema.json`).

## Fields
| Field | Type | Rule |
|---|---|---|
| slug | text | LinkedIn profile slug from `/in/<slug>`. |
| name, role, organisation | text | As shown on the profile today; spelled exactly. |
| segment, tier | text | From the scored prospect row. |
| evidence | quote + date | One verifiable detail from the person's own public profile or organisation page, with the date seen and a confidence label (Confirmed / Likely / Unverified). Notes use Confirmed only. |
| variant | Q or S | Question ask or statement ask; alternate across the approved list. |
| text | string | At most 200 characters including sign-off, spaces and line breaks (or the limit found in the G0 check). No links, emojis or hashtags. |
| char_count | int | Computed by code, not estimated. |
| structure | check | Their work → what the client does that fits → soft ask → first-name sign-off. |
| qa_scores | 7 integers | Relevance, personalisation accuracy, clarity, credibility, voice, ask, mechanics; each 1-5. |
| qa_pass | bool | True only if every score is at least 4 and there is no compliance failure. |
| compliance | checklist | No link; no Premium reference; no invented fact or connection; excluded person not targeted; correct brand. |
| status | enum | drafted / QA-passed / approved / sent / verified. Never `sent` without on-screen "Pending". |
| text_hash | SHA-256 | Of the approved text; the sent text must match. |

## Completion rules
- One note per person; one contact per organisation in wave 1.
- The personal detail must come from the evidence field; if no verifiable detail exists, hold the person.
- Do not claim mutual connections, shared events, results, clients or numbers the client has not supplied. The founder's personal record is personal.
- A fresh evaluator scores the note; the drafter never scores their own.
- Any edit after approval voids approval and changes the hash.

## Blank
```markdown
Person: <name> (<slug>) | <role>, <organisation> | segment: | tier: | variant: Q|S
Evidence: "<quote>" (seen <date>, Confirmed)
Text (<=200): 
Count: 
QA: relevance _ personalisation _ clarity _ credibility _ voice _ ask _ mechanics _  => pass: yes|no
Compliance: [ ] no link [ ] no Premium [ ] no invented fact [ ] not excluded [ ] brand correct
Status: drafted | Hash: 
```

## Worked example
Illustrative: fictional person and organisations; do not send.
```markdown
Person: Asha Verma (asha-verma-example) | Programme Manager, Northwind Foundation | segment: foundation | tier: A | variant: Q
Evidence: "Leading the Kurnool rural skilling pilot" (profile headline, seen 2026-12-01, Confirmed)
Text: Hi Asha, saw you lead Northwind's Kurnool skilling pilot. We run hands-on tech workshops in tier-2 colleges. How are you handling trainer supply there? - Ravi
Count: 158
QA: relevance 5 personalisation 5 clarity 4 credibility 5 voice 4 ask 4 mechanics 5 => pass: yes
Compliance: all ticked
Status: QA-passed
```

## AI fill prompt
```
You draft one LinkedIn connection note for a human to approve.
Inputs: the scored prospect row, the evidence quote and date, the segment message strategy, the sender's sign-off, the character limit from the G0 check.
Rules: at most the limit including sign-off; structure their work → what we do that fits → soft ask → first name; one verifiable detail from the evidence;
no links, emojis, hashtags, flattery or hype; no claim the client has not supplied; correct brand name. Write variant <Q|S>.
Output the Blank skeleton with a computed character count. Do not send or contact anyone.
```
