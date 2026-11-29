---
id: five-forces
title: Five Forces market structure
kind: framework
use_when: Judge how structurally attractive a market is, explain pricing and margin pressure, or test whether a segment is worth entering.
inputs: [market-boundary, own-position, known-players, substitutes, decision]
outputs: [force-ratings, attractiveness-synthesis, pricing-power-implications]
related: [pestle, competitive-benchmarking, tam-sam-som, issue-trees, market-intelligence]
notion_ids: [MCK-FR-011]
---
# Five Forces market structure

## Purpose
Rate the five structural forces (entrants, suppliers, buyers, substitutes, rivalry) with evidence, and conclude what they imply for price, margin and positioning. Attribute the framework to Michael Porter (Harvard Business Review, 1979). It rates the market, not your company.

## When not to use
- To compare named competitors (use `competitive-benchmarking.md`).
- To predict whether you will win. Structure bounds margin; execution decides share.
- When the market boundary is unresolved. Fix the boundary first.

## Inputs
| Input | Rule |
|---|---|
| Boundary | Product category, customer segment and geography in one sentence. |
| Evidence set | Competitor list, buyer concentration, switching terms, substitutes. |

## Procedure
1. Write the boundary. Run the analysis at the segment you would actually sell into. Repeat at a second boundary if the decision is entry into an adjacent one.
2. Rate each force Low / Medium / High using the evidence checklist below. Use `[WEB_SEARCH]`, pricing pages, filings, review sites, job postings (see `market-intelligence/references/source-playbook.md`).
   - **New entrants:** capital and talent needed, regulatory licenses, distribution access, switching costs, data or network effects, recent entrant count in 24 months (count them).
   - **Supplier power:** concentration, substitutability, share of your cost of goods (cloud, data, platform dependencies).
   - **Buyer power:** buyer concentration, price transparency, switching cost, procurement formality, in-house build option.
   - **Substitutes:** other ways to do the job, including spreadsheets, agencies, "do nothing", and in-house build. Treat "do nothing" and in-house build as named substitutes with an estimated share.
   - **Rivalry:** number and balance of players, growth rate, fixed costs, differentiation, discounting evidence.
3. Cite at least one fact per force. A rating without a fact is "Unknown".
4. Mark interactions (for example falling entry barriers raise rivalry within 12 to 24 months).
5. Synthesize: attractiveness (Low/Medium/High), likely gross-margin and price direction, and 2 to 3 positioning implications (where to avoid price competition).
6. Set revisit triggers (new funded entrant, major vendor price change, regulation).

## Output schema
```markdown
| Force | Rating | Evidence (fact, source, date) | Confidence | Trend (up/flat/down) | Implication |
Synthesis: attractiveness; pricing power; margin outlook; positioning moves; revisit triggers.
```

## Interpretation rules
- Two or more High buyer-side or substitute forces plus High rivalry means compete on a narrow segment or a differentiator, not on price.
- Include "do nothing" in the substitutes force every time; it is the most common loser to ignore.
- An Unknown force blocks a final attractiveness rating of High. Report the gap.
- Output feeds the entry go/no-go in `market-intelligence/SKILL.md` P7.

## Failure modes
| Symptom | Cause | Recovery |
|---|---|---|
| Ratings by impression | No evidence per force | Add fact and source; else Unknown |
| Boundary too broad | "Software" as the market | Redraw to the segment sold into |
| Rating your company | Confuses structure with position | Move to benchmarking |
| Substitutes list only direct rivals | Missed "do nothing" and build | Add both with share estimates |

## AI execution prompt
```text
Apply Five Forces to this market: {boundary}. For each force give a Low/Medium/High rating, at least one cited fact with source and date, a confidence label, a trend, and an implication. Treat "do nothing" and in-house build as named substitutes with an estimated share. Flag force interactions. Conclude with attractiveness, pricing-power and margin outlook, positioning implications and revisit triggers. If you lack a fact, write Unknown; do not rate by impression and do not invent competitors, financials or statistics.
```
