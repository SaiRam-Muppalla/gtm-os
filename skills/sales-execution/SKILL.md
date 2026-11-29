---
name: sales-execution
description: >-
  Runs the sales motion from qualified reply to handoff for the human closer: pipeline stages with entry and exit criteria, discovery preparation, MEDDPICC qualification, demo design, objection handling, proposals, value-based pricing guardrails, mutual action plans and forecast hygiene. Use when the client needs pipeline definitions, call prep, qualification, proposals, pricing support, deal plans, a closer handoff package or a forecast review. Triggers: "prepare for discovery", "qualify this deal", "MEDDPICC", "write a proposal", "pricing", "objection", "mutual action plan", "pipeline review", "handoff to the closer". The agent never commits price or terms without approval; a human runs the final closing meeting.
metadata:
  version: "1.0.0"
  modes: "consult, execute"
---

# Sales Execution

Mission: move qualified opportunities through disciplined stages with evidence at every step, and give the human closer a complete package. AI prepares, qualifies, drafts and tracks; a human runs the closing meeting and owns price and terms.

## Use when
- A positive reply, inbound inquiry or referral exists and needs qualification and progression.
- Pipeline stages, qualification, discovery plans, proposals, pricing or deal plans are needed.
- A forecast or pipeline needs review, or a deal needs a handoff package.

## Do not use when
- No qualified accounts exist: `account-research-prospecting`.
- The task is cold outreach copy or sequences: `outbound-sequences`.
- Price architecture for the whole offer (packaging, tiers, positioning) is the question: `positioning-messaging` and the `pricing-strategy` skill if available; this skill covers deal-level pricing and guardrails.
- Retention, onboarding and expansion after close: `conversion-retention`.
- The question is channel or partner structure: `partner-channel-gtm`.

## Inputs
| Input | Required | Source | If missing |
|---|---|---|---|
| Opportunity record (account, contact, source, reply) | Yes | prior-artifact:60_execution/outbound-sequences__replies.jsonl or connector:crm | [ASK] for the context; create the opportunity at stage 0 |
| Account brief and buying-committee map | Yes for stage 2 onward | prior-artifact:20_research/account-research-prospecting__briefs/<slug>.md | Run `account-research-prospecting` P6 for that account |
| Offer, packages, proof library | Yes | profile or prior-artifact:40_strategy/positioning-messaging__messaging-architecture.md | [ASK]; never invent proof; use placeholders |
| Pricing floor, discount authority, terms policy | Yes before any quote | ask | [ASK]; without it the agent drafts options only and flags price as pending approval |
| Human closer and approver names, availability | Yes | ask | [ASK]; no meeting is booked for a closer who is not named |
| Sales-cycle history or win/loss data | No | connector:crm | Use default stage probabilities labelled `assumption` |

## Modes
- **CONSULT** (default when stages or qualification are undefined): define the stage model, qualification criteria, discovery framework, pricing guardrails and forecast rules.
- **EXECUTE** (default when live opportunities exist): prepare calls, qualify with evidence, draft proposals and plans, maintain the pipeline and hygiene, and produce handoffs.

## Procedures

### P1. Opportunity intake and stage 1 qualification
**Goal:** Decide whether a response is a real opportunity.
**Steps**
1. Create or update the opportunity record (`gtm-os/references/schemas/opportunity.schema.json`) with source, signal, contact, and first-touch evidence. [CONNECTOR:crm].
2. Run the stage-1 entry check in `references/pipeline-stages.md`: a named person at a fitting account who expressed interest or accepted a meeting.
3. Run a light fit and need screen (`gtm-frameworks/references/icp-fit-scoring.md`); set the stage; record unknowns.
4. If not qualified: nurture or close-lost with a reason code.
**Artifact:** `60_execution/sales-execution__opportunities.jsonl`
**Gate:** Every opportunity has a stage, an owner, a next step with a date and a reason code if closed.

### P2. Discovery preparation
**Goal:** Make the first call decision-grade.
**Steps**
1. Load `references/discovery.md`. Build the call plan from the brief: hypothesised pains, Unknowns turned into questions, MEDDPICC gaps, 3 to 5 priority questions, and the call outcome we need.
2. Prepare a one-page account snapshot for the human; list claims that are Inferred so they are not stated as fact.
3. Draft the agenda email or invite note and the pre-read, using only sourced facts. Human approves before sending.
**Artifact:** `50_assets/sales-execution__discovery-plan__<slug>.md` (`gtm-templates/references/discovery-call-notes.md`, prep section)
**Gate:** Each priority question maps to a MEDDPICC element or a hypothesis; outcome and next-step ask are defined.

### P3. Capture discovery and qualify (MEDDPICC)
**Goal:** Convert the conversation into scored qualification and a next step.
**Steps**
1. After the call, populate notes (`gtm-templates/references/discovery-call-notes.md`) from the human's notes or a transcript with consent. Separate Quoted, Stated by prospect, Inferred, and Unknown.
2. Score with `gtm-frameworks/references/meddpicc.md`; list gaps and the action to close each gap.
3. Update the committee map, hypotheses and risks; recompute stage using `references/qualification.md` rules.
4. Decide: advance, nurture, or disqualify; record the evidence.
**Artifact:** `30_analysis/sales-execution__qualification__<slug>.md`
**Gate:** No MEDDPICC element scored above Unknown without a source in the notes; disqualification reasons are coded.

### P4. Solution design and demo
**Goal:** Show the minimum that proves value against the stated problem.
**Steps**
1. Map each stated pain to a capability and to a measurable outcome; design the demo or working session around 2 or 3 priorities, not a feature tour (`references/discovery.md` demo section).
2. Define the success criteria jointly with the champion; record them in the mutual action plan.
3. Prepare the demo environment and data; run a dry run; list risks.
**Artifact:** `50_assets/sales-execution__demo-plan__<slug>.md`
**Gate:** Success criteria are written and agreed by the prospect's champion or recorded as pending.

### P5. Objection handling
**Goal:** Respond to resistance with evidence and honest trade-offs.
**Steps**
1. Classify the objection (`references/objection-handling.md`): need, trust, price, timing, authority, competitor, risk, implementation.
2. Apply the method: listen, clarify, isolate, respond with evidence, confirm, and propose a next step. Never invent proof or disparage competitors.
3. Log the objection and the response outcome to the objection library; promote repeated objections to messaging fixes.
**Artifact:** `50_assets/sales-execution__objection-library.md` (appended)
**Gate:** Each response cites approved proof or labels itself as a hypothesis to test; no false claims.

### P6. Proposal and pricing
**Goal:** Produce a proposal that a human can approve and send.
**Steps**
1. Load `references/proposals-and-pricing.md` and `gtm-frameworks/references/value-based-pricing.md`. Build the value case from the prospect's own numbers (from discovery); mark estimates as estimates with ranges.
2. Draft options (default 2 or 3) within the approved floor and discount authority. Use `gtm-templates/references/proposal.md`.
3. Mark every price, discount and term `PENDING HUMAN APPROVAL`. The agent never states a price, terms or commitment to the prospect without approval.
4. Pass the draft to [SUBAGENT:qa-red-team] for a claim check: every number traces to the prospect's inputs, the client's price book or a labelled assumption.
5. [APPROVAL] by the named approver before anything is shared.
**Artifact:** `50_assets/sales-execution__proposal__<slug>.md`
**Gate:** Approver sign-off recorded; claims verified; price within authority or escalated.

### P7. Mutual action plan and closing path
**Goal:** Align on dated steps from decision to go-live.
**Steps**
1. Build the plan with `gtm-templates/references/mutual-action-plan.md`: steps, owners on both sides, dates, dependencies, decision criteria, approval and legal steps, success criteria.
2. Share with the champion after human approval; track updates; flag slippage in forecast hygiene.
3. Prepare the closer's package (`references/closing-and-handoff.md`).
**Artifact:** `50_assets/sales-execution__mutual-action-plan__<slug>.md`
**Gate:** Every step has an owner, a date and a completion test; the economic buyer's step is explicit.

### P8. Handoff to the human closer
**Goal:** Give the human everything needed to run the closing meeting.
**Steps**
1. Assemble the handoff package per `references/closing-and-handoff.md`: deal summary, MEDDPICC scorecard, committee map, evidence log, objections and answers, proposal and approved price range, mutual action plan, risks, recommended close plan and questions to ask, and the explicit statement of what the agent has not done.
2. Brief the human; record the meeting in the calendar flow only with human confirmation.
3. After the meeting, capture outcomes and decisions as provided by the human; update stage and forecast.
**Artifact:** `60_execution/sales-execution__handoff__<slug>.md`
**Gate:** The human acknowledges receipt; open risks and approvals needed are listed.

### P9. Pipeline and forecast hygiene
**Goal:** Keep the pipeline truthful.
**Steps**
1. Run the weekly hygiene audit in `references/forecast-hygiene.md`: stale deals, missing next steps, close-date drift, stage without exit evidence, single-threaded deals, missing economic buyer, inflated amounts.
2. Recompute the forecast with evidence-based probabilities; produce commit, best case and pipeline bands.
3. Report with counts and amounts, including what changed and why. Propose actions per deal.
**Artifact:** `70_measurement/sales-execution__pipeline-review.md`
**Gate:** Every deal in commit has the required evidence; every stale deal has an action or a close-out.

## Deliverables
| Artifact | Path | Template | Schema |
|---|---|---|---|
| Opportunity log | `60_execution/sales-execution__opportunities.jsonl` | none | `gtm-os/references/schemas/opportunity.schema.json` |
| Discovery plan | `50_assets/sales-execution__discovery-plan__<slug>.md` | `gtm-templates/references/discovery-call-notes.md` | none |
| Qualification record | `30_analysis/sales-execution__qualification__<slug>.md` | `gtm-frameworks/references/meddpicc.md` | none |
| Demo plan | `50_assets/sales-execution__demo-plan__<slug>.md` | none | none |
| Objection library | `50_assets/sales-execution__objection-library.md` | none | none |
| Proposal | `50_assets/sales-execution__proposal__<slug>.md` | `gtm-templates/references/proposal.md` | none |
| Mutual action plan | `50_assets/sales-execution__mutual-action-plan__<slug>.md` | `gtm-templates/references/mutual-action-plan.md` | none |
| Account plan | `40_strategy/sales-execution__account-plan__<slug>.md` | `gtm-templates/references/account-plan.md` | none |
| Battlecard | `50_assets/sales-execution__battlecard__<competitor>.md` | `gtm-templates/references/battlecard.md` | none |
| Handoff package | `60_execution/sales-execution__handoff__<slug>.md` | none | none |
| Pipeline review | `70_measurement/sales-execution__pipeline-review.md` | none | none |

## Quality gate
All must be true; if any is false, revise before delivery.
- [ ] Every stage change cites exit evidence from `references/pipeline-stages.md`.
- [ ] MEDDPICC elements are scored from sources; unknowns are not scored as known.
- [ ] No price, discount, term or commitment has been communicated without recorded approval.
- [ ] Value claims use the prospect's inputs or labelled assumptions with ranges.
- [ ] Every competitive claim has a public source; no disparagement.
- [ ] The human closer has the full handoff package and knows what the agent did and did not do.
- [ ] Forecast bands reconcile with deal evidence; no deal in commit without an identified economic buyer and a dated next step.
- [ ] Notes separate quotes, statements, inference and unknowns.
- [ ] Personal data in notes is limited to what the sales purpose needs.

## Approval gates
- Any quote, price, discount, payment term, SLA, contract clause, or commitment: human approver, in writing, before sharing (`gtm-os/references/protocols/autonomy-and-approvals.md`).
- Sending proposals, decks or pre-reads to prospects.
- Recording calls or using transcripts: consent of all parties as required by law and the client's policy.
- Booking the closing meeting: the named human confirms.
- Writing to the shared CRM at scale or changing stage definitions: approval of the exact fields and records.
- Sharing the prospect's information with partners or third parties: approval and a lawful basis.

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Deals sit at the same stage for weeks | Exit criteria unclear; no next step | Enforce dated next steps; apply stale rules; close-out or reactivate |
| Optimistic forecast | Stage probabilities used without evidence; single-threaded deals | Evidence-based commit rules (`references/forecast-hygiene.md`) |
| Discovery turns into a pitch | Plan lacked questions; agent wrote a pitch script | Rebuild around question bank; talk-listen target; agent drafts questions only |
| Invented ROI numbers | Model fills gaps | Use prospect's inputs; ranges; label assumptions; run claim check |
| Agent states price to prospect | Missing approval guard | Block outgoing text with price unless approval id is attached |
| Champion not tested | Treating a friendly contact as a champion | Test with the champion criteria in `gtm-frameworks/references/meddpicc.md` |
| Ghosting after proposal | No mutual plan, no economic buyer | Create the MAP; request the economic-buyer conversation; re-qualify |
| Over-discounting | No guardrails | Apply trade-for-value rules; escalate beyond authority |
| Notes mix fact and guess | No labelling | Re-tag every line Quoted, Stated, Inferred, Unknown |
| Handoff gaps | Closer surprised in the meeting | Run the handoff checklist; closer confirms |

## Handoffs
- Human closer: handoff package and approvals list (P8).
- `conversion-retention`: closed-won context, success criteria and the mutual plan for onboarding.
- `outbound-sequences`: closed-lost reasons, objections and phrases that failed, for copy updates; re-engage dates.
- `account-research-prospecting`: lessons on ICP fit and signal quality from won and lost deals.
- `partner-channel-gtm`: deals involving partners or co-sell.
- `analytics-roi`: pipeline, conversion and cycle-time data.

## References
- `references/pipeline-stages.md`: load in P1 and P9 for stage definitions, exit criteria, probabilities and reason codes.
- `references/discovery.md`: load in P2 to P4 for call prep, question banks and demo design.
- `references/qualification.md`: load in P3 for MEDDPICC application and disqualification rules.
- `references/objection-handling.md`: load in P5 for the method and library format.
- `references/proposals-and-pricing.md`: load in P6 for proposal structure, value-based pricing and negotiation guardrails.
- `references/closing-and-handoff.md`: load in P7 and P8 for the mutual action plan and handoff package.
- `references/forecast-hygiene.md`: load in P9 for audits and forecast rules.
- `gtm-frameworks/references/meddpicc.md`, `value-based-pricing.md`, `buying-committee-mapping.md`: load in P3, P6.
- `gtm-templates/references/discovery-call-notes.md`, `proposal.md`, `mutual-action-plan.md`, `account-plan.md`, `battlecard.md`: load as noted.
