# Campaigns and Launches audit

Source: Digital Marketing and Campaigns audit (planning, SEO, paid, experimentation, measurement), rescored 0-4 and extended with launch management, AI-search readiness and spend governance. `gtm-diagnostic` reads this file.

## Scope
Assess the maturity of how the company plans, launches, runs and measures bounded campaigns and launches, organic search (classic and AI answer engines) and paid media. Out of scope: always-on content (`content-thought-leadership`), funnel and pipeline design (`demand-generation`), post-click conversion (`conversion-retention`), attribution modelling (`analytics-roi`). Scores are evidence-based: the agent scores from artifacts; when only the client's word exists, score is capped at 2 and marked `self-reported`.

## Dimensions
| Dimension | What good looks like | Evidence | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|
| D1 Campaign planning and governance | Standard plan per campaign; one owner; objective before channels; backward timeline | Last 2-3 plans, timeline files | No plan | Plans differ by person | Template used, gaps | Used every time, reviewed, owners named | Plans improved by retro; tiering applied |
| D2 Message and orchestration | One message adapted across channels; hero asset; phase roles | Assets across channels | Channel-specific messages | Same theme, uneven | Message house exists | Adaptation rules, consistent | Tested and refined from results |
| D3 Launch management | Tiering, checklists, readiness review, runbook, pre-mortem | Past launch artifacts | Ad hoc launches | Informal checklist | Checklist per launch | Tiered checklists, go/no-go | Incidents rare; learnings applied |
| D4 SEO and AI-search | Technical health reviewed; roadmap tied to intent and revenue; GEO baseline | Search Console, roadmap, prompt audit | No view | Ad hoc fixes | Roadmap exists | Prioritised, tracked, authority plan | GEO baseline and trend tracked; content refresh cycle |
| D5 Paid media | One primary metric; structure measurable; documented reallocations | Account exports, change log | No metric | Metric unclear, fragmented | Metric and rationale | Cadence, baseline, tests | Incrementality tested; quarterly structure review |
| D6 Spend and platform governance | Approvals recorded; caps; no default-enabled paid features; change log | Approvals, platform settings | None | Informal | Caps exist | Request and approval process | Audited; kill rules used |
| D7 Experimentation | Pre-registered tests with computed sample size and guardrails; log | Experiment log | No tests | Occasional, post-hoc rules | Hypotheses written | Rules before launch, sample sized | Velocity tracked; learnings reused |
| D8 Measurement and reporting | UTM convention, KPI definitions, attribution stated, fixed cadence | UTM sheet, dashboards, reports | None | Platform numbers only | Dashboard exists | Reconciled, method stated | Incrementality informs budget |
| D9 Asset and operations | Asset list with owners, approvals and status; compliance review | Asset tracker | None | Files scattered | Tracker exists | Status and approvals tracked | Reuse library; lead times known |

## Red flags
- No named owner or no written objective for the last campaign.
- Channel choices made before the message; even budget splits; no baseline before structural changes.
- Spend increased or features enabled with no recorded approval or rationale.
- Paid platform defaults (auto-apply, expansion) left on without review.
- Tests judged after the fact; no sample size; no log.
- Many near-empty campaigns or ad sets; UTMs missing or inconsistent.
- SEO plan with volumes that cannot be traced; llms.txt or similar presented as the main AI-search fix.
- "Launched" with no readiness review, no rollback, no support enablement.
- Platform-reported ROAS used as revenue truth.

## Maturity levels
Average the scores (0-4) across D1-D9; report the lowest dimension separately.
| Average | Level | Meaning |
|---|---|---|
| below 1.0 | Ad hoc | Outcomes depend on individuals |
| 1.0-1.9 | Developing | Pockets of process, inconsistent |
| 2.0-2.9 | Established | Documented and mostly followed |
| 3.0-3.5 | Advanced | Consistent, measured, tested |
| above 3.5 | Leading | Continuously improved; incrementality and GEO tracked |

## Findings format
```markdown
| ID | Dimension | Finding (one sentence) | Score (0-4) | Evidence path or "self-reported" | Risk if unaddressed | Recommended action | Owner | Priority (H/M/L) | Effort (1-3) |
```
Order by priority = risk x ease; tie goes to the lowest-scoring dimension. Label each finding Proven, Inferred or Unknown.

## 30/60/90 roadmap skeleton
- **Days 1-30 (baseline):** collect evidence for D1-D9; fix tracking and UTM convention; set spend approval and change-log process; pick the single next campaign and apply P1-P4; run SEO technical triage and GEO prompt-audit baseline.
- **Days 31-60 (build):** run the campaign with tier checklist and readiness review; start two registered experiments; ship top SEO/GEO briefs; restructure paid account (consolidate, caps, kill rules) after baseline.
- **Days 61-90 (embed):** close-out and retro; re-score lowest two dimensions; schedule quarterly structure review; publish the playbook updates; plan the next quarter's campaigns and experiment queue.

## AI audit prompt
```text
You are auditing Campaigns and Launches maturity using campaigns-launches/references/audit.md. For each dimension D1-D9: list the evidence files you reviewed (paths), score 0-4 using the anchors, quote the artifact line that justifies the score, and mark "self-reported" (cap 2) when no artifact exists. Do not invent evidence. After scoring, compute the average and level, identify the lowest dimension, produce findings in the findings format, and a 30/60/90 roadmap that names owners and the procedures P1-P12 in campaigns-launches/SKILL.md to run. Save to 30_analysis/campaigns-launches__audit.md and list unknowns requiring data.
```
