---
name: demand-generation
description: >-
  Designs and runs the demand engine: separates demand creation from demand capture, sets MQL/SAL/SQL definitions and SLAs, builds lead scoring (fit x intent x engagement), designs capture funnels and nurture, plans channel tests, instruments measurement including dark social, and diagnoses the funnel with stage-conversion maths. Use when pipeline or lead volume is short, lead quality is disputed between marketing and sales, a lead generation strategy or demand plan is needed, a funnel must be designed or diagnosed, or marketing-to-sales handoffs and SLAs need defining.
metadata:
  version: "1.0.0"
  department: "06"
  modes: "consult, execute"
---

# Demand Generation

Mission: produce a forecastable flow of qualified pipeline by building demand among the ICP before they buy, capturing it when they are ready, and fixing the weakest funnel stage first.

## Use when
- Pipeline or qualified-lead volume is below target and the cause is unknown.
- Marketing and sales disagree on lead quality, or MQL/SQL definitions do not exist.
- A lead generation strategy, channel priority, 12-week demand plan or funnel design is needed.
- Lead scoring, routing, SLAs or nurture are missing or untrusted.
- Funnel diagnosis, channel efficiency or budget reallocation is needed.
- Capture channels (search, retargeting, forms) look healthy while pipeline falls, which signals shrinking demand creation.

## Do not use when
- Writing the content itself or the thought-leadership engine: `content-thought-leadership`.
- LinkedIn post, carousel or profile execution: `linkedin-content-engine`, `linkedin-presence`.
- One-to-one outbound sequences and account lists: `account-research-prospecting`, `outbound-sequences`, `linkedin-prospecting`.
- Launching a specific multi-channel campaign: `campaigns-launches` (this skill supplies targets, definitions and funnels).
- Landing page and on-site conversion tests, lifecycle after the sale: `conversion-retention`.
- Revenue attribution models and executive reporting: `analytics-roi`; CRM and tool plumbing: `gtm-operations`.
- Pricing, proposals, closing: `sales-execution`.

## Inputs
| Input | Required | Source | If missing |
|---|---|---|---|
| Revenue or pipeline target and period | Yes | ask, prior-artifact:40_strategy/gtm-strategy__strategy-document.md | No target: run P4 as a sensitivity table (low/base/high); label any target "scenario, assumption A-n, confirm at EG2". Never stop; do not invent a target. |
| ACV (average contract value), sales cycle length, win rate | Yes | connector:crm, ask | Ask; if unknown, use a labelled assumption with Low confidence and show sensitivity ranges |
| ICP tiers, personas, buying committee, pains | Yes | prior-artifact:40_strategy/customer-research__icp.md, profile | Run `customer-research`, or ask and label |
| Current funnel volumes by stage and channel (own CRM export) | Yes for diagnosis | connector:crm | Skip diagnosis (P10); build instrumentation (P2) first. Never estimate volumes. |
| Existing MQL/SQL definitions and sales feedback | Yes | ask, connector:crm | Propose interim definitions (P3) for confirmation |
| Sales capacity (reps, leads per week, response practices) | Yes | ask | Assume low and flag; cap lead volume targets |
| Channels in use, budget, tools, tracking | Yes | ask, connector:crm | Ask; assume budget zero for paid until approved |
| Content assets and calendar | Recommended | prior-artifact:60_execution/content-thought-leadership__calendar.csv | Plan a minimum asset set in P8 |
| Consent and regional constraints | Yes | ask | Assume the strictest likely regime; flag for the client's counsel |
| Positioning and messaging | Recommended | prior-artifact:40_strategy/positioning-messaging__messaging-architecture.md | Label message risk |

## Modes
- **CONSULT** (default when no tracked funnel exists or the ask is strategic): diagnose, size the target arithmetic, split creation vs capture, recommend channels, definitions, scoring, a funnel set, and a 12-week plan.
- **EXECUTE** (trigger: "build", "set up", "run", "score these leads", "draft the nurture", approved plan exists): build the scoring model, funnel specs, nurture copy, forms and routing rules, dashboards, tracker files; run authorised actions. Sending, publishing, spending and CRM writes need `[APPROVAL]`.

## Procedures

### P1. Recover and baseline
**Goal:** Start from what exists; know what is measured.
**Steps:**
1. Read `00_engagement/`, `10_context/`, prior content and strategy artifacts. List open decisions.
2. Pull from the CRM or analytics (`[CONNECTOR:crm]`, `[BROWSER]`): leads, stage history, source, campaign, owner, timestamps, opportunity value, closed outcomes for the last 2 to 4 quarters. Note the pull date and field definitions. If no data exists, record Unknown and go to P2.
3. Identify the data quality issues: duplicate leads, missing source, undefined stage fields, free-text fields. Fix or flag.
**Artifact:** `30_analysis/demand-generation__baseline.md`.
**Gate:** Each metric has a source, a date and a definition; gaps listed as Unknown.

### P2. Instrument tracking before anything else
**Goal:** Every stage, source and SLA timestamp is recorded.
**Steps:**
1. Define required fields: lead source (first touch), latest source, campaign, created date, stage dates (lead, MQL, SAL, SQL, opportunity, won), first-touch time, owner, score and tier, disqualification reason, self-reported attribution (free text "How did you hear about us?"), consent status.
2. Specify UTM standard (lowercase, fixed vocabulary) and the form-to-CRM field mapping. Prohibit overwriting first-touch source.
3. Add a free-text self-reported attribution field to every capture form and to the sales discovery notes. Track the categories that never appear in digital referrers (communities, podcasts, peer recommendations, private chats).
4. Hand CRM build items to `gtm-operations`; do not edit production systems without `[APPROVAL]`.
**Artifact:** `50_assets/demand-generation__tracking-spec.md`.
**Gate:** A test lead moves through every stage in a sandbox or test record with all timestamps populated.

### P3. Definitions, SLAs and the marketing-sales contract
**Goal:** One written definition per stage, observable in fields, agreed by sales.
**Steps:**
1. Draft definitions (defaults, to be calibrated):
   - **Lead:** a known person or account record with consent to be contacted, or a hand-raise.
   - **MQL:** fit at or above the minimum and (intent signal or engagement score above threshold) per `references/lead-scoring.md`. Written as field conditions.
   - **SAL (sales-accepted lead):** sales reviews and accepts, or rejects with a reason code, within 1 business day (default). Rejection reasons: not ICP, no need, wrong persona, duplicate, no contact data, other (free text).
   - **SQL:** sales confirms need, authority or path to authority, and timing in a conversation; opportunity created per client rule. Conditions written from the sales methodology in use (`gtm-frameworks/references/meddpicc.md` if applicable).
   - **Opportunity, closed-won, closed-lost:** per CRM rules.
2. SLAs (defaults): hand-raise first touch 15 minutes in business hours; warm lead 4 business hours; SAL decision 1 business day; SQL outcome logged within 2 business days of the first meeting. Define escalation if breached (alert, reassign).
3. Feedback loop: weekly 15-minute review of rejected SALs by reason; monthly recalibration.
4. `[ASK]` sales leadership to confirm. A definition sales does not accept is not live.
**Artifact:** `40_strategy/demand-generation__definitions-and-slas.md`.
**Gate:** Each definition is checkable from CRM fields; sales sign-off recorded in `approvals.md`.

### P4. Target arithmetic and capacity
**Goal:** Translate revenue into pipeline, leads and cost ceilings; check against sales capacity.
**Steps (use `[CODE]`; show every number and input source):**
0. If no client target exists, do not stop: build a sensitivity table of required customers, pipeline and leads at low, base and high revenue (and ACV, win rate) values; label any target "scenario, assumption A-n, confirm at EG2".
1. Required new customers = revenue target / ACV.
2. Required pipeline = revenue target / win rate (opportunity to won); required opportunities = customers / win rate.
3. Work back using the client's own stage conversions: SQLs, SALs, MQLs, leads. If stage rates are Unknown, use labelled assumptions and a range (low, base, high); do not present a point estimate as fact.
4. Cost ceilings: allowable CAC from margin and payback policy; cost per qualified lead ceiling = allowable CAC x SQL-to-customer rate.
5. Capacity check: SQLs per week needed vs sales capacity; if over capacity, state the constraint and either raise the threshold or add capacity; do not plan lead volume that cannot be worked.
6. Time check: pipeline created now closes after the sales cycle; flag if the period target cannot be met by new creation alone.
**Artifact:** `40_strategy/demand-generation__target-model.md` (+ `.json`).
**Gate:** Every number traces to input or a labelled assumption; ranges shown; sensitivity of the top two assumptions stated. Watch the common error: a lead-to-customer rate applied to total leads gives total leads required, not qualified leads.

### P5. Demand creation vs capture split
**Goal:** Allocate effort and budget between building future demand and harvesting current demand.
**Steps:**
1. Classify every channel and asset: **create** (reach the ICP before they are in market: thought-leadership content, community, podcasts, events, partners, creator or founder presence, outbound education) or **capture** (reach people already looking: branded and category search, comparison pages, retargeting, review sites, demo forms, outbound to in-market accounts).
2. Estimate the in-market share of the ICP: ask or infer from the sales cycle and the number of accounts with a buying trigger. A small ICP with a long cycle needs a higher creation share, since capture channels only harvest the buyers already looking.
3. Set the starting split `(default)`: if the ICP is under-aware of the category or the brand is unknown, weight creation heavily (about half of effort); if the brand is known and category demand is high, weight capture. Adjust at each quarterly review using the signals below.
4. Measure the creation side with leading indicators, because it rarely shows in last-click: branded search volume trend, direct and referral traffic trend, ICP engagement (saves, forwards, replies, event attendance), self-reported attribution, share of inbound that arrives already warm, prompt-audit mentions (`content-thought-leadership/references/ai-search-visibility.md`).
5. Warning pattern: capture efficiency (conversion, CPL) improves while volume and pipeline fall; creation inputs have been cut. Recommend restoring creation and set a review date.
**Artifact:** `40_strategy/demand-generation__create-vs-capture.md` (channel classification, split, indicators).
**Gate:** Each channel labelled create or capture; the split is justified from the client's data or labelled as an assumption; leading indicators have baselines.

### P6. Signals, dark social and intent
**Goal:** See and act on buying signals, including those that never show in analytics.
**Steps:**
1. List legitimate signals by source: first-party (pricing views, comparison views, demo requests, replies, product usage), second-party (partner or marketplace signals with consent), third-party (job postings, funding, hiring, tech adoption, content engagement on public pages). Score per `gtm-frameworks/references/intent-signal-scoring.md`.
2. Dark social: private shares, DMs, group chats, communities, podcasts, word of mouth, screenshots. Plan: (a) free-text self-reported attribution on forms and calls; (b) shareable assets with a quotable line and a clean URL; (c) presence in 3 to 5 ICP communities with real contributions; (d) a monthly review of attribution answers versus the CRM source; (e) treat direct and branded search lifts after content as evidence of dark-social effect, labelled Inferred.
3. Use only consented or public data, within platform rules; no scraping behind logins, no bypassing limits. Route account-level triggers to `account-research-prospecting`.
**Artifact:** `40_strategy/demand-generation__signal-map.md`.
**Gate:** Each signal has source, legality note, scoring rule, and owner for action.

### P7. Lead scoring and routing
**Goal:** A versioned fit x intent x engagement model with routing.
**Steps:** Follow `references/lead-scoring.md`: define fit rules from ICP; list capturable intent signals and engagement activities with points and half-lives; set tiers sized to sales capacity; write routing and SLAs; validate on historical outcomes with intervals when at least 100 won and 100 lost exist, otherwise ship as rule-based defaults and review monthly. `[CODE]` for scoring and validation.
**Artifact:** `50_assets/demand-generation__lead-scoring-model-v1.json` and `40_strategy/demand-generation__scoring-rationale.md`.
**Gate:** Hand-raisers bypass scoring; hot volume is within sales capacity; model versioned; sales reviewed it.

### P8. Funnel and nurture design, 12-week plan
**Goal:** One working funnel per priority channel and a plan that fits capacity.
**Steps:**
1. Choose 2 or 3 funnels for the first cycle (default). For each, fill `gtm-templates/references/lead-funnel.md`: entry source, audience awareness stage, offer matched to intent (low intent: guide, checklist, tool; high intent: demo, trial, consult), capture fields (each justified), consent, qualification rule, routing, SLA, expected rates labelled `estimate`.
2. **Nurture design:** one track per intent bucket: problem-aware (education, 4 to 6 touches over 3 to 4 weeks), solution-aware (comparison, proof, 4 to 6 touches), evaluation-ready (objections, security, ROI, a clear call to action). Each message: one idea, a reason to reply, an exit condition (reply, meeting, unsubscribe, 3 touches with no engagement then park), and a re-entry trigger (new intent signal). Draft with `[SUBAGENT:copywriter]`; sending needs `[APPROVAL]`.
3. Build the 12-week plan: themes mapped to awareness stages, channel and cadence, owners, production list with effort, fixed dates, checkpoints (midpoint review). Limit to what capacity allows; no more than one major theme launch per channel per week.
4. Channel test sequence: start with the channel with the fastest reliable read for the ICP; run each test with a hypothesis, success metric, minimum sample or duration, budget cap and kill criterion (`gtm-frameworks/references/experiment-design.md`). Outbound execution goes to `outbound-sequences` or `linkedin-prospecting`.
5. Handoff of campaign orchestration to `campaigns-launches`; page-level tests to `conversion-retention`.
**Artifact:** `40_strategy/demand-generation__funnels/FUN-xx.md`, `60_execution/demand-generation__12-week-plan.md`, `50_assets/demand-generation__nurture-tracks.md`.
**Gate:** No more than 3 funnels in cycle one; every funnel has owner, SLA and consent; capacity respected.

### P9. Launch and hold
**Goal:** Get a clean read.
**Steps:**
1. Pre-launch test: forms, tracking, CRM mapping, routing, notifications, SLA timers, consent. `[APPROVAL]` to go live and for any spend (budget cap stated).
2. Hold each funnel unchanged for 4 to 6 weeks (default; longer for low-volume or long-cycle). Exception: a fault (broken form, tracking error, compliance issue).
3. Weekly operational check (volumes, SLA compliance, anomalies); no strategic changes mid-window.
**Artifact:** `60_execution/demand-generation__launch-log.jsonl` (append-only `[LOG]`).
**Gate:** Launch checks passed with evidence; budget cap and approver recorded.

### P10. Funnel diagnosis
**Goal:** Find the stage and segment that cost the most output; recommend one fix.
**Steps:** Run `gtm-frameworks/references/funnel-analysis.md` with `[CODE]` on cohort data: step conversion with intervals, bottleneck by impact vs the client's own prior rates, segment split, upstream checks (lead quality, response time, scoring or tracking changes), 2 to 3 hypotheses, one intervention. Also compute speed-to-lead distribution and SAL rejection reasons.
**Artifact:** `70_measurement/demand-generation__funnel-diagnosis.md`.
**Gate:** Rates show arithmetic; immature cohorts excluded; one change per cycle; small-sample warnings applied.

### P11. Review, reallocate, report
**Goal:** Monthly decisions on the evidence.
**Steps:**
1. Use `references/kpis.md`: weekly operational view, monthly leadership report, quarterly view for pipeline metrics. Read CPL and CPQL together; read creation indicators beside capture metrics.
2. Decisions: scale (two consecutive periods above plan with quality holding), fix (diagnosis, P10), pause (kill criterion hit), stop. Reallocate budget only after the cause is investigated.
3. After two consecutive quarters of materially missed pipeline, run `references/audit.md`.
4. Log learning and update the plan; report with the format in `gtm-os/references/protocols/status-and-reporting.md`.
**Artifact:** `70_measurement/demand-generation__monthly-report.md` (`kpi` schema entries).
**Gate:** One recommended action stated; every claim traces to data; status precise.

## Deliverables
| Artifact | Path | Template | Schema |
|---|---|---|---|
| Baseline | `30_analysis/demand-generation__baseline.md` | none | none |
| Tracking spec | `50_assets/demand-generation__tracking-spec.md` | none | none |
| Definitions and SLAs | `40_strategy/demand-generation__definitions-and-slas.md` | none | none |
| Target model | `40_strategy/demand-generation__target-model.md` | none | none (scenario assumptions go to `00_engagement/assumptions.md`) |
| Create vs capture | `40_strategy/demand-generation__create-vs-capture.md` | none | none |
| Signal map | `40_strategy/demand-generation__signal-map.md` | `gtm-frameworks/references/intent-signal-scoring.md` | none |
| Lead scoring model | `50_assets/demand-generation__lead-scoring-model-v1.json` | `references/lead-scoring.md` | none |
| Funnel specs | `40_strategy/demand-generation__funnels/FUN-xx.md` | `gtm-templates/references/lead-funnel.md` | none |
| Nurture tracks | `50_assets/demand-generation__nurture-tracks.md` | none | `message` |
| 12-week plan | `60_execution/demand-generation__12-week-plan.md` | none | none |
| Funnel diagnosis | `70_measurement/demand-generation__funnel-diagnosis.md` | `gtm-frameworks/references/funnel-analysis.md` | none |
| Monthly report | `70_measurement/demand-generation__monthly-report.md` | none | `kpi` |
| Audit | `30_analysis/demand-generation__audit.md` | `references/audit.md` | none |

## Quality gate
All must be true; otherwise revise before delivery.
- [ ] Targets are derived from the client's revenue goal, ACV, win rate and own stage rates; each input is sourced or a labelled assumption; ranges shown.
- [ ] Lead volume does not exceed stated sales capacity.
- [ ] MQL, SAL, SQL definitions are written as observable fields and signed off by sales.
- [ ] SLAs exist, are measured, and have escalation.
- [ ] Every channel is classified create or capture, with leading indicators for creation.
- [ ] Scoring model is versioned, fit-gated, decays signals, and lets hand-raisers bypass.
- [ ] Each funnel has an offer matched to intent, justified form fields, consent, routing, owner and SLA.
- [ ] No more than 3 new funnels per cycle; one change per fix cycle; minimum hold period respected.
- [ ] Funnel diagnosis shows arithmetic, intervals and excluded immature cohorts; benchmarks are the client's own.
- [ ] No invented statistics, volumes, conversion rates or case results; third-party stats carry source, year and "(re-verify before use)".
- [ ] Nothing was sent, published, spent or written to production systems without approval; statuses are precise.

## Approval gates
Explicit human yes for:
- Any spend, ad campaign, sponsorship or budget change (state cap and period).
- Sending any message or sequence to a lead or prospect (exact text and list), including nurture emails and outbound.
- Publishing pages, forms or tracking snippets; changes to CRM fields, workflow, scoring or routing in production.
- Importing, enriching or purchasing contact data; any use of personal data beyond consent.
- Changing MQL or SQL definitions or SLAs (needs sales and marketing sign-off).
- LinkedIn: no Premium, Boost, InMail, Sales Navigator or paid ads unless the user explicitly asks, then a separate second confirmation.
- Disqualifying or deleting records in bulk.

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Plan optimizes capture only; pipeline decays | Creation ignored | Apply P5; restore creation inputs; track leading indicators |
| Lead target ignores sales capacity | Capacity not asked | P4 step 5; raise thresholds or add capacity |
| Pipeline target treated as revenue | Win rate omitted | Required pipeline = revenue / win rate |
| MQL volume praised, SQL flat | Definitions weak, scoring lacks fit gate | P3, P7; read CPQL not CPL |
| Marketing and sales dispute leads | No reason-coded rejection | Weekly reject review; calibrate scoring |
| Funnel changed weekly | Impatience | Enforce hold and one-change rule |
| Conclusions from tiny samples | No intervals | Use Wilson intervals; pool or wait |
| Invented conversion rates or benchmarks | Missing data filled | Label `estimate`; use own history only; ask for the export |
| Last-click attribution drives cuts | Dark social invisible | Add self-reported attribution; read creation indicators |
| Form too long or too short | Offer-commitment mismatch | Match fields to the offer; justify each |
| Too many channels at once | Option overload | Cap at 2 or 3 funnels; sequence tests |
| Dashboard shows volume only | Quality ignored | Add MQL to SQL, CPQL, pipeline, response time |

## Handoffs
- To `content-thought-leadership`: creation needs by awareness stage, question map from sales calls and attribution answers, capture offers to build.
- To `linkedin-content-engine`: demand themes and the offers a post may point to (no links in first lines; engagement bait forbidden).
- To `outbound-sequences`, `linkedin-prospecting`, `account-research-prospecting`: tier-A and B accounts with triggers and the scoring model; message constraints.
- To `campaigns-launches`: targets, funnels, definitions, budget caps, test plan.
- To `conversion-retention`: the funnel steps with the largest drop and the evidence.
- To `analytics-roi`: KPI definitions, attribution notes, metrics spec in `references/kpis.md`.
- To `gtm-operations`: tracking spec, CRM field and routing build list.
- To `sales-execution`: SQL handoff format and feedback loop.
- To `qa-red-team`: target model and funnel diagnosis for claim and arithmetic checks.
- To `gtm-diagnostic`: `references/audit.md` scored output.

## References
- `references/playbooks.md`: load for the predictable engine build, channel test plan, nurture and dark-social plays.
- `references/audit.md`: load for the maturity audit.
- `references/kpis.md`: load for KPI definitions, formulas, thresholds and reporting.
- `references/lead-scoring.md`: load for P7.
- `references/role-prompts.md`: load to delegate to sub-agents.
- `gtm-frameworks/references/funnel-analysis.md`: P10.
- `gtm-frameworks/references/intent-signal-scoring.md`, `icp-fit-scoring.md`, `buying-committee-mapping.md`, `experiment-design.md`, `kpi-tree.md`: as named in procedures.
- `gtm-templates/references/lead-funnel.md`, `content-calendar.md`: P8.
