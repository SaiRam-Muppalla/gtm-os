---
id: engagement-charter
title: Engagement charter
kind: template
use_when: Phase 0 of every GTM engagement, to fix the objective, metrics, scope, constraints, approver and rules before diagnosis starts.
inputs: [client ask, client profile, question-round answers, prior engagement state]
outputs: [engagement charter, key question, success metrics, approval rules]
related: [engagement-lifecycle, workplan, hypothesis-tracker, steerco-update, decision-memo, gtm-diagnostic]
notion_ids: []
---

## Purpose
A one-to-two-page contract between the client and the agent team: what winning means, how it is measured, what is in and out of scope, the rules of action, who approves what, and when the engagement stops. Every later artifact points back to it. Change it only through change control.

## Fields

| Field | Type | Rule |
|---|---|---|
| Engagement slug | string | Lowercase-hyphen; matches `workspace/<slug>/`. |
| Client | string | Company name. No private individuals' names; use roles. |
| Version and date | string | `v<major>.<minor>`, YYYY-MM-DD. Bump on every approved change. |
| Status | enum | `drafted` (assumptions open) or `approved` (approver said yes). |
| Engagement type | enum | Full GTM build, launch, pipeline rescue, repositioning, market entry, ops scale-up, LinkedIn growth, outbound program. |
| Ask (verbatim) | text | The client's own words, unedited. |
| Objective | sentence | An outcome, not an activity: metric, target, date. |
| Key question | sentence | "What must <client> do to move <metric> from <baseline> to <target> by <date>, within <constraints>?" |
| Primary metric | object | Definition, baseline (or "measure in week 1"), target (or a scenario target labelled "scenario, assumption A-n, confirm at EG2"), date, source system, owner role. Exactly one. |
| Leading metrics | list (2–4) | Each moves within a sprint; same fields as the primary metric. |
| Guardrails | list (1–2) | Each with a breach threshold that pauses the related action. |
| Scope in | list | Workstreams, segments, channels, markets in scope. |
| Scope out | list (≥ 1) | What will not be done. Prevents silent scope creep. |
| Constraints | object | Cash budget; client hours per week; channels allowed and forbidden; platform tiers (free by default); brand and voice rules; compliance rules the client confirmed; data access. |
| Horizon and milestones | object | Start, end, and day 10 / 30 / 60 / 90 milestones. |
| Stakeholders | table | Role, RACI per decision, contact channel. Roles only. |
| Approver | role | One person for contact, publish and spend. |
| Pre-authorized actions | list | Default: none. Any entry names the exact action class, limit and expiry. |
| Cadence | object | Stand-up rule, sprint length and day, steerco day and fortnight start. |
| Assumptions | list | ID, statement, why it matters, how and when it will be tested, owner. Mirrored in `00_engagement/assumptions.md`. |
| Top risks | list (≤ 5) | ID, risk, impact, likelihood, mitigation. Mirrored in the RAID log. |
| Engagement kill criteria | list | The conditions under which the engagement stops or is re-scoped. |
| Done definition | text | The observable state that closes the engagement. |

## Completion rules
1. Fill from the profile, data room and research first. Queue what remains in `00_engagement/question-queue.md`; the orchestrator asks it in one numbered round (at most 10) with recommended answers on scope and authorization items.
2. Every field is either confirmed or marked `[ASSUMPTION A-<n>]`. No blank fields.
3. Targets come from the client or are derived from the client's revenue goal with the maths shown. With neither, write a low/base/high sensitivity table and label any target "scenario, assumption A-n, confirm at EG2". Never invent a target or a baseline, and never stop for a missing one.
4. Write "measure in week 1" for any unknown baseline and add the item to the data request.
5. Pre-authorized actions stay empty unless the approver lists them explicitly. An approved charter does not approve any individual contact, post or spend.
6. Keep it to 2 pages. Detail belongs in the workplan.
7. Status becomes `confirmed` only on the approver's explicit yes, logged in `00_engagement/decisions.md`.

## Blank
```markdown
# Engagement charter: <client> — <engagement type>
Slug: <slug> · Version: v1.0 · Date: <YYYY-MM-DD> · Status: drafted | approved

**Ask (verbatim):** "<...>"
**Objective:** <metric> from <baseline> to <target> by <date>.
**Key question:** What must <client> do to <objective>, within <constraints>?

## Success metrics
| Type | Metric | Definition | Baseline | Target | Date | Source | Owner |
| Primary | | | | | | | |
| Leading | | | | | | | |
| Guardrail | | | breach at: | | | | |

## Scope
In: <...>
Out: <...>

## Constraints
Budget: <cash> · Client time: <hours/week> · Channels allowed: <...> · Forbidden: <...>
Platform tiers: free only (no paid feature is proposed by an agent) · Brand/voice: <profile section> · Compliance: <rules confirmed by client> · Data access: <systems, read-only>

## Horizon
Start <date> · Day 10 <milestone> · Day 30 <milestone> · Day 60 <milestone> · Day 90 <milestone> · End <date>

## People and decisions
| Role | Scope/objective | Strategy option | Lists and text | Publishing | Spend |
Approver (contact, publish, spend): <role>
Pre-authorized actions: none

## Cadence
Stand-up: daily, client messaged only for decisions or blockers · Sprint: <n> days, review on <day> · Steerco: every 2 weeks on <day>

## Assumptions
| ID | Assumption | Why it matters | Test and date | Owner |

## Top risks
| ID | Risk | Impact | Likelihood | Mitigation |

## Kill criteria
- <...>

## Done definition
<...>
```

## Worked example
Illustrative. "Quenby Analytics" is a fictional B2B SaaS company; every figure below is invented.

```markdown
# Engagement charter: Quenby Analytics — Pipeline rescue
Slug: quenby-pipeline-rescue · Version: v1.0 · Date: 2026-12-01 · Status: confirmed

**Ask (verbatim):** "Our pipeline is dry and we have a board meeting in February."
**Objective:** qualified pipeline created per week from 2 to 5 opportunities by 2027-01-31.
**Key question:** What must Quenby do to create 5 qualified opportunities a week by 2027-01-31, with no new hires and no paid media?

## Success metrics
| Type | Metric | Definition | Baseline | Target | Date | Source | Owner |
| Primary | Qualified opps per week | Opportunity passing stage-2 exit criteria | 2 (self-reported) | 5 | 2027-01-31 | CRM | Head of Sales |
| Leading | Meetings held with Tier A accounts | Held, not booked | measure in week 1 | 8/week | 2027-01-15 | CRM | revops-analyst |
| Guardrail | ICP-fit share of new opps | Opps meeting ICP must-haves | measure in week 1 | breach below 0.7 | weekly | CRM | revops-analyst |

## Scope
In: outbound to two segments; open-opportunity acceleration; funnel tracking.
Out: paid media; website redesign; pricing changes.

## Constraints
Budget: no new cash · Client time: 3 hours/week · Channels allowed: email, LinkedIn (free tier) · Forbidden: purchased contact lists
Approver: VP Revenue · Pre-authorized actions: none

## Kill criteria
- If Tier A meetings stay below 4/week after 3 weeks of approved sends, stop outbound and re-diagnose.

## Done definition
Five qualified opportunities a week for two consecutive weeks, with the runbook handed to the client team.
```

## AI fill prompt
```text
Fill the engagement charter template for {client}.
Sources, in order: the client profile at {profile_path}, the data room at {workspace_path}, the client's ask "{ask}", and the question-round answers {answers_or_none}.
Rules:
- Fill every field. Where a value is not confirmed, write a recommended value and tag it [ASSUMPTION A-n], and add it to the Assumptions table with how and when it will be tested.
- Never invent a baseline, target, budget, statistic or stakeholder name. Unknown baselines become "measure in week 1". Targets come from the client or are derived from their revenue goal with the maths shown.
- Exactly one primary metric and one approver role. At least one Scope-out item. Pre-authorized actions = none unless the approver listed them.
- Keep the charter within 2 pages; US spelling; no hype.
Then list the questions still needing the client, as one numbered round of at most 10, each with a recommended answer worded so "yes" accepts it.
```
