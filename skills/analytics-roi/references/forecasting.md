# Pipeline and revenue forecasting

Provenance: scenario logic from MCK-FR-017 and audit question on point-estimate forecasting (MCK-AU-009). Methods, formulas, accuracy tracking and code are added.

Rule: a forecast is a range with stated drivers, a back-test and a record of past accuracy. A single number is only the "base case" label inside a range.

## 1. Method selection

| Data available | Method | Why |
|---|---|---|
| Fewer than 12 months of closed history, or fewer than 30 closed opportunities | Stage-weighted pipeline plus scenario overlay; mark Low sample | Not enough history for cohort curves |
| 12 or more months, stable stages | Cohort (lag) model by opportunity creation month, plus stage-weighted for current-quarter deals | Captures timing and slippage |
| Pre-pipeline stage (new market, pre-revenue) | Driver-based funnel model from `gtm-frameworks/references/value-driver-tree.md` with assumption ranges | No history; assumptions explicit |
| High volume transactional | Time-series baseline (seasonal naive or exponential smoothing) plus driver adjustments | Use only when at least 2 seasonal cycles exist |
| Budget-level, multi-channel | Marketing mix output from `attribution.md` section 5 | Needs enough history |

## 2. Stage-weighted pipeline
Formula: Expected value = sum over open opportunities of amount x P(stage), expected close by date from stage age and median cycle.
- Calibrate P(stage) from history: P(stage s) = closed-won opportunities that ever reached stage s / all opportunities that ever reached stage s, over the last 4 to 8 quarters. Do not use CRM default probabilities unless they reproduce history within tolerance.
- Segment probabilities by deal size band and source when each cell has 20 or more deals (default); otherwise pool and flag.
- Age penalty: if an opportunity has sat in its stage longer than the 75th percentile of historical stage duration, multiply P by the observed survival ratio for such aged deals (compute from history), or exclude to a "stale" bucket.
- Timing: expected close month = today + median remaining days from stage; spread across months using the historical distribution rather than the rep's close date.
- Output three lines: commit (late stage, young, with next step), best case (weighted), pipeline (unweighted) with the weights shown.

```python
import csv, statistics as st
from collections import defaultdict
# opportunities.csv: opp_id, created, stage_history (semicolon list "stage@YYYY-MM-DD"), amount, status (open|won|lost), closed
def stage_probs(rows, stages):
    reached = defaultdict(int); won_from = defaultdict(int)
    for r in rows:
        if r["status"] == "open": continue
        seen = {s.split("@")[0] for s in r["stage_history"].split(";")}
        for s in stages:
            if s in seen:
                reached[s] += 1
                if r["status"] == "won": won_from[s] += 1
    return {s: (won_from[s] / reached[s] if reached[s] else None, reached[s]) for s in stages}
def expected_value(open_rows, probs):
    tot = 0.0
    for r in open_rows:
        stage = r["stage_history"].split(";")[-1].split("@")[0]
        p = probs.get(stage, (None, 0))[0]
        if p is not None: tot += float(r["amount"]) * p
    return tot
```

## 3. Cohort (lag) model
1. Group opportunities by creation month. For each cohort compute cumulative closed-won amount (or count) by months since creation: the conversion curve C(k).
2. Use the median curve over the last 6 or more cohorts (default) with the min and max as band; weight recent cohorts higher only if the sales process changed (note it).
3. Forecast for future month m = sum over cohorts of created amount x (C(k+1) - C(k)) for each cohort age k; for cohorts not yet created use the pipeline-creation forecast (leads x lead-to-opp x average amount, each as a range).
4. Combine: committed (open stage-weighted) plus not-yet-created (driver model) = total range.
5. Fit check: back-test by forecasting each of the last 2 to 4 periods using only data available then.

## 4. Driver-based creation forecast (top of funnel)
Pipeline created = qualified leads x lead-to-opp rate x average opportunity amount. Each driver gets a low, base, high with the evidence for each (trailing 3 and 6 period medians, planned spend, capacity). Tie lead volume to budget with channel CPQL (`kpis.md`). Capacity check: leads that sales cannot work within SLA do not convert at the historic rate; cap them using `gtm-operations` capacity planning.

## 5. Scenario overlay
Run `gtm-frameworks/references/scenario-planning.md`. Scenarios change named drivers, for example conversion rate, CPQL inflation, sales capacity, cycle length, churn. Table:

| Scenario | Narrative (2 sentences) | Driver settings | Pipeline | Revenue | Spend needed | Trigger indicator and threshold |
|---|---|---|---|---|---|---|

No probability weights unless a statistical basis exists; if the client insists on a single budget number, name the base case and show the range beside it.

## 6. Accuracy tracking
- Commit each forecast to `70_measurement/analytics-roi__forecast.json` with timestamp, method, drivers, range; never overwrite.
- WAPE = sum of absolute errors / sum of actuals. Bias = sum of (forecast - actual) / sum of actuals. Report both over a rolling window of at least 4 periods.
- Forecast accuracy = 1 minus WAPE (report as a ratio).
- Recalibrate when bias keeps the same sign for 3 consecutive periods or WAPE exceeds the client tolerance (default: set at first back-test; do not assert a norm).
- Compare against a naive baseline (prior-period actual, or seasonal naive). A model that does not beat the naive baseline is not used.

```python
def wape(actual, forecast):
    return sum(abs(a - f) for a, f in zip(actual, forecast)) / sum(actual) if sum(actual) else None
def bias(actual, forecast):
    return (sum(forecast) - sum(actual)) / sum(actual) if sum(actual) else None
```

## 7. Coverage and gap-to-target
- Required pipeline = remaining target / historical win rate (cohort-based). Coverage = open pipeline in window / required pipeline. Default floor for action: coverage below the level that history shows was needed to hit target; state it from data, not a generic multiple.
- Gap plan: list levers (more pipeline, higher win rate, larger deals, faster cycle) with the value driver tree leverage, each with owner and date.

## 8. Failure modes
- Using CRM default stage probabilities untested.
- Counting stale deals at full weight.
- Reps' close dates taken as truth.
- One-number forecast.
- Re-forecasting history after the fact: forecasts are immutable once committed.
- Pipeline created counted as pipeline available in the same quarter when the cycle is longer than the quarter.
