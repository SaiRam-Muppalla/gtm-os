---
id: campaign-plan
title: Campaign plan
kind: template
use_when: Record one bounded multi-channel campaign or launch in a single standard document that briefs every channel from one source.
inputs: [objective, audience, message, tier, channels, budget, dates, owners]
outputs: [campaign plan, asset list, UTM plan, readiness checklist, monitoring plan]
related: [campaigns-launches, experiment-brief, messaging-architecture, content-calendar, kpi-scorecard]
notion_ids: [MCK-TM-007, MCK-WF-010]
---

# Campaign plan

## Purpose
One document per campaign. Every channel owner, the approver and the measurement owner work from it. Saved to `40_strategy/campaigns-launches__campaign-plan-<slug>.md`.

## Fields
| Field | Type | Rule |
|---|---|---|
| campaign_id | slug | `<yyyy>-<nn>-<short-name>`; reused in UTMs |
| name, owner, approver | text | Owner is a role or named person with authority over sequence and budget shape; approver signs spend and publish |
| launch_tier | T1 / T2 / T3 | Set by `campaigns-launches/references/launch-tiers.md` scoring |
| objective | one sentence | Specific, measurable, dated: verb, quantity, window |
| primary_metric | one metric | Numerator, denominator, source, attribution rule |
| supporting_indicators | 1-2 metrics | Leading indicators only |
| guardrails | 1-3 metrics + limits | Unsubscribe, complaint, refund, lead quality, brand-safety incidents |
| audience | segment + relationship | New, customer, lapsed; size source or "unknown" |
| single_message | text | One proposition, one proof, one call to action, reused in every channel |
| proof_points | list | Each with source file or "needs evidence" |
| channel_roles | table | Channel, role (reach / consideration / capture / convert / retain), asset types, owner, lead time days |
| budget_total, budget_shape | number + phases | Phase weights as fractions summing to one; spend lines flagged `needs approval` |
| timeline | table | Backward from fixed date; production, review, legal, platform lead times as named rows |
| dependencies | list | Each with owner and due date or "not yet confirmed, decide by <date>" |
| risks | table | Risk, likelihood, impact, mitigation, trigger |
| decision_rules | list | Scale / pause / adjust thresholds written before launch |
| monitoring | cadence | What, how often, who sees it |
| utm_plan | table | See `campaigns-launches` P7 |
| asset_list | table | See `campaigns-launches` P6 |
| readiness_checklist | checklist | Tier checklist, all items closed or waived with reason |
| closeout_date | date | At most 14 days after end |

## Completion rules
- Fill in order: objective, audience, message, channel roles, timeline, budget, rest. Never choose channels before the message exists.
- No blank fields. Unknown means "not yet confirmed, decide by <date>, owner <role>".
- Any spend line without a recorded approval is marked `needs approval` and stays unspent.
- Numbers need a source or the label `assumption`.

## Blank
```markdown
# Campaign plan: <name>   (id: <campaign_id>)   Tier: <T1|T2|T3>
Owner: | Approver: | Launch: | End: | Close-out: 
## Objective (one sentence)
## Metrics: primary | supporting | guardrails (with limits)
## Audience and relationship
## Single message: proposition | proof | call to action
## Channel roles
| Channel | Role | Assets | Owner | Lead time (days) |
## Timeline (backward from fixed date)
| Stage | Start | End | Owner | Depends on |
## Budget: total | shape by phase | lines needing approval
## Dependencies | Risks | Decision rules
## Monitoring cadence
## UTM plan | Asset list | Readiness checklist
```

## Worked example
Illustrative (fictional company "Orchard Ledger", a small-business invoicing tool):
- campaign_id: 2026-04-recurring-invoices; tier T2; owner: Head of Marketing (role); approver: founder.
- Objective: "Get 300 existing free-plan accounts to activate recurring invoices within six weeks of launch."
- Primary metric: accounts with at least one recurring invoice sent / free-plan accounts emailed, first-touch from this campaign.
- Guardrail: unsubscribe rate per send, limit set by the client; support tickets tagged "recurring".
- Single message: "Send the same invoice every month without touching it." Proof: product demo recording (needs evidence: customer quote not yet supplied).
- Channel roles: email (convert), in-app banner (capture), blog and help-centre page (consideration, organic), paid social (not used; deferred, no approved budget).
- Budget shape: 0.5 launch weeks, 0.3 weeks two to three, 0.2 sustain; no paid lines.

## AI fill prompt
```text
Fill the campaign-plan template from the engagement files at <paths>. Order: objective, audience, message, channel roles, timeline (backward from <date>), budget, risks, rules. Ask once, in one numbered round with a recommended answer each, for any missing required field. Never invent audience sizes, benchmarks or proof points; mark them "assumption" or "needs evidence". Mark every spend line "needs approval". Save to 40_strategy/campaigns-launches__campaign-plan-<slug>.md.
```
