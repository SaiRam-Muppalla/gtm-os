---
id: battlecard
title: Battlecard
kind: template
use_when: "Prepare the human closer and agent drafts to compete against a named alternative with accurate, sourced comparisons."
inputs: [competitor-research, win-loss-notes, product-facts, buyer-criteria]
outputs: [battlecard-document]
related: [competitive-analysis, competitive-benchmarking, objection-handling, sales-execution]
notion_ids: []
---

# Battlecard

## Purpose
One page per alternative (competitor, in-house, do-nothing) with honest positioning, landmines, discovery questions and responses. Accuracy beats attack; every claim cites a public source and date.

## Fields
| Field | Type | Rule |
|---|---|---|
| alternative | text | Name or "in-house" or "do nothing" |
| overview | text | What they offer and to whom; source and date |
| when_we_win | list | Conditions and buyer criteria |
| when_we_lose | list | Honest conditions |
| strengths_of_alternative | list | Real strengths acknowledged |
| gaps_to_probe | list | Questions, not accusations |
| discovery_questions | list | Surface criteria where we are strong |
| objection_responses | table | Their claim, our response, evidence |
| landmines | list | Topics they may raise about us; prepared answers |
| proof | list | Approved proof only |
| pricing_notes | text | Public info only, with source and date; or "unknown" |
| sources | list | URL and date for each fact |
| last_verified | date | Refresh every 90 days (default) |

## Completion rules
- No unverifiable claims; no disparagement; no leaked or confidential information.
- Facts older than 90 days are re-verified or labelled stale.
- Each "we win" condition ties to buyer criteria from real discovery or labelled hypothesis.
- Legal-sensitive claims go to the human for review.

## Blank
```markdown
# Battlecard: <alternative> | verified <date>
Overview (source, date):
We win when / We lose when:
Their real strengths:
Gaps to probe (as questions):
Discovery questions that favour us:
| Their claim | Our response | Evidence |
Landmines and answers:
Pricing (public, source, date):
Sources:
```

## Worked example
Illustrative (fictional alternative "Brightpath Training Co"):
```markdown
# Battlecard: Brightpath Training Co | verified 2026-11-29
Overview: classroom programmes for manufacturers (Illustrative source: company website).
We win when: the buyer needs on-site delivery at short notice (hypothesis; validate in discovery).
We lose when: the buyer wants a single national vendor with certification (hypothesis).
Questions: "How do you handle ramp for a plant that opens at short notice?"
Pricing: not public.
```
Fictional content.

## AI fill prompt
```
Build a battlecard for <alternative> using only the sources provided or fetched in this session. Cite a URL and date for every fact. Acknowledge real strengths. Write gaps as discovery questions, not attacks. Label any hypothesis as such. Do not include rumours or confidential information. End with a list of facts to re-verify and when.
```
