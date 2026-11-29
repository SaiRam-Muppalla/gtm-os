---
id: pestle
title: PESTLE external scan
kind: framework
use_when: Scan political, economic, social, technological, legal and environmental forces to find the few external shifts that change demand, cost, risk or timing for a GTM decision.
inputs: [industry, geography, horizon, decision, known-factors]
outputs: [factor-register, ranked-factors, implications, monitoring-list]
related: [five-forces, scenario-planning, issue-trees, tam-sam-som, market-intelligence]
notion_ids: [MCK-FR-010, MCK-AG-006]
---
# PESTLE external scan

## Purpose
Produce a dated, sourced register of external factors, each scored for impact, certainty and speed, and convert the top factors into GTM actions and monitoring triggers. A list of factors with no action is a failed output.

## When not to use
- Internal diagnosis (use `root-cause-analysis`).
- Competitive structure (use `five-forces.md`).
- As a one-off. Schedule a refresh (default quarterly for technology and regulation, semi-annually otherwise).

## Inputs
| Input | Rule |
|---|---|
| Scope | Industry, geography, horizon (12 months for signals, 3 to 5 years for structural shifts). |
| Decision | The decision the scan feeds; it filters relevance. |
| Known factors | Existing register to extend, not duplicate. |

## Procedure
1. Fix scope and decision. Pull the prior register if one exists (`20_research/market-intelligence__pestle.md`).
2. For each of the six categories, search sources suited to it (see `market-intelligence/references/source-playbook.md`): regulators and gazettes (Political, Legal), central bank and statistics offices (Economic), census and survey bodies (Social), standards bodies, patent and developer signals (Technological), environmental agencies (Environmental). `[WEB_SEARCH]` `[WEB_FETCH]`.
3. Log 2 to 4 factors per category. Reject generic textbook factors: each must name a mechanism that touches this industry and geography.
4. Score each factor: Impact (1 to 5), Certainty (1 to 5), Speed (1 immediate to 3 beyond horizon), Direction (+, -, mixed).
5. Compute `Priority = Impact x Certainty`. Take the top 5 to 8 across all categories.
6. Classify each top factor: signal (early), shift (accelerating), established (mature); and structural versus fad, with the reasoning.
7. Write one action per top factor: messaging, product, channel, pricing, compliance, or "watch with trigger".
8. For each watch item set a trigger (observable event or threshold) and a source to monitor.
9. Date every factor and record its source URL and retrieval date. Facts about law or regulation must come from the primary text or regulator page.

## Output schema
```markdown
| Cat | Factor | Mechanism for this industry | Direction | Speed | Impact | Certainty | Priority | Class | Source (URL, date) | Confidence |
Top factors -> action table: factor | action | owner | date | trigger to revisit
Monitoring list: item | source | cadence | trigger
```

## Interpretation rules
- Certainty 4 or 5 requires a primary source. Anything from memory is Certainty 2 or lower and labeled "unverified general observation".
- Legal factors never go into external copy without a primary-source check and a human review.
- Over-weighting technology is the default bias. If Technological holds more than half the top factors, re-check the other five categories.
- Pair with `five-forces.md` when a factor changes entry barriers, buyer power or substitutes.

## Failure modes
| Symptom | Cause | Recovery |
|---|---|---|
| Generic factors ("AI is growing") | No mechanism stated | Require mechanism, affected segment and metric |
| Stale regulation cited | Memory or secondary blogs | Fetch regulator text, record date |
| No actions | Scan treated as research end-product | Force action column; drop factors with none |
| Overlong register | No priority cut | Keep top 8 |

## AI execution prompt
```text
Run a PESTLE scan for {industry}, {geography}, horizon {horizon}, feeding this decision: {decision}. Search primary sources per category and log 2 to 4 specific factors each with mechanism, direction, speed, impact (1-5), certainty (1-5), source URL and retrieval date. Priority = impact x certainty; keep the top 8. For each, classify signal/shift/established and structural/fad with reasoning, give one concrete GTM action and a monitoring trigger. Mark anything not backed by a fetched source as "unverified general observation" with certainty 2 or lower. Do not state any regulation, date or statistic you did not retrieve.
```
