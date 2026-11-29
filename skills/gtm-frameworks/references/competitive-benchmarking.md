---
id: competitive-benchmarking
title: Competitive benchmarking
kind: framework
use_when: Compare your offer against a defined competitor set on weighted, buyer-relevant dimensions with evidence grades, to drive positioning, pricing and product decisions.
inputs: [own-offer, competitor-set, dimensions, buyer-criteria, existing-win-loss-notes]
outputs: [competitor-matrix, per-competitor-summary, implications, gaps-to-verify]
related: [five-forces, swot, jobs-to-be-done, competitive-analysis, market-intelligence]
notion_ids: [MCK-FR-014, MCK-AG-005]
---
# Competitive benchmarking

## Purpose
Replace anecdote with a weighted matrix where each cell carries a score, an evidence grade and a source. The output names where you win, where you are exposed, and what to change. Competitors include direct rivals, indirect rivals, adjacent entrants, "do nothing" (status quo) and in-house build.

## When not to use
- Market-level attractiveness (use `five-forces.md`).
- Customer need discovery (use `jobs-to-be-done.md`).

## Inputs
| Input | Rule |
|---|---|
| Competitor set | 3 to 6 plus the two non-vendor competitors; prioritize by frequency in deals and relevance to the decision. |
| Dimensions | 6 to 10, derived from buyer criteria (win/loss, interviews), not from your strengths. |
| Weights | Sum to 100. Default: pricing 15, product fit 25, integration or ecosystem 10, go-to-market reach 10, customer experience 15, brand and proof 10, risk or compliance 15. Override with buyer evidence. |

## Procedure
1. Confirm set and dimensions with the client in one `[ASK]` round. Add "do nothing" and "build in-house" rows.
2. Collect evidence per cell. Evidence grade: **A** observed first-hand (pricing page captured, product trial, filing), **B** third-party independent (review site, analyst, press, job postings), **C** vendor claim, **D** hearsay or memory. Capture URL, date and a screenshot or archive link.
3. Score 1 to 5 against a written anchor per dimension (define what 1, 3, 5 mean before scoring any competitor).
4. Compute `Weighted score = sum(weight x score)/100`. Compute an evidence-weighted view: treat grade C and D cells as range scores (score +/-1) and show whether the ranking changes.
5. Write per-competitor: who they win with, where they are weak, likely next move, how deals are lost to them.
6. Derive 3 to 5 implications: each as "Change X because Y (evidence), expected effect, owner, date".
7. List verification gaps with the cheapest closing test (pricing check, trial, win/loss interviews).
8. Register the matrix in the monitoring cadence (`market-intelligence/SKILL.md` P4); set the next refresh date.

## Output schema
```markdown
| Dimension (weight) | Us | Comp A | Comp B | Comp C | Do nothing | Build in-house | Anchor 1/3/5 |
Cell format: score (grade) [source]
Weighted score row; evidence-adjusted range row.
Per-competitor: wins-with | weak-on | next-move | loss-pattern | evidence gaps
Implications: change | because | expected effect | owner | date
```

## Interpretation rules
- A score above 3 on grade C or D evidence only is capped at 3 until verified.
- If your top rank depends only on dimensions you weighted above buyer evidence, the result is invalid. Re-weight from win/loss.
- Show the "do nothing" column even if it scores low on features: it often wins on cost and risk.
- Never publish claims about a competitor externally from this matrix without a human legal and brand review.

## Failure modes
| Symptom | Cause | Recovery |
|---|---|---|
| We win every row | Dimensions chosen from our strengths | Derive dimensions from win/loss and buyer interviews |
| Matrix is stale | No cadence | Schedule refresh, log changes |
| Marketing copy treated as fact | No evidence grade | Grade every cell |
| Competitor set too long | No prioritization | Cap at 6 vendors |

## AI execution prompt
```text
Benchmark {our_offer} against {competitors} plus "do nothing" and "build in-house". Dimensions and weights: {dimensions}. Before scoring, write a 1/3/5 anchor per dimension. For every cell give score, evidence grade A/B/C/D, source URL and capture date. Compute weighted score and an evidence-adjusted range; state whether ranking changes. Write per-competitor wins-with, weak-on, next move and loss pattern, then 3 to 5 implications (change, because, expected effect, owner, date) and a verification gap list. Cap any score above 3 resting on grade C or D evidence. Do not invent pricing, revenue or customer counts; write Unknown.
```
