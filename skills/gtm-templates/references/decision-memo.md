---
id: decision-memo
title: Decision memo (options, scored trade-offs, recommendation)
kind: template
use_when: Whenever the client must choose between strategic options, approve a change of direction, or decide scale versus kill; mandatory in Phase 2 of an engagement.
inputs: [key question, diagnosis memo, options, scoring criteria and weights, business case, risks]
outputs: [recommendation with so-what, scored option table, sensitivity result, decision record]
related: [engagement-lifecycle, pyramid-principle, prioritization-matrices, scenario-planning, value-driver-tree, steerco-update]
notion_ids: []
---

## Purpose
Put one decision in front of one decision-maker with the recommendation first, the real alternatives beside it, the trade-offs scored in the open, and the consequence of waiting. After the decision, the same file becomes the record of what was decided and why.

## Fields

| Field | Type | Rule |
|---|---|---|
| Title | sentence | An action title stating the recommendation. |
| Decision owner and deadline | role, date | One role; a real deadline tied to a consequence. |
| Recommendation | sentence | At most 25 words, with the so-what for the objective. |
| SCQA | text | At most 4 sentences (`pyramid-principle`). |
| Options | list (2–4) + status quo | Distinct strategic choices: differ in who is targeted, what is offered or how the market is reached. Status quo is the reference case. |
| Option description | object | What we do; what we stop; target; channels; investment; time to first signal; key risks; what must be true. |
| Criteria and weights | table | Defaults: impact 30, confidence 20, time to first signal 15, cost 15, capability fit 10, risk and reversibility 10. Changes logged. |
| Score table | table | 1–5 per cell with a one-line reason; weighted totals computed in code. |
| Sensitivity | text | Result of shifting each weight by ±10 points: does the winner change, and on which criterion? |
| What must be true | list | For the recommended option; the hardest condition and the cheapest test for it. |
| Business case summary | table | Low, base, high outputs and the break-even condition, labeled "model, not a forecast". |
| Risks and mitigations | table | Risk, impact, likelihood, mitigation, early warning signal. |
| Reversibility | enum | One-way door or two-way door, with what reversal would cost. |
| Consequence of delay | text | What is lost per week of waiting, from evidence or labeled assumption. |
| Decision requested | list | Numbered, each answerable yes/no or by choosing an option. |
| Decision record | object | Filled after: chosen option, by whom, date, delegated or not, conditions, review trigger. |

## Completion rules
1. Recommendation first; never hide it at the end.
2. At least 2 real options plus the status quo. A "straw man" option nobody would choose does not count.
3. Every score cell has a reason; every input to the business case is client data, sourced (with year and `(re-verify before use)`) or a labeled assumption.
4. Run and report the sensitivity test. If the winner changes under a plausible weight shift, say so plainly and ask the decision-maker to weigh that criterion.
5. State reversibility. One-way doors get a smaller first step where one exists.
6. At most 2 pages for the main body.
7. After the decision, fill the decision record and log it as `D-<nnn>` in `00_engagement/decisions.md`.

## Blank
```markdown
# <Recommendation as an action title>
Decision owner: <role> · Decide by: <YYYY-MM-DD> · Reversibility: one-way | two-way

**Recommendation:** <≤ 25 words with the so-what>

<Situation.> <Complication.> <Question.> <Answer.>

## Options
| Option | What we do | What we stop | Target | Investment | First signal by | Key risks | What must be true |
| 0 Status quo | | | | | | | |
| A | | | | | | | |
| B | | | | | | | |
| C | | | | | | | |

## Scoring
| Criterion (weight) | A | B | C | Reason notes |
| Impact (30) | | | | |
| Confidence (20) | | | | |
| Time to first signal (15) | | | | |
| Cost (15) | | | | |
| Capability fit (10) | | | | |
| Risk and reversibility (10) | | | | |
| **Weighted total** | | | | |
Sensitivity: <result>

## What must be true for <recommended option>
- <condition> — hardest? <yes/no> — cheapest test: <test, cost, days>

## Business case (model, not a forecast)
| Scenario | Key inputs | Output | Payback / break-even |
Break-even condition: <driver> reaches <value> by <date>.

## Risks
| Risk | Impact | Likelihood | Mitigation | Early warning |

## If we wait
<consequence per week of delay>

## Decision requested
1. Approve option <X>? (yes / choose another)

## Decision record
Chosen: <option> · By: <role> · Date: <date> · Delegated: yes | no · Conditions: <...> · Review when: <trigger>
```

## Worked example
Illustrative. "Quenby Analytics" is fictional; all numbers are invented.

```markdown
# Focus outbound on two segments that already convert, and pause the broad newsletter push
Decision owner: VP Revenue · Decide by: 2026-12-05 · Reversibility: two-way

**Recommendation:** Concentrate outbound on mid-size logistics and food distributors, where 7 of the last 10 won deals came from, to reach 5 qualified opportunities a week by January.

## Scoring (excerpt)
| Criterion (weight) | A Two-segment outbound | B Broad newsletter | C Partner referrals |
| Impact (30) | 4: both segments have open stage-2 demand | 2: reach without fit | 3: two partners interested, unproven |
| Confidence (20) | 4: CRM win history | 2: no past data | 2: verbal interest only |
| **Weighted total** | 3.9 | 2.4 | 3.0 |
Sensitivity: A wins under every ±10-point shift; C overtakes only if time to first signal weight drops below 5.
```

## AI fill prompt
```text
Write a decision memo for {decision_owner_role} on the question "{key_question}".
Inputs: diagnosis memo {diagnosis_path}; candidate options {options}; business case {business_case_path}; charter {charter_path}.
Rules:
- Recommendation first, at most 25 words, with its so-what for the charter objective. Then a SCQA of at most 4 sentences.
- Present 2-4 genuinely distinct options plus the status quo; each with what we do, what we stop, target, investment, first-signal date, risks and what must be true.
- Score with the default criteria and weights unless the charter overrides them; give a one-line reason per cell; compute totals with code and report a ±10-point weight sensitivity test.
- Use only facts and numbers from the inputs. Label every business-case figure as client data, sourced (source, year, "re-verify before use") or assumption. Title the case "model, not a forecast".
- State reversibility and the consequence of delay. End with numbered decisions requested.
- At most 2 pages; US spelling; no hype.
```
