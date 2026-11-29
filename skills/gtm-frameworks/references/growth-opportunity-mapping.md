---
id: growth-opportunity-mapping
title: Growth opportunity mapping
kind: framework
use_when: A complete, unranked list of growth options is needed before prioritization, with special attention to retention and expansion.
inputs: [customer base and segments, current offer and pipeline of new offers, existing retention and expansion activity, capability constraints]
outputs: [four-lens opportunity map, opportunity objects, capability gaps]
related: [three-horizons, prioritization-matrices, mece, kpi-tree, gtm-strategy]
notion_ids: [MCK-FR-015]
---

# Growth opportunity mapping

## Purpose
Generate the full set of growth options by crossing customers (existing, new) with offers (existing, new). The four lenses are: L1 existing customers with the existing offer (retention, frequency, price and packaging, activation), L2 existing customers with a new offer (cross-sell, upsell, new tier), L3 new customers with the existing offer (new segments, channels, geographies, partners), L4 new customers with a new offer (adjacent products, new models). It prevents plans from being only new-customer acquisition. Generation and ranking are separate steps.

## When not to use
- To rank options: use `prioritization-matrices`.
- To size markets: use `tam-sam-som`.
- When a single option is already decided and funded: map only to check blind spots.

## Inputs
| Input | Required | If missing |
|---|---|---|
| Current customers, segments, retention behavior | Yes | Ask; mark retention Unknown |
| Current offer, packaging, pricing, roadmap | Yes | Ask |
| Existing retention, expansion, reactivation activity | Yes | Ask; state "none" explicitly |
| Capability and capacity constraints | Yes | Assume the smallest realistic team; label |
| Research artifacts from `market-intelligence`, `customer-research` | Recommended | Proceed on client knowledge; label as client-sourced |

## Procedure
1. Fix the two reference points: current customer base (by segment from the `mece` structure) and current offer.
2. For each lens, generate opportunities from these prompts: L1 (activation, onboarding, price or packaging, renewal, frequency, win-back); L2 (add-on, tier, service, bundle); L3 (new segment from the segment structure, new channel, new geography, partner or reseller); L4 (adjacent product, new model, new buyer).
3. Aim for at least 2 per lens (default). If a lens has fewer, write why.
4. Make each item specific: who, what change, which mechanism, which metric moves. Remove restatements across lenses.
5. For each item note the capability needed, rough cost and time class (weeks, quarter, year), dependencies and the evidence behind it (client data, customer quote, research, or hunch). Do not size or score here.
6. Tag the horizon (`three-horizons`) and flag capability gaps.
7. Write each as an `opportunity` object and pass the list to `prioritization-matrices`.

## Output schema
```markdown
| Lens | ID | Opportunity (who, what, mechanism) | Metric it moves | Capability needed | Cost/time class | Dependencies | Evidence (source or hunch) | Horizon |
Coverage: L1 <n>, L2 <n>, L3 <n>, L4 <n>; thin lens reasons: <...>
Capability gaps: <list>
Assumptions: <list>
```
```json
{"id":"OPP-001","lens":"L1","title":"","metric":"","horizon":"H1","evidence":"","capability_gap":false,"status":"identified"}
```

## Interpretation rules
- Value concentrated in L3 only signals unexamined retention and expansion; check L1 and L2 before accepting.
- Evidence of "hunch" is allowed at generation, not at ranking; mark it so confidence scores low.
- L4 items are valid only as bounded tests unless evidence supports more.

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Only acquisition ideas | Default thinking | Force the L1 and L2 prompts; interview support or success data |
| Generic items ("improve marketing") | No mechanism | Rewrite as who, what, mechanism, metric |
| Ranking during generation | Mixed steps | Strip scores; rank later |
| Same idea in two lenses | Overlap | Merge and place in the lens of the primary change |
| Invented customer or market numbers | Pressure to size | Remove; request data |
| L4 skipped | Discomfort | Add at least one bounded test or state why none is realistic |

## AI execution prompt
```
Map growth opportunities for this business. Customer base: {{CUSTOMERS_AND_SEGMENTS}}. Offer: {{OFFER}}. Existing retention/expansion activity: {{ACTIVITY_OR_NONE}}. Constraints: {{CONSTRAINTS}}.
1. Generate opportunities under four lenses: L1 existing customers/existing offer; L2 existing customers/new offer; L3 new customers/existing offer; L4 new customers/new offer. Ask me for anything missing; do not invent market or customer figures.
2. At least 2 per lens where realistic; say plainly where fewer exist and why.
3. Each item: who, what change, mechanism, metric moved, capability needed, cost/time class, dependency, evidence source (or "hunch").
4. Do not score or rank.
5. Tag horizons, flag capability gaps and assumptions, and output the table plus JSON opportunity objects.
```
