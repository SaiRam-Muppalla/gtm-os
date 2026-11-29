---
id: positioning
title: Positioning record
kind: template
use_when: Record approved positioning in one canonical file that messaging, sales and content read, built from competitive alternatives, unique capabilities, value, best-fit customers and category.
inputs: [claim ledger, competitive alternatives, capability-value map, icp, category options, swot]
outputs: [positioning statement, one-liner, proof table, objection log, validation status, review date]
related: [positioning-messaging, messaging-architecture, swot, icp, competitive-benchmarking, battlecard]
notion_ids: [MCK-TM-005, MCK-AG-010]
---

# Positioning record

## Purpose
One authoritative record of the decision: who the offer is for, what the buyer would otherwise do, what is different, why it matters, and why to believe it. A record of a decision made in `positioning-messaging` P1 to P6, not a place to decide. Update at the review date or when the competitive set, the segment or the offer changes.

## Fields
| Field | Type | Rule |
|---|---|---|
| offer, version, date, owner, review_date | text | Review default 6 months |
| business_goal | text | One sentence |
| best_fit_customer | text | Segment plus trigger situation; link to the ICP |
| competitive_alternatives | table | Includes do nothing and in-house; name, what customers like about it, where it falls short, source |
| claim_map | table | Claims by alternative: claimed / proven / unclaimed, with URL and date for each competitor claim |
| points_of_parity | list | What must be true just to be considered |
| unique_capabilities | table | Capability, value in customer words, who cares, proof ID, hard-to-copy rationale |
| market_category | text | Chosen option, runner-up, reason |
| positioning_statement | text | "For [segment in trigger], [offer] is the [category] that [difference], because [proof]. Unlike [primary alternative], [offer] [contrast]." |
| one_liner | text | Max 15 words |
| alternates | list | 2 variants with different emphasis |
| proof_table | table | Claim, ledger ID, status Proven/Inferred/Unknown, source, date, permission status |
| stress_tests | table | Substitution, proof, durability, specificity, customer language, claim risk: pass/fail and fix |
| objections | table | Objection, who raises it, response, proof |
| tone | list | 3 to 5 words, plus banned words |
| validation_status | table | Element, validated by (sales, buyers, data), date, open gap |
| resources_used | list | Skills and frameworks that informed it |

## Completion rules
1. Fill every field; write "not yet validated" where true; never leave blank or guess.
2. The segment must be narrow enough that a rep can say yes or no to a prospect.
3. Every claim cites a ledger ID; Unknown claims cannot appear in the statement.
4. Competitor claims need exact words, URL and date.
5. Run the six stress tests and record results; any fail needs a fix or the statement is not final.
6. Get review from one person outside marketing (sales or product) before marking approved.
7. Set a real review date.

## Blank
```markdown
# Positioning: <offer> v<n> | <date> | owner | review <date>
Goal:
Best-fit customer (segment + trigger):
## Alternatives (incl. do nothing, in-house)
| alternative | what buyers like | where it falls short | source |
## Claim map
## Points of parity
## Unique capabilities
| capability | value (customer words) | who cares | proof ID | hard to copy because |
## Category (chosen / runner-up / why)
## Statement
## One-liner (max 15 words)
## Alternates
## Proof table
## Stress tests
## Objections and responses
## Tone / banned words
## Validation status
```

## Worked example
Illustrative. Fictional company "Brightmoor Ledger" (bookkeeping automation for small freight firms). Not real data.
```markdown
# Positioning: Brightmoor Ledger v1 | 2026-03-14 | owner: Head of Marketing | review 2026-09-14
Goal: win more year-one-retained freight accounts.
Best-fit customer: operations or finance leads at freight firms with 15-80 staff after a new contract.
Alternatives: do nothing (shared spreadsheet): familiar, free; breaks at month-end. In-house script: tailored; one person owns it.
Unique capability: imports existing dispatch exports with no re-keying (L-03, demo recording, proven); onboarding led by former freight bookkeepers (L-05, inferred, staff list pending).
Category: freight bookkeeping automation (runner-up: small-business accounting software; lost on recognition of the freight problem).
Statement: For operations leads at small freight firms closing the books after a new contract, Brightmoor Ledger is the freight bookkeeping automation that turns dispatch exports into reconciled invoices without re-keying, because it imports your existing export format. Unlike a shared spreadsheet, it does not depend on one person's formulas.
One-liner: Dispatch exports to reconciled invoices, no re-keying.
Stress tests: substitution pass; proof partial (L-05 pending); durability pass; specificity pass; language pass ("re-keying" appears in 3 VOC items); claim risk pass.
```

## AI fill prompt
```
Complete the positioning record for <offer> from the supplied files only. Do not invent proof, competitor claims, customers or statistics. Steps: list alternatives (do nothing first); build the claim map from public pages with exact text, URL, date; list unique capabilities with value in customer words and proof IDs; choose the category among three scored options; draft the statement in the required structure, two alternates and a one-liner of at most 15 words; run the six stress tests and report pass or fail with fixes; list objections with responses; list validation gaps. If no capability passes the tests, say so and stop. US English, no hype words, no emoji.
```
