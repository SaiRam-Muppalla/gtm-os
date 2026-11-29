---
id: competitive-analysis
title: Competitive analysis record
kind: template
use_when: Record a competitor benchmark, monitoring plan and change log so the analysis can be compared across cycles.
inputs: [own-offer, competitor-set, dimensions, evidence, win-loss-data]
outputs: [competitive-analysis-record, change-log]
related: [competitive-benchmarking, five-forces, swot, market-research, market-intelligence]
notion_ids: [MCK-TM-003]
---
# Competitive analysis record

## Purpose
One record per benchmark cycle: competitor set and rationale, weighted matrix with evidence grades, per-competitor profile (pricing, jobs, hiring, wins, losses), implications, gaps, monitoring cadence and a change log. Save as `20_research/market-intelligence__competitive-analysis.md`; machine-readable matrix in `30_analysis/market-intelligence__competitor-matrix.json`.

## Fields
| Field | Type | Rule |
|---|---|---|
| title, date | string, ISO date | Date of last evidence capture. |
| decision_supported | string | Positioning, pricing, launch, entry or sales enablement. |
| competitor_set | list of {name, type, why_included, threat_level} | type: direct, indirect, adjacent, do_nothing, build_in_house. Include the last two always. |
| dimensions | list of {name, weight, anchor_1, anchor_3, anchor_5} | Weights sum to 100. |
| matrix | map competitor x dimension -> {score 1-5, grade A-D, source_url, captured_on} | Grade rules in `gtm-frameworks/references/competitive-benchmarking.md`. |
| pricing_intel | per competitor {model, tiers, public_prices, value_metric, discount_signals, captured_on, archive_link} | Observed only. |
| hiring_signals | per competitor {roles_open, themes, seniority, inference, confidence} | Inference labeled as inference. |
| win_loss | {n_deals, win_rate_vs_each, top_reasons_won, top_reasons_lost} | From CRM or interviews; n shown. |
| strengths_weaknesses | per competitor | Relative to us. |
| implications | list of {change, because, effect, owner, date} | 3 to 5. |
| data_gaps | list of {gap, test, owner} | |
| monitoring | {cadence, triggers, sources} | See `market-intelligence/SKILL.md` P4. |
| change_log | list of {date, competitor, change, source, severity, response} | Append-only. |
| review_date | date | Default 3 months. |

## Completion rules
1. Confirm set and dimensions before collecting data.
2. Score with written anchors; record the grade at entry.
3. Cap scores above 3 on grade C or D evidence.
4. Never copy competitor marketing text into the record; paraphrase and cite.
5. Do not collect personal data about individuals; company-level signals only.

## Blank
```markdown
# Competitive analysis: <title> (<date>)
Decision supported:
Set: name | type | why | threat
| Dimension (weight) | Us | A | B | C | Do nothing | Build in-house |
(score, grade, source per cell)
Weighted score / evidence-adjusted range:
Pricing intel: competitor | model | tiers | prices | value metric | captured | archive
Hiring signals: competitor | roles | themes | inference | confidence
Win/loss: n | vs A | vs B | reasons won | reasons lost
Strengths/weaknesses vs us:
Implications: change | because | effect | owner | date
Data gaps: gap | test | owner
Monitoring: cadence | triggers | sources
Change log: date | competitor | change | source | severity | response
Review date:
```

## Worked example
Illustrative. Fictional company "Brightline Ledgers" versus fictional "Ledgerfox" (direct), "Tallyworks" (direct), "SheetBridge" (adjacent), plus do nothing and build in-house.
- Dimensions: product fit 30, price 20, integrations 15, support 15, proof 10, compliance 10.
- Cell example: Ledgerfox, integrations: 5, grade A, public integration directory captured on the evidence date.
- Pricing intel: Tallyworks publishes three tiers with a per-seat metric (A); SheetBridge shows "contact sales" only (so price: Unknown, not scored).
- Hiring signals: Ledgerfox has several open integration engineer roles (B); inference: investing in ecosystem; confidence Medium.
- Win/loss: 22 logged deals; lost mainly to "do nothing" (9) on cost; n shown, small sample flagged.
- Implication: lead with a cost-of-delay calculator against do nothing; owner head of marketing; date set at kickoff.
- Change log entry: Tallyworks removed its entry tier; severity Medium; response: re-check our entry pricing within 14 days.

## AI fill prompt
```text
Complete the competitive analysis record for {our_offer} vs {competitors}. Add do-nothing and build-in-house rows. Define 1/3/5 anchors, score every cell with grade A to D, a source URL and capture date, cap scores above 3 on grade C or D evidence. Add pricing intel from captured pricing pages, hiring signals from job postings (label inferences), win/loss from {crm_or_notes} with n, per-competitor strengths and weaknesses relative to us, 3 to 5 implications with owner and date, data gaps with the cheapest test, a monitoring cadence and an initial change log. Write Unknown for anything you did not observe. Do not paste competitor copy.
```
