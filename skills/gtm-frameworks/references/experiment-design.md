---
id: experiment-design
title: Experiment design (hypothesis, power, decision rule, guardrails)
kind: framework
use_when: Decide whether a change to a message, creative, page, offer, channel or targeting works before committing budget or rolling out.
inputs: [decision to inform, change, primary metric, baseline rate, weekly volume, constraints]
outputs: [hypothesis, design, sample size and MDE, decision rule, guardrails, execution brief, result record]
related: [customer-journey-mapping, funnel-analysis, conversion-retention, campaigns-launches, experiment-brief, hypothesis-driven]
notion_ids: [MCK-WF-018, MCK-WF-014]
---

# Experiment design

## Purpose
Produce an experiment whose result can be trusted and acted on: one decision, one primary metric, a pre-registered decision rule, sample size and minimum detectable effect (MDE) computed rather than guessed, and guardrail metrics that catch harm.

## When not to use
- Traffic cannot reach a feasible sample size in the time box (see step 5): use qualitative validation, a before/after with a stated bias, or a bigger change.
- The decision is already made or the change is legally or operationally required.
- The change is irreversible and cannot be exposed to a subset.

## Inputs
| Input | Rule |
|---|---|
| Decision | "If A, we will do X; if B, Y". If no decision changes, do not run the test. |
| Change | One variable. Bundled changes make a "package test"; label it so. |
| Primary metric | One metric, with exact numerator, denominator and unit of randomisation |
| Baseline rate and weekly eligible volume | Real data only. If missing, run a baseline-measurement week first. |
| Guardrails | At least one downstream-quality metric (for example 90-day retention, refund rate, unsubscribe rate, lead-to-opportunity rate) and one technical metric (error or latency) |
| Constraints | Maximum duration, maximum variants, seasonality windows, approvals |

## Procedure
1. Write the hypothesis: "If we change [element] for [segment], [metric] will [direction] by at least [MDE], because [mechanism grounded in evidence]." Cite the research or data behind the mechanism.
2. Choose design: A/B (default), A/B/n (only with a multiple-comparison correction), holdout (for lifecycle or paid incrementality), geo or time-split (when user-level randomisation is impossible), or pilot (no randomisation, directional only; label it).
3. Choose the unit of randomisation (user, account, session, geo) and keep it equal to the unit of analysis. For B2B with few accounts randomise by account.
4. Set the statistical parameters before launch (defaults): significance 0.05 two-sided, power 0.80, fixed horizon, one primary metric. Record them.
5. Compute with `[CODE]` (script below): required sample per arm for the target relative MDE, the MDE achievable at the available volume, and duration = 2 x n / weekly eligible volume, rounded up to whole weeks (minimum one full week and two business cycles where weekday effects exist). If duration exceeds the time box, enlarge the MDE, reduce variants, pick a higher-volume proxy metric tied to the same mechanism, or stop.
6. Write the decision rule before launch: ship if primary lift is positive, the confidence interval excludes zero at the set alpha, the observed lift is at least the MDE floor, and no guardrail breaches its limit. Keep control if the interval excludes zero in the negative direction or a guardrail breaches. Otherwise call it inconclusive and do not ship on a hunch. State the pre-agreed action for each outcome.
7. Set guardrail limits as numbers (for example "unsubscribe rate may not rise by more than X absolute"); X comes from the client's own tolerance, not from this file.
8. Run quality checks at launch and daily: traffic split matches design (sample ratio mismatch check, `srm_p` below 0.001 means stop and debug), tracking fires for every arm, no overlapping tests on the same audience, no external event (promotion, outage, press) in the window.
9. Do not peek and stop early on significance. If early stopping is required, pre-register a sequential method (alpha-spending) instead of using the fixed-horizon rule.
10. Analyse once, at the planned horizon, against the pre-registered rule. Report effect size with interval, not only a p-value. Run pre-declared segments only; label any other cut exploratory.
11. Record the result in `70_measurement/experiment-log.jsonl` and the experiment brief; state the learning and the next test. Failed and inconclusive tests are logged too.

## Output schema
```markdown
Experiment ID: EXP-<yyyy>-<nn>   Owner: <role>   Status: drafted|approved|attempted|completed (result in `outcome`)
Decision: ...   Hypothesis: ...   Mechanism evidence: <source>
Design: A/B|A/B/n|holdout|geo|pilot   Unit: ...   Variants: control + ...
Primary metric: <numerator/denominator>   Baseline: <value, source, window>
alpha 0.05 | power 0.80 | MDE (relative): ... | n per arm: ... | weekly volume: ... | weeks: ...
Guardrails: <metric, limit>   Decision rule: ship if ...; keep if ...; inconclusive if ...
Result: <effect, interval, SRM p, guardrails>   Decision taken: ...   Learning: ...   Next: ...
```

## Sample size, MDE and SRM script ([CODE])
```python
from statistics import NormalDist
from math import sqrt, ceil
N = NormalDist()

def n_per_arm(p1, rel_mde=None, abs_mde=None, alpha=0.05, power=0.80, two_sided=True):
    if abs_mde is None: abs_mde = p1 * rel_mde
    p2 = p1 + abs_mde
    za = N.inv_cdf(1 - alpha / (2 if two_sided else 1)); zb = N.inv_cdf(power)
    pbar = (p1 + p2) / 2
    num = (za * sqrt(2 * pbar * (1 - pbar)) + zb * sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return ceil(num / abs_mde ** 2)

def mde_for_n(p1, n, alpha=0.05, power=0.80, two_sided=True):
    lo, hi = 1e-6, 1 - p1 - 1e-6
    for _ in range(80):
        mid = (lo + hi) / 2
        if n_per_arm(p1, abs_mde=mid, alpha=alpha, power=power, two_sided=two_sided) > n: lo = mid
        else: hi = mid
    return hi   # absolute lift

def srm_p(n_a, n_b, expected=0.5):
    n = n_a + n_b
    chi = (n_a - n*expected)**2/(n*expected) + (n_b - n*(1-expected))**2/(n*(1-expected))
    return 2 * (1 - N.cdf(sqrt(chi)))
# Check: n_per_arm(0.05, rel_mde=0.10) = 31234 per arm (normal approximation).
```
For a continuous metric (revenue per visitor) use n = 2 x ((za + zb) x sd / delta)^2 with sd from real historical data; heavy tails need a log or capped transform decided before launch. For more than one comparison against control, divide alpha by the number of comparisons (Holm is acceptable).

## Interpretation rules
- Inconclusive is a valid result. It means the effect, if any, is below the MDE; do not re-run the same test hoping for significance.
- A significant result with a failed guardrail is a loss.
- A lift in a proxy metric (clicks) without a lift in the primary metric is not a win.
- Novelty effects: for changes visible to returning users, extend to at least two full cycles or re-check at a later date before rolling out.
- Interaction effects: do not run two tests on the same step for the same users.
- Small-volume rule: if required duration is more than eight weeks, do not run a split test; use qualitative validation or a bold, bundled change labelled as a package test.

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| "Winner" declared on day three | Peeking | Enforce fixed horizon; discard and rerun if rule was broken |
| Rule changed after results | No pre-registration | Reject analysis; restore the logged rule; record the breach |
| Sample size invented | No baseline | Run a baseline week; compute with `[CODE]` |
| SRM flagged | Assignment or tracking bug | Stop; fix; restart with fresh data |
| Many variants, no winner | Power spread thin | Cut to control plus one or two variants |
| LLM asserts significance from a screenshot | No raw counts | Ask for raw counts per arm; recompute with `[CODE]` |

## AI execution prompt
```text
You are executing the experiment-design framework. Inputs: decision, change, primary metric (numerator/denominator), baseline rate and window, weekly eligible volume, guardrails, time box.
Steps: write the hypothesis with mechanism evidence; pick the design and unit; set alpha 0.05, power 0.80 unless told otherwise; run [CODE] to compute n per arm, achievable MDE and duration; if duration exceeds the time box, adjust per the framework (never invent a baseline); write the decision rule and guardrail limits BEFORE launch; list launch checks including SRM; output the schema. After launch, wait for raw counts; analyse once against the pre-registered rule with [CODE]; log the record to 70_measurement/experiment-log.jsonl.
Never run or launch the test yourself: launching changes live traffic and needs approval.
```
