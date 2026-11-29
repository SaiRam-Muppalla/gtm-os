# Unit economics: formulas, variants, data checks, calculator spec

Provenance: CAC, ROMS and conversion formulas extend MCK-DB-001. Everything else is added. Do not state a benchmark (for example a target LTV:CAC) as fact; use the defaults below as client-overridable heuristics, labelled `(default)`.

## 1. Choose the basis first (state it on every output)

| Choice | Option A | Option B | Default |
|---|---|---|---|
| Cost basis | Program-only (media, agency, content, events, tools) | Fully loaded (A plus marketing and sales salaries, commissions, overhead share) | Show both; headline = fully loaded for investor/CFO audiences, program-only for channel decisions |
| Customer basis | Blended (all new customers incl. organic, referral, direct) | Paid (customers attributed to paid channels only, divided by paid spend only) | Show both; never divide blended customers by paid-only spend |
| Revenue basis | Booked or contracted recurring revenue | Recognised revenue | Recurring revenue per customer (MRR) |
| Margin basis | Gross margin (revenue minus cost of goods or service delivery) | Contribution margin (also minus variable costs) | Gross margin for payback and LTV; contribution for scale decisions |
| Time basis | Cohort by acquisition month, lagged to the sales cycle | Same-period spend over same-period customers | Same-period for monthly view; if sales cycle exceeds 1 month, lag spend by the median cycle length (state the lag) |

## 2. Formulas (exact)

Let S_prog = program spend, S_people = sales and marketing people cost (salaries, commissions, bonuses), S_other = other attributable cost, N = new customers in the window, N_paid = new customers attributed to paid channels, S_paid = paid media + agency + creative for paid channels, ARPA = average monthly recurring revenue per new customer, GM = gross margin as a fraction (0 to 1), c = monthly logo churn (churned customers / customer-months at risk), L_cap = lifetime cap in months.

- CAC (blended, program-only) = (S_prog + S_other) / N
- CAC (blended, fully loaded) = (S_prog + S_other + S_people) / N
- CAC (paid) = S_paid / N_paid
- Channel CAC = channel program spend / customers sourced to that channel (state the attribution rule; low sample if under 10 customers)
- Monthly gross profit per customer = ARPA x GM
- CAC payback (months) = CAC / (ARPA x GM)
- Expected lifetime (months) = min(1 / c, L_cap); default L_cap = 60. If c = 0 observed, use L_cap and label Inferred.
- LTV (simple, subscription) = ARPA x GM x expected lifetime
- LTV (cohort-based, preferred with 12 or more months of cohort data) = sum over months t of survival(t) x ARPA_t x GM / (1 + d)^(t/12), where survival comes from the observed cohort curve (extrapolate with the fitted tail and cap at L_cap); d = annual discount rate (default 0, state if used)
- LTV:CAC = LTV / CAC (compute for each CAC basis)
- Transactional (non-subscription): LTV = AOV x GM x purchases per year x expected years; expected years from repeat-purchase curve, cap at L_cap/12
- Services or project revenue: LTV = average gross profit per engagement x expected engagements per client; CAC = total acquisition cost / clients won
- Contribution margin = revenue - cost of goods/service delivery - variable costs (payment fees, usage costs, variable support, channel commissions)
- Contribution margin ratio = contribution margin / revenue
- Contribution after acquisition = contribution margin - acquisition spend (fully loaded) for the same period
- ROMS = marketing-sourced revenue / total marketing spend; MER = total new revenue / total marketing spend
- Pipeline-based CAC proxy (when customers are few): cost per opportunity = spend / opportunities created; expected CAC = cost per opportunity / win rate
- Burn multiple (optional, venture-funded) = net burn / net new ARR
- Magic number (optional, subscription) = (this quarter recurring revenue - last quarter recurring revenue) x 4 / last quarter S&M spend

Heuristic bands to compare against `(default; override with client policy; treat as rules of thumb, not facts)`: LTV:CAC below 1 loses money per customer; between 1 and 3 is thin; at or above 3 is the commonly used comfort zone; far above 5 may signal under-investment in growth. CAC payback: set a client ceiling (for example 12 months for SMB-like cycles, longer for enterprise) in `00_engagement/decisions.md`; do not assert an industry norm.

## 3. Minimum data and low-sample rules
- CAC: at least 30 new customers in the window for a Proven label; otherwise "Low sample, n=<N>" and show a range using the pipeline-based proxy.
- Churn: at least 30 churn events for Proven; otherwise "Low sample" and show LTV as a range using churn at plus and minus 25 percent.
- Channel CAC: below 10 customers, do not rank channels on it.
- Cohorts younger than 3 months: exclude from churn exposure or flag.
- Sales cycle longer than the window: use the lagged-spend basis or pipeline proxy.

## 4. Data checks (run before computing; log in `analytics-roi__data-quality-log.md`)
1. Duplicate customer IDs; duplicate spend rows (same month, channel, type, amount).
2. Customers with no source: report count and share; compute channel CAC with an explicit "unknown" bucket; never reallocate unknowns silently.
3. Churn before acquisition; close before create; future dates.
4. Non-positive MRR or spend; currency mix (convert with a stated rate and date, or stop).
5. Spend by channel sums to ledger total within tolerance (default 1 percent); spend types recognised.
6. UTM or source coverage: share of new customers with a source field (target 90 or more percent, default).
7. Revenue basis consistent (booked vs recognised) across files.
8. New-customer definition applied (no renewals, no expansions, no reactivations counted as new).

## 5. Sensitivity and presentation
- Always show LTV and LTV:CAC under churn x 0.75, x 1.0, x 1.25 and gross margin minus 10, 0, plus 10 points (the script emits this grid).
- Show counts next to every ratio (N, churn events).
- Label: Proven = computed from reconciled data with minimum sample; Inferred = depends on churn extrapolation or a cap; Unknown = missing input (name it).
- Never publish an LTV:CAC without its CAC basis and payback beside it.
- Segment cuts (segment, channel, cohort) only where each cut meets the sample rule.

## 6. Calculator spec ([CODE])
Inputs, in `10_context/inputs/` (header row required; ask the client to export, never invent rows):
- `spend.csv`: month (YYYY-MM), channel, spend_type (media, agency, content, events, tools, salary_marketing, salary_sales, commission, other), amount
- `customers.csv`: customer_id, acquired_month, source_channel, segment, mrr, churned_month (blank if active), gross_margin (optional)
- `costs.csv` (optional): month, revenue, cogs, variable_costs

Parameters: gross margin (required unless the customers file has it; never assumed), lifetime cap (default 60 months), paid-channel list, window (default 3 months), end month.
Outputs: JSON with CAC (program-only, fully loaded, paid), payback, LTV, LTV:CAC, by-channel CAC with low-sample flags, contribution margin, sensitivity grid, data issues, labels. Then write `analytics-roi__unit-economics.md` with a table per basis and the label per metric.
Run with `python3 -I script.py ...` from a scripts folder, passing data paths as arguments. Tested against synthetic data (illustrative only).

Reference implementation (save as `70_measurement/analytics-roi__unit-economics-calc.py`):

```python
#!/usr/bin/env python3
"""GTM unit economics calculator. stdlib only. Usage:
python3 -I calc.py --spend spend.csv --customers customers.csv [--costs costs.csv]
  [--gross-margin 0.8] [--cap-months 60] [--paid-channels paid_search,paid_social]
  [--window 3] [--end-month 2026-03] [--out out.json]
Inputs (CSV, header row required):
 spend.csv:     month(YYYY-MM), channel, spend_type, amount
                spend_type in media|agency|content|events|tools|salary_marketing|salary_sales|commission|other
 customers.csv: customer_id, acquired_month, source_channel, segment, mrr, churned_month(optional), gross_margin(optional 0-1)
 costs.csv:     month, revenue, cogs, variable_costs   (optional, for contribution margin)
"""
import argparse, csv, json, math, sys
from collections import defaultdict

PROGRAM = {"media", "agency", "content", "events", "tools"}
PEOPLE = {"salary_marketing", "salary_sales", "commission"}

def months_between(a, b):  # a<=b, YYYY-MM strings -> inclusive list
    ya, ma = map(int, a.split("-")); yb, mb = map(int, b.split("-"))
    out = []
    while (ya, ma) <= (yb, mb):
        out.append(f"{ya:04d}-{ma:02d}"); ma += 1
        if ma == 13: ya, ma = ya + 1, 1
    return out

def idx(m):
    y, mo = map(int, m.split("-")); return y * 12 + mo

def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def fnum(x, default=None):
    try:
        return float(x)
    except (TypeError, ValueError):
        return default

def checks(spend, cust):
    issues = []
    ids = [c["customer_id"] for c in cust]
    dup = len(ids) - len(set(ids))
    if dup: issues.append({"check": "duplicate_customer_ids", "count": dup})
    nosrc = sum(1 for c in cust if not (c.get("source_channel") or "").strip())
    if nosrc: issues.append({"check": "customers_without_source", "count": nosrc})
    bad = sum(1 for c in cust if c.get("churned_month") and c["churned_month"] < c["acquired_month"])
    if bad: issues.append({"check": "churn_before_acquisition", "count": bad})
    neg = sum(1 for s in spend if (fnum(s["amount"], 0) or 0) <= 0)
    if neg: issues.append({"check": "nonpositive_spend_rows", "count": neg})
    nomrr = sum(1 for c in cust if (fnum(c.get("mrr"), 0) or 0) <= 0)
    if nomrr: issues.append({"check": "nonpositive_mrr", "count": nomrr})
    unk = {s["spend_type"] for s in spend} - PROGRAM - PEOPLE - {"other"}
    if unk: issues.append({"check": "unknown_spend_types", "values": sorted(unk)})
    return issues

def compute(spend, cust, costs, gm_default, cap, paid, window, end):
    months = months_between(f"{(idx(end)-1-window+1)//12:04d}-{(idx(end)-1-window+1)%12+1:02d}", end)
    mset = set(months)
    sp = [s for s in spend if s["month"] in mset]
    prog = sum(fnum(s["amount"], 0) for s in sp if s["spend_type"] in PROGRAM)
    people = sum(fnum(s["amount"], 0) for s in sp if s["spend_type"] in PEOPLE)
    other = sum(fnum(s["amount"], 0) for s in sp if s["spend_type"] == "other")
    paid_spend = sum(fnum(s["amount"], 0) for s in sp
                     if s["channel"] in paid and s["spend_type"] in {"media", "agency", "content"})
    newc = [c for c in cust if c["acquired_month"] in mset]
    n_new = len(newc)
    n_paid = sum(1 for c in newc if c["source_channel"] in paid)
    arpa = sum(fnum(c["mrr"], 0) for c in newc) / n_new if n_new else None
    gms = [fnum(c.get("gross_margin")) for c in newc if fnum(c.get("gross_margin")) is not None]
    gm = sum(gms) / len(gms) if gms else gm_default
    # churn over all customers: events / exposure customer-months up to end
    exposure = 0; events = 0
    for c in cust:
        start = idx(c["acquired_month"]); stop = idx(c["churned_month"]) if c.get("churned_month") else idx(end)
        stop = min(stop, idx(end))
        if stop >= start: exposure += stop - start
        if c.get("churned_month") and idx(c["churned_month"]) <= idx(end): events += 1
    churn = events / exposure if exposure else None
    life = min(1 / churn, cap) if churn else (cap if churn == 0 else None)
    def cac(x, n): return x / n if n else None
    cac_prog = cac(prog + other, n_new)
    cac_full = cac(prog + other + people, n_new)
    cac_paid = cac(paid_spend, n_paid)
    unit_gp = arpa * gm if arpa is not None and gm is not None else None
    def payback(c): return c / unit_gp if (c is not None and unit_gp) else None
    ltv = unit_gp * life if (unit_gp is not None and life is not None) else None
    def ratio(c): return ltv / c if (ltv is not None and c) else None
    out = {
        "window_months": months, "n_new_customers": n_new, "n_paid_customers": n_paid,
        "spend": {"program": prog, "people": people, "other": other, "paid_channels": paid_spend},
        "arpa_monthly": arpa, "gross_margin": gm, "monthly_churn": churn, "churn_events": events,
        "exposure_customer_months": exposure, "lifetime_months_capped": life,
        "cac": {"blended_program_only": cac_prog, "blended_fully_loaded": cac_full, "paid": cac_paid},
        "payback_months": {"program_only": payback(cac_prog), "fully_loaded": payback(cac_full), "paid": payback(cac_paid)},
        "ltv": ltv,
        "ltv_to_cac": {"program_only": ratio(cac_prog), "fully_loaded": ratio(cac_full), "paid": ratio(cac_paid)},
        "labels": {},
    }
    # by channel
    ch = defaultdict(lambda: {"spend": 0.0, "customers": 0})
    for s in sp:
        if s["spend_type"] in PROGRAM: ch[s["channel"]]["spend"] += fnum(s["amount"], 0)
    for c in newc: ch[c["source_channel"] or "unknown"]["customers"] += 1
    out["by_channel"] = {k: {**v, "cac": cac(v["spend"], v["customers"]), "low_sample": v["customers"] < 10}
                         for k, v in ch.items()}
    # contribution margin
    if costs:
        cr = [r for r in costs if r["month"] in mset]
        rev = sum(fnum(r["revenue"], 0) for r in cr); cogs = sum(fnum(r["cogs"], 0) for r in cr)
        var = sum(fnum(r["variable_costs"], 0) for r in cr)
        cm = rev - cogs - var
        out["contribution"] = {"revenue": rev, "cogs": cogs, "variable_costs": var, "contribution_margin": cm,
                               "cm_ratio": cm / rev if rev else None,
                               "cm_after_acquisition_fully_loaded": cm - (prog + other + people)}
    # sensitivity
    sens = []
    if None not in (arpa, gm, churn):
        for dc in (-0.25, 0, 0.25):
            for dm in (-0.1, 0, 0.1):
                ch2 = churn * (1 + dc); gm2 = max(0.0, min(1.0, gm + dm))
                l2 = min(1 / ch2, cap) if ch2 else cap
                v = arpa * gm2 * l2
                sens.append({"churn_change": dc, "gm_change": dm, "ltv": v,
                             "ltv_to_cac_fully_loaded": v / cac_full if cac_full else None})
    out["sensitivity"] = sens
    L = out["labels"]
    L["cac"] = "Proven" if n_new >= 30 else "Low sample"
    L["churn"] = "Proven" if events >= 30 else "Low sample (events < 30)" 
    L["ltv"] = "Inferred" if ltv is not None else "Unknown"
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spend", required=True); ap.add_argument("--customers", required=True)
    ap.add_argument("--costs"); ap.add_argument("--gross-margin", type=float, default=None)
    ap.add_argument("--cap-months", type=int, default=60)
    ap.add_argument("--paid-channels", default=""); ap.add_argument("--window", type=int, default=3)
    ap.add_argument("--end-month"); ap.add_argument("--out", default="-")
    a = ap.parse_args()
    spend, cust = read(a.spend), read(a.customers)
    costs = read(a.costs) if a.costs else None
    end = a.end_month or max(s["month"] for s in spend)
    issues = checks(spend, cust)
    gm = a.gross_margin
    if gm is None and not any(c.get("gross_margin") for c in cust):
        print("ERROR: provide --gross-margin or a gross_margin column; margin is never assumed.", file=sys.stderr); sys.exit(2)
    paid = {p.strip() for p in a.paid_channels.split(",") if p.strip()}
    res = compute(spend, cust, costs, gm, a.cap_months, paid, a.window, end)
    res["data_issues"] = issues
    txt = json.dumps(res, indent=2, default=lambda x: None)
    (sys.stdout.write(txt + "\n") if a.out == "-" else open(a.out, "w").write(txt))

if __name__ == "__main__":
    main()
```

## 7. Worked example (Illustrative, fictional company "Fernbridge Analytics", invented numbers)
Window: 3 months. Program spend 105,000; people cost 135,000; 60 new customers; ARPA 500; GM 0.8; observed monthly churn 0.0266 (11 events over 414 customer-months, Low sample); lifetime 37.6 months.
- CAC program-only 1,750; fully loaded 4,000; paid (90,000 / 35) 2,571.
- Payback = 4.4, 10.0 and 6.4 months. LTV = 500 x 0.8 x 37.6 = 15,055. LTV:CAC = 8.6, 3.8, 5.9.
- Reading: program-only flatters; fully loaded 3.8 is the decision number; churn is Low sample so LTV carries a range; do not scale paid on the program-only view.
