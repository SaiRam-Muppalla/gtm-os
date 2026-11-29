---
id: meddpicc
title: MEDDPICC qualification
kind: framework
use_when: "Qualify a B2B opportunity with evidence, expose gaps, and decide stage progression and forecast category."
inputs: [discovery-notes, buying-committee-map, opportunity-record, proposal-status]
outputs: [meddpicc-scorecard, gap-list-with-actions, stage-recommendation]
related: [buying-committee-mapping, value-based-pricing, sales-execution, discovery-call-notes, mutual-action-plan]
notion_ids: []
---

# MEDDPICC

## Purpose
Qualify opportunities on eight elements with sourced evidence, so stage and forecast reflect buyer reality. Elements: Metrics, Economic buyer, Decision criteria, Decision process, Paper process, Identify pain, Champion, Competition.

## When not to use
- Very small transactional sales with no committee (use a light check: need, authority, timing).
- Pre-engagement accounts with no conversation yet (use fit and intent scoring).
- As a script read aloud to the buyer; it is an internal discipline.

## Inputs
Notes tagged Quoted, Stated, Inferred, Unknown; the committee map; the MAP; the proposal; email threads.

## Procedure
1. For each element, extract evidence from the notes; reject Inferred evidence for scores above 1.
2. Score 0 to 3 with these anchors:
   | Element | 0 Unknown | 1 Hypothesis | 2 Partial | 3 Confirmed |
   |---|---|---|---|---|
   | Metrics | None | We think X matters | Buyer named a measure, no baseline or target | Buyer stated baseline, target, value, and agreed how it is measured |
   | Economic buyer | None | Role suspected | Named; no direct access | Named, met, confirmed budget authority and support |
   | Decision criteria | None | Assumed | Some criteria stated | Written or confirmed criteria, ranked, and we map to them |
   | Decision process | None | Assumed | Steps known, dates unclear | Steps, owners and dates confirmed, in the MAP |
   | Paper process | None | Assumed | Known legal or procurement owner | Steps, durations and signatories confirmed; started |
   | Identify pain | None | Industry pain assumed | Pain stated, impact unclear | Pain in their words, quantified or costed, with urgency driver |
   | Champion | None | Friendly contact | Helpful contact, access limited | Passed the champion test (`sales-execution/references/qualification.md`) |
   | Competition | None | Assumed | Alternatives named | Alternatives, incumbent and do-nothing analysed; our edge validated by buyer |
3. Weights (defaults, sum 100): Metrics 15, Economic buyer 15, Decision criteria 10, Decision process 15, Paper process 10, Identify pain 15, Champion 15, Competition 5. Score = sum(weight x score / 3).
4. List the three lowest weighted elements as gaps; write one concrete action, owner and date per gap.
5. Recommend stage using `sales-execution/references/qualification.md` gates; compare with the recorded stage.
6. Set forecast category per `sales-execution/references/forecast-hygiene.md`.
7. Re-score after each significant interaction; append, never overwrite.

## Output schema
```json
{"opp_id":"","scored_at":"","elements":{"metrics":{"score":0,"evidence":[{"tag":"Quoted|Stated|Inferred","ref":"note#anchor","text":""}],"gap_action":""}, "economic_buyer":{}, "decision_criteria":{}, "decision_process":{}, "paper_process":{}, "identify_pain":{}, "champion":{}, "competition":{}},"total":0,"gaps":[{"element":"","action":"","owner":"","due":""}],"stage_recommendation":"","forecast_category":"commit|best_case|pipeline|omit"}
```

## Interpretation rules
- Total below 40: not qualified; nurture or disqualify unless a dated action can change it.
- 40 to 64: developing; stage 2 or 3 depending on gates.
- 65 and above: a candidate for proposal stage only if gates pass.
- Any element at 0 for Economic buyer or Decision process blocks forecast commit regardless of total.
- A single champion without access to the economic buyer is a risk, not a strength.
- The score is a coaching tool; the human owner decides.

## Failure modes
| Failure | Cause | Fix |
|---|---|---|
| Elements scored from optimism | Inference counted as fact | Require tags; Inferred caps at 1 |
| Friendly contact treated as champion | No test | Apply the champion test |
| Metrics left vague | "Save time" with no number | Ask for baseline and target; use ranges |
| Competition ignored | Assume no competitor | Include do-nothing and in-house |
| Paper process discovered late | Not asked | Ask at stage 2; add to the MAP |

## AI execution prompt
```
You are the qualification analyst. Input: the opportunity record and tagged discovery notes. Score the eight MEDDPICC elements 0-3 using the anchors, citing note references for every score above 0. Treat Inferred evidence as capping the score at 1. Compute the weighted total with code. List the three largest gaps with action, owner and date. Recommend a stage and forecast category per the gates. Output JSON per schema and a one-paragraph plain summary of the risks. Do not invent evidence.
```
