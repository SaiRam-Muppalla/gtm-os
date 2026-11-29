# Governance: operating model, RACI, approvals, SLAs, data hygiene, definitions, capacity

Provenance: ownership, approval and governance questions from MCK-AU-010 and MCK-AG-025; RACI recommendation from MCK-AU-010; scaling approval-tier example from MCK-PB-012. Formal RACI rules, SLAs, field governance, change control and the capacity model are added.

## 1. Operating model design rules
1. Start from outcomes, not departments: list the GTM outcomes (qualified pipeline, closed revenue, retention, expansion, content output, reporting), then assign each one accountable owner.
2. One Accountable per activity. Responsible can be several. Consulted and Informed are listed and kept short.
3. Organise by what scales: channel teams scale with volume per channel; segment or market teams scale with new markets; a small central RevOps function owns data, process and tools once the team passes roughly 8 to 10 people (default trigger; verify with the audit, not by headcount alone).
4. Create a role only when the capacity model shows a bottleneck that simplification and automation cannot remove. State the hire-vs-automate-vs-simplify decision in `capacity-and-allocation.md`.
5. Define fallback for every owner and approver (named deputy, auto-escalation time).
6. Document each of the three highest-volume processes as a one-page runbook a new joiner can follow without help.
7. Keep the operating model file short and versioned. Review at each growth milestone and every two quarters.

## 2. RACI file (format and rules)
```markdown
| Activity / decision | A (one) | R | C | I | Approval tier | SLA | Fallback |
|---|---|---|---|---|---|---|---|
| Campaign brief approval | Head of Marketing | Campaign manager | Sales lead, Finance | RevOps | T2 | 2 working days | Deputy head |
```
Rules: no blank A; no activity with two As; R must be able to do the work; C is two-way and pre-decision, I is one-way post-decision; every metric in `analytics-roi` has an owner role here; AI agents appear as R only inside an automation register entry with a human A.

Default activity list to start from: intake triage; strategy and budget; campaign brief, creative, claims/legal review; publish; lead routing; lead qualification; opportunity creation; pipeline forecast; CRM field changes; tool purchases; data pulls and reporting; executive report; incident handling (wrong send, data leak, broken tracking); agent runs.

## 3. Approval tiers (default; tune to client risk)

| Tier | Scope | Approver | Speed | Examples |
|---|---|---|---|---|
| T0 auto | Reversible, internal, low spend, within a pre-approved template | None (logged) | Immediate | Internal report refresh, updating a dashboard, renaming a campaign |
| T1 channel lead | Routine output on approved messaging | Channel lead | 1 working day | Standard post, email within an approved sequence |
| T2 function head | New message, new audience, new asset type, spend inside budget | Head of function | 2 working days | New campaign, landing page, new nurture |
| T3 executive | Brand-defining, regulated claims, new market, spend above budget, any irreversible or external legal commitment | CEO/CFO or legal | 5 working days | Market entry, pricing claims, partnership announcements |
| T-data | Any change to personal data handling, consent, retention or sharing | Data owner plus legal as needed | Per policy | New enrichment vendor, new tool receiving contact data |
Rules: autonomous agents cap at T0 and T1 per the autonomy tiers in `automation-and-agents.md`; each approver has a deputy and an auto-escalation after the SLA lapses; approvals are recorded in `00_engagement/approvals.md`; the cost of each tier (days of delay) is stated before adding one.

## 4. Service levels between teams (starting values, calibrate with data)
- Inbound lead response (first human touch): set a target in minutes by lead type; measure median and 90th percentile; default targets are proposals, not norms.
- Marketing to sales handoff: lead accepted or rejected with a coded reason within 1 working day (default).
- Sales feedback loop: every rejected lead and every closed-lost opportunity carries a reason code within 2 working days.
- Content or campaign request to first draft: set per request type; publish the queue age.
- Data request to answer: standard pulls within 1 working day; new analysis within 5 (default).
- Incidents: acknowledge in 1 hour during business hours; containment plan same day; post-incident record within 3 working days.
Report breaches weekly; two breaches of the same SLA in 4 weeks triggers a root cause analysis (P3).

## 5. Data hygiene and field governance

### 5.1 Field dictionary entry
```yaml
object: Lead | Contact | Account | Opportunity | Campaign | Activity
field: lead_source_original
type: picklist
values: [paid_search, paid_social, organic_search, content, email, event, referral, partner, outbound, community, direct, other]
required_at: lead creation
set_by: system on creation (never editable after)
validation: not null; value in list; "other" requires free-text detail
owner_role: RevOps
used_by: [attribution, routing, scorecard]
sensitivity: low
source_of_truth: crm
change_policy: T2 + RevOps review + test + log
```
Required core fields: original source, latest source, campaign ID, created date, lifecycle stage and timestamp for every stage change, owner, ICP-fit score or tier, disqualification reason, opportunity amount, close date, loss reason, consent status and basis.

### 5.2 Hygiene rules (default)
- Dedupe on a stable key (normalised email or domain plus company), with a documented merge rule (oldest created date wins for original source; newest for contact details).
- Normalise country, industry, company size using picklists; ban free text where reporting needs a category.
- Lifecycle timestamps are write-once per stage; backward moves require a reason code.
- Enrichment: append only to empty fields unless overwrite is approved; record provider and date; enrichment vendors need T-data approval.
- Decay: stale contact policy (bounce, no engagement window) with suppression rather than deletion where consent history is needed.
- Consent: store basis and timestamp; honour opt-out across all tools; retention schedule per data category.
- Monthly hygiene run (`[CODE]`): duplicates, null required fields, orphan contacts, stage-date inversions, UTM coverage, picklist drift; output counts and owners; failing a hard rule blocks the reporting run.

### 5.3 Lifecycle stages (definition template)
```markdown
| Stage | Entry criteria (testable) | Exit criteria | Owner | SLA | Reporting timestamp field |
|---|---|---|---|---|---|
| Lead | ... | ... | Marketing | ... | lead_created_at |
| MQL | ICP tier at or above X AND intent score at or above Y (from icp-fit-scoring and intent-signal-scoring) | accepted or rejected with code | Marketing | ... | mql_at |
| SAL | ... | ... | Sales | ... | sal_at |
| Opportunity | amount, close date, next step | won or lost with reason | Sales | ... | opp_created_at |
```
Every entry criterion must be computable from fields; no "when it feels qualified".

## 6. Definitions governance and change control
- `analytics-roi` owns metric definitions; this skill owns field and stage definitions. Both are versioned; one changelog per file.
- Change request flow: request (what, why, who is affected) -> impact check (which reports, automations, scores use it) -> test in a sandbox or on a copy -> approve at the tier -> release with date -> restate affected history or mark the break -> log.
- Freeze windows: no definition changes in the last week of a reporting period (default).
- Quarterly review: remove unused fields; confirm owners; sample 20 records against definitions (default).

## 7. Capacity planning model ([CODE])
Inputs: roles with FTE, weekly hours, non-GTM share; workload drivers with weekly volume and minutes per unit per role; utilisation ceiling (default 0.75, leave room for rework and variance); growth factors per driver by milestone.
Method: demand hours = volume x minutes per unit / 60 per role; available = FTE x hours x (1 - non-GTM share); utilisation = demand / available; FTE needed at ceiling = demand / (hours x (1 - non-GTM share) x ceiling). Time per unit must come from a time-study or system timestamps; if guessed, label Inferred and show a range.
Decision order when a role exceeds the ceiling: (1) remove or batch the work; (2) simplify or template it; (3) automate the task under `automation-and-agents.md` gates; (4) reassign; (5) hire or contract. Record the order followed.

Reference implementation (save as `30_analysis/gtm-operations__capacity-model.py`; run with `python3 -I`):

```python
import json, sys
# roles: {role: {"fte": float, "hours_per_fte_week": 40, "non_gtm_share": 0.15}}
# drivers: {driver: {"volume_per_week": n, "tasks": [{"role": r, "minutes_per_unit": m}]}}
def capacity(roles, drivers, ceiling=0.75):
    demand = {r: 0.0 for r in roles}
    for d, spec in drivers.items():
        for t in spec["tasks"]:
            demand[t["role"]] += spec["volume_per_week"] * t["minutes_per_unit"] / 60
    out = {}
    for r, spec in roles.items():
        avail = spec["fte"] * spec.get("hours_per_fte_week", 40) * (1 - spec.get("non_gtm_share", 0.0))
        util = demand[r] / avail if avail else None
        out[r] = {"demand_hours": round(demand[r], 1), "available_hours": round(avail, 1),
                  "utilisation": None if util is None else round(util, 2),
                  "over_ceiling": util is not None and util > ceiling,
                  "hours_gap_to_ceiling": round(max(0, demand[r] - avail * ceiling), 1),
                  "fte_needed_at_ceiling": round(demand[r] / (spec.get("hours_per_fte_week", 40) * (1 - spec.get("non_gtm_share", 0.0)) * ceiling), 2)}
    return out
def scale(drivers, factor_by_driver):
    return {d: {**s, "volume_per_week": s["volume_per_week"] * factor_by_driver.get(d, 1.0)} for d, s in drivers.items()}
```
Run the model for current volume and for each growth milestone; output a table role x milestone with utilisation and FTE needed; mark the first role to exceed the ceiling and the trigger volume.

## 8. Onboarding standard
A new joiner gets within week 1: the operating model, RACI, runbooks for their role, tool access list with owners, definitions links, approval matrix, escalation paths. Time to first independent output is tracked as a success metric.
