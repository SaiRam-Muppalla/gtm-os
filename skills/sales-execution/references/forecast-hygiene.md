# Forecast hygiene

Load in P9. A forecast is a set of evidence-backed deals, not a hope. Run weekly (default), review with the human sales owner, and publish with numerators and denominators.

## Weekly audit checklist
For every open deal check:
| Check | Fail condition | Action |
|---|---|---|
| Next step | Missing or no date | Add; or mark stale |
| Last activity | More than 14 days without buyer activity (default) | Contact plan; reduce stage probability; or close-out after 30 days |
| Stage evidence | Exit criteria not documented | Move back or add evidence |
| Close date | Moved 2 or more times; in the past; no buyer source | Reset with the buyer; remove from commit |
| Single thread | Only one contact | Multi-thread plan in 7 days |
| Economic buyer | Unknown at stage 3 or later | Block stage progress; plan access |
| Champion | Unvalidated | Champion test |
| Amount | Not tied to proposal or value case | Set estimated; flag |
| Stage age | Over stage age limit in `references/pipeline-stages.md` | Stale action |
| Competitor | Unknown at stage 3 or later | Ask in the next call |
| Duplicate | Same account has two open opportunities for the same scope | Merge |
| Data quality | Missing owner, source, reason code | Fix |

## Stale deal policy
Day 14 without activity: flag. Day 21: contact via a different channel or person; reduce probability by one stage level in the forecast. Day 30: move to nurture or close-lost with a reason code unless a dated buyer-confirmed step exists. Reactivating requires new evidence.

## Forecast categories (evidence-based)
| Category | Criteria (all) |
|---|---|
| Commit | Stage 4 or 5; economic buyer engaged; MAP with dates; no unresolved blocking risk; close date confirmed by the buyer in writing or in a recorded meeting note |
| Best case | Stage 3 or 4 with a confirmed decision process and date; or stage 5 with open risks |
| Pipeline | Stage 1 to 3 with valid next steps |
| Omit | Stale, no economic buyer, no next step, close date unsupported |
A deal moves between categories only on evidence and is logged.

## Forecast calculation
1. Weighted pipeline: sum of amount times the default or calibrated probability by stage (label `assumption` until calibrated).
2. Commit total: sum of amounts in Commit, unweighted; report separately.
3. Compare to target; report coverage, gap and the actions needed to close the gap.
4. Run [CODE] to produce the numbers; keep the script and inputs with the report; reconcile counts (total deals, deals by stage).
5. Show scenario range: commit only; commit plus best case at observed conversion; weighted pipeline. Do not present one point estimate as certain.

## Calibration (monthly)
Compute actual conversion from stage to stage and to won over the last 90 days or 30 deals, whichever is larger (default); compare with default probabilities; update; report the sample size. With fewer than 30 closed deals, keep defaults and say so.

## Metrics
Pipeline created by source and signal, stage conversion rates, cycle time per stage, win rate, average deal size, slippage rate (close date pushes), stale count, coverage ratio, forecast accuracy (forecast versus actual), reason-code mix, objection mix.

## Report format (`70_measurement/sales-execution__pipeline-review.md`)
```
Period / Headline: commit, best case, pipeline vs target
Changes since last week: new, advanced, slipped, lost, with reasons
Risks and top 5 deals with next actions and owners
Hygiene failures by type with counts
Forecast method and assumptions; calibration status
Decisions needed from the human owner
```

## Integrity rules
Never change a stage or date to improve a number; never include a deal without evidence; log every manual override with the approver; show raw counts alongside percentages.
