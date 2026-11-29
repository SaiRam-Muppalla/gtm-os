# Customer research and segmentation audit

Read by `gtm-diagnostic`. Source lineage: MCK-AU-003, rescaled to 0 to 4.

## Scope
Assess how well the company knows who buys and why, how well that knowledge is documented and validated, and how consistently it drives targeting, messaging, qualification and roadmap. Covers ICP, personas, committee coverage, VOC, interviews, JTBD, segmentation and operating cadence. Excludes market sizing (`market-intelligence`) and the positioning itself (`positioning-messaging`). Scores are assessor judgments from evidence seen in this run, not verified facts; say so in the findings.

## Dimensions
| Dimension | What good looks like | Evidence | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|
| D1 ICP documentation | One canonical ICP with testable criteria, weights and a date | ICP file, CRM field definitions | None | Slide or notes, vague | Written, criteria partly testable | Testable criteria, owner, date | Versioned, machine-readable, used by scoring |
| D2 Evidence base | Built from customer outcomes and interviews/VOC, not belief | Tier table, interview files, corpus | None | Founder belief | Some customer data, no contrast | Tiered contrast with prevalence | Contrast plus interviews plus VOC, counts stated |
| D3 Negative ICP | Disqualifiers derived from churned and poor-fit accounts | Churn review, disqualifier list | None | Implied only | Listed, not evidence-based | Evidence-based list | In use at qualification, tracked for exceptions |
| D4 Situational triggers | Observable trigger events with detection sources | Trigger list, signal sources | None | Generic "growth" | Triggers named, no signal | Signals and sources named | Signals feed prioritization and outbound timing |
| D5 Buying committee and personas | Role cards with decision rights, metrics, objections | Persona cards, committee view | None | Titles only | Cards, demographic heavy | Decision-relevant cards, some provisional | Evidence-tagged cards, validated with real buyers |
| D6 Voice of customer | Fresh verbatim corpus and interview program | Corpus date, interview count and dates | None | Anecdotes | Occasional, unanalyzed | Analyzed in the last 12 months | Monthly delta, language feeds copy |
| D7 JTBD and segmentation | Product-free job statement; at most 5 operational segments | JTBD file, segment tests | None | Segments by firmographics only | Job drafted, unvalidated | Job validated across sources, segments defined | Job-based segments with treatment and priority |
| D8 Validation | Holdout test and red-team done | Validation file | None | Reviewed informally | Peer reviewed | Holdout of 10 or more accounts | Holdout plus drift tracking each quarter |
| D9 Operational use | Reps qualify with it; marketing targets by segment; product uses it | CRM fields, campaigns, roadmap notes | None | Exists, ignored | Used by one function | Used by sales and marketing | Used by all three, exceptions logged |
| D10 Ownership and cadence | Named owner, review date, update log | Owner, calendar, log | None | None named | Owner, no cadence | Cadence set | Cadence kept, learnings promoted |

## Red flags
- ICP last updated more than 12 months ago, or nobody can say when.
- Functions describe the best customer differently.
- No churned or poor-fit account has ever been studied.
- Interview notes exist and were never analyzed.
- Campaigns and outreach show no link to a documented segment.
- Personas list age and hobbies but not decision rights or objections.
- Quotes in decks cannot be traced to a source.
- ICP "validated" only on its own building set.
- Product line or price changed since the last ICP review.

## Maturity levels
| Level | Total score (of 40) | Description |
|---|---|---|
| 1 Ad hoc | 0-10 | Customer knowledge lives in heads; no shared document |
| 2 Developing | 11-20 | Documents exist, assumption-based or stale |
| 3 Established | 21-28 | Evidence-based ICP and personas exist; use is uneven |
| 4 Advanced | 29-35 | Validated, used across functions, owner and cadence |
| 5 Leading | 36-40 | Continuous VOC, drift tracking, learnings promoted to standards |
Cap the level at 2 if D2 or D8 scores 0, whatever the total.

## Findings format
One row per finding, sorted by priority:
```
Finding: <one sentence>
Dimension: D1..D10
Score (0-4, assessor): <n>
Evidence observed: <file, data pull, count, date>
Label: Proven | Inferred | Unknown
Risk if unaddressed: <specific cost: wasted outreach, mispositioned copy, ...>
Fix: <procedure P# or playbook PB-x>
Priority: High | Medium | Low (High = affects current spend or pipeline)
```
End with the overall level, the two highest-impact gaps and the evidence not available.

## 30/60/90 roadmap skeleton
- **Days 1-30 Diagnose and gather:** complete this audit; run P1 and P2; start P3; name an owner; schedule interviews (`[APPROVAL]`).
- **Days 31-60 Build and validate:** P4, P5, P6 draft; persona cards (P7); holdout validation (P9).
- **Days 61-90 Embed:** publish the ICP to CRM and prospecting; update qualification rules, campaign targeting and message angles; set the monthly VOC delta and quarterly drift check; schedule the six-month review.

## AI audit prompt
```
You are auditing customer research and segmentation for <company>. Read only the files and data supplied. For each dimension D1-D10 in the table above: (1) list the evidence you saw, with file paths and counts; (2) assign a 0-4 score using the anchors; (3) label the finding Proven, Inferred or Unknown. If evidence is missing for a dimension, score it 0 only when absence is shown; otherwise write "not assessed" and list the evidence needed. Compute the total and maturity level, applying the cap rule. Produce findings in the findings format, sorted by priority, then the two highest-impact gaps and a 30/60/90 roadmap that cites procedures P1-P9. Do not invent customers, numbers or quotes. State that scores are assessor judgments.
```
