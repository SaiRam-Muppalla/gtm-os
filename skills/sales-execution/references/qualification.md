# Qualification

Load in P3. Use `gtm-frameworks/references/meddpicc.md` for element definitions, evidence standards and scoring. This file adds application rules, stage gating and disqualification.

## Application procedure
1. Score each MEDDPICC element 0 to 3 from evidence in the notes (framework defines anchors): 0 Unknown, 1 Hypothesis, 2 Partial, 3 Confirmed.
2. Record the source per score: note anchor, email or document; no source means score 0 or 1.
3. Compute the weighted score with the framework weights; list the lowest three elements as the gap list with the action, owner and date to close each.
4. Apply stage gates:
| Target stage | Minimum requirement |
|---|---|
| Stage 2 Qualified | Identify pain at 2 or higher; Metrics at 1 or higher; Champion at 1 or higher; Decision process at 1 or higher; no hard disqualifier |
| Stage 3 Solution validated | Metrics 2 or higher; Decision criteria 2 or higher; Champion 2 or higher; Economic buyer identified (at least 1) |
| Stage 4 Proposal | Economic buyer 2 or higher (engaged or access agreed); Decision process 2 or higher; Paper process 1 or higher |
| Stage 5 Negotiation | Economic buyer 3; Decision process 3; Paper process 2; Champion 2 or higher; Competition understood (2 or higher) |
5. If a gate fails, hold the stage, state the gap, and schedule the action; never override with optimism.

## Disqualification rules
Disqualify (or move to nurture) when any is true and evidenced:
| Condition | Action |
|---|---|
| No identified pain after discovery, or pain not worth solving | Nurture; re-check in 90 days |
| No access to anyone with authority after two attempts | Nurture or close-lost; note the blocker |
| No budget and no path to budget in a reasonable period | Close-lost with reason; re-check at the next budget cycle |
| Fit failure (segment, size, geography, data, regulatory) | Close-lost; update ICP rules |
| Competitor is a locked-in incumbent and no trigger exists | Nurture |
| The buyer is a competitor or a researcher | Close-lost; suppress |
| Legal or compliance blocker on either side | Escalate to human; hold |
| Prospect asks for something the client cannot deliver | Say so; close-lost or redirect (no stretching claims) |

## Qualification questions mapped to elements (quick reference)
Metrics: what number moves and how much? Economic buyer: who signs and controls budget? Decision criteria: what must be true? Decision process: steps and dates? Paper process: legal, security, procurement steps? Identify pain: what hurts and why now? Champion: who sells internally and what do they gain? Competition: what else, including nothing?

## Champion test (all must be true to score 3)
Has power or influence in the organization; has a personal win; has access to the economic buyer; has given us information that was not public; has done a task for us (for example arranged a meeting); is willing to disagree with colleagues in our favour.

## Fit and need check (stage 1)
Reuse `gtm-frameworks/references/icp-fit-scoring.md`; require need evidence in their words. Reject "interest" without a problem.

## Evidence ledger
Maintain `30_analysis/sales-execution__qualification__<slug>.md` with a table: element, score, evidence quote or reference, date, confidence, gap action. Do not delete old scores; append with dates so score changes are auditable.

## Red flags
Single-threaded contact; champion with no access; budget "will be found"; no date; the prospect cannot describe the problem without our help; procurement not mentioned in a regulated buyer; legal surprises at stage 5; the economic buyer unavailable for 3 weeks.
