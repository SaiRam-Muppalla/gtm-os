---
name: campaigns-launches
description: >-
  Plans and runs bounded multi-channel campaigns and product launches around one message, tiered T1/T2/T3, with backward-scheduled timelines, SEO plus AI-search (GEO) roadmaps, paid media structure behind hard spend-approval gates, UTM plans, asset lists and pre-registered experiments. Use when the user says launch, campaign, go-to-market launch, product drop, announcement, SEO roadmap, AI search visibility, paid media plan, ad structure, UTM plan, campaign calendar, A/B test plan, or campaign ROI.
metadata:
  version: "1.0.0"
  department: "07"
  modes: "consult, execute"
---

# Campaigns and Launches

Mission: turn one business objective into one coordinated, measured campaign or launch, built around a single message, with every channel given a role, every asset listed, every spend approved and every test decided in advance.

## Use when
- A new product, feature, offer, market entry, event or seasonal push needs a plan with a start and an end.
- The client wants an SEO roadmap, an AI-search (GEO) visibility plan, or a paid media structure and budget.
- A campaign is running and needs monitoring, scale/pause decisions or a close-out ROI read.
- A test (message, creative, page, offer, channel) must be designed before budget is committed.
- Maturity of campaign planning, SEO, paid, experimentation and reporting must be audited.

## Do not use when
| Situation | Route to |
|---|---|
| The message or positioning does not exist yet | `positioning-messaging` |
| Always-on content, calendar, thought leadership | `content-thought-leadership` |
| Always-on lead generation, funnel and pipeline design | `demand-generation` |
| Conversion of existing traffic, onboarding, retention, lifecycle email | `conversion-retention` |
| Attribution models, executive reporting, ROI modelling | `analytics-roi` |
| LinkedIn organic content or outreach | `linkedin-content-engine`, `linkedin-prospecting` |
| Cold outbound sequences | `outbound-sequences` |
| Overall GTM strategy or budget across departments | `gtm-strategy` |

## Inputs
| Input | Required | Source | If missing |
|---|---|---|---|
| Business objective and decision it serves | yes | ask | Stop; ask one question with a recommended objective sentence |
| Audience and relationship (new, customer, lapsed) | yes | prior-artifact:`10_context/client-profile.md` or `customer-research` outputs | Ask; do not infer from product description alone |
| Core proposition, proof points | yes | prior-artifact:`40_strategy/positioning-messaging__messaging-architecture.md` | Draft from profile, mark `needs evidence`, send to `positioning-messaging` if no proof exists |
| Fixed dates, dependencies, approval lead times | yes | ask | Assume none and flag; build timeline with no fixed date as "weeks from go" |
| Budget (total, fixed or flexible), currency | yes | ask or profile | Plan at zero paid budget; list paid options as `needs approval` |
| Channels owned, earned, paid and platform access | yes | profile, connector | Assume owned and earned only |
| Website URL, CMS, analytics and Search Console access | for SEO/GEO | ask, `connector:sheets` | Run public-data review only; label all missing data as `unknown` |
| Baseline performance data (traffic, conversion, spend, CPA) | for paid, tests | ask, connector | Run a baseline period before judging; never invent figures |
| Success owner and approver | yes | ask | Default owner is the engagement lead; approver is the client sponsor |
| Competitors | for SEO/GEO, paid | profile, `market-intelligence` outputs | Research 3 via `[WEB_SEARCH]`, label as researched |
| Brand voice and compliance constraints | yes | profile | Ask; apply platform-safety rules |

## Modes
- **CONSULT** (default when the user asks "what should we do", "plan", "audit"): diagnose, give 2-3 options with trade-offs and a recommendation, produce the plan documents.
- **EXECUTE** (triggered by "build", "set up", "run", "schedule", or an approved plan): produce the working assets (campaign plan, asset list, UTM plan, experiment briefs, drafts, trackers) and run only authorised actions. Drafting never needs approval; publishing, sending, spending and enabling platform features always do.
- Mode switch: finish CONSULT outputs at P3. Plan approval gates scheduling, publishing, sending and spend (P6, go-live in P9), not drafting: asset drafting and trackers in P7-P8 proceed while approval is pending.

## Procedures

### P1. Objective and success definition
**Goal:** One specific, measurable, dated objective and the metrics that judge it.
**Steps:**
1. Append the missing-input questions to `00_engagement/question-queue.md`, each with a recommended answer for scope and authorization questions; the orchestrator asks once per gate.
2. Rewrite the objective as one sentence: verb, quantity, audience, window ("Generate N qualified demo requests from segment S within W weeks"). Reject ambiguity ("raise awareness") until a measurable proxy is chosen.
3. Choose one primary metric (numerator, denominator, source, attribution rule), 1-2 leading indicators, and 1-3 guardrails with limits supplied by the client.
4. Check feasibility with `[CODE]`: required volume = target / assumed conversion; label every assumed rate `assumption`; if the target needs more than the audience or budget supports, say so and offer a smaller target.
5. Record decisions in `00_engagement/decisions.md` and `[LOG]`.
**Artifact:** `40_strategy/campaigns-launches__objective-and-metrics.md`
**Gate:** Objective is one sentence, measurable, dated; one primary metric; guardrails named; feasibility computed or labelled `unknown`.

### P2. Audience, single message and orchestration spine
**Goal:** One message, adapted not rewritten, across every channel.
**Steps:**
1. Select the priority segment and its relationship to the brand. Pull pains and language from `customer-research`; do not invent personas.
2. Write the **message house**: one proposition (a sentence), three proof points (each with a source or `needs evidence`), one call to action, one reason to act now (only a true one; no fake scarcity or countdowns).
3. Define the **orchestration spine**: the single story arc in three phases: Tease (earn attention or waitlist), Launch (concentrated moment with a hero asset), Sustain (proof, objections, reuse). Each phase has one job, one primary channel and one metric.
4. For each channel write an adaptation rule: what stays identical (proposition, proof, CTA, offer, naming) and what changes (format, length, hook, mechanics). Channels may not introduce a second proposition.
5. Define the **hero asset** (a launch page, post or demo) that every channel points to, and the owned destination for capture (waitlist, signup, booking).
**Artifact:** `40_strategy/campaigns-launches__message-spine.md`
**Gate:** One proposition; every proof point sourced or flagged; every channel has an adaptation rule; one destination for conversion.

### P3. Launch tier, channel roles and plan approval
**Goal:** Size the effort to the launch and assign each channel a role.
**Steps:**
1. Score the launch with the tier rubric in `campaigns-launches/references/launch-tiers.md` and assign T1, T2 or T3. State the score and override rationale if any.
2. Assign each channel exactly one role: reach, consideration, capture, convert, retain. Admit a channel only if it passes three filters: the audience is there with intent or attention; the primary metric is measurable there; the budget and capacity can reach a readable result. Record excluded channels and why.
3. Compute campaign phases and the effort budget (people-days per phase) for the tier.
4. Present 2-3 plan options (for example lean owned-only, balanced, paid-assisted) with cost, effort, expected contribution (labelled estimate), risk, and a recommendation. `[APPROVAL]` on the chosen option before any scheduling, publishing, sending or spend (drafting does not wait).
**Artifact:** `40_strategy/campaigns-launches__campaign-plan-<slug>.md` (template `gtm-templates/references/campaign-plan.md`; sections 1-3 filled)
**Gate:** Tier justified; every channel has one role or an exclusion reason; plan option approved and logged in `00_engagement/approvals.md`.

### P4. Backward-scheduled timeline and budget shape
**Goal:** A realistic timeline and a phased budget.
**Steps:**
1. From the fixed date, schedule backwards with named stages: message lock, asset production, internal review, legal/compliance, platform review (ad account review, app store review), list preparation, SEO indexing lag, press lead time, soft launch, go live, sustain, close-out. Use the tier checklist durations as defaults and override with client facts.
2. Flag any stage tighter than its default; either cut scope or move the date, and record the choice.
3. Shape the budget across phases, not evenly: set phase weights as fractions summing to one with the reasoning (reach early, capture and convert at peak, retain after). Mark every paid line `needs approval`.
4. Reserve a contingency of unallocated budget as a fraction set by the client (default: hold back one-tenth until the first decision review).
**Artifact:** timeline and budget sections of the campaign plan
**Gate:** Every stage has owner, start, end and dependency; timeline fits before the fixed date or scope was cut; budget weights sum to one.

### P5. SEO and AI-search (GEO) roadmap
**Goal:** A prioritised organic roadmap covering classic search and AI answer surfaces.
**Steps:**
1. Load `campaigns-launches/references/seo-geo.md` and run its three lenses (technical, content and intent coverage, authority and entity) plus the GEO lens (retrievability, extractable answers, earned mentions, entity clarity).
2. Use only supplied or fetched data (Search Console, analytics, crawl exports, `[WEB_FETCH]` of public pages). Never invent volumes, rankings, traffic or link counts; label unknown fields `unknown` and list the exact report to pull.
3. Score each finding impact (0-3) x confidence (0-3) / effort (1-3) and sequence into 0-30, 30-90, 90+ days. Move any item with impact 3 and effort 1 to the front.
4. Run the AI-search prompt audit (a fixed set of 20-50 buyer questions, run manually or via approved tools, recorded with date, engine, whether the brand is cited, and who is) and set a baseline; never fabricate "share of voice".
5. Write the content briefs for the top five roadmap items to `50_assets/`.
**Artifact:** `40_strategy/campaigns-launches__seo-geo-roadmap.md`, `20_research/campaigns-launches__ai-search-baseline.md`
**Gate:** Every roadmap item traces to a finding with an evidence label; scores shown; unknowns listed; no invented figures; GEO baseline recorded with dates.

### P6. Paid media plan (hard approval gates)
**Goal:** A measurable paid structure that spends nothing without approval.
**Steps:**
1. Load `campaigns-launches/references/paid-media.md`. Confirm one primary metric and a CPA or ROAS ceiling from the client's economics.
2. Evaluate channels with the three filters from P3; allocate budget with a rationale per channel; avoid even splits; check that each ad set can reach the minimum learning volume or merge it.
3. Draft account, campaign and ad set structure, audiences and exclusions, creative slots, tracking requirements, and the minimum spend/time before conclusions.
4. Prepare the **Spend Approval Request** (format in `paid-media.md`) and stop at `[APPROVAL]`. Include total, daily cap, end date, kill rules and who can change them.
5. Default posture: build drafts and structures in paused state; never publish or enable a campaign, boost, promoted post, automated bidding on spend, auto-applied recommendations, "advantage" or audience-expansion features, or any paid or premium feature without explicit approval and, for premium or paid platform tiers, a second separate confirmation.
6. After approval: launch only within the approved cap and dates; log every change in `60_execution/campaigns-launches__paid-changes.jsonl`.
**Artifact:** `40_strategy/campaigns-launches__paid-media-plan.md`, `00_engagement/approvals.md` entry
**Gate:** Structure fits budget; tracking verified; approval record exists before any spend; caps and kill rules written.

### P7. Asset list, creative briefs and UTM plan (EXECUTE)
**Goal:** Every asset enumerated, briefed from one source and trackable.
**Steps:**
1. Build the **asset list** from the channel table: one row per asset with id, channel, format, spec (check current platform specs with `[WEB_SEARCH]`), message element carried, owner, due date (from P4), approval needed, status (identified / drafted / QA-passed / approved / published), and destination URL. Columns: `asset_id, phase, channel, format, spec, message_element, owner, due, approval, status, url, utm_id`.
2. Write one creative brief per asset type from the message spine: audience, the one thing it must communicate, proof used, tone, mandatory and banned elements, CTA, specs.
3. Build the **UTM plan** with the convention: `utm_source` (platform), `utm_medium` (channel type: email, paid-social, cpc, organic-social, referral, partner), `utm_campaign` (the campaign_id), `utm_content` (asset_id and variant), `utm_term` (keyword or audience, paid search only). Lowercase, hyphens, no spaces, no personal data in parameters, one master sheet, one generated URL per asset. Verify each URL resolves with `[CODE]` and that analytics receives the parameters.
4. Draft copy with the `copywriter` agent in the client's voice (profiles/). Drafts have status `drafted` until reviewed.
5. Run `qa-red-team` on claims (every statistic, proof point and comparative claim sourced or removed).
**Artifact:** `50_assets/campaigns-launches__asset-list.md`, `50_assets/campaigns-launches__utm-plan.md`, briefs and drafts in `50_assets/`
**Gate:** Every plan item has an asset row; every URL has a UTM row and passes link check; every claim sourced; no asset above status `drafted` without a recorded review.

### P8. Experiment plan
**Goal:** Pre-registered tests on the elements most likely to move the primary metric.
**Steps:**
1. List candidate tests from the plan (subject lines, hooks, offers, landing variants, audiences). Score each with ICE (impact, confidence, ease, each 1-10; the mean is the score) and keep at most two concurrent tests per audience.
2. For each selected test, run `gtm-frameworks/references/experiment-design.md`: hypothesis with mechanism, one variable, `[CODE]` for sample size, MDE and duration, decision rule, guardrails. Fill `gtm-templates/references/experiment-brief.md`.
3. If volume cannot support a test inside the campaign window, convert it to a sequential pilot labelled directional, or drop it.
**Artifact:** `60_execution/campaigns-launches__experiment-brief-<EXP-ID>.md`
**Gate:** Rule and guardrails written before launch; computed sample/duration fits the window or the test is labelled directional.

### P9. Launch readiness review
**Goal:** Go or no-go with evidence.
**Steps:**
1. Run the tier checklist (`launch-tiers.md`) item by item; each item is `closed` with evidence (link, screenshot path, test result) or `waived` with a reason and owner.
2. Verify tracking end to end: test conversion fires, UTMs arrive, consent and cookie banner behave, redirects work, forms deliver, email authentication and sending limits, mobile rendering, page speed against the Core Web Vitals "good" thresholds (largest contentful paint 2.5 s or less, interaction to next paint 200 ms or less, cumulative layout shift 0.1 or less, at the 75th percentile; web.dev, re-verify before use).
3. Dry run the launch day runbook: who posts what and when, rollback, comms for an incident, escalation contacts (roles).
4. Hand to `[SUBAGENT:qa-red-team]` for a pre-mortem ("it is two weeks after launch and it failed; why?") and fix top risks.
5. `[APPROVAL]` for go-live, listing exactly what will be published, sent or spent.
**Artifact:** `60_execution/campaigns-launches__readiness-checklist.md`, `00_engagement/approvals.md`
**Gate:** All blocking items closed; red-team top risks mitigated or accepted by the approver; go approval recorded.

### P10. Launch, monitor and adjust (EXECUTE)
**Goal:** Run the plan within approvals and decide by pre-agreed rules.
**Steps:**
1. Execute only approved actions through connectors or hand over scheduled items; log each as `identified → attempted → sent → verified` in `60_execution/campaigns-launches__actions.jsonl` with timestamp; confirm each by checking the live result.
2. Monitor on the cadence in the plan (default: daily in launch week, then twice weekly, then weekly): primary metric, indicators, guardrails, spend versus phase budget, SRM on tests.
3. Apply decision rules exactly as written: scale (channel meets target with headroom), hold, adjust (creative or targeting), pause (guardrail breach or persistent miss over two review periods). Any budget increase beyond the approved cap needs a new approval.
4. Weekly note to the sponsor: results against plan, decisions made, next actions, blockers (status vocabulary from `gtm-os/references/protocols/status-and-reporting.md`).
**Artifact:** `70_measurement/campaigns-launches__monitoring-log.md`
**Gate:** Every sent action verified; every change traces to a decision rule or an approval; no spend above caps.

### P11. Close-out, ROI read and learning
**Goal:** Judge against the objective and feed learning forward.
**Steps:**
1. Within 14 days of end, compute KPIs from `campaigns-launches/references/kpis.md` with `[CODE]`, state the attribution method, separate observed from modelled values, and compare with the objective, plan and budget shape.
2. Report channel contribution and efficiency, tests (decision, learning), and what changed versus plan, each with Proven / Inferred / Unknown labels.
3. Write 3-5 lessons, each with an action, owner and the playbook or protocol file to update; log via `gtm-os/references/protocols/learning-loop.md`.
4. Hand results to `analytics-roi`; hand winners to `conversion-retention` (landing, onboarding) and `content-thought-leadership` (assets to recycle).
**Artifact:** `90_retro/campaigns-launches__closeout-<slug>.md`
**Gate:** Objective met/missed stated plainly; attribution method stated; lessons have owners; learning logged.

### P12. Audit
**Goal:** Score maturity of the department.
**Steps:** Run `campaigns-launches/references/audit.md` with evidence per dimension; produce findings and the 30/60/90 roadmap.
**Artifact:** `30_analysis/campaigns-launches__audit.md`
**Gate:** Every score has evidence or is marked `not evidenced`; roadmap items have owners.

## Deliverables
| Artifact | Path | Template | Schema |
|---|---|---|---|
| Objective and metrics | `40_strategy/campaigns-launches__objective-and-metrics.md` | `gtm-templates/references/campaign-plan.md` | none |
| Message spine | `40_strategy/campaigns-launches__message-spine.md` | `gtm-templates/references/messaging-architecture.md` | none |
| Campaign plan | `40_strategy/campaigns-launches__campaign-plan-<slug>.md` | `gtm-templates/references/campaign-plan.md` | none |
| SEO and GEO roadmap | `40_strategy/campaigns-launches__seo-geo-roadmap.md` | none | none |
| AI-search baseline | `20_research/campaigns-launches__ai-search-baseline.md` | none | none |
| Paid media plan and spend request | `40_strategy/campaigns-launches__paid-media-plan.md` | none | none |
| Asset list and UTM plan | `50_assets/campaigns-launches__asset-list.md`, `50_assets/campaigns-launches__utm-plan.md` | none | `content-item.schema.json` (per asset) |
| Experiment briefs | `60_execution/campaigns-launches__experiment-brief-<EXP-ID>.md` | `gtm-templates/references/experiment-brief.md` | none |
| Readiness checklist | `60_execution/campaigns-launches__readiness-checklist.md` | none | none |
| Action and paid-change logs | `60_execution/campaigns-launches__actions.jsonl` | none | none |
| KPI scorecard and close-out | `70_measurement/`, `90_retro/campaigns-launches__closeout-<slug>.md` | `gtm-templates/references/kpi-scorecard.md` | `kpi.schema.json` |
| Department audit | `30_analysis/campaigns-launches__audit.md` | none | none |

## Quality gate
All must be true; any false means revise before delivery.
- [ ] Objective is one sentence, measurable and dated; one primary metric; guardrails with limits.
- [ ] One message; every channel adapts it and none adds a second proposition.
- [ ] Tier assigned with score; checklist matches the tier.
- [ ] Every channel has one role or a recorded exclusion.
- [ ] Timeline built backward with lead times; budget shaped by phase and sums to one.
- [ ] No invented search volume, ranking, cost, conversion, benchmark or audience size; unknowns labelled.
- [ ] Every paid line has an approval record or is marked `needs approval` and unspent.
- [ ] Every test has a pre-registered decision rule, computed sample size and guardrails.
- [ ] Every asset has an owner, due date, UTM and status; every claim sourced.
- [ ] Statuses use the protocol vocabulary; nothing is called "launched" without verification.
- [ ] Any statistic quoted carries source, year and `(re-verify before use)`.

## Approval gates
`[APPROVAL]` is required, following `gtm-os/references/protocols/autonomy-and-approvals.md`, for:
1. Choosing the plan option and budget (P3).
2. Any spend: creating an enabled campaign, raising a cap, extending dates, boosting or promoting a post, enabling auto-apply, audience expansion, automated bidding or any paid or premium platform feature. Paid or premium tiers need a second, separate confirmation.
3. Publishing, scheduling or sending any asset, email or ad to real people.
4. Contacting press, creators, partners or customers.
5. Live-traffic exposure for an experiment and any change to a live site.
6. Go-live (P9) and any pause that cannot be reversed.
7. Using customer names, logos, quotes or data in assets.
Approval covers the stated scope, cap and dates only; it does not carry to another campaign or channel.

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Channel list before objective | Channel-led planning | Restart at P1; delete channel choices until message and objective exist |
| Generic plan that fits any company | Skipped inputs or profile | Re-read profile; add client-specific proof, audience facts and constraints |
| Invented volumes or CPAs | Missing data filled by the model | Replace with `unknown` and the report to pull; run baseline period |
| Even budget split | Default heuristic | Re-derive with phase weights and per-channel rationale |
| Option overload (more than three plans) | No recommendation | Cut to 2-3 options with one recommended |
| Fake urgency or scarcity | Pressure to convert | Remove; use only real deadlines or capacity |
| Test called after peeking | No pre-registration | Void and rerun under the rule |
| "Launched" claimed from a draft or attempt | Status confusion | Verify the live result; correct the status |
| AI-search claims with no data | GEO hype | Run the prompt audit; report only observed citations with dates |
| UTM chaos | No convention | Rebuild from the master sheet; backfill reports |
| Paid features enabled by platform defaults | Auto-applied settings | Audit settings; disable; log; report to the sponsor |

## Handoffs
| To | Pass |
|---|---|
| `analytics-roi` | `70_measurement/` KPI data, UTM plan, attribution method, close-out report |
| `conversion-retention` | Landing and onboarding winners, experiment log, audience segments, funnel drop-off notes |
| `demand-generation` | Capture-channel results, lead quality notes, destination and form specs |
| `content-thought-leadership` | Message spine, asset list, SEO/GEO content briefs |
| `positioning-messaging` | Message tests and proof gaps |
| `qa-red-team` | Plan, claims list, readiness checklist |
| `gtm-operations` | UTM convention, naming, tracker templates |
| `gtm-os` | Status, approvals and decisions to the data room |

## References
- `campaigns-launches/references/playbooks.md`: load for launch, always-on SEO/GEO, paid media operation and experimentation programmes with phases and gates.
- `campaigns-launches/references/launch-tiers.md`: load at P3 and P9 for tier scoring, checklists and lead times.
- `campaigns-launches/references/seo-geo.md`: load at P5.
- `campaigns-launches/references/paid-media.md`: load at P6.
- `campaigns-launches/references/kpis.md`: load at P10-P11 for formulas, sources, thresholds.
- `campaigns-launches/references/audit.md`: load at P12 and for `gtm-diagnostic`.
- `campaigns-launches/references/role-prompts.md`: load to delegate to specialist sub-agents.
- `gtm-frameworks/references/experiment-design.md`, `gtm-frameworks/references/funnel-analysis.md`, `gtm-frameworks/references/prioritization-matrices.md`: load at P8.
- `gtm-templates/references/campaign-plan.md`, `gtm-templates/references/experiment-brief.md`, `gtm-templates/references/messaging-architecture.md`, `gtm-templates/references/kpi-scorecard.md`: templates.
