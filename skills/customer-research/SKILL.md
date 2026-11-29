---
name: customer-research
description: >-
  Builds the evidence base for who buys and why: customer tiering, voice-of-customer mining from public reviews, communities and job posts, interview programs and analysis, jobs-to-be-done, an evidence-weighted ICP with negative ICP, buying-committee persona cards and a small segmentation. Use when the user asks "who is our ideal customer", "build an ICP", "buyer personas", "analyze these interviews", "mine reviews for customer language", "segment our customers", "why do customers buy or churn", or when targeting has drifted or outbound needs a qualified list definition.
metadata:
  version: "1.0.0"
  department: "03"
  modes: "consult, execute"
---

# Customer Research & Segmentation

Mission: turn scattered customer knowledge and public evidence into a validated ICP, persona cards, a job statement and a segmentation that sales, marketing and outbound can apply to a lead in one pass.

## Use when
- No written ICP exists, or sales, marketing and customer success describe the "best customer" differently.
- Conversion, win rate or retention suggests targeting drift.
- Interview, call or survey material exists and has not been analyzed.
- A launch, new segment or outbound push needs an account definition and a buying-committee view.
- A positioning or messaging task lacks customer language, jobs or objections.

## Do not use when
- The task is sizing a market or mapping competitors: use `market-intelligence`.
- The task is writing the positioning statement or messaging: use `positioning-messaging` (it consumes this skill's outputs).
- The task is scoring a specific prospect list or building account dossiers: use `account-research-prospecting` (it applies the ICP file; scoring method in `gtm-frameworks/references/icp-fit-scoring.md`).
- The task is mapping the committee of one named account: use `gtm-frameworks/references/buying-committee-mapping.md` through `account-research-prospecting`.

## Inputs
| Input | Required | Source | If missing |
|---|---|---|---|
| Product description and core value | Yes | profile | `[ASK]`; stop until answered |
| Commercial goal for this work (outbound targeting, ABM, product priority, messaging) | Yes | ask | Assume "outbound targeting"; label the assumption in `00_engagement/assumptions.md` |
| Customer list with value, tenure, renewal/churn status | Yes for data-led ICP | connector:crm or prior-artifact:`10_context/inputs/` | Switch to hypothesis-led ICP (P6 mode H); label every criterion `assumption` |
| Win/loss notes, churn reasons, support themes | No | connector:crm or ask | Proceed; mark negative ICP `provisional` |
| Interview transcripts, call recordings as text, survey free text | No | ask / connector:drive | Run P3 (VOC mining) and schedule P4 interviews |
| Named competitors and alternatives | Yes for P3 query design | prior-artifact:`20_research/market-intelligence__competitive-analysis.md` or ask | Ask for 3 names plus "do nothing" |
| Approval to contact customers for interviews | Only for P4 recruiting | ask | Prepare the guide and recruiting list; do not contact |
| Market definition and segment hypotheses | No | prior-artifact:`40_strategy/gtm-strategy__*.md` | Derive hypotheses from the customer list |

## Modes
- **CONSULT** (default when the user asks a question or wants a diagnosis): audit with `references/audit.md`, recommend the research program, explain trade-offs, give a plan. No contact, no scraping.
- **EXECUTE** (trigger: "build", "produce", "run", "mine", an approved plan): run P1 to P9 and write the artifacts. Public-source mining runs without approval. Contacting customers needs approval.
- Always state the mode in the first line of the response.

## Procedures

### P1. Recover and scope
**Goal:** know what evidence exists and the decision the ICP serves.
**Steps:**
1. Read `00_engagement/` state, `10_context/client-profile.md` and any prior ICP, persona or interview files. Restate prior decisions; do not re-ask answered questions.
2. `[ASK]` one numbered round with a recommended answer each: commercial goal, product/offer in scope, geography, deal size band, sales cycle, who currently buys, known churners.
3. Build an evidence inventory: each source, type (CRM, billing, interview, call, survey, review, community, job post), date range, count, owner, access status.
4. Choose the ICP mode: **D** (data-led) if at least 10 customers with outcome data; **H** (hypothesis-led) otherwise.
5. `[LOG]` the mode and the reason.
**Artifact:** `20_research/customer-research__evidence-inventory.md`
**Gate:** every source has a count and date range; mode D or H is recorded; goal is one sentence naming a decision.

### P2. Customer tiering (mode D)
**Goal:** a contrast set of best-fit, average and poor-fit accounts.
**Steps:**
1. Define the tier rule with the owner. Default signals: retention or renewal, expansion, margin or support burden, advocacy (reference or referral). Default tiers: best = top quartile on at least 3 of 4 signals; poor = churned within first contract term, or bottom quartile on value with high support burden; rest average.
2. `[CODE]` compute tiers from the CRM or billing export; list every account and its tier in a table.
3. Include the uncomfortable poor-fit accounts. Do not drop outliers without a written reason.
4. Check sample size. Under 10 accounts in total, switch to mode H and say so.
**Artifact:** `30_analysis/customer-research__customer-tiers.md`
**Gate:** each tier has at least 3 accounts (otherwise label the contrast `thin`); tier rule is written; no account removed silently.

### P3. Voice-of-customer mining (public sources)
**Goal:** verbatim customer language, triggers, alternatives, objections and switching reasons from public evidence.
**Steps:**
1. Load `references/voc-mining.md`. Design queries from the product category, the named alternatives and the buyer's job. Start simple, then narrow; avoid long boolean strings.
2. `[WEB_SEARCH]` and `[WEB_FETCH]` public review sites, public communities and forums, public Q&A threads, public video comments, and job posts for the target roles. Use `[BROWSER]` only for public pages that need rendering.
3. Capture each item as one JSON line with a source URL, date, source type, segment guess, exact quote and codes (see the file). Quotes are exact copies. Never paraphrase into a quote field.
4. Code items for trigger, struggle, workaround, desired outcome, objection, alternative, vocabulary.
5. Stop at saturation: no new code in the last 20 items (default) or 150 items per segment, whichever comes first.
6. `[SUBAGENT:customer-insights-analyst]` for bulk coding; verify quotes by exact-match with `[CODE]` against saved source text.
7. Strip personal data: no names, handles, emails. Keep source URL and date.
**Artifact:** `20_research/customer-research__voc-corpus.jsonl` and `20_research/customer-research__voc-synthesis.md`
**Gate:** every quote passes the exact-match check; each theme cites at least 3 independent items or is labelled `single-source`; no login-walled or paywalled scraping occurred.

### P4. Interview program and analysis
**Goal:** structured evidence of why customers switched, stayed or left.
**Steps:**
1. Load `references/interview-guide.md`. Draft the recruiting screen and guide. Target default: 6 buyers per priority segment, mixed best-fit and poor-fit, purchase within the last 180 days where possible.
2. `[APPROVAL]` before any outreach to customers or prospects. Until approved, status is `prepared`.
3. When transcripts exist (supplied or approved and captured), segment them into numbered turns (`T01-014`). The agent analyzes only text it has been given.
4. Analyze: themes by code, frequency (sources raising it out of sources analyzed), intensity (1 to 3), verbatim evidence with turn IDs, language gaps (customer words vs company words), hypothesis check (confirmed, partial, contradicted).
5. Run two independent coding passes (two sub-agents or two prompts); reconcile disagreements; record the agreement count.
6. Verify every quote by exact match. Report single-source signals as such.
**Artifact:** `30_analysis/customer-research__interview-findings.md`
**Gate:** every theme has a quote with a turn ID; frequency stated as k of N; at least one contradicting or disconfirming finding is reported or "none found" is justified; thin-sample warning if N is under 5 for the segment.

### P5. Jobs-to-be-done and triggers
**Goal:** one validated job statement per segment, with triggering events.
**Steps:**
1. Apply `gtm-frameworks/references/jobs-to-be-done.md` to the P3 and P4 evidence.
2. Extract triggering events (what changed), the old way, the forces (push, pull, anxiety, habit) and the customer's definition of success.
3. List candidate situational triggers with an observable signal each (feeds `gtm-frameworks/references/intent-signal-scoring.md` through `account-research-prospecting`).
**Artifact:** `30_analysis/customer-research__jtbd.md`
**Gate:** job statement contains no product or feature; evidence strength labelled validated, partial or assumed; each trigger has an observable signal and a source where it can be detected.

### P6. Evidence-weighted ICP (EXECUTE: produce the ICP file)
**Goal:** a criteria table another agent can apply to any account, with negative ICP.
**Steps:**
1. Open `gtm-templates/references/icp.md`. Copy the blank.
2. Build criteria in four dimensions: firmographic (industry, size, geography, structure, growth stage), technographic (tools in use, stack signals, integrations), situational triggers (events, pressures, timing) and negative ICP (disqualifiers).
3. Mode D: for each candidate criterion, compute prevalence in best-fit vs poor-fit accounts with `[CODE]`. Keep it only if best-fit prevalence is at least 2x poor-fit prevalence (default), or if it is a hard disqualifier. Drop criteria shared equally by good and bad accounts.
4. Mode H: take criteria from the job statement, VOC and market data; label each `assumption`; set weight at most 3.
5. Assign weights 1 to 5 per criterion and a confidence tag (validated, partial, assumption). Default dimension budget: situational 35, firmographic 25, technographic 20, reachability 10, committee access 10 (points out of 100). Negative ICP does not add points; each disqualifier is a gate or a deduction with a stated size.
6. Write each criterion as a checkable test with a data source (for example, "uses tool X, detectable on the careers page or a technographic provider"). Reject untestable criteria.
7. Write a 3-sentence ICP summary for CRM and playbooks. Write the deprioritize list.
8. Do not invent a scoring method: hand the criteria table to `gtm-frameworks/references/icp-fit-scoring.md` and use its tiers (A/B/C/disqualified). If the two disagree on weights, that framework's rules win; log the difference.
**Artifact:** `40_strategy/customer-research__icp.md` and `30_analysis/customer-research__icp-criteria.json`
**Gate:** every criterion has test, source, weight, evidence note and confidence; at least 2 negative criteria derived from poor-fit contrast (or marked `provisional`); a stranger can classify 3 sample accounts in under 2 minutes using only the file.

### P7. Buying committee and persona cards (EXECUTE: produce the persona cards)
**Goal:** role-level cards tied to purchase decisions, not demographics.
**Steps:**
1. Identify every role in the buying decision. Default roster: economic buyer, champion, technical evaluator, end user, procurement or finance gate, security or legal gate, blocker. Use `gtm-frameworks/references/buying-committee-mapping.md` for the account-level method and for decision rights (approve, veto, influence).
2. Fill `gtm-templates/references/buyer-persona.md` per role: responsibilities, success metrics, pain tied to the job, current workaround, objections (verbatim where available), trigger events, language that lands and language that fails, channels, content they trust, evidence tag per section.
3. Write the committee view: who must say yes, who can say no, order of engagement, what each needs to hear (one line each).
4. Mark any role with no direct evidence as `provisional`. Plan validation interviews for them (P4).
5. Do not add age, hobbies or stock-photo details.
**Artifact:** `40_strategy/customer-research__persona-cards.md`
**Gate:** each card has at least 3 evidenced objections or is labelled provisional; committee view names approver and blocker roles; every card ends with one sentence "the one thing to communicate" the copy team can use.

### P8. Segmentation
**Goal:** at most 5 operational segments.
**Steps:**
1. Group tiered customers and the prospect universe by job statement, trigger and ICP criteria. Job differences override firmographic similarity.
2. For each segment: definition test, size estimate (from `market-intelligence` if available, else `Unknown`), job, trigger, committee, value tier, treatment in marketing and sales, and priority via `gtm-frameworks/references/prioritization-matrices.md`.
3. If more than 5 segments result, merge by nearest job. A segment a rep cannot recognize on a first call is not operational.
**Artifact:** `40_strategy/customer-research__segmentation.md`
**Gate:** 5 or fewer segments; each has a one-line test; one priority segment named with the reason; sizes marked Unknown where unsourced.

### P9. Validation and hand-off
**Goal:** prove the ICP predicts outcomes before it drives spend.
**Steps:**
1. Hold out 10 to 15 accounts not used to build the ICP (default), including known good and bad outcomes. Score them with the criteria table.
2. Compute hits and misses: predicted tier vs actual outcome. Investigate every miss; edit criteria; re-run on the holdout once. Do not tune repeatedly on the same holdout.
3. If fewer than 10 holdout accounts exist, label the ICP `unvalidated` and schedule validation (P4 and first outbound results).
4. `[SUBAGENT:qa-red-team]` attacks the ICP: find the strongest account that contradicts each top criterion.
5. Hand off per the Handoffs table. Set a review date (default 6 months) and an owner.
**Artifact:** `30_analysis/customer-research__icp-validation.md`
**Gate:** holdout results table exists or ICP is labelled unvalidated; each miss has a cause; review date and owner set; red-team findings resolved or logged as open risks.

## Deliverables
| Artifact | Path | Template | Schema |
|---|---|---|---|
| Evidence inventory | `20_research/customer-research__evidence-inventory.md` | none | none |
| Customer tiers | `30_analysis/customer-research__customer-tiers.md` | none | none |
| VOC corpus and synthesis | `20_research/customer-research__voc-corpus.jsonl`, `...__voc-synthesis.md` | `references/voc-mining.md` | none |
| Interview findings | `30_analysis/customer-research__interview-findings.md` | `references/interview-guide.md` | none |
| JTBD statements | `30_analysis/customer-research__jtbd.md` | `gtm-frameworks/references/jobs-to-be-done.md` | none |
| ICP file and criteria JSON | `40_strategy/customer-research__icp.md`, `30_analysis/customer-research__icp-criteria.json` | `gtm-templates/references/icp.md` | none |
| Persona cards | `40_strategy/customer-research__persona-cards.md` | `gtm-templates/references/buyer-persona.md` | none |
| Segmentation | `40_strategy/customer-research__segmentation.md` | none | none |
| ICP validation | `30_analysis/customer-research__icp-validation.md` | none | none |
| Assumptions | `00_engagement/assumptions.md` (append) | none | `gtm-os/references/schemas/assumption.schema.json` |

## Quality gate
Pass only if all are true; otherwise revise before delivery.
- [ ] Every ICP criterion is a checkable test with a data source, weight, evidence note and confidence tag.
- [ ] Negative ICP derived from poor-fit contrast, or labelled provisional.
- [ ] Every quote exists verbatim in a saved source; no quote is reconstructed from memory.
- [ ] Themes carry k-of-N frequency and intensity; single-source items are labelled.
- [ ] Job statement is product-free and labelled with evidence strength.
- [ ] Persona cards are decision-relevant; every provisional section is flagged.
- [ ] No invented statistic, company, quote or customer; any third-party figure has source, year and `(re-verify before use)`.
- [ ] Segment count is 5 or fewer; every segment has a recognition test.
- [ ] Holdout validation done, or the ICP is labelled `unvalidated` in its header.
- [ ] Status vocabulary is precise (identified, researched, qualified, prepared, attempted, executed, verified); nothing described as done that was only drafted.

## Approval gates
`[APPROVAL]` per `gtm-os/references/protocols/autonomy-and-approvals.md`:
- Contacting any customer, prospect or community member (interview invites, surveys, DMs, posts).
- Storing or processing customer personal data beyond what the client's data policy allows.
- Logging in to or scraping any platform behind authentication, or any action using a paid or premium tier (confirm twice).
- Sharing raw customer quotes outside the engagement.
- Changing the ICP that outbound or ad targeting currently runs on (require a diff and a date).

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| ICP reads as "mid-size companies that need our product" | Built from the product description, not contrast | Redo P2 and P6 step 3; require prevalence numbers |
| Criteria cannot be checked on a real account | Untestable traits ("innovative", "data-driven") | Replace with observable signals or drop |
| Invented or polished quotes | Model paraphrased into a quote field | Run exact-match check; delete failures; re-capture |
| One vivid interview drives the story | No frequency count | Report k of N; label single-source |
| Personas are demographic filler | Template filled by habit | Cut age/hobby fields; add decision rights, metrics, objections |
| Segments multiply to 8 or more | Segmenting by firmographics only | Merge by job and trigger |
| ICP "validated" on the accounts used to build it | Leakage | Use a holdout the builders never saw |
| Synthetic persona chats treated as evidence | Model role-play | Label as sparring only; evidence needs real sources |
| Review mining skews to angry or delighted extremes | Self-selection bias in reviews | Triangulate with communities, job posts and interviews; report source mix |
| Sample too small, confident tone | Small CRM, few interviews | Mark `thin`, mode H, schedule validation |

## Handoffs
| To | Pass |
|---|---|
| `positioning-messaging` | `40_strategy/customer-research__icp.md`, `...persona-cards.md`, `30_analysis/customer-research__jtbd.md`, `20_research/customer-research__voc-synthesis.md` (language bank and objection list) |
| `account-research-prospecting` | `30_analysis/customer-research__icp-criteria.json`, negative ICP list, trigger signals, committee roles to research |
| `outbound-sequences` | Persona cards, trigger events, verbatim-derived language (for angles, not for attributed quotes) |
| `linkedin-content-engine` | VOC themes, questions customers ask, vocabulary, objections to address in posts |
| `demand-generation` | Segmentation and priority segment, channels per persona |
| `market-intelligence` | Segment definitions needing sizing; alternatives discovered in VOC |
| `gtm-diagnostic` | `references/audit.md` scoring |
| `qa-red-team` | ICP, holdout results, claims about customer behavior |

## References
- `references/playbooks.md`: load to plan an ICP build, an interview sprint, a VOC program, a segmentation refresh or a research retainer.
- `references/audit.md`: load to diagnose customer-research maturity (also read by `gtm-diagnostic`).
- `references/role-prompts.md`: load to delegate to specialist sub-agents.
- `references/interview-guide.md`: load before recruiting or interviewing, and before analyzing transcripts.
- `references/voc-mining.md`: load before P3.
- `gtm-frameworks/references/jobs-to-be-done.md`, `gtm-frameworks/references/icp-fit-scoring.md`, `gtm-frameworks/references/buying-committee-mapping.md`, `gtm-frameworks/references/intent-signal-scoring.md`: load in P5, P6, P7.
- `gtm-templates/references/icp.md`, `gtm-templates/references/buyer-persona.md`: load in P6, P7.
- `gtm-os/references/protocols/evidence-and-claims.md`, `autonomy-and-approvals.md`, `platform-safety.md`, `handoff-contract.md`: load at start.
