---
id: customer-journey-mapping
title: Customer journey mapping (evidence-labelled, metric-linked)
kind: framework
use_when: Find where in one segment's relationship with the company conversion, activation, retention or expansion is lost, and what to fix first.
inputs: [segment, product, stage list, touchpoints, qualitative evidence, quantitative evidence per stage, business question]
outputs: [stage table, moments of truth, evidence gap list, metric linkage, stage-tagged recommendations]
related: [experiment-design, funnel-analysis, jobs-to-be-done, conversion-retention, customer-research, lifecycle-program]
notion_ids: [MCK-FR-012, MCK-AG-021, MCK-WF-013]
---

# Customer journey mapping

## Purpose
Make one segment's real sequence of experiences visible, stage by stage, so that fixes target the stage that controls the outcome. Origin: general UX/CX design practice (not proprietary to any consultancy). A map is a diagnostic, not a root cause: a flagged stage tells you where to research or test next.

## When not to use
- You have no defined segment. Define one first (`customer-research`, `gtm-frameworks/references/jobs-to-be-done.md`).
- The problem is a single page or form with known drop-off. Run the CRO cycle (`conversion-retention` P2) instead.
- You would be mapping all customers as one average. Never do this; one map per segment per product.

## Inputs
| Input | Rule |
|---|---|
| Segment and product | Exactly one of each per map |
| Stage list | Use company stages if they exist; otherwise start from the default below and adapt |
| Touchpoints per stage | Include human touchpoints (sales, support, CSM), not only digital |
| Qualitative evidence | Tickets, call notes, churn interviews, NPS or CSAT verbatims, session recordings. Real only. |
| Quantitative evidence | Entries, completions, time-in-stage, drop-off, cohort retention per stage |
| Business question | One sentence (for example "why do trials not become paid") |

Default stages (adapt names): Aware, Consider, Decide/Purchase, Onboard, First value (activation), Habit/Use, Renew or Repeat, Expand, Advocate or Churn.

## Procedure
1. Fix scope: segment, product, business question, time window of data. Write them at the top of the map.
2. Fix the stage list. For each stage define an entry event and an exit event that can be observed in data (for example Onboard: entry = account created, exit = activation event reached). A stage without observable events is an evidence gap.
3. Fill each stage row: customer goal, touchpoints, likely questions or doubts, emotional state, friction points, quantitative evidence.
4. Label every cell `E` (supplied evidence, cite the source file or row), `I` (inference from design knowledge) or `G` (gap, nothing known). Do not write quotes, scores or rates that were not supplied.
5. Compute stage conversion and time-in-stage with `[CODE]` where event data exists. Overall conversion equals the product of stage conversions. Rank stages by `volume lost x improvability`, not by lowest rate.
6. Mark one or two moments of truth: the stages where the experience most strongly determines continue, upgrade or leave. Require at least two independent evidence sources (data plus qualitative) before labelling a moment as confirmed; otherwise label it `hypothesis`.
7. Link each weak stage to one business metric (for example onboarding to activation rate and 90-day retention) and one owner role.
8. List evidence gaps, each with the cheapest closing method (10 support tickets read, 5 churn calls, one in-product survey, one funnel query) and a due date.
9. Write stage-tagged recommendations, each with an owner role, a metric, and the next procedure to run (CRO cycle, lifecycle program, experiment brief).
10. Set a refresh trigger: re-map after a pricing change, major release, new channel or segment shift, and at least every two quarters.

## Output schema
```markdown
# Journey map: <segment> x <product> (data window: <dates>)
Business question: ...
| Stage | Entry/exit event | Goal | Touchpoints | Doubts | Emotion (label) | Friction (label) | Volume in | Conv. out | Median time | Evidence label (Proven/Inferred/Unknown) |
## Moments of truth
1. <stage>: why, evidence, confidence (confirmed|hypothesis)
## Metric linkage
| Weak stage | Metric affected | Current value | Owner |
## Evidence gaps
| Stage | Gap | Cheapest closing method | Due |
## Recommendations
| # | Stage | Action | Owner | Metric | Next procedure |
```

## Interpretation rules
- Two independent sources agreeing outweigh one strong source. A single anecdote is `I`.
- Emotion cells are hypotheses unless a verbatim was supplied.
- A stage with high loss and a gap label is a research task first, not a redesign task.
- If a stage's conversion is high but the next stage's retention is low, suspect expectation mismatch at the earlier stage (promise versus reality), not the later stage.
- Compare cohorts by acquisition source before concluding; a blended map hides source-level differences.

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Map is full but every cell is plausible prose | Inferences presented as facts | Re-label every cell Proven/Inferred/Unknown; delete unlabelled cells |
| One map for all customers | Scope too wide | Split by segment; map the highest-revenue segment first |
| Recommendations are generic ("improve onboarding") | No metric or owner link | Require stage, owner, metric, next procedure per row |
| Map never updated | No refresh trigger | Add triggers in step 10 and log in `00_engagement/decisions.md` |
| Invented quotes | LLM filling gaps | Remove; mark G; schedule real research |

## AI execution prompt
```text
You are executing the customer-journey-mapping framework. Inputs: segment, product, stage list (or default), evidence files at <paths>, business question.
1. Build the stage table with observable entry/exit events. 2. Label every cell E, I or G; cite the source for each E. 3. Compute stage conversion and time-in-stage with code from the data supplied; never estimate missing numbers. 4. Rank stages by volume lost x improvability. 5. Name one or two moments of truth with confidence (confirmed needs two independent sources). 6. Link weak stages to a metric and an owner role. 7. List evidence gaps with the cheapest closing method. 8. Write stage-tagged recommendations with owner, metric and next procedure.
Do not invent quotes, scores, rates or research. Output the schema in the framework file, saved to 30_analysis/customer-journey-mapping__<segment>.md.
```
