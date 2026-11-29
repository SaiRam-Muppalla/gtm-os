# Customer research playbooks

Each playbook is a phased plan. Owners are agent roles from `agents/` (`customer-insights-analyst`, `gtm-strategist`, `qa-red-team`) plus the client owner. Timelines assume evidence is available; compress or extend by stated rules. Source lineage: MCK-PB-004, MCK-WF-005.

## PB-A. Build and validate an ICP (first pass)
**Use when:** no ICP, or the ICP is older than 12 months or contested. **Duration:** 2 to 3 weeks with data; 1 week if interviews are not needed.
| Phase | Days | Work (procedure) | Owner | Exit gate |
|---|---|---|---|---|
| 0 Scope | 1 | P1 evidence inventory, mode D/H, goal | customer-insights-analyst | Inventory and mode logged |
| 1 Evidence | 3-5 | Pull CRM, billing, churn, notes; P2 tiering; start P3 VOC in parallel | customer-insights-analyst | Tiers with at least 3 accounts per tier, or mode H |
| 2 Patterns | 2-3 | Prevalence contrast, candidate criteria, P6 steps 1-3 | customer-insights-analyst | Criteria shortlist with lift numbers |
| 3 Behavior | 2-3 | P4 analysis of any transcripts; P5 job statement and triggers | customer-insights-analyst | Job statement with evidence tag |
| 4 Draft | 1 | P6 steps 4-8 produce ICP file | gtm-strategist | ICP file passes gate |
| 5 Stakeholder review | 1 | Review with sales, marketing, customer success; for each disagreement ask for the contradicting account | client owner | Each disagreement resolved by data or logged |
| 6 Validation | 3-5 | P9 holdout of 10-15 accounts; red-team | qa-red-team | Misses explained; ICP labeled validated or unvalidated |
| 7 Roll-out | ongoing | Handoffs; owner and review date; CRM field definitions | gtm-strategist | ICP live in one canonical location |
**Success metrics:** one canonical ICP file; reps can disqualify on a first call; share of new pipeline checked against the ICP rises over two quarters; three functions describe the ICP the same way when asked independently.
**Failure points:** built from the product team's wishes; poor-fit accounts omitted; skipped validation; owned by marketing only; static after launch. Kill rule: if holdout precision is no better than a coin flip after one revision, stop and run more interviews before re-drafting.

## PB-B. Interview sprint (switch interviews)
**Use when:** ICP or job evidence is thin, a segment is new, or churn is unexplained. **Duration:** 3 weeks.
| Phase | Days | Work | Owner | Exit gate |
|---|---|---|---|---|
| 1 Design | 2 | Segment targets, screener, consent text, guide from `interview-guide.md` | customer-insights-analyst | Guide and screener approved by client owner |
| 2 Recruit | 5-7 | Candidate list from CRM; `[APPROVAL]` for outreach; schedule | client owner (sends) | At least 6 per priority segment scheduled, mix of best-fit and poor-fit |
| 3 Conduct | 5-7 | Interviews by a human or client-run calls; transcripts as text | client owner | Transcripts saved with turn IDs |
| 4 Analyze | 3 | P4 analysis, two coding passes, quote verification | customer-insights-analyst | Findings file with k-of-N and quotes |
| 5 Synthesize | 1 | Update ICP, personas, JTBD; list open questions | gtm-strategist | Downstream files updated with diffs |
**Stop rules:** saturation (last 2 interviews added no new theme) or cap of 12 per segment (default). If recruiting yields under 4 interviews in 10 days, switch to VOC-only (PB-C) and mark findings thin.

## PB-C. VOC mining program
**Use when:** no interviews available, language is missing for messaging, or a competitor's customers need to be understood. **Duration:** 1 to 2 weeks, then monthly refresh.
| Phase | Days | Work | Owner | Exit gate |
|---|---|---|---|---|
| 1 Query design | 1 | Product category, alternatives, job phrases; simple queries first | customer-insights-analyst | Query list with expected source types |
| 2 Collect | 3-5 | P3 steps 2-3 across at least 4 source types | customer-insights-analyst | At least 60 items per segment or saturation |
| 3 Code | 2 | Bulk coding by sub-agent, human-style spot check of 20 items | customer-insights-analyst | Quote exact-match pass |
| 4 Synthesize | 1 | Language bank, trigger list, objection list, alternatives list | customer-insights-analyst | `voc-synthesis.md` |
| 5 Refresh | monthly | Delta items since last run; new objections; stale terms | customer-insights-analyst | Delta note logged |
**Failure points:** extreme-review bias; one platform dominating; scraping beyond terms; quoting identifiable people in outbound copy.

## PB-D. Segmentation refresh
**Use when:** more than 5 working segments, or pipeline shows a segment mismatch. **Duration:** 1 to 2 weeks.
1. Pull current segments and per-segment win rate, cycle length, retention, deal size (from `analytics-roi` or CRM).
2. Re-cluster by job and trigger; merge any pair whose treatment would be identical.
3. Score segments with `gtm-frameworks/references/prioritization-matrices.md` (default criteria: pain intensity, ability to win, reachability, value, strategic fit).
4. Pick one priority segment for the next quarter; park others with a revisit date.
**Gate:** a rep can place 5 recent leads into segments with agreement from two reviewers.

## PB-E. Continuous customer-intelligence cadence
**Use when:** ICP is validated and must stay current. **Cadence:** monthly VOC delta, quarterly ICP drift check, semiannual full review.
| Cadence | Work | Output | Trigger to escalate |
|---|---|---|---|
| Monthly | VOC delta; new objections; win/loss language review | Delta note | New objection seen in 3 or more items |
| Quarterly | Compare last quarter's closed-won and lost accounts to ICP; score miss rate | ICP drift note | Miss rate rising two quarters in a row |
| Semiannual | Full P9 re-validation; refresh personas; update job statement | Versioned ICP | Product, price or market change |
Log each correction in the learning loop (`gtm-os/references/protocols/learning-loop.md`): promote to a standing rule on the second occurrence.
