---
title: GTM strategy playbooks
---

# Playbooks: GTM Strategy & Growth Planning

Source mapping: MCK-PB-001 (strategy from scratch), MCK-PB-002 (90-day sprint), MCK-WF-001, MCK-WF-002, MCK-WF-017. Owners are agent roles from `agents/` or the named human. Timelines are defaults.

## PB1. Build a GTM strategy from scratch (2 to 4 weeks; 1 week compressed)
| Phase | Days | Steps | Owner | Gate | Failure point |
|---|---|---|---|---|---|
| 0 Intake | 1 to 2 | SKILL P1: goals, baselines, assumptions, one numbered question round | `gtm-strategist` | Goals and sign-off authority confirmed | Starting analysis without goals |
| 1 Structure | 3 to 7 | P2: MECE segments, lead hypothesis; request research from `market-intelligence`, `customer-research` | `gtm-strategist`, `market-intel-analyst`, `customer-insights-analyst` | Overlap and gap tests passed; hypothesis has kill criterion | Segments that overlap; hypothesis that cannot fail |
| 2 Choose | 8 to 14 | P3 beachhead, P4 motion, positioning hand-off | `gtm-strategist` | Decision memo with rejected alternatives; client confirms target market before objectives | Picking the easiest-to-describe segment |
| 3 Commit | 15 to 21 | P5 objectives and KPI tree, P6 opportunity ranking, stop list | `gtm-strategist` | Zero orphan KPIs; at least one explicit "will not do" | Objectives that restate ambition |
| 4 Document | 22 to 28 | P7 compile, red-team the load-bearing claims, client review, sign-off | `gtm-strategist`, `qa-red-team` | Sign-off recorded in `approvals.md` | Strategy rewritten informally by campaign owners |
Compressed (1 week): run phases 0 to 4 in sequence with a single decision-maker; keep every gate; reduce research to the evidence the client already holds and label the document `DRAFT-LOW-EVIDENCE`.
Success metrics: one signed strategy file exists; two people independently state target segment and reason in one sentence; later activity traces to a stated priority. Review the strategy every quarter and fully every 12 months (defaults).

## PB2. 90-day growth sprint
### Calendar (days)
| Days | Phase | Required outputs |
|---|---|---|
| 1 to 7 | Set-up | Goal confirmed; tracker live; baselines captured or "establish" tasks scheduled; owners confirmed; assets and access list; kickoff approval |
| 8 to 44 | Execute phase one | Weekly review each week; initiative milestones; first leading-KPI readings by day 14 |
| 45 | Midpoint review | Re-score backlog; re-forecast ranges; reallocation decisions; contingency decision; hypothesis log update |
| 46 to 83 | Execute phase two | Weekly review; scale winners, fix or stop laggards per pre-set criteria |
| 84 to 90 | Consolidate | No new initiatives; results; lessons; continue, scale or stop per initiative; next-sprint candidates |

### Weekly review agenda (30 minutes equivalent; the agent prepares everything before the review)
1. KPI table: actual, weekly target, variance, trend (3-week).
2. Milestones: due, done, slipped, reason.
3. RAG status per initiative (rules below).
4. Decision menu per Amber or Red item: continue, fix (name the fix and date), reallocate, stop.
5. Risks and triggers fired.
6. Next week's top 3 actions with owners.
### RAG rules (defaults)
| Status | Rule |
|---|---|
| Green | Leading KPI at or above weekly target range floor; no milestone slipped more than 3 days |
| Amber | Leading KPI below floor for 1 week, or a milestone slipped 4 to 7 days |
| Red | Leading KPI below floor for 2 consecutive weeks, or a milestone slipped more than 7 days, or kill criterion met |
Red triggers a mandatory decision in that review: fix with a dated test, reallocate, or stop. Do not carry a Red item unchanged.
### Sprint rules
- Maximum 3 initiatives (default). A fourth enters only when one is stopped, with approval.
- Set kill and scale criteria on day 1 per initiative, e.g. "scale if the leading KPI holds above its base target for 3 straight weeks; stop if below its low target at day 45".
- Midpoint is a real decision: at least one reallocation, scope cut or explicit "no change because evidence X".
- Close-out compares actual to goal range, explains the gap with evidence, and records learnings for `learning-loop.md`.
- Success metrics: goal met or gap explained with evidence; every initiative has a documented result; weekly cadence held; day-90 decisions recorded.

## PB3. Motion playbooks (first 90 days after P4)
| Motion | Days 1 to 30 | Days 31 to 60 | Days 61 to 90 | Kill or switch signal (set thresholds from client baselines) |
|---|---|---|---|---|
| Sales-led | Name 50 target accounts; define qualification criteria; script discovery; founder or rep runs first conversations (approval for outreach via `outbound-sequences`) | Run pipeline reviews; log objections; refine pitch and proof | Repeatable playbook draft; first win and loss analysis | Opportunity-to-win and cycle length miss the runway model for 2 reviews |
| Product-led | Map activation event; instrument signup to activation; fix the first-session path | Run onboarding experiments (`experiment-design`); add upgrade trigger | Pricing and packaging test; qualify sales-assist leads | Activation below the kill threshold after 6 weeks of fixes: consider assisted onboarding |
| Partner-led | Shortlist 10 partners with a stated mutual benefit; design a one-page offer; approach first 3 (approval) | Co-create assets; track partner-sourced pipeline | Decide scale or stop by partner on evidence | No partner-sourced opportunity by day 60 |
| Community-led | Pick one niche and one home channel; publish a point of view series with a real contributor (`content-thought-leadership`) | Host recurring sessions; record member questions as research | Convert engaged members via a defined next step | Engagement without any qualified conversation by day 75: add a direct conversion path |
| Hybrid | Run the primary motion as above; instrument the second | Test the second on a small slice | Decide sequencing; set switch trigger | The second motion drains more than its budget cap without leading KPIs moving |
Detail for each channel lives in the owning skills; this table sets sequencing and stop criteria only.

## PB4. Budget model script
Run with `[CODE]` (`python3 -I budget_model.py input.json > budget-model.json`). Input fields are in the docstring. It validates inputs (every cost per outcome must be > 0), allocates floors first, then proportional to priority × expected_return with a per-line cap (`max_share`, default `max_line_share`; overflow is re-weighted only among lines still under their cap, and what no line can take goes to contingency), forecasts low, base and high outcomes per line from cost-per-outcome ranges, rebuilds the plan for the scenario budgets, and exits non-zero if the totals do not reconcile. Never hand-edit totals; change inputs and re-run. Save the script to `60_execution/gtm-strategy__budget_model.py` for reproducibility.
```python
#!/usr/bin/env python3
"""Budget model: fixed -> discretionary -> contingency -> capped weighted allocation -> range forecast -> scenarios.
Usage: python3 -I budget_model.py input.json > budget-model.json
Input JSON: {"currency":"INR","period":"Q1","total":1000000,"fixed":[{"name":"Tools","amount":100000}],
 "contingency_rate":0.10,"max_line_share":0.40,
 "lines":[{"name":"x","horizon":"H1","priority":1-5,"expected_return":1-5,"floor":0,"max_share":0.35,
           "cost_per_outcome_low":a,"cost_per_outcome_high":b,"outcome":"qualified leads","evidence":"historical|assumption"}],
 "scenario_budget_deltas":[-0.2,0.2]}
max_share (per line, optional) is a fraction of the allocatable pool and overrides max_line_share (default 0.40) for that line.
Allocation: floors first; the rest in proportion to priority x expected_return; a line that would pass its cap is fixed at the cap and
its overflow is re-weighted only among the lines still under their cap; whatever no line can take goes to contingency.
Validation (exit non-zero): costs must be > 0 and low <= high; priority and expected_return > 0; shares in (0,1]; floor <= cap."""
import json, sys

def die(msg):
    raise SystemExit("INPUT ERROR: " + msg)

def validate(cfg):
    if not cfg.get("lines"): die("no lines")
    if not 0 <= cfg.get("contingency_rate", 0) < 1: die("contingency_rate must be in [0,1)")
    if cfg["total"] <= 0: die("total must be > 0")
    if any(f["amount"] < 0 for f in cfg.get("fixed", [])): die("fixed amounts must be >= 0")
    names = [l["name"] for l in cfg["lines"]]
    if len(set(names)) != len(names): die("duplicate line names")
    dm = cfg.get("max_line_share", 0.4)
    if not 0 < dm <= 1: die("max_line_share must be in (0,1]")
    for l in cfg["lines"]:
        n = l["name"]
        lo, hi = l.get("cost_per_outcome_low"), l.get("cost_per_outcome_high")
        if not (isinstance(lo, (int, float)) and isinstance(hi, (int, float)) and lo > 0 and hi > 0):
            die(f"{n}: cost_per_outcome_low and cost_per_outcome_high must be numbers > 0")
        if lo > hi: die(f"{n}: cost_per_outcome_low {lo} exceeds high {hi}")
        if l["priority"] <= 0 or l["expected_return"] <= 0: die(f"{n}: priority and expected_return must be > 0")
        if not 0 < l.get("max_share", dm) <= 1: die(f"{n}: max_share must be in (0,1]")
        if l.get("floor", 0) < 0: die(f"{n}: floor must be >= 0")

def alloc(pool, lines, default_cap):
    """Floors, then capped proportional fill. Returns ({line: amount}, leftover_for_contingency). Integer units, exact sum."""
    cap = {l["name"]: int(l.get("max_share", default_cap) * pool) for l in lines}
    out = {l["name"]: int(l.get("floor", 0)) for l in lines}
    for n in out:
        if out[n] > cap[n]: die(f"{n}: floor {out[n]} exceeds its cap {cap[n]} (max_share of the pool {pool})")
    if sum(out.values()) > pool: die(f"floors {sum(out.values())} exceed pool {pool}: cut floors or raise budget")
    w = {l["name"]: l["priority"] * l["expected_return"] for l in lines}
    rest = pool - sum(out.values())
    open_ = {n for n in out if out[n] < cap[n]}
    while rest > 0 and open_:
        tw = sum(w[n] for n in open_)
        share = {n: rest * w[n] / tw for n in open_}
        over = [n for n in open_ if out[n] + share[n] > cap[n]]
        if over:  # fix these at their cap; the overflow is re-weighted among the others on the next pass
            for n in over:
                rest -= cap[n] - out[n]; out[n] = cap[n]; open_.discard(n)
            continue
        base = {n: int(share[n]) for n in open_}
        left = rest - sum(base.values())
        for n in sorted(open_, key=lambda n: (share[n] - base[n], w[n]), reverse=True)[:left]:
            base[n] += 1
        for n in open_:
            out[n] += min(base[n], cap[n] - out[n])
        rest = pool - sum(out.values())
        open_ = {n for n in open_ if out[n] < cap[n]}
    return out, rest  # rest > 0 only when every line is at its cap

def build(cfg, total):
    fixed = sum(f["amount"] for f in cfg.get("fixed", []))
    disc = total - fixed
    if disc <= 0: die("fixed costs consume the whole budget")
    cont = round(disc * cfg.get("contingency_rate", 0))
    pool = disc - cont
    a, extra = alloc(pool, cfg["lines"], cfg.get("max_line_share", 0.4))
    cont += extra  # surplus no line can absorb under its cap goes to contingency, never silently dropped
    rows = []
    for l in cfg["lines"]:
        s = a[l["name"]]
        lo = s / l["cost_per_outcome_high"]; hi = s / l["cost_per_outcome_low"]
        rows.append({"name": l["name"], "horizon": l["horizon"], "amount": s,
                     "pct_of_discretionary": round(100 * s / disc, 1), "outcome": l["outcome"],
                     "outcome_low": round(lo, 1), "outcome_base": round((lo + hi) / 2, 1), "outcome_high": round(hi, 1),
                     "evidence": l["evidence"]})
    if fixed + sum(r["amount"] for r in rows) + cont != total:
        raise SystemExit("RECONCILIATION FAILED")
    return {"total": total, "fixed": fixed, "discretionary": disc, "contingency": cont,
            "overflow_to_contingency": extra, "lines": rows, "reconciles": True}

cfg = json.load(open(sys.argv[1]))
validate(cfg)
res = {"currency": cfg["currency"], "period": cfg["period"], "base": build(cfg, cfg["total"]), "scenarios": {}}
for d in cfg.get("scenario_budget_deltas", [-0.2, 0.2]):
    res["scenarios"][f"{round(d*100):+d}pct"] = build(cfg, round(cfg["total"] * (1 + d)))
json.dump(res, sys.stdout, indent=2)
```
Rules for inputs:
- `priority` comes from the beachhead and opportunity ranking (1 to 5); `expected_return` from client history or a labelled assumption (1 to 5). Use `evidence: "assumption"` whenever cost-per-outcome is not client data, and treat those lines as tests with a small cap.
- Test lines for H2 and H3 items get a floor, never more than the per-line cap.
- Show the allocation as a table: line, horizon, amount, percent of discretionary, rationale, outcome range, evidence type. Also report the percent of spend that rests on assumptions.
- Cut-first and add-first order across scenarios: cut lowest expected_return × priority first, never below floors on strategically necessary lines; add to the line with the best evidence and room under the cap.
- Currency and period come from the client. Percent figures in the output are computed, not benchmarks.

## PB5. Reallocation rules (set before spend; defaults)
| Trigger | Check date | Action | Approval |
|---|---|---|---|
| Line's cost per outcome beats its low-case range for 3 consecutive weeks and volume is not capacity-limited | Weekly, formal at day 45 | Release contingency to that line, up to a pre-approved band (default: half the reserve) | Within band: agent proposes, client confirms by message; above band: `[APPROVAL]` |
| Line's cost per outcome is worse than its high-case range for 3 consecutive weeks | Weekly | Pause growth in spend, run a diagnostic test; if no fix by day 45, move its remaining budget to the best line | `[APPROVAL]` |
| Leading KPI misses kill criterion | Day 45 | Stop the line; return unspent budget to contingency | `[APPROVAL]` |
| Fixed cost changes or a commitment is added | On event | Re-run the model; show the delta | `[APPROVAL]` |
| Contingency unused at day 75 | Day 75 | Offer scale-up of the best line or carry forward; no spend on new lines | `[APPROVAL]` |
Log each reallocation in `decisions.md` with before and after allocations.

## PB6. Quarterly planning cycle
1. Week 12 of the current sprint: re-run P6 with new evidence; refresh baselines.
2. Re-test the beachhead and motion hypotheses against the hypothesis log; refine or refute.
3. Re-run P8 with the actual cost-per-outcome ranges learned; replace assumptions with data.
4. Plan the next sprint (P9). Run the audit (`references/audit.md`) every second quarter.

## PB7. AI-era practices for this department
- Use agents for drafting, scoring and tracker upkeep; keep humans on goals, trade-offs and sign-off.
- Make every score reproducible: store inputs and weights in the JSON, compute with `[CODE]`, never by narrative.
- Treat model-generated market claims as leads: verify via `evidence-and-claims.md` before they enter the strategy.
- Run an independent `qa-red-team` pass on the strategy's load-bearing claims before sign-off.
- Keep a living assumptions register; every assumption has a verification task and a date.
