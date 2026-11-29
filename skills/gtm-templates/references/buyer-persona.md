---
id: buyer-persona
title: Buyer persona card (committee role)
kind: template
use_when: Document one buying-committee role so copy, outbound and sales know their decision rights, metrics, objections and language.
inputs: [icp, committee roles, voc synthesis, interview findings, jtbd]
outputs: [persona card, one-sentence message brief, validation plan]
related: [customer-research, buying-committee-mapping, icp, messaging-architecture, jobs-to-be-done]
notion_ids: [MCK-AG-008]
---

# Buyer persona card

## Purpose
A decision-relevant description of one role in a purchase: what they can approve or veto, what they are measured on, what the purchase does for them, what they fear, the words they use and where they can be reached. Not a biography. One card per role per ICP. Produced by `customer-research` P7; consumed by `positioning-messaging` P7, `outbound-sequences` and `linkedin-content-engine`.

## Fields
| Field | Type | Rule |
|---|---|---|
| role, typical titles | text | Titles vary; list 3 to 6 |
| committee_position | enum | economic buyer, champion, technical evaluator, end user, procurement or finance gate, security or legal gate, blocker |
| decision_right | enum + text | approve / veto / influence; condition |
| measured_on | list | Metrics or outcomes they answer for |
| job_for_them | text | What this purchase does for this person; link to the JTBD |
| old_way | text | Current workaround |
| trigger_events | list | What makes this role start caring |
| objections | table | Objection, verbatim quote if any with source ID, severity 1-3, response, proof ID |
| fears_and_risks | list | Career, cost, implementation, switching risks |
| language_that_lands | list | Phrases from the language bank, with item IDs |
| language_that_fails | list | Jargon and claims they distrust |
| channels | list | Where to reach them, with source for the claim |
| trusted_content | list | Formats and sources they trust |
| needs_to_see | list | Proof they require before saying yes |
| one_thing_to_say | text | One sentence, max 25 words |
| evidence_tags | per section | evidenced (n sources) / inferred / provisional |
| validation_plan | text | How to validate provisional sections |

## Completion rules
1. No age, gender, hobbies or stock-photo detail unless it changes the buying decision.
2. Objections come from evidence; mark guesses as inferred.
3. Tag every section; a card with no evidenced sections is labelled provisional at the top.
4. Include a one-sentence message brief; it is the field copy owners read first.
5. Add a committee view across cards: who says yes, who can say no, order of engagement.
6. Use no invented names or quotes. Use role names, not people.

## Blank
```markdown
# Persona: <role> | committee position | decision right | evidence: <summary>
Measured on:
Job this purchase does for them:
Old way:
Triggers:
| objection | quote (source ID) | severity | response | proof ID |
Fears and risks:
Language that lands (IDs):
Language that fails:
Channels / trusted content:
Needs to see before yes:
One thing to say (max 25 words):
Evidence tags by section:
Validation plan:
```

## Worked example
Illustrative. Fictional company "Brightmoor Ledger" (small freight firms). Not real data.
```markdown
# Persona: Operations Manager | champion | influence, can block rollout | evidence: 3 sources
Measured on: invoices out on time; days to month-end close; driver payment errors.
Job: "When the month-end close eats two days, I want invoices and driver pay to reconcile without re-keying, so I stop being the person who chases the owner for numbers."
Old way: shared spreadsheet plus manual re-keying from dispatch exports.
Triggers: new contract adds vehicles; audit request; a payment error reaches a driver.
| objection | quote | severity | response | proof |
| Another tool to learn | "we just got used to the sheet" (V-0412) | 2 | Import from the existing sheet during onboarding | L-07 (pending) |
Language that lands: "re-keying", "close". Fails: "digital transformation".
One thing to say: "Close month-end without re-keying dispatch data."
Validation plan: interview two recent buyers about rollout objections.
```

## AI fill prompt
```
Build persona cards for each committee role listed in <icp file>, using only the supplied VOC, interviews and JTBD. For each role fill the fields in order: decision right first, then metrics, job, old way, triggers, objections (exact quotes with source IDs, else mark inferred), fears, language that lands and fails (with item IDs), channels, needs to see, one thing to say (max 25 words). Tag each section evidenced (n sources), inferred or provisional. Do not add demographics, hobbies, names or invented quotes. After the cards, write the committee view and a validation plan for provisional sections.
```
