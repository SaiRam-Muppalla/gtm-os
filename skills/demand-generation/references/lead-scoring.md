# Lead scoring: fit, intent, engagement

Purpose: rank leads and accounts so sales time goes where the odds are best, using rules two reviewers would apply identically. Model: score = fit as a gate multiplied by a weighted blend of intent and engagement. Fit says whether they should buy; intent says whether they are looking now; engagement says whether they are paying attention to us. For account-level intent detail use `gtm-frameworks/references/intent-signal-scoring.md`; for ICP tiers use `gtm-frameworks/references/icp-fit-scoring.md` and `gtm-templates/references/icp.md`.

## 1. Principles
1. Start with a transparent rules model. Move to a statistical model only after enough closed-won and closed-lost outcomes exist (default: at least 100 of each and a held-out test); otherwise a fitted model is noise.
2. Fit gates hot status: a highly engaged student or competitor is not a hot lead.
3. Intent and engagement decay: old signals count less (half-life per signal).
4. Behavior that proves a buying job (pricing, comparison, demo request, integration docs, security page) outranks consumption (blog views).
5. Use only signals obtained within platform rules and consent; no scraping behind logins, no bypassing limits, no purchased personal data without a lawful basis (`gtm-os/references/protocols/platform-safety.md`).
6. Validate against outcomes every quarter; recalibrate when tier-to-SQL conversion no longer separates tiers.
7. Record the model as a versioned file; changes are logged and approved.

## 2. Components and defaults
All numbers are `(default)` starting points to be calibrated on the client's outcomes.

### Fit (0 to 100, additive, capped)
| Attribute | Rule (example) | Points |
|---|---|---|
| ICP tier | Tier A / B / C from `icp-fit-scoring` | 50 / 30 / 10 |
| Persona | Economic buyer or champion; influencer; other | 30 / 15 / 0 |
| Firmographic minimums | Employee band, region, industry within ICP | up to 20 |
| Technographic or situational trigger | Uses adjacent tool; recent trigger event | up to 20 (cap total at 100) |
Negative or disqualify: competitor or agency (disqualify), student or job seeker (disqualify), personal email on a B2B offer (minus 20), outside served regions (disqualify), existing customer (route to CS).

### Intent (0 to 100, sum of decayed signal points, capped)
| Signal | Points | Half-life (days) |
|---|---|---|
| Demo or contact request | 100 | 30 |
| Pricing page, repeated visits (2 or more in 7 days) | 40 | 14 |
| Competitor comparison or alternatives page | 30 | 21 |
| Integration or security documentation view | 25 | 21 |
| Case study view (ICP-matched) | 15 | 30 |
| Third-party intent topic surge (if the client has a paid or owned source) | 25 | 14 |
| Self-reported "evaluating now" in form or reply | 60 | 30 |
Decay: points x 0.5 ^ (age / half-life).

### Engagement (0 to 100, decayed, capped)
| Activity | Points | Half-life (days) |
|---|---|---|
| Webinar attended live | 35 | 45 |
| Guide or tool use | 15 | 30 |
| Email click | 10 | 30 |
| Reply to nurture email | 30 | 30 |
| Community or LinkedIn interaction recorded by consented, owned data | 10 | 30 |
Email opens are unreliable (privacy proxies inflate them); give them zero points.

### Composite
score = (fit / 100) x (0.6 x intent + 0.4 x engagement) `(default weights)`, minus negatives, bounded 0 to 100.
Tiers `(default)`: Hot at score 55 or more and fit 60 or more; Warm 35 to 54; Nurture 15 to 34; Hold below 15; Disqualified by rule.
Dual path: any demo or contact request routes to sales at once regardless of score, unless disqualified. The score never blocks a human who raised a hand.

## 3. Routing and SLA (defaults)
| Tier | Route | First touch SLA | Notes |
|---|---|---|---|
| Hot / hand-raiser | AE or SDR | 15 minutes in business hours; else first business hour | Alert in CRM and chat |
| Warm | SDR with personalised touch, or priority nurture | 4 business hours | Include the signal that triggered |
| Nurture | Automated track `NUR-xx` | Track timing | Re-score weekly |
| Hold | Marketing ops review | 3 business days | Fix data, enrich, or disqualify |
SAL: sales accepts or rejects within 1 business day with a reason code; rejection reasons feed model recalibration.

## 4. Account-level view
For multi-stakeholder deals roll up to the account: account score = max person score plus a breadth bonus (default plus 10 per additional distinct persona engaged in the last 30 days, cap plus 30). Route to account owner. Use `gtm-frameworks/references/buying-committee-mapping.md` for coverage.

## 5. Calibration and validation (`[CODE]`)
1. Export 6 to 12 months of leads with fields at creation time and outcomes (SQL, opportunity, won, lost). Use only features known before the outcome (avoid leakage).
2. Compute conversion by tier and by score decile with intervals (`funnel-analysis.md`). Tiers should separate: hot above warm above nurture by a margin larger than the intervals.
3. Check each rule's lift: conversion with rule vs without. Remove rules with no lift; reweight strong ones by hand in small steps.
4. Check capacity: hot volume per week must be at most the sales capacity; otherwise raise the threshold rather than overload.
5. Version the model (`lead-scoring-model-vN.json`), log changes, A/B test major rewrites on a holdout where feasible (`gtm-frameworks/references/experiment-design.md`).
6. Report sales feedback: rejected SALs by reason; update rules monthly.

## 6. Reference implementation (`[CODE]`, run with `python3 -I`)
```python
import json, sys
from datetime import date

def decayed(points, age_days, half_life):
    return points * (0.5 ** (age_days / half_life))

def match(lead, r):
    v = lead.get(r["field"]); op = r["op"]
    return (v == r["value"] if op == "eq" else v in r["value"] if op == "in"
            else (v is not None and v >= r["value"]) if op == "gte" else v in (None, "") if op == "missing" else False)

def score(lead, m, today=None):
    today = today or date.today()
    fit = max(0, min(100, sum(r["points"] for r in m["fit_rules"] if match(lead, r))))
    def side(items, table):
        t = 0.0
        for s in items:
            w = table.get(s["type"])
            if w:
                t += decayed(w["points"], (today - date.fromisoformat(s["date"])).days, w["half_life_days"])
        return min(100.0, t)
    intent, eng = side(lead.get("signals", []), m["intent_signals"]), side(lead.get("activity", []), m["engagement"])
    w = m["weights"]; s = (fit/100) * (w["intent"]*intent + w["engagement"]*eng) / (w["intent"] + w["engagement"])
    for n in m.get("negatives", []):
        if match(lead, n):
            if n.get("disqualify"):
                return {"fit": fit, "score": 0.0, "tier": "disqualified", "reason": n["name"]}
            s += n["points"]
    s = max(0.0, min(100.0, s)); t = m["tiers"]
    tier = ("hot" if fit >= m["min_fit_for_hot"] and s >= t["hot"] else "warm" if s >= t["warm"]
            else "nurture" if s >= t["nurture"] else "hold")
    return {"fit": fit, "intent": round(intent, 1), "engagement": round(eng, 1), "score": round(s, 1), "tier": tier}

if __name__ == "__main__":
    m = json.load(open(sys.argv[1])); leads = json.load(open(sys.argv[2]))
    print(json.dumps([dict(id=l.get("id"), **score(l, m)) for l in leads], indent=1))
```
Model file keys: `weights`, `min_fit_for_hot`, `tiers`, `fit_rules[]` (`field, op, value, points`), `intent_signals{type: {points, half_life_days}}`, `engagement{...}`, `negatives[]` (`name, field, op, value, points`, optional `disqualify`). Test the script on a synthetic lead before use; never run on real personal data outside the client's own systems.

## 7. Worked example
Illustrative (fictional "Fernbrook Ledger"): a Tier A champion at a company over 50 employees has fit 100. On 2026-11-27 they requested a demo (100 points, 2 days old, near full) and viewed pricing twice on 2026-11-20 (40 points, 9 days old, decayed to about 26). Intent capped at 100. They attended a webinar 19 days ago (about 26) and clicked an email 4 days ago (about 9): engagement about 35. Score = 1.0 x (0.6 x 100 + 0.4 x 35) = about 74, Hot; the demo request alone already forces immediate sales routing.

## 8. Failure modes
| Symptom | Cause | Recovery |
|---|---|---|
| Sales ignores scores | No sales input, opaque rules | Co-write rules; show the top reasons per lead; reason-coded rejects |
| Hot list full of non-buyers | Engagement outweighs fit | Enforce the fit gate |
| High scorers never convert | Consumption signals overweighted; leakage | Reweight toward buying-job behavior; remove leaked features |
| Everyone is hot | No decay, thresholds low | Apply decay; raise thresholds to sales capacity |
| Model overfit | Too few outcomes | Stay rule-based |
| Privacy breach | Unconsented tracking or purchased lists | Remove; follow `platform-safety.md` and regional law; ask the client's counsel for jurisdictions |
| Score used to deny a hand-raiser | No dual path | Hand-raisers route by rule |

## 9. AI prompt
```
Build or recalibrate a lead scoring model. Inputs: ICP tiers and personas, the signals the client can actually capture (with consent), CRM export with outcomes, sales capacity. Propose fit, intent and engagement rules with points and half-lives as defaults, thresholds sized to sales capacity, routing and SLAs. If outcome data exists, validate tier separation with intervals using code; otherwise label every weight a default awaiting calibration. Output lead-scoring-model-v1.json and a one-page rationale with rule-by-rule evidence. Never invent conversion data. Do not contact leads.
```
