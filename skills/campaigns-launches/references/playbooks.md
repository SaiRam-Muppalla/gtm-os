# Campaigns and Launches playbooks

Each programme: phases, gates, timelines, owners (agent roles), success metrics, failure points. Timelines are defaults `(default)` for a mid-scale campaign; compress or extend proportionally, never skip a phase.

## PB-A: Multi-channel campaign or launch (source: launching a multi-channel digital campaign, upgraded)
**Applies to:** bounded efforts across more than one channel. **Owner:** campaign lead. **Roles:** `gtm-strategist` (objective, options), `content-strategist` (message spine, assets), `copywriter` (drafts), `revops-analyst` (tracking, UTM, KPIs), `qa-red-team` (claims, pre-mortem).
| Phase | Weeks before launch | Work | Gate |
|---|---|---|---|
| 0 Intake | 10-12 (T1) / 5-8 (T2) | P1 objective and metrics; confirm approver and owner | One-sentence objective; sponsor agrees |
| 1 Message and spine | 9-10 | P2; proof gathering; objection list | Message house locked; claims sourced |
| 2 Tier, roles, options | 8-9 | P3; plan option approved | Option approval logged |
| 3 Timeline and budget | 8 | P4 | Timeline fits or scope cut |
| 4 Production | 4-8 in parallel | P7 assets, P5 landing/SEO content, P6 paid build (paused), P8 experiment briefs | Assets approved; tracking verified in staging |
| 5 Readiness | 1-2 | P9 checklist, pre-mortem, dry run | Go approval |
| 6 Launch | 0 | P10 execute runbook | Actions verified live |
| 7 Sustain | 1-6 after | Monitor, decide by rules, recycle winners | Decision log current |
| 8 Close-out | within 14 days after end | P11 | Retro filed, learning logged |
**Success metrics:** primary metric vs objective; on-time delivery; spend within phase shape (variances explained by decisions); close-out done on time; experiments concluded with decisions.
**Failure points:** channel-led planning; underestimated lead times; even budget; no mid-campaign decision rules; skipped retro; second message introduced by a channel; tracking unverified at launch.

## PB-B: Product launch by tier
T1: PB-A with all T1 checklist items, beta or soft launch, press and partner programme, sales and support enablement, executive go/no-go. T2: PB-A with compressed phases 0-3 into two to three weeks. T3: P1, P2 (one-line), P7, P9 short, P10, log. Gate: tier checklist complete per `launch-tiers.md`. Failure points: treating a T1 launch with a T3 checklist; launching before support and sales are enabled; announcing availability before billing and onboarding work.

## PB-C: Always-on SEO and AI-search programme
**Owner:** SEO lead (agent role `content-strategist` with `revops-analyst`). Cycle: monthly.
| Phase | Work | Gate |
|---|---|---|
| Baseline (weeks 1-4) | P5 technical triage, intent map, authority and entity review, GEO prompt-audit baseline | Roadmap approved |
| Build (months 2-3) | Ship scored items; internal linking; schema; content briefs to publication through `content-thought-leadership` | Items published and indexed (verified) |
| Authority (months 3+) | Original data, partner co-publishing, digital PR (approval for outreach) | Mentions logged with URLs |
| Operate (monthly) | Refresh stale pages; review Search Console and AI audit; prune cannibalisation | Dashboard and decisions logged |
| Review (quarterly) | Re-score lenses; reset roadmap | Updated roadmap |
**Success metrics:** indexed priority pages, non-brand clicks and conversions from organic (trend), presence and citation rate in the prompt audit (with counts and dates), fix cycle time. **Failure points:** content volume without intent fit; promises of rankings; no refresh; ignoring entity inconsistencies; measuring only rank.

## PB-D: Paid media programme (source: running a high-performing paid media programme, with approval gates)
**Owner:** paid media lead; **spend authority:** the client approver only.
| Phase | Work | Gate |
|---|---|---|
| Set standing goal | Primary metric, allowable CPA from economics, cadence | Metric and ceiling agreed |
| Baseline (default four weeks) | Run approved test budget; no structural changes beyond fixes | Baseline table by channel |
| Structure audit | Consolidate fragments, naming, exclusions, tracking, settings audit (paid features off) | Audit logged |
| Allocation cycle (weekly/biweekly) | Compare vs target; propose scale/hold/adjust/pause with a reason; approval for increases beyond caps | Change log complete |
| Test pipeline | At least one registered test running after baseline | Test log current |
| Quarterly review | Mix, structure, tracking and policy health | Escalate persistent misses to P6 rerun |
**Success metrics:** primary metric over periods; share of changes with documented reasons; tests per quarter; reporting cadence met; zero unapproved spend. **Failure points:** changes before baseline; instinct reallocations; test pipeline dry; trimming budget when the structure or targeting is the problem; platform defaults left on.

## PB-E: Experimentation programme (source: marketing experiment design, upgraded)
**Owner:** experiment lead. Cadence: planning every two weeks.
1. Intake ideas into a backlog with hypotheses and mechanism evidence.
2. Prioritise with ICE (impact, confidence, ease, 1-10 each; mean) and cap concurrency per audience.
3. Brief with `experiment-brief`; compute sample size and duration with `[CODE]`; register decision rule.
4. Launch after `[APPROVAL]`; monitor SRM and tracking.
5. Analyse once; log decision; roll out or iterate; update the playbook.
**Gate per test:** rule before launch; logged result. **Success metrics:** completed tests with decisions per quarter, share that changed a decision, learnings reused. **Failure points:** peeking, underpowered tests, no log, tests that cannot change a decision.

## PB-F: Close-out and learning
Within 14 days of end: compute KPIs (P11), compare with plan, write lessons with owners, update lead-time defaults and checklists, log in `learning-loop`. Gate: lessons have owners and dates.
