# CRO playbook: research, hypothesis, prioritise, test, learn

Load at P3. Source logic kept: funnel decomposition, five cause categories (traffic quality, friction, trust, clarity, value or pricing presentation), hypothesis form, impact/confidence/effort scoring, guardrail metrics. Upgraded with research methods, PIE/ICE rubrics, low-traffic methods and quality guards.

## Cycle
Research → Diagnose → Hypothesise → Prioritise → Design → Test → Decide → Learn. One focus stage per cycle (default cycle length: four to six weeks, longer where volume is low).

## 1. Focus stage selection
Overall conversion = product of stage conversions. For each stage compute with `[CODE]`: entries, completions, rate, volume lost = entries - completions, and an improvability judgment (0-3) from evidence. Focus = max(volume lost x improvability), tie broken by closeness to revenue. Also check by device, source, new vs returning, geography, and plan; a blended rate can hide a broken segment (for example mobile checkout).

```python
# funnel.py: stage conversion and volume lost (inputs: list of (stage, entries))
def funnel(stages):
    out = []
    for i in range(len(stages) - 1):
        a, b = stages[i][1], stages[i + 1][1]
        out.append({"from": stages[i][0], "to": stages[i + 1][0], "entries": a, "completions": b,
                    "rate": b / a if a else None, "lost": a - b})
    return out
```

## 2. Research methods (use at least two independent sources per cause)
| Method | Answers | Minimum evidence rule |
|---|---|---|
| Funnel and path analytics | Where and for whom do people drop | Counts per stage, segment, device |
| Form and field analytics | Which field causes abandonment or errors | Per-field drop and error counts |
| Session recordings and heatmaps | What users try and miss | Watch a defined sample (default 30 sessions per segment) and tally patterns; do not generalise from one clip |
| On-page and exit surveys | Why they hesitate | Real verbatims, coded; report n |
| Support tickets, chat logs, sales call notes | Repeated confusion, objections | Tag 30 or more items; count themes |
| User tests (5 per segment as a start) | Task failure, comprehension | Task success counts and notes |
| Heuristic review | Clarity, relevance, friction, trust, accessibility, speed | Checklist below; label as hypothesis until evidence agrees |
| Speed and stability | Slow or janky experiences | Field data against the Core Web Vitals "good" thresholds: LCP 2.5 s or less, INP 200 ms or less, CLS 0.1 or less at the 75th percentile (web.dev, re-verify before use) |
| Competitor and alternative review | Reference points buyers compare | Observed pages only |

## 3. Heuristic checklist (hypothesis generator)
- **Clarity:** In five seconds can a new visitor say what it is, who it is for, and what happens next? One primary action per screen. Plain headline stating the outcome.
- **Relevance:** Message matches the ad, email or search intent that brought the visitor (scent).
- **Value and price presentation:** Plans comparable; the recommended fit is clear; costs (shipping, taxes, fees) shown early; no hidden surprises at checkout; guarantees and cancellation terms stated truthfully.
- **Trust:** Real proof near the decision (named customers with consent, real reviews, security and policy information, contact details); no fabricated testimonials, counters or badges.
- **Friction:** Fewest fields; sensible defaults; clear errors; guest or social login options where appropriate; autofill works; payment options matching the market; no forced account before value.
- **Urgency:** Only genuine deadlines and capacity; fake scarcity is prohibited.
- **Accessibility:** Keyboard navigation, contrast, labels, alt text, focus states, error messaging; accessibility fixes are CRO and compliance.
- **Mobile:** Tap targets, sticky actions, keyboard types, load speed.
- **Traffic quality:** Mismatch between audience and offer shows as high bounce with low engagement from specific sources; fix at the source (`campaigns-launches`).

## 4. Hypothesis format
"If we change [element] for [segment/page], [metric] will [direction] by at least [MDE], because [mechanism], as evidenced by [source]." Reject if no mechanism, no evidence source, or more than one change (unless labelled a package test).

## 5. Prioritisation rubrics
Use ICE (default) or PIE; show scores. Do not mix within one backlog.

**ICE** (each 1-10; score = mean):
| Score | Impact (effect on the primary metric if it works) | Confidence (evidence strength) | Ease (effort and risk) |
|---|---|---|---|
| 1-3 | Small, minor segment | Opinion only | Weeks of engineering or legal |
| 4-6 | Moderate, one segment | One supporting source | Days of work |
| 7-10 | Large, high-traffic stage | Two or more independent sources agree | Hours, no engineering |

**PIE** (each 1-10; score = mean): Potential (headroom from the gap to best-performing segment or reference), Importance (traffic and revenue through the page), Ease.

Tie-breakers: higher confidence; lower risk to retention quality; learning value (resolves a belief affecting many pages).

## 6. Test design and method choice
| Situation | Method |
|---|---|
| Enough volume per computed sample size within a reasonable window | A/B test (`experiment-design`) |
| Volume low but traffic stable | Bolder single change, longer test, higher-volume proxy tied to the same mechanism |
| Volume very low (computed duration more than eight weeks) | Qualitative validation first (user tests, interviews), then a labelled pre/post with seasonality and traffic mix noted |
| Change cannot be randomised (pricing seen by all, legal) | Geo or time-split with a control, or phased rollout with holdout |
| Lifecycle or messaging | Holdout group (no message) plus variant tests |
Always: one primary metric (the real conversion, not clicks), a quality guardrail (downstream retention, refund, lead acceptance, support contacts), a technical guardrail (errors, speed), pre-registered decision rule, no peeking, SRM check, at least one full business cycle (default two weeks of runtime minimum even when the sample is reached sooner, unless the traffic is daily-stable and the client agrees).

## 7. Decision and rollout
Per `experiment-design`: ship (interval excludes zero, lift at least MDE floor, no guardrail breach), keep control, or inconclusive. For shipped changes plan a post-rollout check and, for changes visible to returning users, re-check after the novelty period. Where a win lifts conversion but a quality guardrail moves the wrong way, treat as a loss and open P9.

## 8. Learning loop
Record in the experiment log: hypothesis, result, effect with interval, guardrails, mechanism confirmed or not, what to test next. Quarterly: count tests, win rate, share that changed a decision, average effect of shipped wins; review whether the backlog is evidence-led.

## 9. Common page patterns (apply only when evidence agrees)
- Landing page: outcome headline, who-it-is-for line, one primary CTA, proof near CTA, objections answered, honest expectations for what happens after.
- Pricing page: tiers compared on the decision features, recommended tier labelled with fit logic, FAQs for billing and cancellation, no hidden fees.
- Sign-up: minimal fields, progressive profiling, value preview before account if possible.
- Checkout: guest option, total cost early, trust and policy visible, payment methods fit, error recovery, abandoned-cart follow-up (consented).
- Demo or contact forms (B2B): fields only needed to route and qualify; instant confirmation with next steps; speed-to-lead process; routing rules; measure qualified acceptance, not form fills.

## Failure modes
| Symptom | Cause | Recovery |
|---|---|---|
| Backlog of 50 untested opinions | No research | Do research step; delete items lacking mechanism |
| Cosmetic tests only | Easy ideas first | Weight Impact and Confidence; include message and offer tests |
| Lift in clicks, none in outcomes | Wrong primary metric | Use the true conversion event |
| Winner shipped, revenue flat | Quality shift or novelty | Check cohort retention; re-test later |
| Everyone tests the same page | Overlap | Sequence or split audiences |
