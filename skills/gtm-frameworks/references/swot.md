---
id: swot
title: SWOT analysis (input to positioning)
kind: framework
use_when: Take an honest inventory of internal strengths and weaknesses and external opportunities and threats to find candidate points of difference, before drafting positioning or reviewing messaging.
inputs: [claim ledger, offer description, competitive analysis, market intelligence, customer evidence, win/loss notes]
outputs: [four-quadrant list with relevance notes, cross-reference, prioritized shortlist, candidate differentiators]
related: [positioning-messaging, market-intelligence, mece, competitive-benchmarking, five-forces, pestle, positioning]
notion_ids: [MCK-FR-009]
---

# SWOT analysis

## Purpose
Separate what is true inside the company (strengths, weaknesses) from conditions outside it (opportunities, threats), then link them so positioning draws on strengths that matter to the target customer. SWOT organizes facts; it does not decide. Origin: commonly attributed to work at the Stanford Research Institute in the 1960s. It is not a consulting-firm framework.

## When not to use
- As the sole basis of a positioning or strategy decision.
- When no evidence is available: lists of adjectives add noise.
- For market selection (use `market-intelligence`) or competitor depth (use `gtm-frameworks/references/competitive-benchmarking.md`).

## Inputs
| Input | Required | If missing |
|---|---|---|
| Scope: offer or business unit and purpose | Yes | Ask |
| Internal evidence: capabilities, delivery data, customer outcomes, resources | Yes | Ask; label inferred items |
| External evidence: competitors, regulation, customer trend, economics | Yes | `[WEB_SEARCH]`; label sources and dates |
| Customer voice (VOC, interviews, win/loss) | Preferred | Note the gap |

## Procedure
1. State scope and purpose in one line each.
2. Strengths: internal facts true today that help. Each needs evidence (data, artifact, customer statement) or an `inferred` label.
3. Weaknesses: internal facts that hurt, listed with the same honesty. Zero weaknesses means the analysis is not done.
4. Opportunities: external conditions that could help, independent of company action. Each needs a source and date.
5. Threats: external conditions that could hurt, same rule. A competitor's pricing is a threat, not a weakness.
6. Check classification: if an item only exists because of something the company did, it is internal.
7. Prefer 3 to 6 specific items per quadrant. Delete generic items ("good team", "great service").
8. Cross-reference: pair strengths with opportunities (use), weaknesses with threats (exposure), weaknesses that block opportunities (fix first).
9. Prioritize the top 2 or 3 items per quadrant against the stated purpose.
10. Positioning step: from the strengths, mark those that are different from the alternatives and valued by the ICP; pass them as candidate unique capabilities to `positioning-messaging` P4.

## Output schema
```markdown
Scope / purpose:
| Quadrant | Item (specific) | Evidence or source, date | Label (Proven/Inferred/Unknown) | Why it matters to the purpose | Top-3? |
Cross-reference:
- Use: S# x O# -> implication
- Exposure: W# x T# -> implication
- Blockers: W# blocks O#
Candidate differentiators (from strengths): | S# | different from alternatives? | valued by ICP? (evidence) | provable? |
Open questions:
```

## Interpretation rules
- Strengths and weaknesses must be true today, not aspirations.
- A strength that is true but irrelevant to the buyer is not positioning material.
- A strength shared with the nearest alternative is table stakes.
- Unlabelled items default to Unknown and cannot support a claim.
- Revisit when the competitive set changes or at the positioning review date.

## Failure modes
| Symptom | Cause | Fix |
|---|---|---|
| Generic items | No evidence demanded | Require evidence and a specific noun |
| Internal and external mixed | Weak classification | Apply the step 6 test |
| Long unprioritized lists | No top-3 pass | Cut to the purpose |
| Invented market facts | Model filling gaps | Cite source and date or drop |
| SWOT treated as strategy | Misused as output | Treat as input to P4 and P5 |
| No weaknesses | Defensive inputs | Interview sales and customer success; use win/loss |

## AI execution prompt
```
Run a SWOT for <scope> to support <purpose>. Use only the supplied files and sources you fetch; cite source and date for external items and label every item Proven, Inferred or Unknown. Do not invent items; ask for what is missing.
Output the four lists (3-6 specific items each) with a one-line relevance note, then the cross-reference (use, exposure, blockers), the top 2-3 items per quadrant, and a table of candidate differentiators (different from alternatives? valued by the ICP, with evidence? provable?). Flag generic items you removed. Then list open questions. Do not use hype words or emoji.
```
