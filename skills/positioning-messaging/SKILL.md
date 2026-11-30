---
name: positioning-messaging
description: >-
  Builds positioning from competitive alternatives, unique capabilities, value, best-fit customers and market category, then turns it into a messaging architecture (narrative, pillars, proof, objection map per persona), a messaging matrix and copy angles, and tests the messages. Use when the user asks "positioning statement", "how do we differentiate", "messaging framework", "value proposition", "reposition", "why do buyers see us as interchangeable", "message testing", "what should outbound and LinkedIn say", or when teams describe the product inconsistently.
metadata:
  version: "1.0.0"
  department: "04"
  modes: "consult, execute"
---

# Positioning & Messaging

Mission: define the one defensible reason the best-fit customer should choose this offer over their real alternatives, prove it, and cascade it into messages every channel can reuse.

## Use when
- No written positioning, or three people describe the offer three ways.
- Buyers compare on price or call the offer "the same as" competitors.
- A launch, new segment, new category or repositioning is planned.
- Outbound, LinkedIn or ad copy needs approved angles, proof and objection responses.
- Existing messages need testing before spend.

## Do not use when
- The task is the ICP, personas or interviews: use `customer-research` (run it first if the ICP is missing).
- The task is mapping competitors in depth or sizing markets: use `market-intelligence`; this skill consumes its competitive analysis.
- The task is the full GTM strategy or channel plan: use `gtm-strategy`.
- The task is writing a specific sequence, post or ad at volume: hand off to `outbound-sequences`, `linkedin-content-engine`, `content-thought-leadership`, `demand-generation`.
- The task is logo, naming or visual identity: out of scope; flag it.

## Inputs
| Input | Required | Source | If missing |
|---|---|---|---|
| Offer description, capabilities and limits | Yes | profile | `[ASK]`; stop until answered |
| ICP, persona cards, job statement, language bank | Yes | prior-artifact:`40_strategy/customer-research__icp.md`, `...persona-cards.md`, `30_analysis/customer-research__jtbd.md`, `20_research/customer-research__voc-synthesis.md` | Run `customer-research` P1-P7 first, or proceed in hypothesis mode and label all customer claims `assumption` |
| Competitive alternatives incl. "do nothing" | Yes | prior-artifact:`20_research/market-intelligence__competitive-analysis.md` or research | Ask for 3 names; run P3 research |
| Proof inventory (data, case results, certifications, customer permissions) | Yes | ask / connector:drive | Treat all claims as unproven; no proof-dependent claim can ship |
| Business goal for the positioning | Yes | ask | Assume "win more qualified pipeline in the priority segment"; log assumption |
| Constraints: legal, regulated claims, brand voice, banned words | No | profile / ask | Use plain-language defaults; ask before regulated-sector claims |
| Win/loss notes, sales call text | No | connector:crm | Proceed; plan win/loss capture (P9) |

## Modes
- **CONSULT** (default for questions, diagnostics, "should we reposition"): audit with `references/audit.md`, give options with trade-offs, recommend, plan.
- **EXECUTE** (trigger: "write", "build", "produce", "test", an approved plan): run P1 to P9, write the positioning statement, messaging architecture, matrix and copy angles. Tests that send messages need approval.
- State the mode in the first line.

## Procedures

### P1. Recover, scope and open the claim ledger
**Goal:** a brief and a ledger of every claim the offer might make.
**Steps:**
1. Read `00_engagement/`, the profile and all `customer-research` artifacts. Restate prior decisions.
2. `[ASK]` one numbered round (recommended answer each): positioning goal, offer in scope, target segment, price band, banned or regulated claims, who approves wording.
3. List every candidate claim (capability, outcome, speed, cost, trust, ease). For each: source, proof status (Proven, Inferred, Unknown), proof artifact, owner who can confirm.
4. `[LOG]` open questions.
**Artifact:** `30_analysis/positioning-messaging__claim-ledger.md`
**Gate:** every claim has a status; no claim with Unknown proof is marked usable; goal is one sentence.

### P2. Context review (SWOT as input only)
**Goal:** an honest internal and external inventory that surfaces candidate differentiators.
**Steps:**
1. Run `gtm-frameworks/references/swot.md` using the claim ledger and market-intelligence inputs. Strengths and weaknesses must be true today.
2. Cross-reference: which strengths address which opportunities; which weaknesses block them.
3. Shortlist up to 5 strengths as candidate unique capabilities.
**Artifact:** `30_analysis/positioning-messaging__swot.md`
**Gate:** at least one strength is both different from alternatives and plausibly valued by the ICP; otherwise pause and run more discovery.

### P3. Competitive alternatives and claim map
**Goal:** what the best-fit customer would do if this offer did not exist, and what each option claims.
**Steps:**
1. List alternatives from VOC, interviews and win/loss, in this order: "do nothing", in-house workaround, spreadsheet or manual process, adjacent category product, direct competitors. Direct competitors are often not the main alternative.
2. `[WEB_FETCH]` the public pages of each (home, pricing, a recent case study). Extract their claims and proof; quote exact words with URL and date.
3. Build the claim map: rows are claims (speed, price, ease, depth, trust, support), columns are alternatives; mark claimed, proven, unclaimed. Use `gtm-frameworks/references/competitive-benchmarking.md` for method if deeper work is needed.
4. Mark overused claims (3 or more alternatives make them) as table stakes, not differentiators.
**Artifact:** `40_strategy/positioning-messaging__competitive-alternatives.md`
**Gate:** "do nothing" and one in-house option are present; every competitor claim has a URL and date; at least one unclaimed or weakly claimed space is named or "none found" is stated.

### P4. Unique capabilities, value and proof
**Goal:** differentiated attributes translated to customer value with proof.
**Steps:**
1. For each shortlisted capability fill a chain: capability, what it enables for the customer, the value in the customer's words (use the language bank), who cares most (persona/segment), proof, and what the customer gives up elsewhere.
2. Test each capability: true and provable; valued by the ICP (evidence from VOC or interviews, not opinion); different from the named alternatives; hard to copy within one product cycle (default 12 months). Discard any that fail 2 or more.
3. Rank survivors by value x proof strength x defensibility. Choose one primary and at most 2 supporting.
**Artifact:** `40_strategy/positioning-messaging__capability-value-map.md`
**Gate:** primary differentiator passes all 4 tests or the failure is stated with the plan to close it; value is stated in customer terms, not feature terms.

### P5. Best-fit customers and market category
**Goal:** choose the frame in which the differentiator is obvious.
**Steps:**
1. Narrow to the segment where the differentiator matters most (from `customer-research` segmentation). The positioning serves that segment, not "everyone".
2. Generate 3 category options: (a) established category (customers already know how to buy; you compete on the differentiator), (b) subcategory (a narrower label that makes your strength the norm), (c) new category (needs education budget; use only when no existing frame fits). List what the buyer assumes under each.
3. Score options: fit with the differentiator, buyer recognition, education cost, competitive set it invites, sales cycle effect. Use `gtm-frameworks/references/prioritization-matrices.md`.
4. Choose one; record the runner-up and why it lost.
**Artifact:** `40_strategy/positioning-messaging__category-options.md`
**Gate:** one category chosen with scored comparison; the competitive set it implies matches P3; a rep can say the category in under 6 words.

### P6. Positioning statement (EXECUTE: produce the statement)
**Goal:** one statement and a one-line form that pass the stress tests.
**Steps:**
1. Open `gtm-templates/references/positioning.md`. Fill every field.
2. Draft the statement: "For [best-fit customer in trigger situation], [offer] is the [category] that [primary differentiator], because [proof]. Unlike [primary alternative], [offer] [specific contrast]."
3. Write two alternates with different emphasis, and a one-line summary of at most 15 words.
4. Stress tests (all required): substitution (put a competitor's name in; it must sound wrong), proof (each claim maps to a ledger item that is Proven or flagged), durability (still true in 12 months?), specificity (names a segment and a trigger), customer language (uses at least 2 phrases from the language bank), claim-risk (no regulated or comparative claim without evidence).
5. List the objections and the response to each (internal and external).
6. `[SUBAGENT:qa-red-team]` attacks the statement.
**Artifact:** `40_strategy/positioning-messaging__positioning-statement.md`
**Gate:** all six stress tests recorded pass or fail with fixes; every claim cites a ledger ID; unvalidated claims flagged; review date set.

### P7. Messaging architecture
**Goal:** master narrative, 3 to 5 pillars, proof, objections, audience variants.
**Steps:**
1. Open `gtm-templates/references/messaging-architecture.md`.
2. Write the master narrative in 2 sentences: the shift in the customer's world, the cost of the old way, the new way, the result. It must agree with the positioning statement.
3. Derive 3 to 5 pillars as reasons to choose, mutually exclusive and collectively covering the claims that survived P4 (check with `gtm-frameworks/references/mece.md`). A pillar with no Proven or labelled proof is a hypothesis; set `exception: on_hold`.
4. For each pillar: proof points (ledger IDs), the job or trigger it answers, and the sentence a rep would say.
5. For each persona in `customer-research__persona-cards.md`: choose the lead pillar, rewrite emphasis for their metrics and risks, and list their top 3 objections with a response and the proof that backs it. Same argument, different emphasis.
6. Write the voice rules: tone words, banned words (hype and generic filler), required terms from the language bank.
**Artifact:** `40_strategy/positioning-messaging__messaging-architecture.md`
**Gate:** pillars non-overlapping; each pillar has proof or `exception: on_hold`; each persona has a lead pillar and 3 objections; narrative consistent with positioning.

### P8. Messaging matrix and copy angles (EXECUTE: produce the matrix)
**Goal:** reusable pillar to persona to proof to objection matrix, and angles for copy owners.
**Steps:**
1. Build the matrix: rows are pillars, columns are personas (and buying stages if relevant). Each cell holds: lead message (max 20 words), proof ID, top objection, response, call to action, best channel.
2. From the matrix derive copy angles: for each priority persona and pillar, write an angle record with an id, trigger situation, the hook idea in customer language, the proof to cite, the objection to pre-empt, forbidden claims, and the channel fit. Generate at least 3 distinct angles per priority persona (for example pain-led, outcome-led, switching-cost-led) so A/B tests have real variants.
3. Include channel adaptation notes: outbound first-touch (short, one idea, no hype), LinkedIn post (story or insight, one pillar), landing page (full argument), ad (single claim).
4. Do not write final sequences or posts here. Pass the angles.
**Artifact:** `50_assets/positioning-messaging__messaging-matrix.md` and `50_assets/positioning-messaging__copy-angles.md`
**Gate:** no empty cells (use `exception: on_hold` with the missing evidence); each angle cites a pillar, persona, and proof ID; forbidden-claims list present.

### P9. Message testing
**Goal:** evidence that messages are understood, believed and chosen.
**Steps:**
1. Load `references/message-testing.md`. Pick tests by decision size: 5-second comprehension test, claim-believability test, win/loss language analysis, A/B on outbound and ads.
2. Write the test plan: hypothesis, variants, audience, sample, metric, stop rule, decision rule. Use `gtm-frameworks/references/experiment-design.md`.
3. `[APPROVAL]` before any test that contacts people or spends money.
4. Run, log in `60_execution/` (append-only), analyze, and record the verdict and the next action.
5. Update the claim ledger and matrix with results. LLM-simulated panels are pre-screens only and are never reported as evidence.
**Artifact:** `70_measurement/positioning-messaging__message-test-results.md`
**Gate:** each test has a pre-registered decision rule; no winner declared below the minimum sample; results mapped back to pillars.

### P10. Validate, cascade and review
**Goal:** the new positioning is believed internally and used.
**Steps:**
1. Validate with sales and customer-facing teams: one objection log; where an objection exposes an evidence gap, close the gap or downgrade the claim.
2. Brief internal teams before any external change. Provide the one-page summary and the claim ledger "safe to say" list.
3. Update highest-traffic assets first (homepage, sales deck, top outbound sequence, LinkedIn profile and pinned content).
4. Set a review date (default 6 months) and the leading indicators: how prospects describe the offer back, win rate vs named alternatives, share of price-led conversations. Positioning needs one to two quarters to show effect; do not abandon it early.
5. For crowded-market repositioning use `references/playbooks.md` PB-B.
**Artifact:** `40_strategy/positioning-messaging__rollout-plan.md`
**Gate:** objection log closed or open items assigned; internal brief sent (status `sent` only after the client confirms); review date and owner set.

## Deliverables
| Artifact | Path | Template | Schema |
|---|---|---|---|
| Claim ledger | `30_analysis/positioning-messaging__claim-ledger.md` | none | `gtm-os/references/schemas/assumption.schema.json` (for Unknown claims) |
| SWOT | `30_analysis/positioning-messaging__swot.md` | `gtm-frameworks/references/swot.md` | none |
| Competitive alternatives and claim map | `40_strategy/positioning-messaging__competitive-alternatives.md` | none | none |
| Capability to value map | `40_strategy/positioning-messaging__capability-value-map.md` | none | none |
| Category options | `40_strategy/positioning-messaging__category-options.md` | none | none |
| Positioning statement | `40_strategy/positioning-messaging__positioning-statement.md` | `gtm-templates/references/positioning.md` | none |
| Messaging architecture | `40_strategy/positioning-messaging__messaging-architecture.md` | `gtm-templates/references/messaging-architecture.md` | none |
| Messaging matrix and copy angles | `50_assets/positioning-messaging__messaging-matrix.md`, `...__copy-angles.md` | `gtm-templates/references/messaging-architecture.md` | none |
| Message test results | `70_measurement/positioning-messaging__message-test-results.md` | `references/message-testing.md` | none |
| Rollout plan | `40_strategy/positioning-messaging__rollout-plan.md` | none | none |

## Quality gate
Pass only if all are true; otherwise revise before delivery.
- [ ] The statement names one segment and one trigger situation, not "everyone".
- [ ] The frame reflects the customer's real comparison set, including "do nothing".
- [ ] Differentiator is not equally claimable by a named alternative (substitution test recorded).
- [ ] Every claim maps to a ledger ID with Proven status or an explicit flag; no invented stats, logos, quotes or case results.
- [ ] Pillars are mutually exclusive; each has proof or is marked `exception: on_hold`.
- [ ] Each persona has a lead pillar and 3 objections with responses.
- [ ] No hype words (revolutionary, game-changing, best-in-class, world-class, cutting-edge, seamless, supercharge) and no unverifiable superlatives.
- [ ] Competitor claims quoted with URL and date; no statements about competitors beyond verified public facts.
- [ ] Message tests have decision rules; simulated panels are not presented as evidence.
- [ ] Review date, owner and validation status are set.

## Approval gates
`[APPROVAL]` per `gtm-os/references/protocols/autonomy-and-approvals.md`:
- Publishing or sending any message, including test variants.
- Spending on ads or panels to test messages (paid platform features need a second, separate confirmation).
- Using a named customer, logo or quote as proof (needs written permission).
- Comparative or regulated claims (health, finance, security, legal, environmental).
- Replacing positioning on live assets.
- Contacting customers for message validation.

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Statement could belong to any competitor | Generic attributes (easy, powerful, flexible) | Redo P4 with substitution test; require a contrast to a named alternative |
| Differentiator is what the team wants to be true | Aspirational claim | Check ledger; if Unknown, downgrade or build proof before use |
| Pillars overlap or number 7 | No MECE check | Merge by argument; keep 3 to 5 |
| Messages read like AI marketing copy | Hype and filler | Rebuild from the language bank; apply banned-word list; humanize in the client's voice |
| Invented proof (numbers, customers) | Gap-filling | Delete; set `exception: on_hold`; ask for the proof |
| Positioning anchored on a direct competitor while buyers use spreadsheets | Wrong frame | Re-run P3 from VOC and win/loss |
| A/B winner called after a handful of replies | Under-powered test | Apply minimum sample and decision rule from message-testing |
| Persona variants change the argument instead of emphasis | Rewriting from scratch | Keep pillar set fixed; vary lead pillar, proof and objection response |
| Positioning abandoned after 4 weeks | Early metrics flat | Use the review date; check leading indicators first |
| Rollout touches external assets before sales is briefed | Order skipped | Brief internally first (P10 step 2) |

## Handoffs
| To | Pass |
|---|---|
| `outbound-sequences` | `50_assets/positioning-messaging__copy-angles.md`, matrix rows for the priority persona, claim ledger "safe to say" list, forbidden claims, objection responses |
| `linkedin-content-engine` | Copy angles marked for LinkedIn, master narrative, language bank, voice rules, claims allowed |
| `content-thought-leadership` | Narrative, pillars, point of view candidates, proof inventory |
| `demand-generation` | Positioning one-liner, pillar to channel fit, ad-length claims, landing-page argument |
| `account-research-prospecting` | Persona objections and proof for personalization hooks |
| `sales-execution` | Objection map and win/loss language plan |
| `campaigns-launches` | Positioning statement, narrative, launch claims cleared |
| `qa-red-team` | Statement and ledger for claim verification |
| `gtm-diagnostic` | `references/audit.md` scoring |

## References
- `references/playbooks.md`: load to plan positioning development, crowded-market repositioning, a messaging refresh or a launch narrative.
- `references/audit.md`: load to diagnose positioning health (read by `gtm-diagnostic`).
- `references/role-prompts.md`: load to delegate to specialist sub-agents.
- `references/message-testing.md`: load for P9.
- `gtm-frameworks/references/swot.md`, `mece.md`, `competitive-benchmarking.md`, `prioritization-matrices.md`, `experiment-design.md`: load in P2 to P9 as named.
- `gtm-templates/references/positioning.md`, `messaging-architecture.md`: load in P6 to P8.
- `gtm-os/references/protocols/evidence-and-claims.md`, `platform-safety.md`, `handoff-contract.md`: load at start.
