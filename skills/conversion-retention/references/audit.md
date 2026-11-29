# Conversion, Retention and Expansion audit

Source: Conversion, Retention and Customer Growth audit (CRO, journey, lifecycle, retention and CLV; coordination of conversion with lifetime value), rescored 0-4 and extended with activation, churn diagnosis, expansion and experimentation rigour. `gtm-diagnostic` reads this file.

## Scope
Assess how the company converts prospects, gets customers to first value, retains them, expands them, and manages conversion and lifetime value together. Out of scope: acquisition channel mechanics (`campaigns-launches`, `demand-generation`), attribution modelling (`analytics-roi`), pricing level (`gtm-strategy`). Score from artifacts; when only the client's statement exists, cap at 2 and mark `self-reported`.

## Dimensions
| Dimension | What good looks like | Evidence | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|
| D1 Funnel visibility | Stage-level rates, volume, segment and source cuts | Dashboards, exports | No funnel data | Top-level rate only | Stage rates, no segments | Segments, sources, trends | Reviewed weekly; drives backlog |
| D2 CRO practice | Research-led hypotheses, scored backlog, tests with rules and guardrails | Backlog, test log | None | Ad hoc changes | Backlog, no rules | Rules, sample sizing, guardrails | Learning loop; velocity tracked |
| D3 Journey understanding | Evidence-labelled map per segment, moments of truth, gaps tracked | Map, research | None | Opinion map | Map with some evidence | Evidence-labelled, linked to metrics | Refreshed on triggers; used in decisions |
| D4 Onboarding and activation | Defined activation event, time to first value, instrumented path | Event spec, reports | Not measured | Qualitative only | Metric defined | Tested, segmented | Continuously optimised; causal checks |
| D5 Retention and churn diagnosis | Voluntary/involuntary split, cohorts, coded reasons, validated risk signals | Cohort tables, reasons | None | Single churn number | Cohorts exist | Coded reasons, validated indicators | Interventions measured; saves tracked |
| D6 Lifecycle marketing | Stage-based, behaviour-triggered, suppression, holdout, consent | Journey configs, messages | Single stream | Calendar stages | Some triggers | Full triggers, caps, transitions | Incrementality measured |
| D7 Expansion and NRR | Validated signals, plays, NRR components tracked, guardrails | Billing data, plays | Not tracked | Revenue only | NRR tracked | Signals and plays | Plays tested; guardrails active |
| D8 CLV and economics | CLV by cohort or segment as a range, payback known | Model, finance data | None | Rough guess | Simple CLV | Cohort-based, margin-adjusted | Used to set acquisition limits |
| D9 Joint conversion and retention governance | Shared review, guardrails on every conversion change, aligned incentives | Review minutes | Silos | Occasional | Scheduled | Guardrails reviewed | Trade-offs caught and corrected |
| D10 Data, consent and compliance hygiene | Events trusted, consent recorded, unsubscribe honoured | Tracking audit, consent records | Unknown | Gaps | Basic | Audited | Monitored |

## Red flags
- Overall conversion reported with confidence but no stage breakdown.
- Journey map older than the last pricing or major product change, or built without evidence.
- Lifecycle messaging entirely calendar-based; same upsell to everyone at renewal.
- Retention not visible by acquisition source or cohort.
- Conversion tests with no pre-set rule or no guardrail; winners called early.
- Activation defined from correlation and never validated.
- Discounts, long trials or loosened qualification introduced without a retention check.
- Churn reasons that are guesses; voluntary and involuntary mixed.
- Messaging sent without a consent basis or unsubscribe path.
- Acquisition targets by volume only with no quality measure.

## Maturity levels
Average D1-D10 (0-4); report the lowest dimension separately.
| Average | Level |
|---|---|
| below 1.0 | Ad hoc: reactive, undocumented, no shared customer view |
| 1.0-1.9 | Developing: pockets of practice, disconnected from retention |
| 2.0-2.9 | Established: documented funnel, map and some lifecycle messaging; gaps in triggers, segmentation or joint review |
| 3.0-3.5 | Advanced: managed and reviewed; behavioural triggers; joint visibility |
| above 3.5 | Leading: conversion and lifetime value managed jointly; guardrails have caught and corrected a trade-off; incrementality measured |

## Findings format
```markdown
| ID | Dimension | Finding | Score (0-4) | Evidence (path or self-reported) | Risk if unaddressed | Recommended action (procedure) | Owner | Priority | Effort (1-3) |
```
Label each finding Proven / Inferred / Unknown. Order by risk x ease.

## 30/60/90 roadmap skeleton
- **Days 1-30:** baseline (P1): stage funnel, cohort retention by source, churn split, CLV range; inventory events and consent; pick top finding per dimension; fix tracking gaps.
- **Days 31-60:** journey map for the main segment (P2); launch the first scored CRO cycle with a registered test (P3); define activation event and instrumentation (P4); draft the lifecycle stage structure and the most under-served stage (P6).
- **Days 61-90:** launch the highest-priority lifecycle stage with a holdout (P7); first joint conversion and retention review (P9); churn diagnosis findings and top interventions (P5); re-score the focus dimensions.

## AI audit prompt
```text
You are auditing Conversion, Retention and Expansion maturity using conversion-retention/references/audit.md. For D1-D10: list the evidence files reviewed (paths), score 0-4 per the anchors, cite the artifact line that justifies the score, and mark "self-reported" (cap 2) where no artifact exists. Do not assign scores from assumptions; where the client self-scored, record theirs and flag inconsistencies with evidence. Compute the average and level, name the lowest dimension, write findings in the findings format, and produce a 30/60/90 roadmap naming procedures P1-P11 from conversion-retention/SKILL.md and owners. Never fabricate scores, evidence or statistics. Save to 30_analysis/conversion-retention__audit.md.
```
