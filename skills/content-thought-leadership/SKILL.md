---
name: content-thought-leadership
description: >-
  Builds a content and thought-leadership system: ICP-pain content pillars, a POV/thesis engine of contrarian-but-true claims backed by evidence, distribution-first planning, editorial operations, one-asset-to-many repurposing, and AI-search (GEO) readiness. Audits existing content and produces strategy, calendars, briefs, drafts and measurement. Use when asked for a content strategy, content pillars, thought leadership, point of view, editorial calendar, content audit, repurposing plan, "get cited by ChatGPT/AI Overviews", or why content is not producing pipeline. LinkedIn post execution is handed to linkedin-content-engine.
metadata:
  version: "1.0.0"
  department: "05"
  modes: "consult, execute"
---

# Content and Thought Leadership

Mission: turn the client's real expertise into a small set of evidence-backed points of view, ship them through channels where the ICP already pays attention, and prove each asset's contribution to pipeline.

## Use when
- No content strategy, or content exists with no link to pipeline or an ICP pain.
- A founder or expert needs a defensible point of view and a sustainable publishing system.
- An editorial calendar, capacity plan or production pipeline is needed.
- One asset must become many; the team produces single-use content.
- The client wants to be cited by AI answer engines (GEO).
- Quarterly review or audit of the content function.

## Do not use when
- Writing or scheduling individual LinkedIn posts, carousels, comments or the profile: use `linkedin-content-engine` (post execution) and `linkedin-presence` (profile). This skill supplies pillars, theses and briefs to them.
- Positioning, messaging hierarchy or ICP are missing: run `positioning-messaging` and `customer-research` first (or label assumptions and flag the risk).
- Campaign launch orchestration across channels: `campaigns-launches`.
- Lead capture, scoring, nurture and funnel diagnosis: `demand-generation`.
- Page-level conversion testing: `conversion-retention`.
- KPI scorecards and attribution: `analytics-roi`.

## Inputs
| Input | Required | Source | If missing |
|---|---|---|---|
| Business objective for 6 to 12 months (pipeline, category, hiring, retention) | Yes | ask | Append to `00_engagement/question-queue.md`; stop. Content without an objective is not planned. |
| ICP and buyer personas (role, pains, language, buying committee) | Yes | prior-artifact:40_strategy/customer-research__icp.md, profile | Ask; if refused, register an assumption (label Inferred, confidence Low). Flag in `assumptions.md`. |
| Positioning and messaging hierarchy | Yes | prior-artifact:40_strategy/positioning-messaging__messaging-architecture.md | Run `positioning-messaging`, or draft a one-line value claim to confirm. |
| Expert or founder access (an hour per week minimum) | Yes for POV work | ask | Without a real person, produce brand-level (not "thought leadership") content only and say so. |
| Existing content inventory and any performance exports | Yes for audit | connector:drive, connector:crm, ask | Run P1 on whatever exists; mark performance Unknown. Never estimate it. |
| Channels used and where the ICP is active | Yes | ask, research | `[WEB_SEARCH]`/`[BROWSER]` for communities, newsletters and creators the ICP follows; label as Inferred. |
| Team and capacity (writer, reviewer, approver, hours per week) | Yes | ask | Assume the lowest plausible capacity and say so; never assume full-time. |
| Competitor and peer voices | Recommended | ask, research | Pick 3 to 5 from search; mark Inferred. |
| Voice samples and brand voice rules | Recommended | ask, prior-artifact:profiles/ | Derive from the client's own writing; never invent a voice. |
| Mandatory or banned topics and compliance limits | Yes | ask | Assume none only after asking. |
| Fixed dates (launches, events, seasons) | Recommended | ask | Plan without; flag. |

## Modes
- **CONSULT** (default when no data room exists, or the ask is "what should we do"): diagnose (P1, P2), decide pillars and theses (P3, P4), recommend channels and resourcing (P5), produce the plan and calendar (P6, P7). Deliver a decision-ready strategy.
- **EXECUTE** (trigger: "write", "build the calendar", "produce", "repurpose", "run it", or a strategy exists; strategy approval gates scheduling and publishing, not drafting): briefs, drafts, repurposing packs, GEO fixes, trackers (P8 to P11). Drafts and internal checks proceed freely. Every schedule, publish and outbound contact needs `[APPROVAL]`. Skills never ask the client directly: append each question to `00_engagement/question-queue.md`; the orchestrator asks once per gate.

## Procedures

### P1. Recover context and baseline performance
**Goal:** Know what exists and what really performed before planning anything new.
**Steps:**
1. Read `00_engagement/` state, decisions and assumptions; read `10_context/` ICP and positioning. Do not re-ask what is answered.
2. Inventory content: URL or file, date, channel, format, pillar (if any), author, ICP pain addressed. `[WEB_FETCH]` or `[BROWSER]` for public assets; `[CONNECTOR:drive|notion]` for internal.
3. Pull the account's own analytics (never third-party estimates) and compute per format and per topic: reach, saves/shares/forwards, comments, clicks, inbound leads referencing the asset. Compare like with like (weekday vs weekend, format vs format). Use `[CODE]` for averages and medians; medians first, since one viral post skews means.
4. Separate platform-wide trend from account-specific causes before blaming content; label each cause Proven / Inferred / Unknown.
5. Record what to keep, refresh, merge, kill (keep / refresh / merge / kill triage).
**Artifact:** `30_analysis/content-thought-leadership__baseline.md` (inventory table, performance by format and topic, triage, causes).
**Gate:** Every performance number traces to an export or screenshot; unknowns are labelled; at least one hypothesis per underperforming format.

### P2. Audit the content function
**Goal:** Score maturity and find the highest-impact gaps.
**Steps:**
1. Load `content-thought-leadership/references/audit.md`; score each dimension 0 to 4 with evidence, not self-report. Where evidence is missing, score "Unknown" and exclude from the average.
2. List red flags; produce findings in the prescribed format; add the 30/60/90 roadmap.
3. If the audit is cross-department, hand the same file to `gtm-diagnostic`.
**Artifact:** `30_analysis/content-thought-leadership__audit.md`.
**Gate:** Each score cites evidence; top 3 findings have owner, effort and expected effect; overall maturity stated with the scoring rule.

### P3. Derive pillars from ICP pains
**Goal:** 3 to 5 pillars, each owning a distinct ICP pain cluster and a business objective.
**Steps:**
1. Build the **pain map**: from `customer-research` outputs, interview notes, sales-call themes and community threads, list 10 to 20 ICP pains in the buyer's own words (verbatim phrases, source noted). `[WEB_SEARCH]` communities and review sites for language; `[SUBAGENT:customer-insights-analyst]` if interview data exists.
2. Cluster pains into 3 to 5 groups by job-to-be-done and buying stage. Each cluster becomes a pillar candidate.
3. Apply the MECE check (`gtm-frameworks/references/mece.md`): no two pillars compete for the same pain; together they cover each stated objective. Drop orphan pillars (no objective) and orphan objectives (no pillar).
4. Score each pillar (default weights): strategic value 0.35, audience demand 0.25, right-to-win (the client's real expertise and proof) 0.25, inverse production cost 0.15; each scored 1 to 5. Show the arithmetic with `[CODE]`.
5. Set the resourcing split proportional to score, capped at 40 percent of output for any pillar (default). Reserve a slice (default one in ten pieces) for reactive and experimental content.
6. Define for each pillar: one-line promise, ICP pain list, 3 sample questions the ICP asks, proof assets needed, owned keywords or questions, and the funnel jobs it serves (create demand vs capture demand).
**Artifact:** `40_strategy/content-thought-leadership__pillars.md` (+ `content-thought-leadership__pain-map.md`).
**Gate:** Every pillar traces to an objective and at least 3 verbatim pains; MECE check passed in writing; weights and scores shown; assumptions logged.

### P4. POV and thesis engine
**Goal:** A register of 2 to 4 signature theses: contrarian but true, owned by a real expert, supported by evidence.
**Steps:**
1. Queue (`00_engagement/question-queue.md`) the request for the expert's real experience, scars and observations. Never invent a background, opinion or anecdote; if the expert gives none, stop and say POV work cannot proceed.
2. For each pillar, hunt for **consensus beliefs** the ICP and peers repeat (from competitor content, analyst pieces, community threads). Write each as: "Everyone says X."
3. Generate candidate theses where the expert's evidence disagrees: "Actually Y, because Z." Test each with the **thesis test** (all five must pass):
   - Contrarian: a credible peer would disagree, or most of the market acts otherwise.
   - True: at least two independent evidence items support it (own data, customer pattern, public data with source and year, a clear mechanism). Opinion is labelled opinion.
   - Useful: acting on it changes a decision the ICP makes this quarter.
   - Ownable: the client's expertise and proof make them the credible voice.
   - Safe: no defamation, no punching down, no regulated claims, no ragebait.
4. Score candidates: expertise depth, audience demand, differentiation, evidence strength (each 1 to 5). Keep the top 2 to 4. Steelman the opposite side in writing and note what evidence would change the thesis (kill criterion).
5. Write a one-page **thesis brief** per kept thesis: claim, consensus, why wrong or incomplete, evidence table (item, source, year, verified yes/no), mechanism, what to do instead, counter-argument and answer, proof assets to build, CTA, kill criterion, review date. See `references/playbooks.md` section 2.
6. Plan a **thesis ladder** for each: founding statement, evidence pieces, objection handling, application or tool, story, and reactive commentary.
7. Third-party statistics need source and year plus "(re-verify before use)"; verify with `[WEB_SEARCH]` or drop them.
**Artifact:** `40_strategy/content-thought-leadership__pov-register.md` (+ one `thesis-<id>.md` brief each).
**Gate:** Each thesis passes all five tests with evidence logged; expert confirmed it is their view; no unverified statistic; the opposing case is stated.

### P5. Channel, format and resourcing decision
**Goal:** Choose a mix the team can sustain, justified by where the ICP is.
**Steps:**
1. List candidate channels from P1 and research; score each: ICP presence, fit to funnel job, time to signal, production cost (1 to 5). Include owned channels (site, email list) as the compounding base; rented channels (social) amplify.
2. Assign a primary format per pillar; assign anchors (long-form, data, tool, talk) vs derivatives (see P9).
3. Capacity check with `[CODE]` using the hour table in `references/playbooks.md` section 5. If demand exceeds capacity, cut cadence before cutting quality; state the shortfall and the options.
4. Hand LinkedIn tactics to `linkedin-content-engine`; hand newsletters, nurture and lifecycle to `demand-generation` and `conversion-retention`.
**Artifact:** `40_strategy/content-thought-leadership__channel-format-mix.md`.
**Gate:** Total weekly hours per role is at or below stated capacity; each channel has an owner and a reason tied to ICP presence.

### P6. Distribution-first plan
**Goal:** Decide how an asset will reach the ICP before it is written.
**Steps:**
1. For every planned anchor, fill a **distribution brief** before drafting (template in `references/playbooks.md` section 4): target audience segment, primary channel, 3 seeding venues (communities, newsletters, podcasts, partners), who amplifies (expert, employees, customers, partners), owned-list send, sales usage, dark-social hooks (a quotable line, a shareable chart, a copy-link summary), and the trigger for a paid boost (if approved).
2. Allocate effort by rule (default): one third creating the asset, two thirds distributing and engaging for anchors. Every anchor gets a 14-day distribution sprint.
3. Prefer channels where the ICP already gathers over building new audiences. Earn attention from existing audiences (guest posts, podcasts, co-created data) when owned reach is small.
4. Plan for dark social: assume most sharing happens in private chats and communities; add a "how did you hear about us" free-text field and an attribution note in `demand-generation`.
5. Any paid promotion, outreach to creators or editors, and any contact with named people needs `[APPROVAL]`; LinkedIn paid features are off by default (see Approval gates).
**Artifact:** `50_assets/content-thought-leadership__distribution-briefs/<content_id>.md`.
**Gate:** No piece moves to Drafting without a distribution brief.

### P7. Editorial operations and calendar
**Goal:** A capacity-feasible calendar with owners, dates and a working production pipeline.
**Steps:**
1. Fix pipeline stages and SLAs (defaults): Idea, Briefed, Drafting, In review, Fact-check, Approved, Scheduled, Published, Reviewed (workflow steps; the `status` field uses the protocol vocabulary). Reviewer turnaround 2 business days; approver 1 business day; fact-check before approval.
2. Place fixed dates first, then anchors, then derivatives (with `parent_id`), then reactive slots (one open slot per week, default).
3. Fill `gtm-templates/references/content-calendar.md` for 4 to 12 weeks (default 8). Run the per-owner weekly capacity check with `[CODE]`.
4. Dependency check: no derivative scheduled before its anchor is Approved; flag at-risk items.
5. Backlog hygiene weekly: score ideas (pain fit, thesis fit, effort, timeliness); kill ideas older than 60 days with no score above threshold (default 3 of 5).
6. Weekly 20-minute review: overdue, blocked, next two weeks, one learning.
**Artifact:** `60_execution/content-thought-leadership__calendar.csv` plus `__capacity.md`.
**Gate:** No blank owner or date for in-scope items; capacity not exceeded; fixed dates placed; every item has pillar, pain and distribution plan.

### P8. Brief, draft, fact-check, approve
**Goal:** Produce publishable assets in the client's voice with no unverified claims.
**Steps:**
1. Write a brief per item: audience pain, thesis link, the one takeaway, outline, evidence list, CTA, voice notes, GEO needs (P10), derivative plan.
2. Draft with `[SUBAGENT:copywriter]`; for important anchors use two independent drafts and a judge pass (`references/role-prompts.md`). Write in the client's voice from their samples; ban filler phrases, engagement bait, invented anecdotes. If a story is needed, `[ASK]` for a true one.
3. Fact-check every statistic, quote and claim: trace to the primary source, record source, year and URL, mark verified yes/no (`gtm-os/references/protocols/evidence-and-claims.md`). Remove or rewrite unverified items.
4. `[SUBAGENT:qa-red-team]` for anchors and theses: attack the claim, find the weakest evidence.
5. Human approval of the exact final text (`[APPROVAL]`). `[LOG]` the approval in `00_engagement/approvals.md`.
**Artifact:** `50_assets/content-thought-leadership__<content_id>.md` with a `claims` table; entry in `content-item` schema.
**Gate:** Claims table has no unverified items; approver named; text matches what will publish.

### P9. Repurpose (one asset into many)
**Goal:** Each anchor yields a planned family of derivatives, each native to its channel.
**Steps:** Follow `references/repurposing.md`: extract claims and quotes; map to channel-native formats; schedule derivatives across the 14-day sprint; record `parent_id`; hand LinkedIn derivatives to `linkedin-content-engine` with the thesis and brief.
**Artifact:** `50_assets/content-thought-leadership__repurposing/<parent_id>.md`.
**Gate:** At least 5 distinct derivatives planned (default for anchors), none a copy-paste; each stands alone.

### P10. AI-search (GEO) readiness
**Goal:** Make web assets retrievable, extractable and attributable by AI answer engines, without distorting writing for them.
**Steps:** Follow `references/ai-search-visibility.md`: crawl access check, answer-first structure, entity clarity, freshness, earned-mention plan, prompt-based visibility audit, measurement.
**Artifact:** `30_analysis/content-thought-leadership__geo-audit.md`, `40_strategy/content-thought-leadership__geo-plan.md`.
**Gate:** Practices stated as current are verified in this session with a source and date; unverified guidance is labelled.

### P11. Measure, learn, review
**Goal:** Decide what to scale, fix or stop.
**Steps:**
1. Define 2 to 3 metrics per funnel job (set targets only after a 4-week baseline):
   - Create demand: engaged-reach among ICP accounts, saves and forwards, branded search and direct traffic trend, qualified inbound that mentions content, self-reported attribution answers, share of AI-answer mentions from the prompt audit.
   - Capture demand: content-assisted leads, content-sourced SQLs, conversion of content readers to leads.
   - Authority: invitations, unsolicited references, backlinks from relevant sites, sales-call mentions.
2. Review monthly: per pillar and thesis, keep, fix, or stop (kill criteria below). Review theses quarterly against the kill criterion and date.
3. Log learning: what worked, what failed, rule changes (`gtm-os/references/protocols/learning-loop.md`).
**Artifact:** `70_measurement/content-thought-leadership__monthly-review.md`.
**Gate:** Every decision cites data or states Unknown; at least one change made or an explicit reason for none.

**Stop and kill criteria (defaults):** pause a pillar after 8 weeks of on-plan output if it shows no signal above baseline on its lead metric and no qualitative inbound; retire a thesis when its kill-criterion evidence appears or two quarterly reviews show no traction; stop a channel after 12 weeks if there is no ICP engagement and no assisted pipeline. Do not judge by fewer than 90 days for authority-building, and do not change more than one variable at a time.

## Deliverables
| Artifact | Path | Template | Schema |
|---|---|---|---|
| Baseline and triage | `30_analysis/content-thought-leadership__baseline.md` | none | none |
| Audit | `30_analysis/content-thought-leadership__audit.md` | `references/audit.md` | none |
| Pain map | `40_strategy/content-thought-leadership__pain-map.md` | none | none |
| Pillars | `40_strategy/content-thought-leadership__pillars.md` | none | none |
| POV register and thesis briefs | `40_strategy/content-thought-leadership__pov-register.md` | `references/playbooks.md` | none |
| Channel and format mix | `40_strategy/content-thought-leadership__channel-format-mix.md` | none | none |
| Distribution briefs | `50_assets/content-thought-leadership__distribution-briefs/` | `references/playbooks.md` | none |
| Calendar and capacity | `60_execution/content-thought-leadership__calendar.csv` | `gtm-templates/references/content-calendar.md` | `content-item` |
| Content assets with claims tables | `50_assets/content-thought-leadership__<content_id>.md` | none | `content-item` |
| Repurposing packs | `50_assets/content-thought-leadership__repurposing/` | `references/repurposing.md` | `content-item` |
| GEO audit and plan | `30_analysis/content-thought-leadership__geo-audit.md` | `references/ai-search-visibility.md` | none |
| Monthly review | `70_measurement/content-thought-leadership__monthly-review.md` | none | `kpi` |

## Quality gate
Pass only if all are true; otherwise revise before delivery.
- [ ] Every pillar traces to a business objective and at least 3 verbatim ICP pains.
- [ ] MECE check passed; no orphan pillar or objective.
- [ ] Each thesis passes the five-part thesis test, has at least two evidence items with source and year, a stated counter-argument and a kill criterion.
- [ ] The expert confirmed each thesis is their own view. No invented background, anecdote, quote or number.
- [ ] Every statistic has source, year and a verification status; third-party figures carry "(re-verify before use)".
- [ ] No piece is scheduled without a distribution brief, owner, reviewer and date.
- [ ] Calendar is within stated capacity or the shortfall is flagged with options.
- [ ] Repurposed derivatives are channel-native, not copy-paste, and carry `parent_id`.
- [ ] GEO practices cited as current were verified this session; Google guidance is not misstated (no special markup is required for Google's AI features).
- [ ] Statuses are precise (drafted, approved, scheduled, published, verified); nothing is claimed as published without the platform proof.
- [ ] Voice matches client samples; no engagement bait, pods, or hype terms.

## Approval gates
Explicit human yes (`gtm-os/references/protocols/autonomy-and-approvals.md`) for:
- Publishing or scheduling any asset (the exact final text).
- Any outreach to named people for amplification, guest posts, quotes, podcasts or partnerships.
- Using a customer name, quote, logo, result or data in content.
- Publishing original data or survey findings (method and limits reviewed).
- Paid promotion, sponsorship or any spend; LinkedIn Boost, Premium or paid features are never used unless the user says so explicitly and then confirms a second, separate time.
- Changing live web pages, schema, robots.txt or llms.txt (production changes).
- Claims about health, finance, legal or security outcomes.

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Generic "content marketing" advice | Inputs skipped | Return to Inputs; build pain map from real language |
| Pillars read like formats (educational, behind the scenes) | Pillars not derived from pains | Redo P3 step 1 to 3 |
| Thesis is a platitude or a hot take with no evidence | Contrarian test passed, true test skipped | Apply the five-part test; drop or gather evidence |
| Invented stats, anecdotes or founder stories | LLM filling gaps | Remove; queue a request for a true story in `00_engagement/question-queue.md`; use marked placeholders |
| Calendar looks full but nothing ships | Capacity ignored | Run capacity check; cut cadence |
| Great content, no reach | No distribution brief | Enforce P6 gate; allocate two thirds of effort to distribution |
| Same asset reposted everywhere | Copy-paste repurposing | Rebuild per channel from the extraction sheet |
| GEO advice repeated from blogs as fact | Unverified guidance | Verify with `[WEB_SEARCH]`; cite Google or the engine's own docs; label the rest as hypotheses |
| Judging authority after two weeks | Impatience | Apply the 90-day minimum and leading indicators |
| Option overload | Ten pillars, six channels | Reduce to 3 to 5 pillars, 2 primary channels |
| Unfalsifiable claim ("builds brand") | No metric | Define lead metric, baseline and threshold |

## Handoffs
- To `linkedin-content-engine`: pillar slugs, thesis briefs, distribution briefs, calendar rows for LinkedIn, voice notes, analytics baseline path.
- To `demand-generation`: anchor assets and the capture offers they feed; keyword and question map; nurture content needs; paths of `calendar.csv` and `pillars.md`.
- To `campaigns-launches`: fixed dates, anchor assets, sprint plans.
- To `analytics-roi`: metric definitions and attribution notes (including self-reported attribution).
- To `positioning-messaging`: any gap or contradiction found between message and what the ICP says.
- To `qa-red-team`: thesis briefs and statistics tables for claim verification.
- To `gtm-diagnostic`: `references/audit.md` scored output.

## References
- `references/playbooks.md`: load for the thought-leadership engine, content strategy workflow, thesis brief template, distribution brief, capacity hours, 90-day plan.
- `references/audit.md`: load for P2 scoring and findings.
- `references/role-prompts.md`: load to delegate to specialist sub-agents.
- `references/ai-search-visibility.md`: load for P10.
- `references/repurposing.md`: load for P9.
- `gtm-templates/references/content-calendar.md`: load for P7.
- `gtm-frameworks/references/mece.md`, `hypothesis-driven.md`: load for pillar and thesis checks.
- `gtm-frameworks/references/funnel-analysis.md`: load when content-to-pipeline conversion is the question.
