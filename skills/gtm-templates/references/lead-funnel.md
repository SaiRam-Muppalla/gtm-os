---
id: lead-funnel
title: Lead funnel specification (one funnel per record)
kind: template
use_when: A lead capture-to-handoff funnel is designed, rebuilt or handed over, and its definitions, scoring, SLAs and expected rates must be recorded in one place.
inputs: [entry-source, audience-and-intent, offer, form-fields, mql-sal-sql-definitions, scoring-model, routing-and-sla, expected-rates]
outputs: [funnel-record, qa-checklist-result]
related: [demand-generation, lead-scoring, funnel-analysis, conversion-retention, content-calendar, intent-signal-scoring]
notion_ids: [MCK-TM-008]
---

## Purpose
Durable, agent-readable record of one funnel: source, offer, capture, qualification, routing, SLA, expected and measured rates. A funnel with an undefined qualification rule, owner or SLA is not operational.

## Fields
| Field | Type | Rule |
|---|---|---|
| funnel_id / name | string | `FUN-##`, short and specific |
| funnel_job | enum | `capture-demand` or `create-demand` (a create-demand funnel captures no contact; it measures attention and re-engagement) |
| entry_source | string | Specific channel or asset; note whether it is dark-social-prone (private shares, communities, podcasts) |
| audience_and_intent | string | ICP tier, persona, awareness stage (problem-aware, solution-aware, evaluation-ready) |
| offer | string | Value exchange; commitment must match intent (low intent: guide, tool, checklist; high intent: demo, trial, consult) |
| capture_mechanism | string | Page, form, booking tool; list each field and why it exists |
| consent_basis | string | Consent text and regional rules applied (`platform-safety.md`) |
| definitions | object | MQL, SAL, SQL entry rules in observable fields (see `demand-generation` P3) |
| scoring_model_ref | path | Reference to `lead-scoring` model version |
| routing_rules | table | Condition, destination (sales, nurture, hold, disqualify), owner |
| sla | object | First-touch time for hot, warm and default leads; SAL accept/reject time |
| nurture_track | string | Track id and exit criteria |
| expected_rates | table | Per step: rate, basis (`estimate` or `measured`), date |
| owner / review_cadence / last_reviewed | string, string, date | Default review every 6 weeks |
| known_issues | list | Open risks |
| status | enum | drafted, QA-passed, approved, sent (live), verified (stable), completed (retired); a paused funnel keeps its status with `exception: on_hold` |

## Completion rules
1. Complete every field before status `drafted`. Unknown rates stay marked `estimate`, never blank.
2. Qualification is a rule that two reviewers would apply identically; no "sales judgement" without a written rubric.
3. Ask only for fields used in scoring, routing or personalization; each extra field needs a reason.
4. Before `sent` (live): test the form, routing, notification, CRM field mapping and the SLA timer with a test record.
5. Moving to `sent` (live) needs `[APPROVAL]` for any spend or contact. Hold the funnel unchanged for the minimum measurement window (default 4 to 6 weeks) before edits.
6. `verified` (stable) after two consecutive periods within the agreed variance band.

## Blank
```yaml
funnel_id: FUN-00
name:
funnel_job: capture-demand
entry_source:
audience_and_intent:
offer:
capture_mechanism: {url: , fields: [{field: , reason: }]}
consent_basis:
definitions: {mql: , sal: , sql: }
scoring_model_ref:
routing_rules: [{when: , to: , owner: }]
sla: {hot: , warm: , default: , sal_decision: }
nurture_track:
expected_rates: [{step: , rate: , basis: estimate, date: }]
owner:
review_cadence: 6 weeks
last_reviewed:
known_issues: []
status: drafted
```

## Worked example
Illustrative (fictional "Fernbrook Ledger"):
```yaml
funnel_id: FUN-01
name: Comparison guide to demo request
funnel_job: capture-demand
entry_source: Search content on "close software comparison" (organic) and retargeting of guide readers
audience_and_intent: Finance managers, solution-aware, mid-market tier A and B
offer: 20-minute walkthrough booked on the page; secondary offer is the checklist
capture_mechanism: {url: /compare-close-software, fields: [{field: work email, reason: routing and enrichment}, {field: company size band, reason: fit score}, {field: "biggest close bottleneck (select)", reason: personalisation}]}
consent_basis: Consent checkbox plus privacy link; regional rules checked
definitions: {mql: "fit score >= 60 and intent >= 1 high-intent action", sal: "owner accepts within 1 business day", sql: "pain, authority and timeline confirmed in call"}
scoring_model_ref: 50_assets/demand-generation__lead-scoring-model-v1.json
routing_rules: [{when: "score >= 70", to: AE, owner: AE-pool}, {when: "40 <= score < 70", to: SDR-nurture, owner: SDR}, {when: "score < 40 or personal email", to: hold, owner: marketing-ops}]
sla: {hot: 15 minutes (business hours), warm: 4 business hours, default: 1 business day, sal_decision: 1 business day}
nurture_track: NUR-02 (problem-to-solution, 5 touches over 21 days)
expected_rates: [{step: view to submit, rate: 0.20, basis: estimate, date: 2026-12-01}, {step: submit to MQL, rate: 0.55, basis: estimate, date: 2026-12-01}]
owner: Demand lead
review_cadence: 6 weeks
known_issues: ["SLA timer not yet in CRM; manual log until built"]
status: drafted
```

## AI fill prompt
```
Complete a lead funnel record. Ask for the entry source, audience and awareness stage, offer, form fields, consent basis, MQL/SAL/SQL definitions in observable fields, scoring model, routing, SLAs, owner and any measured rates. Mark every unmeasured rate as `estimate`; invent no numbers. Check: offer commitment matches intent; each form field justified; qualification is rule-based; an owner and SLA exist. Output the YAML in the Blank structure and a list of checks passed or failed.
```
