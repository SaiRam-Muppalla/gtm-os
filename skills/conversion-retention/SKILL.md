---
name: conversion-retention
description: >-
  Raises conversion, activation, retention and expansion together: journey mapping, evidence-led CRO (research, hypothesis, ICE/PIE, test, learn), onboarding and activation design, churn diagnosis, expansion and net revenue retention, lifecycle triggers and message drafts, with conversion changes guarded by retention and lifetime-value metrics. Use when the user says conversion rate, CRO, landing page, funnel drop-off, onboarding, activation, churn, retention, renewal, expansion, upsell, NRR, lifecycle email, win-back, customer journey, or customer lifetime value.
metadata:
  version: "1.0.0"
  department: "08"
  modes: "consult, execute"
---

# Conversion, Retention and Expansion

Mission: find the stage that controls revenue, fix it with tested changes, carry customers through activation, renewal and expansion, and never let a conversion win damage customer quality.

## Use when
- Traffic, leads or trials exist but too few convert; a page, form, pricing or checkout underperforms.
- New customers do not reach first value; onboarding is vague or unmeasured.
- Churn, downgrades or non-renewal are rising or unexplained; at-risk accounts are not identified.
- Existing customers should expand (seats, plans, products) on usage evidence.
- Lifecycle communication is a single newsletter stream or calendar-only.
- Conversion and retention are reported in separate silos and might be working against each other.

## Do not use when
| Situation | Route to |
|---|---|
| Not enough traffic or leads yet | `demand-generation`, `campaigns-launches` |
| Message or positioning is unclear | `positioning-messaging` |
| Attribution modelling, executive reporting | `analytics-roi` |
| Sales-led closing, discovery, proposals | `sales-execution` |
| Cold outbound | `outbound-sequences` |
| Pricing level or packaging strategy | `gtm-strategy` (this skill only tests presentation and guards effects) |
| Roles, tooling and process at scale | `gtm-operations` |
| A bounded launch or campaign | `campaigns-launches` |

## Inputs
| Input | Required | Source | If missing |
|---|---|---|---|
| Segment and product in scope | yes | ask, profile | Ask; one segment per map and per program |
| Business goal and metric (activation, conversion, renewal, NRR) | yes | ask | Propose one with a reason; confirm |
| Funnel stages with entry and exit events | yes | ask, `connector:sheets` | Define from the default stage list; mark unobservable stages `gap` |
| Stage-level counts and rates for the last full period (and prior periods) | yes | analytics export, CRM | Request the exact query; do not estimate; run a measurement period |
| Retention, renewal, repeat-purchase data by cohort and acquisition source | yes for P5-P9 | CRM, billing | Request; if none exists, build the cohort table first (P1) |
| Unit economics (value per order or deal, gross margin, CAC) | for revenue impact, CLV | ask, finance | Label as assumption; compute ranges |
| Qualitative evidence (tickets, call notes, churn interviews, session recordings, survey verbatims) | recommended | ask, connector | Plan lightweight collection (P2 step 6); do not invent |
| Event and trigger inventory (what the product, CRM and billing record) | for P4, P6, P7 | engineering, CRM export | Build an inventory; mark `calendar fallback` where data is absent |
| Channels, consent records, sending limits, compliance constraints | for lifecycle | ask, profile | Ask; no sends without consent basis |
| Technical constraints (CMS, test tool, release cycle) | yes | ask | Assume no split-testing tool; propose pre/post with labelled bias |
| Voice and brand constraints | for drafts | profile | Ask |

## Modes
- **CONSULT** (default for "why", "audit", "what should we fix"): diagnose, rank stages and options, recommend with trade-offs, write plans and briefs.
- **EXECUTE** (triggered by "build", "write the emails", "set up the test", "run"): produce briefs, hypotheses backlog, message drafts, trigger specs, trackers and dashboards; execute authorised actions only. Drafting needs no approval; changing a live site, running a test on real traffic, sending messages or changing prices needs `[APPROVAL]`.

## Procedures

### P1. Shared baseline: funnel, retention and value
**Goal:** One quantitative picture linking acquisition to retention.
**Steps:**
1. Request exports: stage counts by period and source; customers by start period with activity or renewal flags; revenue by customer and month; CAC inputs.
2. With `[CODE]` compute: stage conversion and overall conversion (product of stages); retention and churn per period; cohort retention table by acquisition month and source; revenue retention (gross and net) if subscription revenue exists; simple and margin-adjusted CLV; CAC payback. Formulas in `conversion-retention/references/kpis.md`.
3. Show every number with period, source and a sample size; flag cohorts too small to read (default: fewer than 30 customers per cell) and label them `directional`.
4. Rank funnel stages by volume lost x improvability. Rank cohorts and sources by retention to expose quality differences.
5. State what data is missing and the cheapest way to get it.
**Artifact:** `30_analysis/conversion-retention__baseline.md`, `70_measurement/conversion-retention__baseline-data.json`
**Gate:** Every stage has a rate or `not supplied`; cohort table exists or the gap is a scheduled task; no invented figures.

### P2. Customer journey map and evidence plan
**Goal:** Locate moments of truth and evidence gaps for one segment.
**Steps:**
1. Run `gtm-frameworks/references/customer-journey-mapping.md` on one segment x product using P1 data and any qualitative evidence.
2. Label every cell E, I or G. Identify one or two moments of truth with confidence.
3. Link each weak stage to a metric and owner role; produce stage-tagged recommendations naming the next procedure (P3, P4, P5, P6).
4. Plan lightweight evidence collection for gaps: read the latest 20-30 support tickets and tag them; run 5 churn or lost-trial interviews with consent; add a one-question in-product survey; watch a sample of session recordings. Any customer contact needs `[APPROVAL]`.
**Artifact:** `30_analysis/conversion-retention__journey-map-<segment>.md`
**Gate:** Proven/Inferred/Unknown labels complete on every map cell; moments of truth named; each weak stage has a metric, owner, next step.

### P3. CRO cycle: research, hypothesis, prioritise, test, learn
**Goal:** Evidence-led test programme on the highest-value funnel stage.
**Steps:**
1. Pick the focus stage from P1 (largest volume lost x improvability). Record baseline rate, volume, devices and segments.
2. **Research** with `conversion-retention/references/cro-playbook.md`: quantitative (funnel, device, source, form-field and speed data), qualitative (recordings, surveys, tickets, user tests), heuristic review (clarity, relevance, friction, trust, urgency that is true, accessibility). Label findings evidenced or hypothesis.
3. **Diagnose** causes by category: traffic quality, friction, trust, clarity, value or price presentation. Distinguish a traffic-quality problem (route to `campaigns-launches` or `demand-generation`) from an on-page problem.
4. **Hypothesise**: "If we change [element] for [segment], [metric] will rise by at least [MDE], because [mechanism with evidence]."
5. **Prioritise**: score with ICE (impact, confidence, ease; 1-10 each; mean) or PIE (potential, importance, ease) per the rubric in `cro-playbook.md`; shortlist the top three; sequence independent tests in parallel only on different pages or audiences.
6. **Design tests** with `gtm-frameworks/references/experiment-design.md` and `gtm-templates/references/experiment-brief.md`: `[CODE]` for sample size and MDE; decision rule before launch; primary metric plus a retention or quality guardrail. If volume is too low, choose qualitative validation, a bolder single change, or a labelled pre/post.
7. **Run**: request approval for live exposure; monitor tracking, split ratio and external events; analyse once at the horizon.
8. **Learn**: ship, iterate or drop per the rule; log in `70_measurement/experiment-log.jsonl`; update the hypothesis backlog and the journey map.
**Artifact:** `40_strategy/conversion-retention__cro-backlog.md`, `60_execution/conversion-retention__experiment-brief-<EXP-ID>.md`
**Gate:** Backlog scored with visible scores; each selected test has hypothesis with mechanism, computed sample size, rule and guardrail; no live exposure without approval.

### P4. Onboarding and activation design
**Goal:** Get new customers to first value fast and measure it.
**Steps:**
1. Define the **activation event(s)**: the earliest observable behaviour that predicts retention. With `[CODE]`, compare retention of cohorts who did or did not do each candidate action in the first N days (N set from the product's cycle); choose the action with a clear retention gap, plausible causal story and controllable by onboarding. Correlation is not proof: validate with a test or holdout before declaring it causal.
2. Define time to first value and the activation rate; segment by source, plan, and role.
3. Map the path to activation: steps, friction, required inputs, help available. Remove or defer steps that do not contribute; pre-fill, default and template where possible.
4. Design the onboarding system using `lifecycle-and-expansion.md`: in-product checklist, empty-state guidance, a short welcome sequence triggered by behaviour (not calendar), human assist for high-value accounts, stuck-user triggers.
5. Write the instrumentation spec (events, properties, owners) so every step is measurable.
6. Register tests for the highest-uncertainty changes (P3 steps 4-8).
**Artifact:** `40_strategy/conversion-retention__onboarding-activation-plan.md`
**Gate:** Activation event justified with data and flagged correlation vs tested; instrumentation spec complete; metrics: activation rate, time to first value, 30/90-day retention (windows set by the client).

### P5. Churn and retention diagnosis
**Goal:** Explain why customers leave and which levers matter.
**Steps:**
1. Split churn: voluntary (customer chose) vs involuntary (failed payment, expired card); logo vs revenue; by tenure band, segment, source, plan, and first-value status.
2. Build survival curves and cohort tables with `[CODE]`; find where the hazard peaks (early life, renewal date, specific milestone).
3. Build a reason taxonomy from real data: exit survey answers, cancellation notes, tickets, interviews (with consent). Code each case to a reason; report counts with the sample size; do not invent reasons.
4. Root-cause with `gtm-frameworks/references/root-cause-analysis.md` on the top reasons: expectation gap from acquisition, activation failure, product gap, price or value, competitor, service failure, involuntary billing.
5. Define leading indicators of risk (no activation, usage drop, seats unused, support escalations, payment failure, champion change); fit a simple health score (rules first; model only with enough data) and validate it on past cohorts with `[CODE]` before using it to trigger action.
6. Prioritise levers by revenue at risk x tractability; write interventions (fix activation, dunning, save offers, success plays, product feedback) and tests.
**Artifact:** `30_analysis/conversion-retention__churn-diagnosis.md`
**Gate:** Voluntary and involuntary separated; reasons coded from real cases with n; hazard peak identified; health-score validated or marked unvalidated; levers ranked.

### P6. Lifecycle program design (triggers and transitions)
**Goal:** Behaviour-triggered communication for one segment.
**Steps:**
1. Define lifecycle stages with observable entry and exit events (default set: onboard, activate, habit, expand, renew, at-risk, win-back, advocate); adapt to the model (subscription, repeat purchase, long cycle).
2. Build the trigger inventory (event, source system, freshness, owner) and mark gaps; use `calendar fallback` only where no behavioural data exists.
3. For each stage define objective, trigger, channel, message theme, call to action, suppression, success metric, and transitions; define escalation for at-risk (different channel, offer, sender) instead of repeating the message.
4. Require a usage signal behind every upsell or cross-sell; never time alone.
5. Set frequency caps, quiet rules, consent basis per channel, unsubscribe and sender identity; a random holdout group for measuring incrementality.
6. Set build order by impact on the goal metric; use `conversion-retention/references/lifecycle-and-expansion.md` for trigger catalogues and plays.
**Artifact:** `40_strategy/conversion-retention__lifecycle-program-<segment>.md` (template `gtm-templates/references/lifecycle-program.md`)
**Gate:** Every stage has entry/exit events, trigger or labelled fallback, suppression and metric; upsells justified by signals; holdout defined; compliance basis recorded.

### P7. Lifecycle message drafts and trigger specs (EXECUTE)
**Goal:** Ready-to-review drafts and build specs.
**Steps:**
1. For each stage in build order, write for each message: trigger logic as pseudo-query or event rule, audience and suppression, channel, subject or title and preview, body, CTA, link with UTM (`utm_medium=email` or `in-app`, `utm_campaign=<lifecycle-id>`), fallback plain-text, and send-time rule.
2. Write in the client's voice from `profiles/`; one purpose per message; plain language; no invented numbers, testimonials or urgency; honest unsubscribe path.
3. Draft in `50_assets/conversion-retention__lifecycle-messages-<segment>.md` with status `drafted`; run `qa-red-team` on claims; request `[APPROVAL]` for copy and for activation in the sending system.
4. Provide the test plan for subject, offer and timing using P3 step 6.
5. After activation, verify the first live sends (arrival, rendering, links, suppression working) before status `verified`.
**Artifact:** `50_assets/conversion-retention__lifecycle-messages-<segment>.md`, `60_execution/conversion-retention__trigger-specs-<segment>.md`
**Gate:** Every message has trigger, suppression, CTA, UTM; claims sourced; approval recorded before any send.

### P8. Expansion and net revenue retention
**Goal:** Grow revenue from existing customers on evidence of value.
**Steps:**
1. Compute gross and net revenue retention, expansion, contraction and churn components per cohort with `[CODE]` (formulas in `kpis.md`).
2. Identify expansion signals from usage: seat or workspace saturation, limit hits, feature adoption beyond the current plan, new team adoption, integrations, executive sponsor activity; test their predictive value on past accounts before relying on them.
3. Define plays per signal (in-product prompt, success outreach, tailored offer, customer story request), owner role, entry/exit rules, and suppression for accounts at risk, in dispute or in onboarding.
4. Guard trust: no expansion prompts before activation; track complaints and downgrade rates as guardrails.
5. Hand sales-led expansion opportunities to `sales-execution` with the signal evidence.
**Artifact:** `40_strategy/conversion-retention__expansion-plan.md`
**Gate:** Each play tied to a validated or labelled-hypothesis signal; guardrails set; NRR components reported.

### P9. Conversion x lifetime-value coordination
**Goal:** Prevent conversion wins that hurt retention.
**Steps:**
1. For each live or proposed conversion tactic (discounts, trial length, qualification threshold, form friction, urgency claims) state the CLV risk and set a retention or quality guardrail.
2. Report conversion by cohort and source with downstream retention on one page; define a joint review (default: monthly for metrics, quarterly for the full review) with acquisition and retention owners.
3. When conversion rises and retention or renewal falls for two periods, open a review (journey, source mix, offer terms).
4. Align incentives: flag volume-only acquisition targets to the sponsor.
**Artifact:** `70_measurement/conversion-retention__joint-review-<period>.md`
**Gate:** Every conversion test has a guardrail with a review date; joint review held with both metric sets.

### P10. Dashboard and reporting
**Goal:** One connected view.
**Steps:** Build the KPI set from `kpis.md` as rows conforming to `kpi.schema.json`; weekly funnel and CAC, monthly retention, churn, CLV, expansion, activation; quarterly joint review. Use the executive summary format in `kpis.md`; call out sample sizes and trend length (at least three periods before declaring a shift).
**Artifact:** `70_measurement/conversion-retention__scorecard.md`
**Gate:** Each KPI has definition, source, period, trend and action; small-sample values flagged.

### P11. Audit
**Goal:** Score maturity.
**Steps:** Run `conversion-retention/references/audit.md` with evidence; produce findings and the 30/60/90 roadmap.
**Artifact:** `30_analysis/conversion-retention__audit.md`
**Gate:** Each score has evidence or `self-reported` (capped at 2).

## Deliverables
| Artifact | Path | Template | Schema |
|---|---|---|---|
| Baseline | `30_analysis/conversion-retention__baseline.md` | none | `kpi.schema.json` |
| Journey map | `30_analysis/conversion-retention__journey-map-<segment>.md` | none (framework output schema) | none |
| CRO backlog | `40_strategy/conversion-retention__cro-backlog.md` | none | none |
| Experiment briefs | `60_execution/conversion-retention__experiment-brief-<EXP-ID>.md` | `gtm-templates/references/experiment-brief.md` | none |
| Onboarding and activation plan | `40_strategy/conversion-retention__onboarding-activation-plan.md` | none | none |
| Churn diagnosis | `30_analysis/conversion-retention__churn-diagnosis.md` | none | none |
| Lifecycle program | `40_strategy/conversion-retention__lifecycle-program-<segment>.md` | `gtm-templates/references/lifecycle-program.md` | none |
| Lifecycle message drafts and trigger specs | `50_assets/`, `60_execution/` | `gtm-templates/references/lifecycle-program.md` | `message.schema.json` |
| Expansion plan | `40_strategy/conversion-retention__expansion-plan.md` | none | none |
| Joint review and scorecard | `70_measurement/conversion-retention__joint-review-<period>.md`, `__scorecard.md` | `gtm-templates/references/kpi-scorecard.md` | `kpi.schema.json` |
| Audit | `30_analysis/conversion-retention__audit.md` | none | none |

## Quality gate
All must be true; any false means revise before delivery.
- [ ] Every stage rate, retention figure and CLV input has a source, period and sample size, or is labelled `not supplied` or `assumption`.
- [ ] No invented statistics, quotes, tickets, research or benchmarks.
- [ ] Every cause of drop-off or churn is labelled evidenced or hypothesis.
- [ ] Every test has hypothesis with mechanism, computed sample size, decision rule before launch, and a retention or quality guardrail.
- [ ] Prioritisation scores are visible (ICE or PIE), not only a ranked list.
- [ ] Correlation-based findings (activation event, health score, expansion signal) are labelled, with the validation plan.
- [ ] Every lifecycle message has trigger, suppression, consent basis, CTA and metric; every upsell has a usage signal.
- [ ] Voluntary and involuntary churn are separated; small cohorts flagged.
- [ ] Nothing live was changed, sent or priced without a recorded approval; statuses follow the protocol vocabulary.

## Approval gates
`[APPROVAL]` is required (per `gtm-os/references/protocols/autonomy-and-approvals.md`) for:
1. Any change to a live page, form, checkout, pricing display or product flow, and any test exposing real users.
2. Sending or scheduling any message to customers or prospects; activating a lifecycle journey; changing sender identity.
3. Contacting customers for interviews or surveys; using customer data, quotes or names in assets.
4. Any discount, offer, price or terms change; any save offer or credit.
5. Importing or exporting personal data to a new tool; changing consent settings.
6. Spend on tools or paid features (never enabled by default; a second confirmation for paid or premium tiers).
Approval covers the stated scope and dates only.

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| "Improve the CTA and hero" advice | Generic CRO | Rebuild from evidence: stage data, qualitative findings, mechanism |
| Test ideas without baseline or volume | Skipped P1 | Run P1; compute feasibility; choose method for low traffic |
| Winner declared early | Peeking | Restore pre-registered horizon; rerun if broken |
| Conversion up, retention down | No guardrail, quality shift | P9 review; add cohort retention to the dashboard; adjust offer |
| Activation event chosen from correlation only | Confounded behaviour | Validate with a test or a holdout |
| Churn "reasons" fabricated | No data | Collect real cases; report counts; mark unknown |
| Lifecycle schedule is a calendar | No event data | Build event inventory; use labelled fallback |
| Upsell sent to everyone at renewal | Time-based rule | Require usage signal and suppression |
| Option overload (a 40-item backlog) | No prioritisation | Shortlist three; park the rest |
| Health score trusted without validation | Overfit or no backtest | Backtest on past cohorts; start with rules |

## Handoffs
| To | Pass |
|---|---|
| `campaigns-launches` | Landing and offer learnings, traffic-quality findings, segments that retain |
| `demand-generation` | Source-level retention and CAC-to-CLV evidence; lead quality criteria |
| `analytics-roi` | KPI definitions, cohort tables, experiment log, joint review |
| `customer-research` | Evidence gaps and interview needs |
| `positioning-messaging` | Expectation-gap findings between promise and product |
| `sales-execution` | Expansion and at-risk account signals with evidence |
| `gtm-operations` | Trigger specs, event inventory, tooling needs |
| `qa-red-team` | Test results and claims for verification |
| `gtm-os` | Status, approvals, decisions |

## References
- `conversion-retention/references/cro-playbook.md`: load at P3 for research methods, cause taxonomy, ICE/PIE rubrics, page patterns, low-traffic methods.
- `conversion-retention/references/lifecycle-and-expansion.md`: load at P4-P8 for onboarding, churn, triggers, plays, NRR.
- `conversion-retention/references/kpis.md`: load at P1, P8, P10 for formulas, sources, thresholds, actions.
- `conversion-retention/references/playbooks.md`: load to run the programmes end to end.
- `conversion-retention/references/audit.md`: load at P11 and for `gtm-diagnostic`.
- `conversion-retention/references/role-prompts.md`: load to delegate.
- `gtm-frameworks/references/customer-journey-mapping.md`, `gtm-frameworks/references/experiment-design.md`, `gtm-frameworks/references/funnel-analysis.md`, `gtm-frameworks/references/root-cause-analysis.md`, `gtm-frameworks/references/prioritization-matrices.md`: frameworks.
- `gtm-templates/references/lifecycle-program.md`, `gtm-templates/references/experiment-brief.md`, `gtm-templates/references/kpi-scorecard.md`: templates.
