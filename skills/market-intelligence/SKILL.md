---
name: market-intelligence
description: >-
  Sizes markets bottom-up with triangulation, builds the account universe, benchmarks competitors (including "do nothing" and in-house build), runs pricing-page, job-posting and win/loss intelligence, scans trends and market structure, maintains a competitor monitoring cadence and change log, and issues a market-entry go/no-go with kill criteria. Use when the user asks for TAM/SAM/SOM, market size, competitor analysis, competitive intelligence, battlecard inputs, industry trends, PESTLE, five forces, win/loss, "should we enter this market", or needs a target account universe.
metadata:
  version: "1.0.0"
  department: "02"
  modes: "consult, execute"
---
# Market intelligence

Mission: give the client decision-ready, sourced, confidence-labeled answers about how big the market is, who competes for the same budget, what is changing, and whether to enter, so that strategy, positioning and prospecting rest on evidence.

## Use when
- The client needs market size (TAM/SAM/SOM), a segment comparison or a revenue target check.
- The client needs competitor profiles, a benchmark matrix, pricing comparison, win/loss insight or a monitoring system.
- The client asks for trends, regulation or market structure analysis (PESTLE, Five Forces).
- The client is deciding whether to enter a market, segment or geography.
- `account-research-prospecting` needs a bounded universe of target accounts.
- `gtm-diagnostic` requests the department 02 audit (`references/audit.md`).

## Do not use when
| Need | Route to |
|---|---|
| Who buys and why (interviews, JTBD, personas, ICP definition) | `customer-research` |
| Choose growth bets, three horizons, prioritization | `gtm-strategy` |
| Positioning, messaging, battlecard copy | `positioning-messaging` (this skill supplies the evidence) |
| Research on a single named account or buying committee | `account-research-prospecting` |
| Funnel, attribution, KPI dashboards | `analytics-roi` |

## Inputs
| Input | Required | Source | If missing |
|---|---|---|---|
| Decision this research informs, decider, deadline | Yes | ask | Ask. Stop: no research without a decision. |
| Product or offer and unit of sale | Yes | profile | Ask; if still missing, size on a labeled assumption "per account per year". |
| Geography and segment definition (filterable) | Yes | ask | Propose a default from the profile; label as assumption. |
| Price or ACV evidence | Yes for sizing | profile, `research` | Use competitor price pages as a labeled range; mark Low. |
| Own current customers, win/loss data, pipeline | No | `connector:crm`, prior-artifact:`10_context/inputs/` | Run P6 in interview mode; mark win/loss "not available". |
| Known competitors and alternatives | No | ask, research | Discover in P3 (search, review sites, customers). |
| Existing market reports or prior sizing | No | prior-artifact:`20_research/` | Skip; do not assume any exists. |
| Time horizon | No | ask | Default: year 1 and year 3. |
| Capacity (sales reps, outbound volume, budget) | For SOM | ask, profile | Ask. Without it SOM stays "unconstrained ceiling", labeled. |
| Account data sources the client can use | For P9 | ask | Use public sources only (see `references/source-playbook.md`). |

Batch missing questions in one numbered `[ASK]` round with a recommended answer each.

## Modes
- **CONSULT** (default when the request is a question or decision): diagnose, structure (P1), size and analyze (P2, P3, P5, P6, P7), recommend (P8, P10). Output: decision memo, models, assumptions, next steps.
- **EXECUTE** (trigger: "build", "run", "set up", "monitor", "make the list", or an engagement plan assigns a build): produce working assets: sizing model via `[CODE]` (P2), competitor matrix via `[CODE]` (P3), monitoring job and change log (P4), account universe file (P9). Run authorized research actions only. Contacting people, publishing and spending need approval (see Approval gates).
- A run may do both: CONSULT first, then EXECUTE the assets the recommendation needs.

## Operating rules
1. Open every engagement with an issue tree (P1). No research task without a leaf.
2. Every number carries a confidence label: **High** (counted or quoted from a primary source within 12 months, reproducible), **Medium** (modeled from sourced inputs, or source older than 12 months), **Low** (analogy or single unsourced estimate), **Unknown** (no basis; do not fill). Follow `gtm-os/references/protocols/evidence-and-claims.md`. In schema fields, write High/Medium/Low as the lowercase `confidence` enum (`high`, `medium`, `low`) and Unknown as `label: Unknown`.
3. Rank sources with the hierarchy in `references/source-playbook.md` (S1 to S6). Map S-grades to the schema `source_tier` token: S1 and S2 to `primary` or `official` (own record vs government/regulator), S3 to `official` or `secondary` (standards bodies vs trade-body surveys), S4 to `secondary`, S5 to `primary` when the entity's own page or `vendor` otherwise, S6 to `forum` (lead only). Never cite an analyst teaser, repost or snippet as the source: trace to the original or downgrade.
4. Separate fact (observed), claim (the vendor says) and inference (you conclude) in every competitor record. Tag claims Proven / Inferred / Unknown.
5. Always model "do nothing" and in-house build as competitors.
6. Report ranges, not points. Sizing is bottom-up first, top-down as check, variance shown.
7. Fetch live evidence in this session before asserting anything time-sensitive (prices, headcount, regulation). Add the retrieval date. Statistics from memory are barred: state a statistic only if it was retrieved this session, with source, year and `(re-verify before use)`.
8. Public, ToS-compliant sources only. No scraping behind logins, no CAPTCHA or rate-limit bypass, no impersonation, no pretexting competitor staff. See `gtm-os/references/protocols/platform-safety.md`.
9. Log each research action with `[LOG]` to `60_execution/market-intelligence__research-log.jsonl` (time, query or URL, purpose, result status).

## Procedures

### P1. Frame the decision and build the issue tree
**Goal:** convert the request into a decision, a lead hypothesis and a leaf-level research plan.
**Steps:**
1. `[ASK]` the missing inputs in one round. Write the decision statement: "Decide whether/which X by date D, owner O."
2. State a lead hypothesis (`gtm-frameworks/references/hypothesis-driven.md`). Include one falsifier.
3. Build the issue tree per `gtm-frameworks/references/issue-trees.md` (decision tree for go/no-go, diagnostic tree for share loss). Default L1 branches for a market question: (a) Is it big enough (P2)? (b) Can we win (P3, P5, P6)? (c) Is the structure and timing favorable (P7)? (d) Can we serve it profitably and at what risk (P8)?
4. Tag leaves with source type, effort, impact, kill flag. Sequence kill leaves first.
5. Set the time box (default 5 working days for a sizing plus competitor scan; 10 for full entry assessment).
**Artifact:** `30_analysis/market-intelligence__issue-tree.md` (template: issue-trees framework output schema).
**Gate:** every leaf has a named source type; at least one kill leaf; decision and decider written; lead hypothesis has a falsifier.

### P2. Size the market (bottom-up, triangulated)
**Goal:** TAM, SAM and SOM as ranges with formulas, variance, sensitivity and per-number confidence.
**Steps:**
1. Define unit of sale and a segment filter a list can reproduce (`gtm-frameworks/references/tam-sam-som.md`).
2. Establish `Accounts_total`: count from the best source available (S1 to S3). If P9 has run, use its deduplicated count. Record the counting rule and date.
3. Establish price: `ACV_potential` (full-fit price) and `ACV_realistic` (after discount and mix) from own deals, quotes or competitor price pages (P5). Range each.
4. Estimate `Reach_fit` by listing each exclusion (language, compliance, integration, minimum size, channel) with a count or an analogy. Do not enter one round number.
5. Build SOM from capacity: `opps_worked x win_rate x (1 - do_nothing_share - build_in_house_share) / SAM_accounts = Penetration`. Estimate do-nothing and build-in-house shares from win/loss (P6), interviews or analogies; label confidence.
6. Run the model with `[CODE]` using the recipe in `references/playbooks.md` (Recipe A). It outputs low/base/high, one-at-a-time sensitivity and top-down variance.
7. Top-down: source an industry spend figure (S1 to S4), apply filters, record each. Compute variance. If beyond +/-30% (default), identify the driver and re-run; report both figures.
8. Label every number; list the top 3 swing assumptions with the cheapest test each; write `assumption` records (`gtm-os/references/schemas/assumption.schema.json`).
9. Record in `gtm-templates/references/market-research.md`.
**Artifact:** `30_analysis/market-intelligence__sizing-model.json`, `20_research/market-intelligence__tam-sam-som.md`, `20_research/market-intelligence__market-research.md`, `00_engagement/assumptions.md` (append).
**Gate:** bottom-up and top-down both present; variance computed with a driver if beyond the threshold; each metric has low/base/high, formula and confidence; SOM is capacity-derived; alternatives (do nothing, build in-house) are in the formula; top 3 swing assumptions have tests.
**Early stop:** if base SOM y3 is below the minimum viable revenue stated by the client (ask; default: cost of the entry plan x 3), stop and report before P3 to P7.

### P3. Map competitors and benchmark (EXECUTE builds the matrix)
**Goal:** a weighted, evidence-graded competitor matrix with the full competitor set.
**Steps:**
1. Build the candidate set in four layers: direct vendors; indirect (different category, same job); adjacent entrants (platforms moving in); non-vendor options: **do nothing** (status quo, spreadsheet, manual) and **in-house build** (internal team or agency). Discovery queries: category and "alternatives to <known competitor>", review-site category pages, community threads, customer answers, job postings that mention competitors. `[WEB_SEARCH]`
2. Prioritize to 3 to 6 vendors plus the two non-vendor rows (frequency in deals, relevance to decision). Confirm with the client `[ASK]`.
3. Derive 6 to 10 dimensions from buyer criteria (win/loss P6, `customer-research` outputs). Set weights (default in `gtm-frameworks/references/competitive-benchmarking.md`). Write 1/3/5 anchors before scoring.
4. Collect evidence per cell (grade A to D), capturing URL, date and an archive link. `[WEB_FETCH]` `[BROWSER]` for pages needing rendering. For do nothing: estimate cost of delay, status quo cost and switching effort. For build in-house: estimate build effort, required skills, time to value, maintenance burden.
5. Score; run the matrix script with `[CODE]` (Recipe B in `references/playbooks.md`): weighted score, evidence-adjusted range, lead robustness flag.
6. Write per-competitor profile: target customer, positioning claim (claim) vs observable offer (fact), pricing model, strengths, weaknesses, likely next move (inference with confidence), how deals are lost to them.
7. Derive 3 to 5 implications (change, because, effect, owner, date). Hand battlecard-ready facts to `positioning-messaging`.
8. Record in `gtm-templates/references/competitive-analysis.md`.
**Artifact:** `20_research/market-intelligence__competitive-analysis.md`, `30_analysis/market-intelligence__competitor-matrix.json`.
**Gate:** both non-vendor rows present; anchors defined; every cell graded and sourced; scores above 3 on grade C or D capped; implications owned and dated.

### P4. Competitive monitoring cadence and change log
**Goal:** keep competitive intelligence current with a defined cadence, triggers and an append-only change log.
**Steps:**
1. Tier competitors: Tier 1 (top 3 by deal frequency or threat), Tier 2 (others), Tier 3 (watch-only: emerging). 
2. Set cadence (defaults, override on evidence): Tier 1 weekly light check (pricing page, changelog or release notes, blog, careers page, press) and monthly deep check; Tier 2 monthly light check; Tier 3 quarterly. Full matrix refresh quarterly; sizing refresh semi-annually; PESTLE quarterly in fast categories.
3. For each competitor record a watch list of URLs (pricing, product or changelog, careers, newsroom, partner or integrations directory, docs, status page, review profile, social handles) in `30_analysis/market-intelligence__watchlist.json`.
4. Define triggers and severity: Sev 1 (pricing or packaging change, funded round, acquisition, major launch, security incident, exec change in GTM or product) respond within 2 business days; Sev 2 (new integration, new segment page, notable hiring theme, messaging change) respond within 10 days; Sev 3 (minor content) log only.
5. On each check, compare to the last captured snapshot (`[CODE]` diff of fetched text or hashes, Recipe C in `references/playbooks.md`), classify, log, and open a response item for Sev 1 and 2.
6. Append to `20_research/market-intelligence__change-log.jsonl`: `{date, competitor, source_url, change, evidence_grade, severity, implication, response, owner, status}`. Never edit past rows; add a correction row.
7. EXECUTE: schedule the cadence with `[CONNECTOR:calendar]` or the runtime scheduler only after the client approves the schedule. Do not claim a schedule exists unless it was created and verified.
8. Publish a monthly digest (max 1 page): changes by severity, what they mean, actions, open questions.
**Artifact:** watchlist, change log, monthly digest `70_measurement/market-intelligence__competitor-digest-<yyyy-mm>.md`.
**Gate:** every Tier 1 competitor has a full watch list; the change log has at least the baseline snapshot; each Sev 1 and 2 entry has an owner and due date.

### P5. Pricing-page and job-posting intelligence
**Goal:** observed pricing and strategic-direction signals per competitor.
**Steps (pricing):**
1. Capture each public pricing page: full text, screenshot and archive link; date it. `[BROWSER]` `[WEB_FETCH]` For "contact sales" pages, record the absence of price; do not guess. Check the web archive for 12 to 24 months of history to find tier, metric and price changes.
2. Extract: model (seat, usage, flat, platform plus modules), tiers and names, value metric, included limits, add-ons, annual vs monthly spread, free tier or trial, enterprise gating, currency and regional pricing, public discounts, minimums.
3. Normalize to a comparison unit (per account per year at the client's typical size). Show the formula and every assumption. Mark the unit-cost conversion as Medium confidence at best.
4. Infer strategy (label as inference): who they are moving up-market from, packaging to push a product, value metric alignment to buyer pain.
5. Compare to the client's price: position (premium, parity, discount) and the headroom; hand to `gtm-frameworks/references/value-based-pricing.md`.
**Steps (job postings):**
1. Collect current open roles from the competitor's careers page and from job boards that list them without login. `[WEB_SEARCH]` Count by function (engineering, sales, CS, marketing, data, partnerships) and by geography. Record posting date and re-check in 30 days (roles removed vs added).
2. Read for signals: new function (first compliance or security role), geography (new country sales team), segment (enterprise AE titles), tech stack (named tools, models, cloud), build direction (platform, integrations), customer pain (CS leadership hiring may signal churn or expansion), and named competitors or customers in the text.
3. Convert to hypotheses with a confidence label. A single posting is Low. Three or more consistent postings over 60 days is Medium. Only confirmation (release, press, filing) makes a signal High.
4. Use only public postings. Do not profile or contact individual employees; do not store personal data.
**Artifact:** `20_research/market-intelligence__pricing-intel.md`, `20_research/market-intelligence__hiring-signals.md`.
**Gate:** every price is observed with URL, date and archive link or marked Unknown; every hiring inference has a count, date range and confidence label.

### P6. Win/loss analysis
**Goal:** the actual reasons deals are won and lost, including losses to "do nothing" and in-house build.
**Steps:**
1. Pull closed deals (last 12 months default, minimum 15 won and 15 lost to start) from `[CONNECTOR:crm]` or the client's list. If none exist, state "no win/loss data", skip to step 6 for design, and set P2 shares to Low.
2. Code each deal: segment, size, source, stage lost, decision outcome (won, lost to named vendor, lost to do nothing, lost to build in-house, disqualified), stated reason, true reason (from interview), competitors present, price delta, champion strength, trigger event.
3. Do not rely on CRM loss-reason picklists alone: they skew toward price. Interview buyers: `[APPROVAL]` to contact (client's own prospects and customers only). Use `customer-research` guides. 5 to 8 interviews per outcome class (default).
4. Quantify: win rate vs each competitor and vs do nothing, reasons ranked with counts, median cycle by outcome, price sensitivity. Show n always; flag n below 10 as Low confidence.
5. Feed results back: dimensions and weights (P3), do-nothing and in-house shares (P2), messaging and battlecard needs (`positioning-messaging`, `sales-execution`).
6. Design a standing win/loss program: structured loss reason fields, a post-decision interview within 30 days of close (default), a quarterly review. Propose CRM field changes; do not modify the CRM without approval.
**Artifact:** `30_analysis/market-intelligence__win-loss.md`.
**Gate:** n reported per cell; interview evidence separated from picklist evidence; do-nothing and in-house loss counts reported; every finding links to a recommended change.

### P7. Trends and market structure
**Goal:** the external forces and structural attractiveness that change the decision.
**Steps:** run `gtm-frameworks/references/pestle.md` (top 8 factors with actions) and `gtm-frameworks/references/five-forces.md` (five ratings with facts). Add AI-era checks: (a) can a foundation model or an AI-native entrant collapse the product category or the price (substitution risk), (b) does AI search change how buyers discover vendors in this category (search the category in two AI answer engines and a standard search engine, record who gets named and why, label sample size), (c) has the buying process moved toward self-serve evaluation or agent-assisted research. Treat these as hypotheses with evidence. Set watch triggers feeding P4.
**Artifact:** `20_research/market-intelligence__pestle.md`, `20_research/market-intelligence__five-forces.md`.
**Gate:** top factors each have action and trigger; each force has a cited fact or is Unknown; Technological does not exceed half of top factors without justification.

### P8. Market-entry decision with kill criteria
**Goal:** a go / conditional go / no-go with measurable conditions and kill criteria.
**Steps:**
1. Collect P2 (SOM), P3 (competitive gap), P5/P6 (price and win evidence), P7 (structure, timing). Add organizational fit: product fit to segment needs, channel and sales motion transfer, compliance and localization, capacity, cash.
2. Score six criteria 1 to 5 with written anchors (defaults and weights): Size (SOM y3 vs required revenue) 25; Winnability (benchmark gap, win rate evidence) 25; Structure (five forces) 15; Timing and trend alignment 10; Fit and capability 15; Risk and reversibility 10. Compute weighted score. Thresholds (defaults): 3.8 or above and no kill triggered = go; 3.0 to 3.7 = conditional go; below 3.0 or any kill triggered = no-go.
3. Evaluate kill criteria (defaults; override with client numbers; each must be measurable):
   - K1: base SOM y3 below the client's minimum viable revenue.
   - K2: bottom-up and top-down variance beyond +/-30% unresolved and SOM confidence Low.
   - K3: weighted benchmark score trails the leader on the top-2 weighted dimensions with no credible 12-month closing plan.
   - K4: do nothing and in-house build together exceed 60 percent of opportunities in win/loss with no differentiator addressing them (default threshold).
   - K5: a structural showstopper (license, regulation, mandatory local entity) with cost or time beyond the budget.
   - K6: Five Forces attractiveness Low with Unknown pricing power and no differentiated position.
4. For conditional go, write measurable conditions with test, owner, deadline (for example a pilot with a conversion threshold, a verified price point, a signed design partner). Define pilot metrics before the pilot begins (as in `references/playbooks.md` pilot design).
5. Run a pre-mortem: three most likely reasons this fails, the earliest signal for each, and the kill date.
6. Run `qa-red-team` on the recommendation and the sizing before delivery.
**Artifact:** `40_strategy/market-intelligence__entry-decision.md` (decision memo: `gtm-templates/references/decision-memo.md`).
**Gate:** decision is one of go, conditional go, no-go; each kill criterion evaluated with a number; each condition measurable and owned; red-team verdict attached.

### P9. Build the account universe (EXECUTE; feeds `account-research-prospecting`)
**Goal:** a deduplicated, sourced list of accounts that match the segment, conforming to `gtm-os/references/schemas/account.schema.json`.
**Steps:**
1. Read the schema file now. Map each universe field to a schema field; the schema wins on names, types and enums. Fields with no schema home go in the schema's notes or extension field if it has one, else are dropped and reported.
2. Write the segment filter file (`industries`, `countries`, size band, exclusions: competitors, existing customers, restricted industries, the client's do-not-contact list). Use only filters the sources can support.
3. Source accounts from public and client-authorized sources in the order in `references/source-playbook.md` (registers and directories, association member lists, event exhibitor and sponsor lists, review-site category pages, public job boards, public filings, client CRM export). Record `source_id` and URL per row; map each to a `sources` object (`url`, `retrieved_at`, `label`; `minItems: 1`). A `quote` is required only when `label` is Proven; a directory or register listing without a fetched quote is labelled Inferred. Do not use sources whose terms forbid automated collection; do not scrape behind a login. Paid databases only with explicit approval.
4. Run the builder with `[CODE]` (Recipe D in `references/playbooks.md`): normalize domains and names, dedupe by domain then by normalized name, apply the filter, log rejects with reasons.
5. Dedupe parent and subsidiary (keep the buying entity); merge duplicates keeping all source IDs. Keep status `identified` only. Do not claim qualification.
6. Score segment fit with a transparent rubric (default: size band fit 30, industry fit 30, trigger or signal present 25, reachability 15). Record `fit_reasons`. Hand scoring refinement to `gtm-frameworks/references/icp-fit-scoring.md`.
7. Sample-check 20 rows (default) against the source for accuracy; report the error rate. If errors exceed 10 percent (default), fix the extraction and re-run.
8. Reconcile the count with P2 `Accounts_total`: explain the gap between the list and the market count (coverage rate = list count / Accounts_total).
9. Validate each record against the schema with `[CODE]` (jsonschema). Do not hand off failing records.
10. No personal data of individuals in the universe file. Contacts are added later by `account-research-prospecting` under its own rules.
**Artifact:** `20_research/market-intelligence__account-universe.json` (array of schema-valid accounts) plus `20_research/market-intelligence__account-universe-rejects.json`, `20_research/market-intelligence__account-universe-qa.md` (counts, sample check, coverage rate).
**Gate:** 100 percent of handed-off records validate; duplicates zero by domain; every row has at least one `sources` object (url, retrieved_at, label; quote only when Proven); sample error rate reported; coverage rate stated.

### P10. Synthesize and hand off
**Goal:** one decision-ready document (pyramid structure: answer first).
**Steps:** (1) answer in two sentences; (2) three supporting findings with numbers, confidence and source; (3) risks, kill criteria status; (4) recommendation and owned next steps with dates; (5) appendix: assumptions, sources, model, change log pointer. Use `gtm-frameworks/references/pyramid-principle.md`. Run the Quality gate. Update `00_engagement/state.json` via the status protocol and write handoff notes per `gtm-os/references/protocols/handoff-contract.md`.
**Artifact:** `40_strategy/market-intelligence__market-brief.md`.
**Gate:** quality gate passes.

## Deliverables
| Artifact | Path | Template | Schema |
|---|---|---|---|
| Issue tree | `30_analysis/market-intelligence__issue-tree.md` | `gtm-frameworks/references/issue-trees.md` | none |
| Sizing model | `30_analysis/market-intelligence__sizing-model.json` | none | `assumption` (for each assumption record) |
| TAM/SAM/SOM brief | `20_research/market-intelligence__tam-sam-som.md` | `gtm-templates/references/market-research.md` | none |
| Market research record | `20_research/market-intelligence__market-research.md` | `gtm-templates/references/market-research.md` | none |
| Competitive analysis | `20_research/market-intelligence__competitive-analysis.md` | `gtm-templates/references/competitive-analysis.md` | none |
| Competitor matrix | `30_analysis/market-intelligence__competitor-matrix.json` | `gtm-templates/references/competitive-analysis.md` | none |
| Watchlist and change log | `30_analysis/market-intelligence__watchlist.json`, `20_research/market-intelligence__change-log.jsonl` | none | none |
| Pricing and hiring intel | `20_research/market-intelligence__pricing-intel.md`, `20_research/market-intelligence__hiring-signals.md` | none | none |
| Win/loss | `30_analysis/market-intelligence__win-loss.md` | none | none |
| PESTLE, Five Forces | `20_research/market-intelligence__pestle.md`, `20_research/market-intelligence__five-forces.md` | frameworks | none |
| Entry decision | `40_strategy/market-intelligence__entry-decision.md` | `gtm-templates/references/decision-memo.md` | none |
| Account universe | `20_research/market-intelligence__account-universe.json` | none | `account` |
| Market brief | `40_strategy/market-intelligence__market-brief.md` | none | none |
| Audit | `30_analysis/market-intelligence__audit.md` | `references/audit.md` | none |

## Quality gate
All must be true; if any is false, revise before delivery.
- [ ] A decision, decider and deadline are written; every analysis maps to an issue-tree leaf.
- [ ] Market size has bottom-up and top-down, variance computed, driver explained if beyond threshold.
- [ ] Every number has low/base/high (where a range applies), formula or source, and a confidence label.
- [ ] No statistic from memory; each third-party figure has source, year and `(re-verify before use)`.
- [ ] Do nothing and in-house build are modeled in sizing and shown in the competitor matrix.
- [ ] Competitor facts, claims and inferences are separated and graded; scores above 3 on grade C or D evidence are capped.
- [ ] Every price and hiring signal has URL, date and (for prices) an archive or screenshot reference, or is Unknown.
- [ ] Win/loss n is shown; sample under 10 is flagged Low.
- [ ] Recommendation is go, conditional go or no-go; kill criteria evaluated numerically; conditions measurable.
- [ ] Account universe records validate against the schema, are deduplicated and sourced; no personal data.
- [ ] Assumptions logged with top 3 by swing and cheapest tests; unresolved items listed as open questions.
- [ ] Status words follow `gtm-os/references/protocols/status-and-reporting.md`; nothing is reported as done that was only attempted.
- [ ] `qa-red-team` reviewed the recommendation and sizing for high-stakes decisions (entry, budget above the client's threshold).

## Approval gates
Stop with `[APPROVAL]` (see `gtm-os/references/protocols/autonomy-and-approvals.md`) before:
- Contacting any person (buyer interviews, competitor staff, customers, partners).
- Scheduling recurring jobs that fetch or notify, or writing to the client's CRM, sheet or workspace.
- Using any paid database, report, data API, scraping service or premium subscription (second confirmation required by default).
- Purchasing or commissioning third-party research or surveys.
- Publishing or sharing any competitor comparison externally.
- Mystery shopping or creating accounts on competitor products (trial sign-ups only with approval, real identity, no deception, ToS reviewed).

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Single TAM number from a headline report | Top-down only, source untraced | Rebuild bottom-up; trace the report to its method; downgrade to Low if untraceable |
| SOM is a round percent of SAM | Default capture rate | Rebuild from capacity, funnel and alternatives |
| Invented competitor price or headcount | Memory used instead of fetch | Fetch and capture or write Unknown; delete unsourced values |
| Matrix flatters the client | Dimensions chosen from client strengths | Re-derive from win/loss and buyer criteria |
| Competitor set omits do nothing and in-house build | Vendor-only thinking | Add both rows and shares |
| Stale findings presented as current | No refresh date | Add review date, run P4 |
| Hiring signal over-read | One posting treated as strategy | Require count and time span; label inference |
| Universe full of duplicates and subsidiaries | No normalization | Re-run Recipe D with domain and name dedupe; review parent mapping |
| Account list is a bought-style dump with no source | Source missing per row | Drop rows without source; re-collect |
| Option overload in the memo | Too many alternatives | Present one recommendation and at most two alternatives |
| Unfalsifiable "market is growing" claims | No measurable condition | Add the metric, threshold and date or delete |
| Analysis continues after a kill leaf fails | Sunk-cost | Stop, report kill, recommend no-go or re-scope |
| Search returns nothing | Complex boolean strings | Use short plain queries, then narrow one term at a time |

## Handoffs
| To | Pass |
|---|---|
| `account-research-prospecting` | `20_research/market-intelligence__account-universe.json`, the segment filter, QA file, fit rubric |
| `positioning-messaging` | competitor matrix, pricing intel, win/loss reasons, white-space notes |
| `gtm-strategy` | sizing brief, entry decision, trend implications |
| `customer-research` | win/loss interview guide needs, segment hypotheses, open buyer questions |
| `sales-execution` | win/loss findings, objection patterns, competitor facts for battlecards |
| `demand-generation` / `campaigns-launches` | segment sizes, channel and category search findings |
| `analytics-roi` | assumptions that become KPIs, review dates, monitoring digest |
| `qa-red-team` | sizing model, matrix, entry decision for verification |
| `gtm-diagnostic` | `references/audit.md` results |

## References
- `references/playbooks.md`: load for phased programmes (opportunity assessment, competitive intelligence program, market entry pilot, win/loss program), cadence tables and the `[CODE]` recipes A to D.
- `references/audit.md`: load for the department 02 diagnostic.
- `references/role-prompts.md`: load to brief `[SUBAGENT:market-intel-analyst]` and the specialist roles.
- `references/source-playbook.md`: load before any evidence collection, to choose sources by question type and grade them.
- `gtm-frameworks/references/{issue-trees,tam-sam-som,pestle,five-forces,competitive-benchmarking}.md`: the methods.
- `gtm-templates/references/{market-research,competitive-analysis}.md`: the records.

### Source map (Notion library IDs to files)
| Source ID | New location |
|---|---|
| MCK-AG-004 Market Sizing Agent | P2, `references/role-prompts.md` (market-sizing-analyst), `gtm-frameworks/references/tam-sam-som.md` |
| MCK-AG-005 Competitor Benchmarking Agent | P3, `references/role-prompts.md` (competitor-benchmarker) |
| MCK-AG-006 Industry Trends Agent | P7, `references/role-prompts.md` (trends-analyst) |
| MCK-FR-003 / FR-006 / FR-010 / FR-011 / FR-014 | `gtm-frameworks/references/{issue-trees,tam-sam-som,pestle,five-forces,competitive-benchmarking}.md` |
| MCK-WF-003 Market Opportunity Assessment | P1, P2, P3, P7, P8; `references/playbooks.md` programme 1 |
| MCK-WF-004 Competitive Intelligence Research | P3, P4, P5; `references/playbooks.md` programme 2 |
| MCK-PB-003 Entering a New Market or Segment | P8; `references/playbooks.md` programme 3 |
| MCK-TM-002 / TM-003 | `gtm-templates/references/{market-research,competitive-analysis}.md` |
| MCK-AU-002 Audit | `references/audit.md` |
