---
id: icp
title: Ideal customer profile (evidence-weighted)
kind: template
use_when: Record the validated ICP as one canonical, machine-usable file that scoring, prospecting, outbound and messaging all read.
inputs: [customer tiers, prevalence contrast, jtbd statement, voc synthesis, interview findings, committee roles]
outputs: [icp file, criteria table, negative icp, committee view, validation status]
related: [customer-research, icp-fit-scoring, buying-committee-mapping, intent-signal-scoring, jobs-to-be-done, buyer-persona]
notion_ids: [MCK-TM-004, MCK-AG-007]
---

# Ideal customer profile

## Purpose
One canonical record of which accounts to pursue, why, how to detect them, and which to avoid. Each criterion is a test an agent can run on an account. Scoring and tiers come from `gtm-frameworks/references/icp-fit-scoring.md`; this file supplies the criteria and weights. Produced by `customer-research` P6; update, do not recreate, at each review.

## Fields
| Field | Type | Rule |
|---|---|---|
| company, version, date | text | Version increments on every change; keep a change log |
| mode | enum D / H | D = built from at least 10 accounts with outcomes; H = hypothesis |
| validation_status | enum validated / partial / unvalidated | Validated needs a holdout of 10 or more accounts |
| commercial_goal | text | One sentence naming the decision served |
| summary | text | 3 sentences for CRM and playbooks |
| criteria[] | table | One row per criterion; fields below |
| criteria.id | text | F1.. firmographic, T1.. technographic, S1.. situational, N1.. negative |
| criteria.dimension | enum | firmographic, technographic, situational, reachability, committee, negative |
| criteria.test | text | Checkable statement; no adjectives |
| criteria.data_source | text | Where an agent finds it (CRM field, careers page, public filings, tech detection, news, job posts) |
| criteria.weight | int 1-5 | Mode H caps at 3 |
| criteria.evidence | text | Prevalence in best-fit vs poor-fit with counts, or source IDs |
| criteria.confidence | enum | validated / partial / assumption |
| criteria.type | enum | scored / gate / deduction (negative: gate = hard exclude; deduction = points) |
| triggers[] | table | Event, observable signal, detection source, typical lag, linked job |
| committee[] | table | Role, decision right (approve/veto/influence), what they need, who to research first |
| deprioritize | list | Segments or account types to skip, with reason |
| jtbd | text | Primary job statement and evidence strength |
| exceptions_log | table | Accounts that broke a rule and what was learned |
| validation | text | Holdout size, hits, misses, causes |
| owner, review_date | text, date | Default review 6 months |

## Completion rules
1. Do not fill a field you cannot evidence; write "assumption, not yet evidenced" and add a validation step.
2. Keep a criterion only if it separates best-fit from poor-fit (best-fit prevalence at least 2x, default) or is a hard disqualifier.
3. Every criterion must be testable from a named source in under 2 minutes by someone unfamiliar with the company.
4. Include at least 2 negative criteria derived from poor-fit contrast, or mark them provisional.
5. Default weight budget (100 points): situational 35, firmographic 25, technographic 20, reachability 10, committee access 10. Negative criteria do not add points.
6. Include all four criteria dimensions plus committee view.
7. Export the criteria table as JSON for scoring (`30_analysis/customer-research__icp-criteria.json`).

## Blank
```markdown
# ICP: <company> v<n> | <date> | mode <D/H> | validation <status>
Goal:
Summary (3 sentences):
## Criteria
| id | dimension | test | data source | weight | evidence | confidence | type |
## Triggers
| trigger | observable signal | detection source | lag | job |
## Buying committee
| role | decision right | needs to see | research first? |
## Deprioritize
## Primary job statement (evidence strength)
## Validation (holdout n, hits, misses, causes)
## Exceptions log
## Owner / review date / change log
```

## Worked example
Illustrative. Fictional company "Brightmoor Ledger", a bookkeeping automation tool for small logistics firms. Not real data.
```markdown
# ICP: Brightmoor Ledger v1 | 2026-03-14 | mode D | validation partial
Goal: tighten outbound to accounts likely to stay beyond year one.
Summary: Regional freight and courier firms with 15 to 80 staff, no in-house finance analyst, and a month-end close that depends on spreadsheets. Best triggers are a new fleet contract or an audit request. Skip owner-operators and firms on enterprise ERP.
| id | dimension | test | data source | weight | evidence | confidence | type |
| F1 | firmographic | Freight, courier or last-mile; 15-80 employees | company site, registry | 4 | 5 of 6 best-fit vs 1 of 5 poor-fit | partial | scored |
| T1 | technographic | Uses spreadsheet-based invoicing or a basic accounting package, no ERP | careers page, tech detection | 3 | 4 of 6 vs 1 of 5 | partial | scored |
| S1 | situational | Won a new multi-year contract in last 90 days | news, LinkedIn | 5 | 4 of 6 mentioned in interviews (3 sources) | partial | scored |
| N1 | negative | Owner-operator with under 5 staff | company site | - | 3 of 5 poor-fit | validated | gate |
| N2 | negative | Runs an enterprise ERP with a finance team over 5 | careers page | - | 2 of 5 poor-fit | assumption | deduction (-15) |
```
Fictional counts for illustration only.

## AI fill prompt
```
Fill the ICP template for <company> from the supplied files only (tiers, prevalence table, VOC synthesis, interview findings, JTBD). Mode D if at least 10 accounts have outcomes, else H. For each candidate criterion compute best-fit and poor-fit prevalence with counts; keep criteria with at least 2x separation or hard disqualifiers; list what you dropped. Every criterion needs a test, data source, weight, evidence and confidence. Include at least 2 negative criteria or mark them provisional. Write "assumption, not yet evidenced" instead of guessing. Output the markdown and the criteria JSON. List validation steps for every non-validated criterion.
```
