# RACI and role map

Load when assigning roles for a workstream type, or deciding who decides. R = does the work, A = accountable (one per row), C = consulted before, I = informed after. The Manager is the main session. The Approver is the human named in the profile (default: the requesting user).

## Role map
| Team role | Agent file | Never does |
|---|---|---|
| Manager | main session | grades its own agents' drafts without QA; sends without G5 |
| Market Intelligence (MI) | `agents/market-intel-analyst.md` | scores people; writes outreach copy |
| Customer Insights (CI) | `agents/customer-insights-analyst.md` | contacts customers; invents quotes |
| Strategist (STR) | `agents/gtm-strategist.md` | executes outreach; overrides the Manager's log |
| Prospector (PRO) | `agents/prospector.md` | scores or tiers its own rows; drives the browser as a subagent |
| Qualifier (QUA) | `agents/qualification-analyst.md` | finds new rows; edits raw rows |
| Copywriter (COP) | `agents/copywriter.md` | sends; approves own drafts |
| Content Strategist (CON) | `agents/content-strategist.md` | publishes or schedules; invents stories |
| RevOps (REV) | `agents/revops-analyst.md` | edits log lines; sends |
| QA Red Team (QA) | `agents/qa-red-team.md` | edits the artifact; sees drafting reasoning |
| Sales Strategist (SAL) | `agents/sales-strategist.md` | contacts prospects; commits price or terms |

## Default RACI: prospecting and outreach
| Stage | Mgr | MI | CI | STR | PRO | QUA | COP | QA | REV | Approver |
|---|---|---|---|---|---|---|---|---|---|---|
| Brief, G0 and plan | A/R | C | C | C | C | C | C | I | I | C |
| Market intel (G1) | A | R | C | C | I | C | C | I | I | I |
| ICP and criteria | A | C | R | C | C | C | C | I | I | I |
| Prospect list (G2) | A | C | I | I | R | I | I | I | I | I |
| Qualification (G3) | A | C | C | C | C | R | I | C | I | I |
| Messaging (G4) | A | C | C | C | I | C | R | C | I | I |
| QA and compliance (G4) | A | I | I | I | I | I | C | R | I | I |
| Approval (G5) | R | I | I | C | I | I | I | I | I | A |
| Execution and log (G6) | A/R | I | I | I | I | I | I | I | C | I |
| Verify and retro (G7) | A | C | C | R | C | C | C | C | R | I |
Where two Rs appear (retro) REV writes the numbers and STR writes the changes.

## Overrides per workstream
| Workstream | Add or change | Drop |
|---|---|---|
| Market research | STR is R for the recommendation; QA is R for claim verification of every cited source; CI is R for buyer evidence | PRO, QUA (unless scoring accounts), COP, execution |
| Content sprint | CON is R for analysis, plan and drafts (two independent writer instances, then a judge: STR or Manager); QA is R for fact-check against analytics and sources; REV is R for measurement; Manager schedules after G5 | PRO, QUA, MI (unless a topic scan is needed) |
| Partner hunt | MI is R for the ecosystem map; QUA scores partners with the partner scorecard; SAL is R for deal structure and terms (draft only); COP drafts first-touch | CON |
| ABM | CI is R for buying committees; SAL is C on account plans and R for account plans; PRO builds committee lists; COP writes per-account messages | broad keyword search stage |
| Sales support (warm opportunities) | SAL is R and A for plans; Manager is A for sending; QA checks proposals | PRO, MI unless competitive intel is needed |

## Decision rights
| Decision | Decides | Consults | Logged in |
|---|---|---|---|
| Objective, success metric | Approver | Manager, STR | `brief.md` |
| Segment or beachhead priority | Manager | STR, MI, CI | `decisions.md` |
| Scorecard weights and thresholds | Manager | STR, QUA | `multi-agent-team__scorecard-config.json` |
| Role conflict (evidence disagrees) | Manager | STR recommends | `decisions.md` |
| QA outcome after round 2 | Manager | QA | `decisions.md` |
| Borderline exclusion | Approver | Manager | `approvals.md` |
| Any contact, publish, spend | Approver | Manager | `approvals.md` |
| Use of a Premium feature | Approver, with a separate second confirmation | none | `approvals.md` |
| Stop on a platform limit | Manager | none; report | `status.md` |

## Escalation
1. Agent returns `NEEDS_CONTEXT` or `BLOCKED`: the Manager tries to resolve from the data room, then a legitimate alternative.
2. Unresolved and it changes outcome, audience, cost or authorisation: one consolidated question to the Approver with a recommended answer.
3. Everything else is the Manager's call, logged.
