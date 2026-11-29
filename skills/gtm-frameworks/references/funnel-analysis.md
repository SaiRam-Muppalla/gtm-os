---
id: funnel-analysis
title: Funnel analysis (stage conversion diagnosis)
kind: framework
use_when: Pipeline or lead volume is below target and you must find which stage, channel or segment is losing the most output before choosing a fix.
inputs: [stage-definitions, stage-volumes-per-cohort, period, segment-cuts, change-log, prior-period-rates]
outputs: [funnel-table, bottleneck-by-impact, segment-split, hypotheses, one-priority-intervention]
related: [demand-generation, conversion-retention, analytics-roi, kpi-tree, root-cause-analysis, experiment-design, intent-signal-scoring, customer-journey-mapping]
notion_ids: [MCK-FR-016]
---

## Purpose
Locate where a funnel loses the most final output, then direct one intervention at that stage. Separates three problem types: not enough entering (top), not progressing (middle), not closing (bottom). The method descends from the AIDA tradition and the generic marketing funnel; it is not a proprietary consulting method.

## When not to use
- Fewer than 30 entrants at the stage under test (use confidence intervals, or wait; see step 6).
- Stage definitions are not tracked in a system (fix tracking first, see `demand-generation` P2).
- Self-serve or loop-shaped journeys where stages are routinely skipped: use `customer-journey-mapping` and cohort retention instead.
- Cross-company benchmarking: stage definitions differ, so external rates mislead. Compare only to the client's own prior periods or segments.

## Inputs
| Input | Rule |
|---|---|
| Stage definitions | Only stages the CRM or analytics tool actually records. Default chain: visitor, lead, MQL, SQL/SAL, opportunity, closed-won. Mark which stage is demand creation vs capture. |
| Volumes | Count by cohort (entry date), not by period of stage exit, or the rates mix cohorts. Default: cohort by lead-created month. |
| Period | At least one full sales cycle for bottom stages; otherwise mark them "immature" and exclude. |
| Segments | Channel, campaign, ICP tier, persona, region. |
| Change log | Launches, pricing, form edits, scoring changes, headcount changes in the period. |
| Prior-period rates | The client's own, same definitions. If absent, no "weakest vs benchmark" claim; rank by impact only on relative gaps. |

## Procedure
1. Fix definitions. Write each stage's entry rule and the system field that proves it. Reject stages with no field.
2. Pull cohort counts per stage per segment. Record the pull date; flag immature cohorts (younger than the median stage-to-stage lag).
3. Compute per step: rate = to_n / from_n; end-to-end = last / first. Use `[CODE]` (script below). Show arithmetic in the output table.
4. Compute a 95 percent Wilson interval per step. If the intervals of two periods overlap, call the change "not distinguishable from noise".
5. Rank steps by impact, not by lowest rate: impact = final output if that step alone returned to its prior-period rate, minus current final output. The bottleneck is the largest impact. A low rate at a stage that is low by nature (visitor to lead) is not automatically the bottleneck.
6. Segment the bottleneck step. If one segment holds most of the loss, the cause is local (targeting, offer, one campaign). If uniform, the cause is systemic (process, positioning, price, speed).
7. Check inputs to the step before blaming it: lead quality from the upstream channel, response time, scoring changes, definition changes, tracking breaks (a step that jumps to near zero or one hundred percent is usually a tracking fault).
8. Write 2 to 3 hypotheses, each with the evidence that would confirm or kill it and the cheapest test (`experiment-design`).
9. Recommend one intervention on one stage. Others wait one measurement period.
10. Save to `70_measurement/demand-generation__funnel-diagnosis.md` (and `.json` for the numbers).

Reference script (`[CODE]`, run with `python3 -I`):
```python
import json, math, sys
def wilson(k, n, z=1.96):
    if n == 0: return (0.0, 0.0)
    p = k / n; d = 1 + z*z/n; c = p + z*z/(2*n)
    m = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n))
    return ((c-m)/d, (c+m)/d)
def analyse(stages, benchmark=None, min_n=30):
    rows = []
    for a, b in zip(stages, stages[1:]):
        rate = b["n"]/a["n"] if a["n"] else None
        lo, hi = wilson(b["n"], a["n"]); key = f'{a["name"]}->{b["name"]}'
        rows.append({"step": key, "from_n": a["n"], "to_n": b["n"], "rate": rate,
                     "ci95": (round(lo,4), round(hi,4)), "small_sample": a["n"] < min_n,
                     "benchmark": (benchmark or {}).get(key)})
    end = stages[-1]["n"]/stages[0]["n"] if stages[0]["n"] else None
    base = stages[-1]["n"]
    for r in rows:
        ok = r["benchmark"] and r["rate"]
        r["extra_final"] = round(base*r["benchmark"]/r["rate"] - base, 1) if ok else None
    ranked = sorted([r for r in rows if r["extra_final"] is not None],
                    key=lambda r: r["extra_final"], reverse=True)
    return {"end_to_end": end, "steps": rows,
            "bottleneck_by_impact": ranked[0]["step"] if ranked else None}
if __name__ == "__main__":
    d = json.load(open(sys.argv[1]))   # {"stages":[{"name","n"}...], "benchmark":{"a->b":0.3}}
    print(json.dumps(analyse(d["stages"], d.get("benchmark")), indent=1))
```
Limit of the impact calculation: it assumes stage rates are independent and that returning to the prior rate is achievable. State both.

## Output schema
```markdown
# Funnel diagnosis: <client> <period> (cohort basis: <cohort rule>, pulled <date>)
| Stage | Definition (system field) | Volume | Rate to next | 95 percent CI | Prior rate | Extra final if restored |
Weakest by impact: <step> (<n> extra <final-stage units>). Label: Proven / Inferred / Unknown.
Segment split of that step: | Segment | from_n | to_n | rate |
Upstream checks: <lead quality, response time, scoring or tracking changes>
Hypotheses: H1 ... (confirm if ..., kill if ..., test ...)
Priority intervention: <one change, owner, start, measurement window, kill criterion>
Immature cohorts excluded: <list>
```

## Interpretation rules
- Top step (visitor to lead) low: targeting, offer or page problem. Check traffic mix before the page.
- Middle steps (lead to MQL, MQL to SQL) low: scoring, qualification, nurture or speed-to-lead. Check whether the scoring model or definition changed.
- Bottom step (SQL to won) low: sales process, price, competition, or poor lead quality passing as a sales problem. Test by segment before accusing sales.
- A drop concentrated in one campaign points to targeting; uniform drop points to process.
- Rates at or near zero or one hundred percent: suspect tracking before behavior.
- Capture-stage metrics improving while pipeline falls: capture is harvesting a shrinking demand pool; check demand-creation inputs (branded search, direct traffic, self-reported attribution).

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Fix aimed at lowest absolute rate | Impact not computed | Rank by extra final output (step 5) |
| "Trend" from a 20-lead sample | No interval | Apply step 4; wait or pool segments |
| Rates compare unfairly across months | Period-of-exit counting | Recount by entry cohort |
| External benchmark quoted | Different definitions | Remove; use own history |
| Several fixes at once | No attribution possible | One change per cycle |
| Invented volumes | Missing data filled | Mark Unknown and stop |

## AI execution prompt
```
You are running funnel analysis. Ask for stage definitions with their CRM fields, cohort counts per stage (by entry cohort), the period, segment cuts, a change log and the client's own prior-period rates. Never invent volumes or benchmarks. Compute step rates, end-to-end rate and 95 percent Wilson intervals with code; exclude immature cohorts; rank steps by extra final output if restored to prior rate; segment the top step; check upstream causes (quality, response time, scoring or tracking changes); write 2-3 hypotheses with confirm/kill evidence; recommend ONE intervention with a kill criterion. Label each finding Proven / Inferred / Unknown and show all arithmetic. Save to 70_measurement/demand-generation__funnel-diagnosis.md.
```
