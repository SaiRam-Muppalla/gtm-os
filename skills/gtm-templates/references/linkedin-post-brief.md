---
id: linkedin-post-brief
title: LinkedIn post brief
kind: template
use_when: Brief one LinkedIn post (text, image or carousel) so two independent writers and a judge can draft it from the same facts and the approver can check it.
inputs: [objective, audience, topic, format, hook idea, facts and true stories, proof sources, reason to forward, CTA, link, slot]
outputs: [post brief, claims list, approval record row]
related: [linkedin-content-engine, linkedin-presence, content-calendar, experiment-brief, content-thought-leadership]
notion_ids: []
---

# LinkedIn post brief

## Purpose
One brief per post. It fixes the objective, the facts the writers may use, and the checks the post must pass, so drafts are independent but comparable and nothing is invented. Saved as one entry in `50_assets/linkedin-content-engine__briefs.json` (status `identified` in the `content-item` schema; `drafted` once written) and rendered here for the writers.

## Fields
| Field | Type | Rule |
|---|---|---|
| post_id | slug | `<sprint>-<nn>`; used in logs and hashes. |
| slot | datetime + zone | Date and time in the client's zone, for example `Wed 2026-12-02 15:30 IST`. |
| objective | one sentence | One verb, one outcome (teach / build trust / recruit / invite a reply / announce). |
| kpi | metric | The one metric this post is judged on, with the account's baseline median from the diagnosis. |
| audience | segment | Who this is for; state whether it is broad or narrow and who can act on it. |
| topic | label | One of the 3-4 profile topics. |
| format | enum | text / image / document / poll / link. Differs from the previous slot's format. |
| finding_link | text | The diagnosis finding this tests, or "experiment: <hypothesis>". |
| hook_idea | text | The angle and the pattern (number, contrast, story open, question, open loop). Not the final line. |
| obvious_questions | list | Questions a reader will have (cost, place, eligibility, timing, how to apply) and where the post answers each. |
| reason_to_forward | text | Who would forward it and why; true and specific. |
| facts | list | Every fact the writers may use, each with source: `client-supplied`, `analytics`, or `public-link:<url>`. |
| true_story | text or placeholder | The client's real story, or `[TRUE STORY NEEDED: <moment, detail>]`. Never invented. |
| cta | text | A forward, a reply to a real question, or the link action. Never "like" or "comment YES". |
| link | url or none | `https://` form; the preview card is dismissed. |
| hashtags | list | At most 3. |
| voice_notes | text | Pointer to the voice kit and any post-specific tone. |
| compliance | checklist | No bait, no Premium, no fake claim, no copied text, no unapproved names or logos. |
| measurement | text | Checkpoints at 24h, 72h, 7d and the keep/change/kill rule. |
| status | enum | identified / drafted / QA-passed / approved / attempted / sent (scheduled or published) / verified / replied / completed. Measurement results go in `performance`, not status. |

## Completion rules
- Fill in order: objective, audience, topic, format, facts, true story, hook idea, the rest.
- No blank fields; unknown facts become a placeholder and a question to the client.
- `facts` is the only source for factual claims in the draft; anything else is a claim to be removed or sourced.
- Writers do not see each other's drafts. The brief is the only shared input.
- Approval records the exact final text, not the brief.

## Blank
```markdown
# Post brief: <post_id>
Slot: | Format: | Topic: | Status: identified
Objective: | KPI (baseline median): 
Audience (broad/narrow, who can act): 
Tests finding / experiment: 
Hook idea (pattern): 
Obvious questions the post must answer: 
Reason to forward: 
Facts (with source): 
True story: [TRUE STORY NEEDED: ...]
CTA: | Link: | Hashtags (max 3): 
Voice notes: 
Compliance: [ ] no bait [ ] no Premium [ ] no fake claim [ ] no copying [ ] names/logos permitted
Measurement: 24h / 72h / 7d; keep-change-kill rule: 
```

## Worked example
Illustrative (fictional company and facts; not to be reused).
```markdown
# Post brief: s1-03
Slot: Wed 2026-12-02 15:30 IST | Format: document | Topic: campus skilling | Status: identified
Objective: Teach a checklist worth saving. | KPI: saves and sends; baseline median impressions 600 (illustrative)
Audience: broad; any college training head can use it.
Tests finding: narrow posts underperformed; this one is broad (diagnosis finding 2, n=6).
Hook idea (contrast): "Most workshop plans list topics. The ones that work list what students will build."
Obvious questions: duration (slide 6), equipment (slide 5), cost (not stated: we do not publish prices) 
Reason to forward: send to the placement officer planning next semester.
Facts: seven-step lab checklist (client-supplied); no student counts used.
True story: [TRUE STORY NEEDED: one lab session that changed the plan, with the real detail]
CTA: "Forward this to whoever plans your next workshop." | Link: none | Hashtags: #campustraining
Voice notes: plain, first person, short sentences.
Compliance: all ticked after QA.
Measurement: 24h/72h/7d; keep if above baseline median with n of at least 3 documents.
```

## AI fill prompt
```
You fill a LinkedIn post brief from the sprint plan and the performance diagnosis.
Inputs: sprint plan (path), diagnosis (path), client profile (path), supplied facts and stories (path).
Rules: use only supplied facts; unknown stories become [TRUE STORY NEEDED: ...] plus a question to the client; no engagement bait in the CTA;
format must differ from the previous slot; at most 3 hashtags; tie each brief to a diagnosis finding or label it an experiment.
Output the Blank skeleton, one per slot, and a numbered list of questions for the client with a recommended answer each.
```
