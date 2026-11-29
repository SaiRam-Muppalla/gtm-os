# Market intelligence playbooks

Four programmes plus code recipes. Roles are agent roles from `agents/` (`market-intel-analyst`, `gtm-strategist`, `qa-red-team`). Timelines are defaults for one analyst agent with human approvals; scale with scope.

## Programme 1. Market opportunity assessment (3 to 10 working days)
Objective: a go / conditional go / no-go on a market, segment or product line. Entry: a decision, decider and deadline exist (SKILL.md P1).

| Phase | Days | Work | Owner | Exit gate |
|---|---|---|---|---|
| 0 Frame | 0.5 to 1 | Decision statement, lead hypothesis, issue tree, kill leaves (P1) | market-intel-analyst | Tree approved by client or defaulted with flagged assumptions |
| 1 Size | 1 to 2 | Bottom-up model, top-down check, variance, sensitivity (P2) | market-intel-analyst | Variance within threshold or driver explained; early-stop test passed |
| 2 Compete | 1 to 3 | Competitor set incl. do nothing and in-house build, matrix, pricing intel (P3, P5) | market-intel-analyst | Matrix graded; implications owned |
| 3 Structure | 1 to 2 | PESTLE and Five Forces with AI-era checks (P7) | market-intel-analyst | Top factors with triggers |
| 4 Decide | 0.5 to 1 | Scoring, kill criteria, conditions, pre-mortem (P8) | gtm-strategist | Decision is one of three; red-team verdict |
Parallel lanes: phases 1, 2 and 3 run in parallel after phase 0 (different evidence types). Serialize anything that contacts people.
Success metrics: decision made by deadline; every load-bearing number labeled; later pilot results land inside the stated SOM range or the variance is explained.
Failure points: sizing from a headline report; vendor-only competitor set; ignoring the kill leaf result; delivering without the early-stop check.

## Programme 2. Competitive intelligence program (setup 5 days; run monthly)
Objective: always-current competitor view with a response path. Entry: client names at least 3 known competitors or accepts discovery.

| Phase | Time | Work | Exit gate |
|---|---|---|---|
| Setup | Days 1 to 5 | Discover set; tier; watchlist; first matrix; baseline snapshots (P3, P4, P5) | Baseline in change log; Tier 1 watch lists complete |
| Run weekly | 30 min per Tier 1 competitor | Light check of pricing, changelog, careers, newsroom; diff via Recipe C; log | Sev 1 items escalated within 2 business days |
| Run monthly | 1 to 2 hours | Deep check: product pages, docs, integration directory, review-site trend, hiring counts vs last month; digest | Digest delivered; actions owned |
| Run quarterly | 1 day | Matrix refresh, weights re-derived from latest win/loss, five forces re-rate | Matrix version bumped; changes explained |
Responses to Sev 1: classify the move (price, package, product, segment, partnership, funding), assess exposure (deals in pipeline against that competitor, accounts at risk), choose response (hold, counter-message, adjust pricing test, product bet), route to `positioning-messaging` or `gtm-strategy`. Never change prices on an unverified claim; verify first (grade A evidence).
Success metrics: share of Sev 1 changes detected within 7 days of occurrence (measure by later discovery), time from detection to owned response, share of decisions citing current intelligence (audit Dimension 6).
Failure points: watch lists that rot (check URLs quarterly); alert fatigue (only Sev 1 and 2 notify); no owner; storing competitor employee personal data.

## Programme 3. Market entry (8 to 14 weeks)
Objective: decide and test entry into a new geography, segment or buyer type. Do not use for pre-product-market-fit companies without a stable core; route to `gtm-strategy`.

| Phase | Weeks | Work | Gate |
|---|---|---|---|
| 1 Assess | 1 to 3 | Programme 1 in full | Go or conditional go |
| 2 Fit and mode | 4 to 5 | Organizational fit; entry mode (direct, partner via `partner-channel-gtm`, localized product, phased pilot); budget ring-fence | Mode chosen with rationale; pilot owner named |
| 3 Pilot design | 5 to 6 | Define metrics, sample, duration, success and kill thresholds before starting (below) | Thresholds approved and written to `00_engagement/decisions.md` |
| 4 Pilot | 6 to 13 | Run with `account-research-prospecting`, `outbound-sequences`, `sales-execution` after approvals | Weekly scorecard; kill check each week |
| 5 Review | 13 to 14 | Compare pilot to model: conversion, ACV, cycle, win vs do nothing and in-house; update sizing and assumptions | Scale, adjust or exit recorded |
Pilot design defaults: sample at least 30 accounts from the universe (P9) or the number needed to observe the target conversion with a stated margin; metrics: reply or meeting rate, qualified opportunity rate, win rate, ACV vs model, cycle days; thresholds as ranges derived from the SOM model's base and low cases; kill: low-case metrics not reached by the midpoint review, or any K-criterion from P8 triggered. Write thresholds before the pilot; changing them afterward is a protocol breach and must be logged with a reason.
Failure points: skipping organizational fit; thresholds set after seeing data; scaling spend on a pilot sample too small to distinguish base from low case; leaving the pilot open-ended.

## Programme 4. Win/loss program (setup 2 weeks; quarterly cycle)
| Step | Work | Gate |
|---|---|---|
| 1 | CRM fields: outcome class (won, lost to vendor, lost to do nothing, lost to build in-house, disqualified), competitor, price delta, trigger, stated reason | Field spec approved (client edits CRM) |
| 2 | Interview guide (buyer journey, alternatives considered, decision criteria, what almost changed the outcome); consent script | Approval to contact; consent recorded |
| 3 | Interview within 30 days of decision; third-party interviewer where possible to reduce bias | Interviews logged with date, role (no personal data in notes beyond role) |
| 4 | Quarterly synthesis (P6) and distribution to product, sales, marketing | Findings tied to changes, owners, dates |
Success metrics: coverage (share of closed deals with a coded true reason), interview count per class, number of product, pricing or messaging changes traced to findings.
Failure points: reliance on rep-entered reasons; only interviewing wins; small n presented as fact; no feedback loop.

## Cadence reference
| Activity | Default cadence | Trigger for off-cycle run |
|---|---|---|
| Tier 1 light check | Weekly | Competitor funding, launch announcement |
| Tier 1 deep check | Monthly | Two or more Sev 2 changes in 30 days |
| Matrix refresh | Quarterly | Sev 1 pricing or product change |
| Sizing refresh | Semi-annual | Price change, new regulation, major new entrant, pilot data |
| PESTLE | Quarterly (technology, regulation), semi-annual otherwise | Regulatory announcement in scope |
| Win/loss synthesis | Quarterly | Win rate drops below the base case for two consecutive months |

## [CODE] recipes
Run with `python3 -I <script>` from a directory that contains only the script and its inputs. Inputs are JSON or CSV prepared by the agent. If direct HTTP is blocked in the runtime, collect pages with `[WEB_FETCH]` instead and diff saved files.

### Recipe A. Sizing model (low/base/high, sensitivity, variance)
Input `in.json`: `factors` (each `{low, base, high}`) with keys `accounts_total, acv_potential, reach_fit, acv_realistic, do_nothing_share, build_in_house_share, opps_worked_y1, win_rate`; optional `top_down_sam`, `variance_threshold` (default 0.30). The `low` case should mean the pessimistic value (for example a higher do-nothing share goes in `low`).
```python
import json, sys, itertools
# usage: python3 -I sizing.py inputs.json out.json
inp = json.load(open(sys.argv[1]))
F = inp["factors"]  # name -> {"low":x,"base":y,"high":z}
def model(v):
    tam = v["accounts_total"] * v["acv_potential"]
    sam_accts = v["accounts_total"] * v["reach_fit"]
    sam = sam_accts * v["acv_realistic"]
    no_dec = 1 - v["do_nothing_share"] - v["build_in_house_share"]
    opps = v["opps_worked_y1"]
    pen = min(1.0, opps * v["win_rate"] * max(no_dec, 0) / sam_accts) if sam_accts else 0
    som = sam_accts * pen * v["acv_realistic"]
    return {"tam": tam, "sam": sam, "penetration_y1": pen, "som_y1": som}
def pick(case): return {k: f[case] for k, f in F.items()}
res = {c: model(pick(c)) for c in ("low", "base", "high")}
base = pick("base"); sens = []
for k in F:
    lo = dict(base, **{k: F[k]["low"]}); hi = dict(base, **{k: F[k]["high"]})
    a, b = model(lo)["som_y1"], model(hi)["som_y1"]
    sens.append({"factor": k, "som_low": a, "som_high": b, "swing": abs(b - a)})
sens.sort(key=lambda s: -s["swing"])
td = inp.get("top_down_sam")
var = None if not td else (td - res["base"]["sam"]) / res["base"]["sam"]
out = {"results": res, "sensitivity": sens, "top_down_sam": td, "variance": var,
       "variance_flag": None if var is None else abs(var) > inp.get("variance_threshold", 0.30)}
json.dump(out, open(sys.argv[2], "w"), indent=2)
print(json.dumps(out["results"]["base"], indent=1)); print("top3 swing:", [s["factor"] for s in sens[:3]], "variance:", var)
```
Read the output: `results` per case; `sensitivity` sorted by swing on SOM y1 (top 3 become "assumptions to validate"); `variance_flag` true means resolve the driver before delivery. Extend year 3 by adding `opps_worked_y3` and calling `model` again; keep the same structure.

### Recipe B. Competitor matrix (weights, evidence cap, robustness)
Input `m.json`: `us`, `dimensions` `[{name, weight}]` (weights sum to 100), `matrix` map competitor to dimension to `{score, grade}`; use `score: null` for Unknown. Include rows `do_nothing` and `build_in_house`.
```python
import json, sys
# usage: python3 -I matrix.py matrix_in.json matrix_out.json
d = json.load(open(sys.argv[1]))
dims = {x["name"]: x["weight"] for x in d["dimensions"]}
assert abs(sum(dims.values()) - 100) < 1e-6, "weights must sum to 100"
out = {}
for comp, cells in d["matrix"].items():
    raw = adj_lo = adj_hi = 0.0; unknown = []
    for dim, w in dims.items():
        c = cells.get(dim)
        if not c or c.get("score") is None: unknown.append(dim); continue
        s, g = c["score"], c["grade"]
        if g in ("C", "D") and s > 3: s = 3          # cap rule
        spread = 1 if g in ("C", "D") else 0
        raw += w * s; adj_lo += w * max(1, s - spread); adj_hi += w * min(5, s + spread)
    known_w = sum(w for k, w in dims.items() if k not in unknown)
    out[comp] = {"weighted": round(raw / known_w, 2) if known_w else None,
                 "range": [round(adj_lo / known_w, 2), round(adj_hi / known_w, 2)] if known_w else None,
                 "coverage_weight": known_w, "unknown_dimensions": unknown}
rank = sorted((k for k in out if out[k]["weighted"] is not None), key=lambda k: -out[k]["weighted"])
us = d.get("us", "us")
robust = all(out[us]["range"][0] >= out[k]["range"][1] for k in rank if k != us) if us in out and out[us]["weighted"] else None
json.dump({"scores": out, "rank": rank, "our_lead_robust_to_evidence_grade": robust}, open(sys.argv[2], "w"), indent=2)
print(rank, robust, {k: v["weighted"] for k, v in out.items()})
```
`our_lead_robust_to_evidence_grade` true means our lowest adjusted score beats every competitor's highest adjusted score. If false, say the lead is not robust and name the cells to verify.

### Recipe C. Watchlist snapshot and diff
Input `watchlist.json`: `{"items":[{"competitor","kind","url"}]}`; kinds: pricing, changelog, careers, newsroom, integrations, docs, review. Run only on URLs approved in the watchlist and permitted by the site's terms and robots rules. Review each row with `status: identified` and a "changed" entry by hand: read the page, assign severity 1 to 3 and the implication.
```python
import json, hashlib, re, sys, time, urllib.request, pathlib, datetime
# usage: python3 -I watch.py watchlist.json snapshots_dir change_log.jsonl
# Fetches only public URLs listed by the agent; respects robots via the agent's prior review; no login, no CAPTCHA handling.
wl = json.load(open(sys.argv[1])); snap = pathlib.Path(sys.argv[2]); snap.mkdir(exist_ok=True); log = open(sys.argv[3], "a")
def text(html): return re.sub(r"\s+", " ", re.sub(r"<(script|style)[\s\S]*?</\1>|<[^>]+>", " ", html)).strip()
for item in wl["items"]:   # {"competitor","kind","url","severity_default"}
    key = hashlib.sha1(item["url"].encode()).hexdigest()[:12]; f = snap / f"{key}.txt"
    try:
        req = urllib.request.Request(item["url"], headers={"User-Agent": "research-bot (public pages, contact via client)"})
        body = text(urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore"))
    except Exception as e:
        log.write(json.dumps({"date": str(datetime.date.today()), "competitor": item["competitor"], "source_url": item["url"], "change": "fetch_failed: " + type(e).__name__, "severity": 3, "status": "attempted", "exception": "failed"}) + "\n"); continue
    new_h = hashlib.sha256(body.encode()).hexdigest(); old = f.read_text() if f.exists() else None
    if old is None: change = "baseline_captured"
    elif hashlib.sha256(old.encode()).hexdigest() != new_h:
        ow, nw = set(old.split()), set(body.split()); change = f"changed: +{len(nw - ow)} / -{len(ow - nw)} distinct tokens (review diff)"
    else: change = None
    if change:
        log.write(json.dumps({"date": str(datetime.date.today()), "competitor": item["competitor"], "source_url": item["url"], "kind": item["kind"], "change": change, "evidence_grade": "A", "severity": None if change.startswith("changed") else 3, "status": "identified" if change.startswith("changed") else "completed"}) + "\n")
    f.write_text(body); time.sleep(2)
```

### Recipe D. Account universe builder
Input: `raw.csv` columns `name,domain,country,industry,employees,source_id,source_url`; `segment.json` with `industries, countries, min_emp, max_emp, exclude_domains, exclude_name_regex`. Output is an intermediate file. Then map to `gtm-os/references/schemas/account.schema.json` (read it first) and validate each mapped record with `jsonschema`; write passing records to `account-universe.json` and failures to the rejects file with the validation error.
```python
import csv, json, re, sys, hashlib
# usage: python3 -I universe.py raw.csv segment.json out.json   (raw.csv columns: name,domain,country,industry,employees,source_id,source_url)
raw = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
seg = json.load(open(sys.argv[2]))   # {"industries":[...],"countries":[...],"min_emp":int,"max_emp":int,"exclude_domains":[...],"exclude_name_regex":"..."}
def norm_dom(x): return re.sub(r"^(https?://)?(www\.)?", "", (x or "").strip().lower()).split("/")[0]
def norm_name(x): return re.sub(r"\b(inc|llc|ltd|pvt|limited|corp|gmbh|co)\b\.?", "", re.sub(r"[^a-z0-9 ]", "", (x or "").lower())).strip()
seen, out, rej = {}, [], []
for r in raw:
    dom, nm = norm_dom(r.get("domain")), norm_name(r.get("name"))
    key = dom or nm
    try: emp = int(r.get("employees") or 0)
    except ValueError: emp = 0
    reasons = []
    if seg.get("industries") and r.get("industry") not in seg["industries"]: reasons.append("industry")
    if seg.get("countries") and r.get("country") not in seg["countries"]: reasons.append("country")
    if emp and not (seg.get("min_emp", 0) <= emp <= seg.get("max_emp", 10**9)): reasons.append("size")
    if dom in seg.get("exclude_domains", []): reasons.append("excluded_domain")
    if seg.get("exclude_name_regex") and re.search(seg["exclude_name_regex"], r.get("name", ""), re.I): reasons.append("excluded_name")
    if reasons: rej.append({"name": r.get("name"), "reasons": reasons}); continue
    if key in seen:
        seen[key]["source_ids"] = sorted(set(seen[key]["source_ids"] + [r.get("source_id", "")])); continue
    rec = {"account_id": "acc_" + hashlib.sha1(key.encode()).hexdigest()[:10], "name": r.get("name"), "domain": dom,
           "country": r.get("country"), "industry": r.get("industry"), "employees": emp or None,
           "source_ids": [r.get("source_id", "")], "source_urls": [r.get("source_url", "")],
           "segment_match": True, "status": "identified"}
    seen[key] = rec; out.append(rec)
json.dump({"accounts": out, "rejected": rej, "counts": {"raw": len(raw), "kept": len(out), "rejected": len(rej), "dupes_merged": len(raw) - len(out) - len(rej)}}, open(sys.argv[3], "w"), indent=2)
print(json.dumps({"raw": len(raw), "kept": len(out), "rejected": len(rej)}))
```
Mapping step (agent-written, schema driven): load the schema, map `source_url` and the read date to `sources: [{url, retrieved_at, label}]` (at least one object per row; add `quote` only when label is Proven, otherwise label Inferred), rename `account_id` to `id`, drop `segment_match`, `source_ids` and `source_urls` (the schema has `source_id` and `sources`; `additionalProperties` is false), build `mapped = {schema_field: value}` for every field the schema defines that the intermediate record can fill; never invent values for required fields the data lacks, move those rows to rejects with reason `missing_required:<field>`. Report the count of rows lost to missing required fields.
