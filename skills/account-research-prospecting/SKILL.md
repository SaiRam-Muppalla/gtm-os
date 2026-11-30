---
name: account-research-prospecting
description: >-
  Builds signal-based target-account lists, maps buying committees, enriches from public sources, scores ICP fit by intent, applies negative filters and dedupe, and writes research briefs by account tier. Use when the client needs target accounts, a prospect list, account research, buying-committee mapping, intent or trigger signals, lead qualification, or a list ready for outbound. Triggers: "find target accounts", "build a prospect list", "who should we sell to", "account research", "buying committee", "trigger events", "score these leads", "dedupe the list".
metadata:
  version: "1.0.0"
  modes: "consult, execute"
---

# Account Research and Prospecting

Mission: turn an ICP into a short, evidence-backed list of accounts and people with a real reason to talk now. Quality over volume; the output is qualified revenue opportunities, never lead counts.

## Use when
- The client needs target accounts, prospects, a buying-committee map or account briefs.
- A list exists but is unscored, undeduped or unsourced.
- An outbound, ABM or partner motion needs a qualified input list.

## Do not use when
- The ICP is undefined: run `customer-research` and `gtm-templates/references/icp.md` first, then return.
- The task is writing or sending messages: use `outbound-sequences`.
- The task is LinkedIn search mechanics, invite limits or in-browser extraction: use `linkedin-prospecting` (this skill owns the account list and scoring; that skill owns the platform procedure).
- The task is pipeline management or calls: use `sales-execution`.
- The task is partner or sub-vendor mapping: use `partner-channel-gtm`.

## Inputs
| Input | Required | Source | If missing |
|---|---|---|---|
| ICP (firmographics, roles, pains, disqualifiers) | Yes | prior-artifact:40_strategy/customer-research__icp.md or `gtm-templates/references/icp.md` | Draft an ICP hypothesis from the profile, label it `assumption`, send in the next [ASK] round |
| Offer and value proposition | Yes | profile | [ASK]; do not research accounts without knowing what is being sold |
| Geography, size and exclusion rules | Yes | ask | Default: client home region plus stated target regions; list assumptions |
| Existing customers, past outreach, do-not-contact list | Yes | connector:crm or ask | Treat as empty but flag "dedupe incomplete" on every output |
| Client-supplied account or prospect list | No | ask, `10_context/inputs/` | If supplied, record data-room path and date received as source type `client_supplied`, skip P3 and start at P4 |
| Target list size and time box | No | ask | Default: 50 qualified accounts (default), time box 5 working days |
| Compliance constraints (government affiliation, regulated sectors) | Yes | profile | Default hard disqualifier: government-affiliated people and entities unless the client states otherwise |
| Tool access (web, CRM, browser, enrichment tools) | No | ask | Public web only; no paid tools without approval |

## Modes
- **CONSULT** (default when no ICP or signal model exists): diagnose targeting, choose signals, set scoring weights and tier rules, propose a list-building plan. Output: `40_strategy/account-research-prospecting__targeting-plan.md`.
- **EXECUTE** (default when an ICP exists and the client says "build the list"): run P1 to P7 and deliver scored, deduped records plus briefs. No contact is made in this skill.

## Procedures

### P1. Intake and recovery
**Goal:** Fix the objective, inherit prior work, avoid repeating outreach.
**Steps**
1. Read `10_context/client-profile.md`, `00_engagement/decisions.md`, prior `20_research/` and `60_execution/` logs. [CONNECTOR:crm] export existing accounts and contacts.
2. Build the exclusion set: customers, open opportunities, previously contacted, opted-out, competitors, government-affiliated, and anything on the client's do-not-contact list.
3. Restate the objective as: "N qualified accounts in segment S, each with at least one dated signal, by date D."
4. [ASK] one numbered round only for missing required inputs, each with a recommended answer.
**Artifact:** `00_engagement/account-research-prospecting__intake.md`
**Gate:** Objective, ICP, exclusion set and compliance rules are written; every assumption is labelled.

### P2. Signal and source plan
**Goal:** Decide which buying signals indicate need, and where to read them.
**Steps**
1. Load `references/signal-library.md`. Select 3 to 6 signals that plausibly precede a purchase of this offer. For each, record: definition, source, freshness window, strength weight, false-positive risk.
2. Load `references/enrichment-sources.md`. Map each signal to free or public sources first. Mark any paid source `needs approval`.
3. Write queries: simple keyword strings first; no long boolean strings; log which strings work.
**Artifact:** `40_strategy/account-research-prospecting__signal-plan.md`
**Gate:** Each chosen signal has a source, a freshness window and a weight; no source requires an unapproved paid tool.

### P3. Discover accounts (broad)
**Goal:** Build a raw account list at 2.5x the target count (default).
**Steps**
1. Run the signal queries via [WEB_SEARCH], [WEB_FETCH], [BROWSER] (public pages, signed-in session only if the client's own). Research accounts first; do people search second.
2. For each hit write a raw record: legal name, domain, segment, location, size band, signal, signal date, signal URL, evidence quote (short), confidence (Confirmed, Likely, Unverified).
3. Stop discovery when raw count reaches the target, or three consecutive query rounds add under 10 percent new accounts (default), or a rate limit or login wall appears (report; never bypass).
4. Parallelise by segment with [SUBAGENT:prospector]; serialise anything that writes to a shared CRM.
**Artifact:** `20_research/account-research-prospecting__accounts-raw.json`
**Gate:** Every record has a source: a URL-backed dated signal, or source type `client_supplied` (data-room path plus date received), which counts as evidence. A record with `signal: none found` is allowed; cap its tier at B. Skipped when the client supplied the list (start at P4).

### P4. Qualify, score, filter
**Goal:** Reduce the raw list to qualified accounts with a tier.
**Steps**
1. Apply negative filters first (see `references/list-building.md` section Negative filters). Record the rule that removed each account.
2. Score ICP fit with `gtm-frameworks/references/icp-fit-scoring.md` and intent with `gtm-frameworks/references/intent-signal-scoring.md`. Combine into the priority matrix. Show the score components, not just the total.
3. Assign tiers by score threshold: A (deep research, human-reviewed plan), B (medium), C (light, automated sequence candidates), hold (below the floor), unscored (not yet scored). Percentages are effort caps only: A up to 10 percent of the list, B up to 30 percent (defaults); never force a tier to hit a share.
4. Send the scored list to [SUBAGENT:qualification-analyst] for an independent re-score of a 20 percent random sample (default). Disagreement on tier above 15 percent of the sample means re-calibrate weights and re-run.
**Artifact:** `30_analysis/account-research-prospecting__accounts-scored.json`
**Gate:** Every kept account has fit score, intent score, tier, reason; every removed account has a removal rule; sample re-score agreement met.

### P5. Map the buying committee
**Goal:** Identify the people and roles that decide, influence, block and use.
**Steps**
1. For Tier A and B accounts apply `gtm-frameworks/references/buying-committee-mapping.md`. Find named people from public sources only (company site, filings, conference programs, press, public profiles).
2. For each person record: name, role, function, role in the deal (economic buyer, champion candidate, technical evaluator, user, blocker, legal/procurement), evidence URL, recency, confidence.
3. Minimum coverage (default): Tier A at least 4 roles across 3 functions; Tier B at least 2 roles; Tier C one role.
4. Run `references/dedupe-and-hygiene.md` on people records. Emit records conforming to `gtm-os/references/schemas/prospect.schema.json`.
**Artifact:** `30_analysis/account-research-prospecting__prospects.json`, `30_analysis/account-research-prospecting__buying-committees.md`
**Gate:** Each Tier A account has a hypothesised economic buyer and champion with evidence; no person record lacks a source; compliance filters applied.

### P6. Research briefs by tier
**Goal:** Give the outreach and sales skills exactly the context they need.
**Steps**
1. Tier A brief (about 1 page, deep): company situation, signal and why now, strategy and priorities from primary sources (annual report, investor material, leadership statements), tech stack evidence, competitors and incumbents, committee map, hypothesised pains with evidence, value hypothesis, risks and unknowns, 3 personalisation hooks (each with source), recommended first action and owner.
2. Tier B brief (about half page): signal, why now, 2 pains, committee (2 roles), 2 hooks, recommended sequence.
3. Tier C brief (3 to 5 lines): signal, role, one hook field, sequence template id.
4. Tag every claim Proven, Inferred or Unknown (`gtm-os/references/protocols/evidence-and-claims.md`). Unknowns become discovery questions for `sales-execution`.
5. [SUBAGENT:qa-red-team] spot-checks 3 Tier A briefs: every hook must trace to a fetched source.
**Artifact:** `20_research/account-research-prospecting__briefs/<account-slug>.md`
**Gate:** Tier A briefs have at least 3 sourced hooks and an explicit Unknowns list; spot-check passes.

### P7. Package, log and hand off
**Goal:** Deliver a clean list to the next skill and capture learning.
**Steps**
1. Write the final records to `30_analysis/account-research-prospecting__accounts-final.json` and `__prospects-final.json`; validate against the schemas with [CODE].
2. Write the list summary: counts by tier, signal mix, removed-by-rule counts, assumptions, coverage gaps, data freshness date.
3. [LOG] append to `60_execution/account-research-prospecting__activity.jsonl`: queries run, sources, counts. Status words: identified, researched, qualified. Do not mark anything contacted.
4. Hand off to `outbound-sequences` (list plus briefs) and `sales-execution` (Tier A account plans).
**Artifact:** `30_analysis/account-research-prospecting__list-summary.md`
**Gate:** Schema validation passes; list summary states what is not done; freshness date set; list is within the approved scope.

## Deliverables
| Artifact | Path | Template | Schema |
|---|---|---|---|
| Targeting plan (CONSULT) | `40_strategy/account-research-prospecting__targeting-plan.md` | none | none |
| Signal plan | `40_strategy/account-research-prospecting__signal-plan.md` | none | none |
| Raw accounts | `20_research/account-research-prospecting__accounts-raw.json` | none | `gtm-os/references/schemas/account.schema.json` |
| Scored accounts | `30_analysis/account-research-prospecting__accounts-scored.json` | none | `account.schema.json` |
| Final accounts | `30_analysis/account-research-prospecting__accounts-final.json` | none | `account.schema.json` |
| Prospects | `30_analysis/account-research-prospecting__prospects-final.json` | none | `gtm-os/references/schemas/prospect.schema.json` |
| Buying-committee maps | `30_analysis/account-research-prospecting__buying-committees.md` | `gtm-templates/references/account-plan.md` (committee section) | none |
| Research briefs | `20_research/account-research-prospecting__briefs/<slug>.md` | `gtm-templates/references/account-plan.md` | none |
| List summary | `30_analysis/account-research-prospecting__list-summary.md` | none | none |

## Quality gate
All must be true; if any is false, revise before delivery.
- [ ] Every account has at least one dated, URL-sourced signal inside its freshness window.
- [ ] Every score shows its components and a reason; no unexplained totals.
- [ ] Negative filters applied before scoring; each removal has a rule.
- [ ] Dedupe run against CRM, prior outreach and within the list; the report states duplicates found.
- [ ] No invented company facts, titles, funding amounts or quotes; unknowns are labelled.
- [ ] Personal data limited to public business information needed for the purpose (name, role, organization, public business profile); no personal emails, phone numbers or private details copied into repo files.
- [ ] Records validate against the account and prospect schemas.
- [ ] Tier sizes within defaults or the deviation is explained.
- [ ] The list size reflects qualification, not a numeric quota; shortfall is reported.
- [ ] Independent sample re-score done.

## Approval gates
Per `gtm-os/references/protocols/autonomy-and-approvals.md`:
- Any paid data source, enrichment credit or tool: [APPROVAL].
- Writing to a shared CRM or exporting personal data to a third-party tool: [APPROVAL] with the exact fields and records.
- Using a signed-in session (LinkedIn or similar) beyond free features: stop; see `linkedin-prospecting` and `gtm-os/references/protocols/platform-safety.md`.
- Releasing the list to outreach: the list becomes sendable only after `outbound-sequences` P-gate approval of the exact list and text.
- Scraping that violates a site's terms or bypasses a login wall, CAPTCHA or rate limit: never.

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| List is large but unconvincing | Quota chasing, weak signals | Raise the signal threshold; report shortfall rather than padding |
| Scores cluster at the top | Weights not calibrated, fit and intent blended | Re-weight; require intent evidence for Tier A; run sample re-score |
| Hooks sound generic or wrong | Hooks drawn from model memory | Require a fetched URL and quote for every hook; delete unsourced ones |
| Invented titles or funding figures | LLM filling gaps | Mark Unknown; only state what a fetched source says |
| Same company under several names | Subsidiaries, rebrands, domain variants | Apply dedupe keys in `references/dedupe-and-hygiene.md`; merge to a parent record |
| Stale signals drive outreach | No freshness window | Enforce windows from `references/signal-library.md`; expire signals |
| Contacted a person already in the pipeline | Dedupe skipped | Block release until CRM and log dedupe passes |
| Search returns nothing | Complicated boolean strings | Restart with 2 to 4 word strings and narrow gradually |
| Option overload in plan | Too many signals chosen | Cap at 6; rank by evidence of past conversion |
| Login wall or 429 | Rate limits reached | Stop, report, switch to public sources; never bypass |

## Handoffs
- `outbound-sequences`: `30_analysis/account-research-prospecting__accounts-final.json`, `__prospects-final.json`, briefs directory, list summary, suppression list, jurisdiction per prospect.
- `sales-execution`: Tier A briefs and committee maps for account plans; Unknowns as discovery questions.
- `linkedin-prospecting`: prioritised account list and role targets for platform search.
- `partner-channel-gtm`: accounts whose signal indicates a partner or sub-vendor route.
- `analytics-roi`: signal-to-meeting conversion data once outreach runs, to recalibrate weights.

## References
- `references/signal-library.md`: load in P2 to choose and weight signals and freshness windows.
- `references/enrichment-sources.md`: load in P2 and P3 for sources, extraction method and legal limits.
- `references/list-building.md`: load in P3 and P4 for list construction, negative filters, tiering and list-size rules.
- `references/dedupe-and-hygiene.md`: load in P5 and P7 for matching keys, merge rules, suppression and decay.
- `gtm-frameworks/references/icp-fit-scoring.md`, `intent-signal-scoring.md`, `buying-committee-mapping.md`: load in P4 and P5.
- `gtm-templates/references/account-plan.md`: load in P6.
- `multi-agent-team`: load when running a multi-role list build.
