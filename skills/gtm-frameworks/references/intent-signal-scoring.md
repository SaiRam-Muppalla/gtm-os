---
id: intent-signal-scoring
title: Intent signal scoring
kind: framework
use_when: "Decide how strongly and how recently an account shows buying intent and combine it with ICP fit to prioritise who to contact now."
inputs: [signal-records, signal-library, icp-fit-scores, decay-windows]
outputs: [intent-score-with-components, priority-matrix-placement, tier]
related: [icp-fit-scoring, account-research-prospecting, outbound-sequences, funnel-analysis]
notion_ids: []
---

# Intent signal scoring

## Purpose
Turn dated, sourced signals into a 0 to 100 intent score that reflects need and timing, and place each account in a fit-by-intent priority matrix. Intent decides when and how to engage, not whether the account is the right type.

## When not to use
- No signals have been collected (collect first via `account-research-prospecting` P2 and P3).
- To justify contacting someone without a lawful basis; intent never overrides compliance (`outbound-sequences/references/compliance.md`).
- To predict revenue; intent scores rank, they do not forecast.

## Inputs
Signal records (type, event date, observed date, source URL, evidence, confidence); the signal catalog with strengths and windows (`account-research-prospecting/references/signal-library.md`); fit scores.

## Procedure
1. **Validate each signal:** source URL fetched, event date present, event relates to the offer, not a duplicate of another signal for the same event.
2. **Base strength** from the catalog (1 to 5). Adjust: plus 1 if the signal names a specific need the offer meets; minus 1 if ambiguous; minus 1 if confidence is Likely or Unverified (floor 1).
3. **Apply decay:** multiplier 1.0 within the window, 0.5 within twice the window, 0 beyond.
4. **Per signal points** = `strength x decay x 4` (so strength 5 inside the window gives 20 points).
5. **Combine signals:** sum the top 3 independent signals; add a corroboration bonus of 10 if two or more independent signal types fall within 90 days (default); cap at 100.
6. **Add first-party intent** (reply, pricing page visit, event registration with consent) as an override: any verified first-party intent within 14 days sets intent to at least 80 and routes to a human.
7. **Subtract negative signals:** layoffs in the buyer function, budget freeze statements, a recent competitor contract (minus 10 to 30 with evidence), a hiring freeze.
8. **Place in the matrix** with the fit band:
   | | Intent 70 or above | Intent 40 to 69 | Intent below 40 |
   |---|---|---|---|
   | Fit A | Tier 1 now | Tier 2 | Nurture; watch signals |
   | Fit B | Tier 2 | Tier 2 or 3 | Hold |
   | Fit C | Tier 3 only if first-party intent | Hold | Drop |
9. **Recalibrate** after 50 outreach outcomes: compute reply and meeting rates by signal type and by intent band; adjust base strengths where the ranking is not monotonic; log the sample.
10. **Refresh weekly:** recompute decay; demote expired.

## Output schema
```json
{"account_id":"","intent":{"score":0,"components":[{"signal_type":"","event_date":"","source_url":"","strength":0,"decay":1.0,"points":0}],"corroboration_bonus":0,"negatives":[{"type":"","points":-10,"source_url":""}],"first_party_override":false,"scored_at":"YYYY-MM-DD"},"matrix_cell":"A-high","tier":"1|2|3|hold"}
```

## Interpretation rules
- Report components; never a bare number.
- Third-party intent vendor scores are one input with confidence Likely; require an observable corroborating signal before Tier 1.
- Intent without fit is noise: do not contact Fit C accounts on intent alone.
- A signal about a person (role change) is valid only in role context; do not use private life events.
- Timing: a high-intent account contacted late is wasted; Tier 1 accounts with intent 70 or above are contacted within 5 working days of the signal (default).

## Failure modes
| Failure | Cause | Fix |
|---|---|---|
| Stale signals inflate scores | No decay | Enforce windows |
| Double counting | Several articles about one event | One event equals one signal |
| Vendor intent trusted blindly | No corroboration | Require independent signal |
| Over-weighting content engagement | Easy to measure | Keep strength 3 maximum; require another signal |
| Negative signals ignored | Positive-only bias | Always search for negatives (layoffs, freezes) |

## AI execution prompt
```
You are the qualification analyst. Input: signal records and fit scores (JSON). For each account: drop signals lacking source URL or event date; collapse duplicates by event; compute strength adjustments, decay and points exactly per the procedure using code; add corroboration and first-party override; subtract evidenced negatives; produce the intent score with components; place the account in the matrix; output JSON per schema and a ranked table with the single strongest signal and its source for each account. Never invent signals or dates.
```
