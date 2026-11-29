---
id: content-calendar
title: Content calendar (editorial operations record)
kind: template
use_when: A content strategy or POV plan is approved and every piece must be tracked from idea to performance review with owners, dates, repurposing and distribution.
inputs: [content-pillars, pov-briefs, team-capacity, cadence-targets, fixed-dates, backlog]
outputs: [content-calendar-table, capacity-check, dependency-flags]
related: [content-thought-leadership, linkedin-content-engine, campaigns-launches, lead-funnel]
notion_ids: [MCK-TM-006]
---

## Purpose
Single operational record of what is produced, for which pillar and pain, by whom, and when. One row per content asset. Machine-readable so an agent can query status, detect overdue items and schedule distribution. LinkedIn post execution detail lives in `linkedin-content-engine`; this row only tracks it.

## Fields
| Field | Type | Rule |
|---|---|---|
| content_id | string | `CAL-###`, unique, never reused |
| working_title | string | Changes allowed until Approved |
| pillar | enum | One of the confirmed pillar slugs; no pillar means do not schedule |
| icp_pain | string | The specific ICP pain this asset addresses (from the pain map) |
| role_in_system | enum | `anchor` (pillar asset), `derivative` (repurposed), `reactive` (news or commentary), `proof` (case/data) |
| parent_id | string or null | `content_id` of the anchor this derives from; required when role is `derivative` |
| thesis_id | string or null | POV claim this supports (from POV register); null only for non-POV assets |
| funnel_job | enum | `create-demand`, `capture-demand`, `nurture`, `retain` |
| format | enum | post, carousel, article, newsletter, video, podcast, webinar, report, other |
| channel_primary | string | Where it publishes first |
| channels_secondary | list | Planned derivative channels |
| distribution_plan | string | Required before status passes Drafting: who amplifies, seeding groups, employee/partner shares, owned-list send |
| geo_ready | bool | Passes the checklist in `content-thought-leadership/references/ai-search-visibility.md` (only for web-published assets) |
| status | enum | identified, researched, drafted, QA-passed, approved, sent (scheduled or published), verified, completed (reviewed). Pipeline stage names (Idea, Briefed, Drafting, In review, Fact-check) are workflow steps, not status values |
| writer / reviewer / approver | string | Named role; never blank for in-scope items |
| est_hours | number | From capacity table by format |
| draft_due / review_due / publish_date | date | ISO 8601; publish_date must follow review_due |
| cta_goal | string | One measurable goal |
| keyword_or_question | string | The search query or question this answers, if any |
| repurposing_plan | string | Required before publish; list derivative formats and dates |
| claims_to_verify | list | Every statistic or factual claim with source, year, `verified: yes/no` |
| metrics_window | string | When performance is read (default: 14 days social, 30 days web) |
| performance_notes | string | Filled only after data exists |
| approval | enum | Not approved, Approved (with approver and date) |

## Completion rules
1. Create the row at Idea stage; assign `content_id`, pillar, pain, role and format at Briefed.
2. Do not move to Drafting without `distribution_plan` (distribution-first rule).
3. Do not move to Scheduled without `Approved`, claims verified, and `repurposing_plan` filled.
4. Capacity check: sum `est_hours` of items due in a week per owner; if above the owner's stated hours, flag the shortfall and propose cut, defer or reassign. Do not schedule over capacity.
5. Place fixed dates (launches, events) first, then anchors, then derivatives, then reactive slots. Reserve one open reactive slot per week (default).
6. Never fill `performance_notes` with expectations.
7. Review weekly: overdue, blocked, dependency risks (derivative whose anchor is late).

## Blank
```csv
content_id,working_title,pillar,icp_pain,role_in_system,parent_id,thesis_id,funnel_job,format,channel_primary,channels_secondary,distribution_plan,geo_ready,status,writer,reviewer,approver,est_hours,draft_due,review_due,publish_date,cta_goal,keyword_or_question,repurposing_plan,claims_to_verify,metrics_window,performance_notes,approval
```

## Worked example
Illustrative (fictional company "Fernbrook Ledger", finance-automation software):
```csv
CAL-014,Why forecast accuracy is the wrong KPI for finance teams,Close-process modernisation,Month-end close takes too long,anchor,,T-02,create-demand,article,Website blog,"LinkedIn carousel; newsletter; sales one-pager","Founder posts with 3 bullet insights; seed in two peer groups; newsletter lead item; AE shares with 5 open deals",true,Approved,Writer-A,Reviewer-B,Founder,6,2026-12-01,2026-12-03,2026-12-08,Drive newsletter signups,"why is month-end close slow","Carousel 12-09; newsletter 12-10; sales one-pager 12-11","None external; one internal observation to be marked as opinion",30 days,,Approved (Founder 2026-12-04)
CAL-015,Close checklist (derivative),Close-process modernisation,Month-end close takes too long,derivative,CAL-014,T-02,nurture,carousel,LinkedIn,,"Founder posts; reply to every comment in the first hour",false,Drafting,Writer-A,Reviewer-B,Founder,2,2026-12-05,2026-12-07,2026-12-09,Saves and forwards,,"Parent: CAL-014",,14 days,,Not approved
```

## AI fill prompt
```
Complete the content calendar. Use only confirmed pillars, ICP pains, channels, capacity and fixed dates. Ask for the owners' names and weekly hours; never assume. For each idea fill every field; set role_in_system and parent_id for derivatives; require a distribution_plan and repurposing_plan before status Drafting. Run the capacity check per owner per week and flag shortfalls with a concrete resolution (cut, defer, reassign, lower cadence). Leave performance_notes and approval blank. Output a CSV matching the Blank header plus a capacity table (owner, week, hours needed, hours available, flag).
```
