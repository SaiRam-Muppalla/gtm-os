# Positioning and messaging audit

Read by `gtm-diagnostic`. Source lineage: MCK-AU-004, rescaled to 0 to 4 with added claims-integrity and testing dimensions.

## Scope
Assess how clear, differentiated, evidenced, consistent and measured the company's positioning and messaging are, across internal understanding and external assets (website, deck, outbound, LinkedIn, ads). The audit diagnoses; it does not write the new positioning (use `positioning-messaging` P1 to P8). Scores are assessor judgments from the evidence seen, not verified facts.

## Dimensions
| Dimension | What good looks like | Evidence | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|
| D1 Clarity | A documented statement for one segment; three people state it alike | Statement; 3 independent descriptions | None | Reconstructed from memory | Documented, broad audience | Documented, one segment and trigger, 2 of 3 agree | All agree; used as the reference |
| D2 Alternatives and frame | Frame matches the buyer's real comparison set incl. "do nothing" | Alternatives list; win/loss; VOC | Not considered | Category assumed | Direct competitors only | Includes do-nothing and in-house | Frame evidenced from buyer language |
| D3 Differentiation | Difference is unclaimed by competitors and valued by the ICP | Claim map; substitution test | None | Generic attributes | Claimed by 2 or more rivals | Distinct, partly evidenced | Distinct, proven, hard to copy |
| D4 Proof and claim integrity | Every claim traces to proof; no invented or stale figures | Claim ledger; sampled claims | No proof | Assertions | Some proof, uneven | Most claims traced | Ledger kept, stale claims retired, permissions on file |
| D5 Architecture | Narrative, 3-5 pillars, proof, objection map per persona | Architecture file | None | Feature lists | Pillars without proof | Pillars with proof, few persona variants | Matrix covers each persona with objections |
| D6 Consistency | Same core argument across site, deck, outbound, social, ads | Sample of 10 assets scored | Contradictory | Writer-dependent | Mostly aligned on site only | Aligned across most channels | Aligned and enforced by a copy checklist |
| D7 Customer language | Copy uses buyer phrases from VOC and interviews | Language bank vs assets | Internal jargon | Some buyer words | Language bank exists, unused | Used in key assets | Updated monthly from VOC and win/loss |
| D8 Market fit | Positioning reflects current competitors and buyer priorities | Competitive refresh date; win/loss | Stale 18+ months | Stale 12-18 months | Refreshed informally | Refreshed within 12 months | Triggers for refresh defined and watched |
| D9 Internal alignment | Sales, product, marketing use one version; a single owner | Owner; sales pitch notes | No owner | Owner, ignored | Marketing only | Sales and marketing aligned | Product, sales, marketing, success aligned |
| D10 Testing and measurement | Messages tested; win rate and language tracked | Test log; win/loss log | None | Opinions | One-off test | Regular tests with decision rules | Tests drive claim retirement and updates |

## Red flags
- Nobody can state the positioning without opening a document.
- The stated differentiator appears on two or more competitor sites.
- Sales says prospects see the offer as interchangeable.
- No review in over 18 months despite new entrants.
- Content shows different core arguments from piece to piece.
- Claims include numbers or customer names with no source.
- Hype words and "all-in-one", "powerful", "seamless" appear in headlines.
- A/B results declared from tiny samples.
- Leadership and marketing disagree on what the company is.

## Maturity levels
| Level | Total score (of 40) | Description |
|---|---|---|
| 1 Ad hoc | 0-10 | Messages written ad hoc by whoever writes |
| 2 Developing | 11-20 | A statement exists; not evidenced or not used |
| 3 Established | 21-28 | Evidence-informed, documented, used by marketing and sales |
| 4 Advanced | 29-35 | Validated, consistent, tested, reviewed on schedule |
| 5 Leading | 36-40 | Market shifts monitored; claims governed; tests feed updates |
Cap the level at 2 if D4 scores 0 or 1, whatever the total.

## Findings format
```
Dimension: D1..D10
Score (0-4, assessor): <n>
Evidence observed: <asset, URL, quote, date>
Label: Proven | Inferred | Unknown
Gap: <specific shortfall>
Impact if unaddressed: <what it costs>
Fix: <procedure P# or playbook PB-x>
Priority: High | Medium | Low
```
List all dimensions, then the one or two highest-impact gaps first, the overall level and the evidence not available.

## 30/60/90 roadmap skeleton
- **Days 1-30 Diagnose and align:** complete the audit; name one positioning owner; build the claim ledger (P1); collect win/loss and VOC; agree the first two gaps to close.
- **Days 31-60 Rebuild or validate:** P2 to P6 as needed; validate with sales and real buyers; build architecture (P7).
- **Days 61-90 Cascade and measure:** brief teams; update homepage, deck, top sequence; produce matrix and angles (P8); start one test (P9); set the review date and win/loss capture (PB-E).

## AI audit prompt
```
You are auditing positioning and messaging for <company>. Use only supplied documents and fetched public pages. Before scoring, collect: current statement, 10 external assets (site pages, deck, 2 outbound messages, 3 LinkedIn posts, ads), descriptions of the offer from 3 internal people, the competitor list, any win/loss notes. For each dimension D1-D10: list evidence with URLs or file paths, score 0-4 by the anchors, label Proven, Inferred or Unknown. Run the substitution test on the statement using the two nearest competitors. Trace 10 claims to proof and report how many trace. Apply the maturity cap. Output findings in the format, the two highest-impact gaps and a 30/60/90 roadmap citing P1-P10. Do not invent evidence. State that scores are assessor judgments.
```
