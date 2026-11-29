---
id: lifecycle-program
title: Lifecycle program
kind: template
use_when: Record the stage structure, triggers, messages, transitions and measures of a lifecycle communication programme for one segment.
inputs: [segment, lifecycle stages, trigger data inventory, channels, constraints, goal metric]
outputs: [stage table, trigger inventory, transition rules, message drafts, measurement plan, build order]
related: [conversion-retention, customer-journey-mapping, experiment-brief, campaign-plan, outbound-sequences]
notion_ids: [MCK-WF-015, MCK-AG-022]
---

# Lifecycle program

## Purpose
Specify behaviour-triggered communication from sign-up or first purchase through activation, habit, renewal, expansion, at-risk, win-back and advocacy, with explicit entry and exit events, suppression rules and one metric per stage. Saved to `40_strategy/conversion-retention__lifecycle-program-<segment>.md`; message drafts to `50_assets/`.

## Fields
| Field | Type | Rule |
|---|---|---|
| segment, product, goal_metric | text | One segment per program |
| stages | table | name, entry event, exit event, objective, primary metric |
| trigger_inventory | table | event, source system, available (yes/no), freshness, owner; gaps flagged |
| messages | table | stage, trigger or fallback timing, channel, theme, call to action, suppression, success metric, draft path |
| transitions | table | from, to, event or threshold; escalation for at-risk (different channel, offer or sender) |
| frequency_caps | numbers | Per user per week; client-set |
| compliance | list | Consent basis per channel, unsubscribe, sender identity, regional rules to verify with counsel; no message sends without consent record |
| measurement | table | Stage metric, rollup to retention or growth metric, review cadence |
| holdout | rule | A random holdout group that receives no program messages, to estimate incrementality |
| build_order | list | Stage order with reason tied to goal metric |
| approvals | list | Copy approval, send approval, sender identity approval |

## Completion rules
- Every stage has an entry and an exit event observable in data; otherwise label it `calendar fallback` and list the data gap.
- Every upsell or cross-sell message names the usage signal that justifies it; time elapsed alone is rejected.
- Every message has a suppression rule (already converted, open support ticket, recently contacted, unsubscribed).
- No benchmark rates appear; targets come from the client's own history or are labelled `baseline to be measured`.

## Blank
```markdown
# Lifecycle program: <segment> x <product>   Goal metric:
## Stages
| Stage | Entry event | Exit event | Objective | Primary metric |
## Trigger inventory
| Event | Source | Available | Freshness | Owner | Gap |
## Messages
| Stage | Trigger/fallback | Channel | Theme | CTA | Suppression | Metric | Draft |
## Transitions and escalation | Frequency caps | Compliance | Holdout | Measurement | Build order | Approvals
```

## Worked example
Illustrative (fictional "Kestrel Notes", a team note-taking app). Stage Onboard: entry = workspace created; exit = three teammates invited; trigger = no invite by day two (event-based); channel = email plus in-app checklist; metric = invite completion; suppression = already invited, ticket open. Stage Habit: entry = invite completion; exit = four consecutive active weeks; no upsell. Stage Expand: trigger = workspace reaches the free-plan limit twice (usage signal), message offers the next plan; suppression = billing contact unresolved. At-risk: entry = no login for the client-defined number of days; escalation = switch from email to a sender who is the account owner. Holdout: a random slice of new workspaces gets no program messages for the first month.

## AI fill prompt
```text
Draft the lifecycle program from the journey map at <path> and the event inventory at <path>. Define stages with observable entry/exit events; mark any stage without behavioural data "calendar fallback". For each stage write message drafts (subject, preview, body, CTA) in the client's voice from profiles/, include suppression rules and a holdout. Justify every upsell with a usage signal. Do not send anything; submit drafts for [APPROVAL] and log status "drafted".
```
