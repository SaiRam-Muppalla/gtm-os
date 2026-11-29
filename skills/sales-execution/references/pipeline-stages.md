# Pipeline stages

Load in P1 and P9. A stage is a claim about the buyer's progress, proven by evidence, not by the seller's hope. Probabilities below are `(default)` assumptions; replace them with the client's own win rates once at least 30 closed deals per stage exist.

## Stage model
| # | Stage | Entry criteria (all) | Exit criteria (all, with evidence) | Default probability | Owner |
|---|---|---|---|---|---|
| 0 | Identified | Account passes ICP fit and has a dated signal | Contact made and a response received | n/a (not forecast) | Prospecting |
| 1 | Engaged | A named person at a fitting account replied positively or accepted a first conversation | Discovery call held with the person who has the problem; pain stated in their words | 10 | Agent plus closer |
| 2 | Qualified | Discovery completed; at least Metrics, Identify pain and Champion hypothesis scored above Unknown in MEDDPICC; need and fit confirmed | A named economic buyer identified; decision process and timeline known; agreed next step on calendar; MEDDPICC gaps have owners | 25 | Closer |
| 3 | Solution validated | Success criteria agreed; demo or working session held with a committee member beyond the champion | Technical and user acceptance recorded; value case reviewed with the prospect; proposal requested or invited | 40 | Closer |
| 4 | Proposal | Approved proposal delivered; economic buyer engaged | Proposal reviewed in a meeting with the economic buyer; objections logged; mutual action plan agreed with dates | 60 | Closer |
| 5 | Negotiation and approval | Commercial and legal discussions underway | Verbal selection; approval path and signatories confirmed; paper process started | 80 | Closer |
| 6 | Closed won | Signed contract or order received | Handoff to onboarding completed | 100 | Closer |
| X | Closed lost or disqualified | Any stage | Reason code recorded, learning logged, nurture or suppression set | 0 | Closer |
Schema `stage` values: 0 `identified`, 1 `engaged`, 2 `qualified`, 3 `solution_validated`, 4 `proposal`, 5 `negotiation`, 6 `closed_won`, X `closed_lost` (a disqualified deal is `closed_lost` plus `exception: disqualified`). The opportunity `status` field stays on the status vocabulary and does not repeat the stage.
Stage 0 is not forecast. Probabilities for stages 1 to 5 are heuristics; mark the forecast `assumption` until calibrated.

## Rules
1. A deal moves forward only when every exit criterion for its current stage is evidenced in the record (note, email, meeting, document). Log the evidence reference with the stage change.
2. A deal moves backward when the evidence is invalidated (champion leaves, budget lost, timeline reset).
3. Every open deal has one next step with a date and an owner. No date means stale.
4. Skipping stages is allowed only when all exit criteria of the skipped stages are met and evidenced.
5. Close date is the buyer's decision date, not the seller's wish; it needs a source (the buyer said so, or the MAP shows it).
6. Amount is set from the proposal or the value-case range; mark `estimated` until a proposal is approved.
7. Stage age limits (default): stage 1 up to 14 days, stage 2 up to 21 days, stage 3 up to 30, stage 4 up to 30, stage 5 up to 30. Over limit triggers the stale-deal action in `references/forecast-hygiene.md`.

## Reason codes for closed lost or disqualified
No budget · No need or priority · Chose competitor (name) · Chose to build or do nothing · Timing · Champion left · Bad fit (ICP) · Trust or risk · Price (with the value gap) · Compliance or security · Lost contact · Procurement process · Other (describe). Require one primary and one optional secondary code and a one-line evidence note. Review monthly for patterns; feed `account-research-prospecting` and `positioning-messaging`.

## Required fields per opportunity
Opportunity id, account id, `primary_contact_id`, owner (human), stage, stage entered date, next step and date, amount and type (estimated or proposed), close date and source, source and signal, MEDDPICC scores with evidence, committee map link, risks, competitor, last activity date. Conform to `gtm-os/references/schemas/opportunity.schema.json`.

## Stage-change log line
```json
{"at":"ISO-8601","opp_id":"","from":"engaged","to":"qualified","evidence":["note:path#anchor"],"by":"agent|human","approved_by":""}
```

## Segment variants
Short-cycle (small ticket) deals may merge stages 3 and 4; keep criteria. Tender-led deals follow the buyer's procurement timeline: model stage 3 as "pre-qualification submitted", stage 4 as "bid submitted", stage 5 as "evaluation and negotiation". Partner-sourced deals add a partner step in stage 1 (`partner-channel-gtm/references/co-sell.md`).

## Pipeline coverage (planning aid)
Required pipeline value is approximately target bookings divided by the observed win rate from stage 2; with no history, state the assumption and the range; do not present coverage ratios as industry fact.
