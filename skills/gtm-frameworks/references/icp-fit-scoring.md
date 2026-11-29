---
id: icp-fit-scoring
title: ICP fit scoring
kind: framework
use_when: "Decide how well an account or person matches the ideal customer profile and assign a fit score and tier before spending research or outreach effort."
inputs: [icp-definition, account-records, closed-won-data-if-any, negative-filters]
outputs: [fit-score-with-components, fit-tier, removal-reasons]
related: [intent-signal-scoring, buying-committee-mapping, account-research-prospecting, icp, customer-research]
notion_ids: []
---

# ICP fit scoring

## Purpose
Convert the ICP into a transparent, repeatable 0 to 100 fit score per account (and per person where roles matter), so that research, outreach and sales effort go to the best-matching accounts. Fit answers "should we sell to them"; intent answers "should we sell to them now" (`gtm-frameworks/references/intent-signal-scoring.md`). Keep them separate.

## When not to use
- The ICP is not defined (run `customer-research` and `gtm-templates/references/icp.md` first).
- Fewer than 10 candidate accounts (judge directly and document).
- The decision is about a partner (use `partner-channel-gtm/references/partner-types.md` scorecard).

## Inputs
ICP with must-haves and nice-to-haves; account facts with sources; negative filters; optional closed-won and closed-lost data for calibration.

## Procedure
1. **Extract criteria** from the ICP into testable attributes, split into:
   - Hard filters (must-have; failing removes the account).
   - Scored criteria (graded).
   - Negative modifiers (penalties).
2. **Choose weights** (defaults, total 100; adapt to the offer):
   | Dimension | Weight | Examples of attributes |
   |---|---|---|
   | Firmographic fit | 25 | Industry, size band, geography, ownership, maturity |
   | Problem fit | 25 | Presence of the pain the offer solves; process or tech indicators |
   | Buyer and authority fit | 15 | Existence of the target roles; budget-holder visible |
   | Capability and readiness | 15 | Stack compatibility, data or regulatory readiness, ability to implement |
   | Economic fit | 10 | Probable deal size versus cost to serve; budget cycle |
   | Strategic value | 10 | Reference potential, ecosystem reach, learning value |
3. **Grade each attribute 0 to 3** using written anchors in the output schema (0 absent or contradicts, 1 weak, 2 good, 3 strong with evidence). Evidence must be a source URL or a record field.
4. **Compute** `fit = sum(weight x grade / 3)` per dimension with [CODE]. Apply penalties after.
5. **Apply penalties** (defaults): weak or unclear role evidence minus 10; inactive or stale organization minus 5; poor reachability (no lawful channel) minus 10; known competitor customer lock-in minus 10.
6. **Assign fit band:** A 75 or above; B 60 to 74; C below 60 (defaults).
7. **Calibrate** when 20 or more outcomes exist: compare fit scores of won versus lost and unanswered accounts; adjust weights where a dimension fails to separate them; record the change and the sample.
8. **Quality check:** run a 20 percent sample re-score by a second agent; require agreement within one band on 85 percent of the sample (default). Otherwise revise anchors.

## Output schema
```json
{"account_id":"","fit":{"score":0,"band":"A|B|C","dimensions":{"firmographic":{"grade":0,"points":0,"evidence":"url"},"problem":{},"buyer":{},"capability":{},"economic":{},"strategic":{}},"penalties":[{"rule":"","points":-10,"evidence":""}],"hard_filter_failures":[],"confidence":"Confirmed|Likely|Unverified","scored_at":"YYYY-MM-DD"}}
```

## Interpretation rules
- Fit alone never sets the tier; combine with intent in the priority matrix: Tier 1 needs fit A and intent 70 or above; Tier 2 fit B or better with intent 40 or above; fit A with low intent goes to nurture or Tier 3 content.
- Do not score what you cannot see: unknown attributes score 0 and lower confidence; list the unknowns as research tasks.
- A single dimension at 0 on Problem fit caps the band at C regardless of the total.
- Scores are ordinal guidance, not probabilities; do not quote them as win likelihood.

## Failure modes
| Failure | Cause | Fix |
|---|---|---|
| Everything scores A | Anchors too lenient | Tighten anchors; require evidence per grade of 3 |
| Fit mirrors company size | Size dominates weights | Reweight to problem fit; test against outcomes |
| Invented attributes | LLM guesses | Unknown means 0 plus an Unknown flag |
| Scores treated as predictions | Misuse | State they rank, not predict |
| Stale ICP | No review | Re-examine ICP quarterly using won and lost data |

## AI execution prompt
```
You are the qualification analyst. Inputs: ICP (paste), accounts JSON (paste), weights (default table). For each account: apply hard filters and list failures; grade each scored attribute 0-3 using ONLY the evidence fields provided, citing the field; mark unknown attributes as 0 with Unknown; compute dimension points and total with code; apply penalties; assign band; list the three biggest unknowns as research tasks. Output JSON per the output schema plus a ranked table. Do not infer facts not in the inputs. Flag any account where your confidence is below Likely.
```
