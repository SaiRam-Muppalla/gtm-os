# Conversion, Retention and Expansion playbooks

Timelines are defaults `(default)`; owners are agent roles with a named human approver. Gates are checkable.

## PB-A: Coordinating conversion and customer lifetime value (source: playbook on coordinating conversion and customer lifetime value, upgraded)
**Objective:** raise conversion and lifetime value together; prevent short-term conversion wins that reduce quality.
**Applies to:** subscription, repeat-purchase and renewal or expansion businesses with some data. **Prerequisite:** conversion and retention data, ability to estimate CLV as a range, access to acquisition and retention owners, one journey map or willingness to build one.
**Owner:** conversion lead (agent roles `revops-analyst`, `customer-insights-analyst`, `copywriter`).
| Phase | Weeks | Work | Gate |
|---|---|---|---|
| 1 Baseline | 1-3 | P1 funnel, cohorts, CLV range, source quality | Baseline file with sample sizes |
| 2 Journey and diagnosis | 2-4 | P2 map; trade-off risk review of live tactics (discounts, trial length, qualification, friction, urgency claims) | Moments of truth; risk table |
| 3 Design | 3-6 | P3 backlog and briefs; P4 activation plan; P6 lifecycle stage design | Briefs with guardrails approved |
| 4 Implement and test | 5-9 | Run approved tests; launch first lifecycle stage with holdout | Tests running with verified tracking |
| 5 Joint review | 8-12 (longer if the renewal cycle is longer; schedule CLV review against the real renewal timeline) | P9 joint review: conversion with cohort retention together | Decision: scale, iterate or revert, per rule |
**Success metrics:** conversion at targeted stages; retention or renewal for cohorts from the improved funnel at a fixed checkpoint; CLV range by cohort before and after; guardrails without material decline.
**Failure points:** separate teams with no shared review; approximate CLV treated as precise; skipping the journey map; guardrails set but not reviewed; volume-only acquisition incentives left unchanged.

## PB-B: CRO programme (source: conversion rate optimisation workflow, upgraded)
Cycle of four to six weeks per focus stage.
| Phase | Work | Gate |
|---|---|---|
| Baseline | P3 steps 1-2; define funnel and rates | Rates recorded or marked unavailable |
| Research and diagnosis | Methods in `cro-playbook.md` | Each cause labelled evidenced or hypothesis |
| Prioritise | ICE or PIE with visible scores; top three | Scored backlog |
| Design and approve | Briefs, sample sizes, rules, guardrails | Approval for live exposure |
| Run | Monitor SRM and tracking; no peeking | Horizon reached |
| Decide and learn | Ship, iterate or drop; log; next cycle | Log updated |
**Metrics:** tests concluded with decisions per quarter; share shipped; effect of shipped wins; guardrail breaches caught. **Failures:** opinion-led ideas; underpowered tests; quality guardrail ignored.

## PB-C: Onboarding and activation sprint (six weeks)
1. Week 1: data pull and activation analysis (P4 steps 1-2). Gate: candidate activation events with retention gaps and sample sizes.
2. Week 2: friction map of path to first value; instrumentation gaps. Gate: spec.
3. Weeks 3-4: ship fixes and first behaviour-triggered messages after approval; set a holdout.
4. Weeks 5-6: read tests; decide; extend. Gate: activation rate and time to first value versus baseline, with guardrails.
**Failures:** activation event never validated; onboarding stops after week one; no human assist for high-value accounts.

## PB-D: Churn reduction programme
| Phase | Work | Gate |
|---|---|---|
| Diagnose (weeks 1-3) | P5: split, cohorts, coded reasons, risk signals | Reasons with counts; hazard peak |
| Fix involuntary (weeks 2-5) | Payment retry, card-expiry notices, dunning copy, update-payment path | Recovery rate measured |
| Fix voluntary root causes (weeks 4-10) | Activation, expectation gap, product feedback loop, success plays | Interventions tested with holdout |
| Operate (monthly) | Health score review, at-risk queue, saves tracked for post-save retention | Cohort curves improved or rule triggers |
**Failures:** one blended churn number; save offers that teach customers to threaten churn; a health score never backtested.

## PB-E: Lifecycle programme build (source: lifecycle marketing programme workflow, upgraded)
Build order by impact on the goal metric (default: onboard and activation first, then renewal window, then at-risk, then expand, then win-back).
| Phase | Work | Gate |
|---|---|---|
| Structure (week 1-2) | P6 steps 1-3 | Stage table with entry/exit events |
| Specify (week 2-4) | Trigger specs, suppression, caps, consent, holdout | Spec complete; ops can build |
| Draft (week 3-5) | P7 messages, approval | Copy approved |
| Launch and verify (week 5-6) | Activate stage by stage; verify first sends | Verified live |
| Measure (monthly) | Stage metrics, incrementality vs holdout | Decision log |
**Failures:** calendar disguised as lifecycle; no suppression; upsells without usage signals; no holdout so lift is unprovable.

## PB-F: Expansion and NRR programme
1. Compute NRR components by cohort (P8 step 1).
2. Validate expansion signals on history.
3. Launch one play at a time with guardrails and a holdout.
4. Review monthly; scale plays whose uplift holds and complaints do not rise; hand larger-account opportunities to `sales-execution`.
**Failures:** expansion prompts before activation; masking churn with expansion; pricing changes without approval.

## PB-G: Quarterly joint review
Agenda: dashboard (`kpis.md`), cohort quality by source, guardrail status, experiment log, churn reasons update, lifecycle stage performance, decisions and owners. Gate: minutes with decisions in `00_engagement/decisions.md`.
