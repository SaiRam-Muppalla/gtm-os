# Audit: GTM operations and scaling (department 10)

Provenance: MCK-AU-010 (22 diagnostic questions across process, governance, tools, resourcing, scaling readiness, continuous improvement; lowest-section maturity rule; findings format). Rescored 0 to 4, regrouped into eight dimensions, data governance and automation readiness added. Read by `gtm-diagnostic`.

## Scope
Assess how GTM work is organised and run: process and intake, ownership and approvals, tools and integration, data and definitions, capacity and allocation, scaling readiness, automation readiness, continuous improvement. Out of scope: performance of individual channels and measurement quality (see `analytics-roi` audit). Time box: 1 to 3 hours. Self-reported answers are accepted and labelled "self-reported"; they cap a score at 2 unless a file or system view confirms them.

## Dimensions

| ID | Dimension | What good looks like | Evidence to request or test | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|---|
| O1 | Process and intake | One documented entry point; the 2 to 3 highest-volume processes documented and followed; rework tracked | Intake channel list; runbooks; sample of 10 recent requests traced start to finish; rework count | Work arrives anywhere; no flow | Informal, person-dependent | Partly documented, often bypassed | Documented, generally followed, edge workarounds | Followed, measured (cycle time, rework), reviewed each quarter |
| O2 | Governance and ownership | Exactly one accountable owner per channel/outcome; approval matrix with fallbacks; compliance built in | RACI; approval log; examples of conflicting approvals; legal review evidence | Nobody sure who decides | Owners known informally | RACI partial; conflicts recur | RACI and approvals documented, fallbacks mostly present | Tiered approvals with SLAs, fallbacks, measured breaches, compliance in the flow |
| O3 | Tools and integration | Stack matches needs; one source of truth per object; integrations monitored | Tool inventory with usage; integration list; count of manual re-entry steps; incident list | Unknown tools | Tools adopted ad hoc; heavy duplication | Overlaps; manual copying; status in many places | Stack reviewed; main integrations work; one system of record per object | Right-sized; monitored integrations; seat/usage reviews; exit tested |
| O4 | Data hygiene and definitions | Field dictionary, lifecycle definitions with SLAs, hygiene runs, change control, consent recorded | CRM field fill rates; duplicate rate; lifecycle sample of 20 records; change log; consent fields | Data unreliable and unowned | Few rules; frequent errors | Some definitions; hygiene occasional; changes uncontrolled | Dictionary and stages defined; periodic hygiene; changes logged | Automated checks block bad data; change control; audit sample passes |
| O5 | Resourcing and capacity | Budget and effort proportional to impact; capacity modelled against volume | Budget split vs impact; capacity model; list of low-value activities; last allocation review date | Never reviewed | Allocated by habit | Reviewed once; no capacity view | Allocation reviewed with impact data; capacity estimated | Quarterly allocation review; capacity model drives hiring and automation decisions |
| O6 | Scaling readiness and onboarding | Operating model reviewed at each growth change; documented onboarding; first-to-break process known | Headcount and budget change in last 12 months vs review dates; onboarding doc; time to productivity | Growth happened with no review | Growth plan unknown | Team grew; model unchanged | Review done after growth; onboarding documented | Reviews are triggered by growth milestones; onboarding measured; load tests of processes |
| O7 | Automation and AI readiness | Tasks scored; tiers and gates set; logs, kill switches, golden-set tests; no ungated contact/spend automation | Automation inventory; permissions list; logs; gate descriptions; test evidence | Unmanaged tools or agents with broad access | Experiments without controls | Some automations with weak or unclear gates | Register exists; gates and logs present; tests partial | Register current; A-tiers enforced; golden sets; incident process; cost vs value tracked |
| O8 | Continuous improvement | Recurring problems captured, root-caused and verified fixed | Improvement records; count of problems recurring more than twice in 6 months; retro notes | No mechanism | Complaints handled ad hoc | Mechanism exists, rarely used | Records kept; root causes used; reviews scheduled | Fixes verified against baseline; failed fixes recorded; learning loop updates standards |

## Red flags
- Any dimension scored 0 or 1.
- A named problem recurring more than twice in six months (unresolved root cause).
- Reliance on one person for approvals or critical process knowledge with no fallback.
- Growth in headcount, budget or markets in the last 12 months with no operating review.
- An activity consuming material resource with unclear value, unaddressed for more than one budget cycle.
- Two tools writing the same field; no system of record for a core object.
- Automation or agents with write access to the CRM or contact tools without a human gate or log.
- No consent record for contacts that are emailed or messaged.
- Requests arriving by three or more channels with no single queue.
- Definitions (lead, MQL, opportunity) differ between marketing and sales.
- Approvals bypassed under time pressure and normalised.

## Maturity levels
Overall level = the lowest dimension score (a serious gap constrains the whole model), as in the source audit.

| Lowest dimension score | Level | Meaning |
|---|---|---|
| 0 or 1 | Ad hoc | Foreseeable operational risk; fix the lowest dimensions before adding anything |
| 2 | Developing | Foundations partly in place; inconsistent application |
| 3 | Established | Functional; not yet resilient to significant growth |
| 4 on all | Advanced | Supports moderate growth without redesign |
| 4 on all and O8 evidence of verified fixes | Leading | Active mechanism keeps the model current |

## Findings format
```markdown
### F-<n> <one-sentence finding>
- Dimension and score: O<k>, <0-4> (verified | self-reported)
- Evidence: <answer, file, system view or example>
- Risk if unaddressed: <specific operational consequence; tie to a known growth event if any>
- Priority: High | Medium | Low (severity x likelihood-soon)
- Fix: <smallest change that removes the cause; owner role; date; procedure reference>
- Success measure and baseline: <metric, current value or "not measured", review date>
```
Order High first; limit High to 3 (default).

## 30/60/90 roadmap skeleton
- Days 1 to 30: fix the single highest-priority finding that can be completed and validated within 30 days (typically one intake point, one RACI for the busiest channel, or one hygiene rule); capture baselines; communicate the reason to the team.
- Days 31 to 60: next one or two priority findings (a resourcing or tooling adjustment; document the highest-volume process; field dictionary v1); run a pilot of the new intake and approval tiers.
- Days 61 to 90: remaining medium findings; automation register with first A2 or A3 pilot; verify the day-30 fix against its baseline; schedule the next audit (default 4 to 6 months, sooner before a planned growth event).

## AI audit prompt
```
You are the gtm-operations auditor. Inputs: current-state map, org chart or team list, tool inventory, RACI or approval records if any, CRM export sample, automation inventory, two recent problem examples. Task: score O1 to O8 on 0 to 4 using the anchors in references/audit.md. Rules: (1) Ask for evidence per dimension; where none, accept self-reported description, label it, cap at 2. (2) Trace at least 10 recent requests or leads end to end and report cycle time, handoffs and rework. (3) Compute field fill rates and duplicate rate from the CRM sample with code; do not estimate. (4) Check every red flag as present, absent or not testable. (5) Overall maturity is the lowest dimension score by the stated rule. (6) Write findings in the findings format, High first, max 10, each fix the simplest that removes the cause, each with a success measure. (7) Build the 30/60/90 plan from High and Medium findings. (8) Never invent evidence, costs, headcount or tool names. Output: scores table, red-flag table, maturity level and reasoning, findings, roadmap, evidence gaps.
```
