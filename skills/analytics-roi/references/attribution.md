# Attribution and incrementality

Provenance: MCK-AG-024 (model selection logic, sensitivity check, incrementality framing). Added: self-reported attribution, incrementality designs, lightweight MMM, triangulation rules, privacy constraints.

Principle: every attribution output is a modelled estimate of credit, not proof of cause. Name the model and its bias first. Decisions that move budget need a second, independent view.

## 1. Option set

| Method | What it answers | Bias (state it) | Needs | Use when |
|---|---|---|---|---|
| Platform-reported | What each ad platform claims | Each platform over-claims its own view-through and last-touch; totals exceed 100 percent | Platform access | Only as an operating metric inside the platform, never to compare channels |
| First-touch | Which source created awareness | Over-credits top-of-funnel, ignores nurture and sales | Source captured on first record | Short brand-led journeys; diagnosing lead origin |
| Last-touch | Which touch preceded conversion | Over-credits branded search, direct, email; under-credits awareness | Any conversion log | Short, single-channel, low-consideration purchases; quick baseline |
| Linear | Equal credit to all touches | Over-credits low-value repeated touches | Touchpoint log | Cross-model sanity check |
| Position-based (default 40 first, 40 last, 20 spread across the middle) | Balanced view for multi-touch journeys | Weights are a choice, not data | Touchpoint log of 3 or more touches on a meaningful share of conversions | Considered B2B journeys with moderate data |
| Time-decay | Credit grows toward conversion | Under-credits early demand creation | Touchpoint timestamps | Journeys with a defined buying window |
| Data-driven (algorithmic) | Credit from observed path differences | Opaque, needs volume, still correlational | Default minimum: several hundred conversions over the lookback and clean path data (override with client data volume) | Large volume, trackable digital journeys |
| Self-reported (open-text "How did you hear about us" plus a coded dropdown) | Where buyers say they learned of you; reveals dark social, communities, podcasts, word of mouth | Recall bias; recency bias; prompted options bias | A required field on forms and demo booking; coding rubric | Always, as a second view, especially B2B and low-volume; the primary view when tracking is thin |
| Incrementality test | Causal lift of a channel or campaign | Needs sample and discipline; measures one channel at one time | See section 4 | Before any large reallocation or cut; to calibrate other methods |
| Marketing mix model (lightweight) | Contribution of channels from aggregate spend and outcome time series | Needs variation in spend; confounds with seasonality unless modelled; needs calibration | See section 5 | Budget-level allocation across 4 or more channels with enough history |

Privacy and tracking reality: browser and OS privacy controls, consent requirements and platform walled gardens reduce user-level path data. Treat touchpoint-level data as incomplete by default, record the consent basis, and prefer aggregate methods (self-reported, lift tests, MMM) where user-level tracking is weak. Re-verify current platform policy before relying on any tracking feature.

## 2. Selection rules (apply in order; state the rule that fired)
1. Classify the data: touchpoint-level / channel-summary / platform-reported-only.
2. Platform-reported-only: do not rank channels. Add self-reported capture and a CRM source field first (P6 step 5). Output: "attribution not yet decision-grade", with a tracking plan.
3. Channel-summary data: use first-touch and last-touch from the CRM record plus self-reported; compare.
4. Touchpoint-level with fewer than 3 touches on most conversions: last-touch plus linear.
5. Touchpoint-level, multi-touch, moderate volume: position-based as primary; last-touch and self-reported as comparators.
6. High volume and clean paths: data-driven as primary only if its output is stable across two time splits; keep position-based as comparator.
7. Any decision that moves more than a defined share of budget (default: more than one fifth of a channel's spend, or any pause): require an independent view (section 4 or 5) or an explicit "decision made on correlational evidence" note signed off by the client.
8. Low volume (a few conversions per month): do not model. Use self-reported coding of every conversion, qualitative path review, and sequential pauses.

## 3. Procedure (P6 detail)
1. State decision, journey length, data level, current model.
2. Pick the primary model by section 2; list known biases in one sentence.
3. `[CODE]` score credit. Minimal pattern:
```python
def position_based(path, first=0.4, last=0.4):
    n = len(path)
    if n == 1: return {path[0]: 1.0}
    mid = 1 - first - last
    w = [first] + [mid / (n - 2)] * (n - 2) + [last] if n > 2 else [first / (first + last), last / (first + last)]
    out = {}
    for ch, wt in zip(path, w): out[ch] = out.get(ch, 0) + wt
    return out
# aggregate: sum credit per channel across converting paths; weight by revenue if available
```
4. Score the same paths under last-touch, linear and self-reported (if available). Output table: channel | primary credit | last-touch | self-reported | rank change | flag.
5. Flag channels with large model-dependence (default: rank change of 2 or more places, or credit swing above one third of the channel's value).
6. For each flag, name the independent check and its cost.
7. Write budget implications in two lists: Safe now (agreed by all views, or low-stakes) and Test first (model-dependent).

Output table skeleton:

```markdown
| Channel | Spend | Credit (primary: position-based) | Last-touch | Self-reported | Rank change | CAC on primary | Flag |
```

## 4. Incrementality (design catalogue)

| Design | Mechanism | Needs | Use when | Main risk |
|---|---|---|---|---|
| Audience holdout / conversion lift | Randomly withhold ads from a share of the target audience | Platform lift tool or ad-platform audience split; enough conversions | Paid social, display, video, programmatic | Platform-run lifts are not independent; leakage |
| Geo holdout (matched markets) | Turn spend off or down in matched regions; compare to control | Several comparable regions; weekly outcome data by region | Search, video, TV, out-of-home, any channel with regional data | Poor matching; spillover; need pre-period fit |
| Budget pause / on-off | Pause or halve spend for a period and read total outcomes | Stable baseline; no concurrent launches | Small teams with no region data | Seasonality confounds; use a pre-registered window and a comparison period |
| Switchback | Alternate on and off by time block | Fast-reacting outcomes | Always-on performance channels | Carryover effects |
| Randomised outreach holdout | Randomly withhold a share of accounts or contacts from a programme | CRM; enough accounts | Outbound, email, nurture, ABM | Contamination via other touches |
| Sequential pauses plus self-reported shift | Pause one channel per period, track self-reported and pipeline | Low volume | Very small companies | Weak statistical power; read as directional |

Design spec (put in `analytics-roi__test-design.md`, use `gtm-frameworks/references/experiment-design.md`):
1. Hypothesis in falsifiable form: "Pausing X for N weeks reduces new qualified pipeline by at least M."
2. Unit, randomisation, control definition, duration (cover at least one full buying cycle slice or the lag between touch and conversion; state the lag).
3. Primary metric (total business outcome, not platform conversions), guardrail metrics.
4. Minimum detectable effect and the volume needed; if the test cannot reach it, do not run it; choose a lower-power design and label directional.
5. Pre-registered decision rule: scale, hold, cut thresholds. Write it before launch.
6. Kill criteria: guardrail breach (for example pipeline below a floor) ends the test.
7. Approval: `[APPROVAL]` because it withholds spend or audience.
8. Read-out: effect with interval, not just a p-value; compare to the attribution estimate and record the calibration gap (incremental share = lift / platform-claimed conversions) for use in later budget models.

## 5. Lightweight MMM
- Preconditions: at least 2 years of weekly data (default; fewer means seasonality cannot be separated), 4 or more channels with real week-to-week spend variation, an outcome series (new customers or pipeline), control variables (price, promotions, seasonality, macro events). If these fail, do not fit; say why and use sections 3 and 4.
- Tools: open-source options exist (Google Meridian, Meta Robyn, PyMC-Marketing). Check current versions and licences before use `(re-verify before use)`. Prefer a Bayesian setup where priors can be calibrated with incrementality test results.
- Method: adstock (carryover) and saturation (diminishing returns) per channel, seasonality and trend, controls; calibrate with lift test results; report intervals; validate on a hold-out window; report out-of-sample error.
- Outputs: contribution by channel with intervals, response curves, marginal return at current spend, budget scenarios. Never present point estimates without intervals.
- Use: allocation across channels at the budget level, quarterly refresh. Not for creative or campaign-level decisions.
- Failure signs: wide intervals on every channel, collinear spend patterns (all channels move together), unstable estimates between refits: report "not identifiable" and run tests instead.

## 6. Triangulation and decision rule

| Views agree? | Action |
|---|---|
| Primary model, self-reported and any test all point the same way | Act; log as Proven if a test exists, else Inferred |
| Models disagree but a test exists | Follow the test; record the gap |
| Models disagree and no test | Do not make a large irreversible move; run a test or a staged reduction |
| Only one view exists | Treat as Unknown; collect a second view first |

## 7. Tracking-quality fixes to recommend (ordered by cost)
1. Required, coded "How did you hear about us" on every form and booking page, plus an open-text field.
2. UTM policy: fixed lowercase naming, allowed values list, builder sheet; reject unlabelled campaign links; audit coverage monthly.
3. CRM: first-touch source, last-touch source, original campaign, and creation-source fields locked from edits by sales; lifecycle timestamps.
4. Offline capture: event scans, call tracking, partner referral codes.
5. Server-side or first-party event collection where the client has consented traffic and engineering capacity.
6. Consent and retention record for any user-level tracking.

## 8. Failure modes
- Declaring a model "right" because it matches expectations.
- Comparing channels using platform-reported conversions.
- Cutting branded search because last-touch credits it (it harvests demand others created); test before cutting.
- Treating a self-reported answer such as "Google" as a channel instead of coding it.
- Running an MMM on 20 weeks of data.
- Reporting lift without the interval or without the pre-registered rule.
