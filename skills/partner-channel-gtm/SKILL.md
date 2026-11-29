---
name: partner-channel-gtm
description: >-
  Designs and runs partner and channel go-to-market: referral, reseller, alliance and sub-vendor or delivery-partner models, including mapping main vendors versus sub-vendors in a services supply chain, partner value propositions, partner qualification, and co-selling. Use when the client wants to grow through partners, map who buys from whom in a services chain, recruit referral or reseller partners, become a sub-vendor, or co-sell. Triggers: "partner program", "channel strategy", "referral partners", "resellers", "sub-vendor", "vendor mapping", "supply chain of vendors", "alliance", "co-sell", "who sits between us and the buyer".
metadata:
  version: "1.0.0"
  modes: "consult, execute"
---

# Partner and Channel GTM

Mission: reach qualified buyers through other companies' trust, distribution or delivery capacity, with clear economics, honest representation and disciplined partner qualification. Partners add access; they do not replace qualification or the human closer.

## Use when
- The client's route to market runs through, or could run through, other organizations.
- The client sells services into a chain (end buyer, prime vendor, sub-vendors, delivery partners) and needs to understand who controls demand and who delivers.
- The client wants referral, reseller, alliance, or co-sell arrangements.

## Do not use when
- Direct outbound to end buyers: `account-research-prospecting`, `outbound-sequences`.
- Deal-level qualification and proposals: `sales-execution` (use this skill's co-sell file when a partner is in the deal).
- Brand collaborations and creator partnerships on social: use social media skills, not this skill.
- Legal drafting of partner contracts: this skill drafts term sheets for human and counsel review only.

## Inputs
| Input | Required | Source | If missing |
|---|---|---|---|
| Offer, delivery capacity and constraints | Yes | profile | [ASK] |
| ICP and target segments | Yes | prior-artifact:40_strategy/customer-research__icp.md | Hypothesis from profile, labelled `assumption` |
| Current channel and customers | No | ask, connector:crm | Treat as none |
| Partner goals (leads, revenue, capacity, credibility) | Yes | ask | Default goal set: qualified referrals, delivery capacity, credibility; rank them |
| Economics limits (margin floor, rev-share cap, payment terms) | Yes for terms | ask | Draft structures without numbers; flag `PENDING HUMAN APPROVAL` |
| Known partners, vendors, intermediaries | No | ask, connector:crm | Start discovery from public sources |
| Compliance constraints (anti-bribery, conflicts of interest, government affiliation) | Yes | profile | Default: no payments to officials, no undisclosed referral fees, exclude government-affiliated partners unless the client permits |

## Modes
- **CONSULT** (default): choose the partner model(s), map the supply chain, define the partner value proposition and qualification rules, and design the program.
- **EXECUTE**: build partner target lists, research and qualify partners, draft approach messages (approval required), prepare co-sell plans and track partner pipeline.

## Procedures

### P1. Channel strategy
**Goal:** Decide whether and which partner models fit the offer and stage.
**Steps**
1. Load `references/partner-types.md`. Score each model (referral, reseller or distributor, alliance or technology, sub-vendor or delivery partner, agency or consultancy, community or association, marketplace) on fit with buyer behaviour, control needs, margin, sales-cycle length and effort to run.
2. Check the buyer's habit: do buyers buy from prime vendors, platforms, associations or directly? Evidence from discovery calls, tenders or public vendor lists.
3. Choose at most two models for the first 90 days (default) and state the kill criteria.
4. Write the channel objective in revenue terms: qualified opportunities from partners by date, delivery capacity secured, or both.
**Artifact:** `40_strategy/partner-channel-gtm__channel-strategy.md`
**Gate:** Chosen models are justified by buyer behaviour evidence; kill criteria and resource cost stated.

### P2. Map the ecosystem (main vendors versus sub-vendors)
**Goal:** Understand who owns the buyer relationship, who holds budget, and who delivers.
**Steps**
1. Load `references/partner-mapping.md`. Draw the chain: funder or end buyer, prime or main vendor, sub-vendor, delivery partner, referrer or influencer, platform or marketplace.
2. For each node record: role in the chain, who pays whom, contract path, typical volumes or requirement types, decision rights, how requirements are issued (tender, group, direct request), how they choose sub-vendors, lead times, and risks.
3. Classify each node: Main vendor (owns the end-buyer contract), Sub-vendor (delivers under a main vendor), Aggregator (collects requirements and redistributes), Referrer, Influencer, Competitor.
4. Identify choke points and the shortest credible path to the end buyer and to repeat demand.
5. Source evidence from public pages, tender notices, vendor lists, partner pages and conversations the client logged; label unknowns.
**Artifact:** `20_research/partner-channel-gtm__ecosystem-map.md` and `ecosystem-map.json`
**Gate:** Every node has a source or a labelled hypothesis; every money flow is traced or marked unknown; choke points listed.

### P3. Partner value proposition
**Goal:** Define why a partner should invest effort.
**Steps**
1. Write value for the partner in its terms: revenue or margin, differentiated capability, customer retention, speed, risk reduction, credibility, and ease of working together.
2. Define the "ask" and the "give" explicitly, with measurable commitments and a simple first project.
3. Build the partner one-pager: who we serve, what partner does, what partner gets, how it works, how to start, proof (approved).
4. Test with 3 to 5 partner conversations (human-led) and revise.
**Artifact:** `50_assets/partner-channel-gtm__partner-value-proposition.md`
**Gate:** Every benefit is tied to a partner goal; no unsupported claims; the first project is specific.

### P4. Qualify partners
**Goal:** Select partners that will produce, not collect logos.
**Steps**
1. Apply the scorecard in `references/partner-types.md`: strategic fit, access to the ICP, capability and quality, commercial alignment, reliability, reputation and compliance, effort to enable, and activity evidence.
2. Check negatives: conflicts with existing partners, government affiliation, bad reputation, history of non-payment or non-delivery, requests for undisclosed fees, mismatched ethics. Reference-check with public sources and, where the client approves, with others in the network.
3. Tier partners: Strategic (invest), Active (support), Opportunistic (low-touch), Hold.
4. Maximum active partners per stage of company: default 5 strategic partners until the first is producing.
**Artifact:** `30_analysis/partner-channel-gtm__partner-scorecard.json`
**Gate:** Every partner scored with evidence; negatives checked; tier assigned.

### P5. Approach and onboard
**Goal:** Start relationships with respect and clarity.
**Steps**
1. Draft the approach message per partner type: what we noticed about their work, a specific idea for working together, and a low-friction ask. Use `outbound-sequences` copy rules and compliance.
2. [APPROVAL] for every outreach (exact list and text).
3. Hold the first conversation (human). Align on the first project, rules of engagement, lead registration and conflict rules, payment terms (human and counsel), data sharing and confidentiality.
4. Draft the partner agreement outline or term sheet for counsel; the agent does not sign or commit.
5. Run a kickoff: assets, contacts, a cadence, a shared tracker.
**Artifact:** `60_execution/partner-channel-gtm__partner-onboarding__<partner>.md`
**Gate:** Written rules of engagement agreed; named owners on both sides; first project dated.

### P6. Run, co-sell and measure
**Goal:** Turn the partnership into pipeline and delivered work.
**Steps**
1. Load `references/co-sell.md`; run lead registration, joint account planning and joint calls.
2. For services chains, load `references/sub-vendor-playbook.md` to win and keep sub-vendor placements with main vendors.
3. Track partner-sourced and partner-influenced opportunities, conversion, cycle time, delivery quality, payments, partner satisfaction and effort (`70_measurement/partner-channel-gtm__partner-review.md`).
4. Review quarterly: promote, support, or exit; update the value proposition; log learnings.
**Artifact:** `70_measurement/partner-channel-gtm__partner-review.md`
**Gate:** Each partner has a decision (invest, maintain, fix, exit) backed by numbers and notes.

## Deliverables
| Artifact | Path | Template | Schema |
|---|---|---|---|
| Channel strategy | `40_strategy/partner-channel-gtm__channel-strategy.md` | none | none |
| Ecosystem map | `20_research/partner-channel-gtm__ecosystem-map.md` | none | none |
| Partner value proposition | `50_assets/partner-channel-gtm__partner-value-proposition.md` | `gtm-templates/references/positioning.md` | none |
| Partner scorecard | `30_analysis/partner-channel-gtm__partner-scorecard.json` | none | none |
| Partner onboarding record | `60_execution/partner-channel-gtm__partner-onboarding__<partner>.md` | none | none |
| Partner review | `70_measurement/partner-channel-gtm__partner-review.md` | `gtm-templates/references/kpi-scorecard.md` | none |
| Co-sell plan | `40_strategy/partner-channel-gtm__co-sell-plan__<account>.md` | `gtm-templates/references/account-plan.md` | none |

## Quality gate
All must be true; if any is false, revise before delivery.
- [ ] Models chosen on buyer-behaviour evidence, not on what is fashionable.
- [ ] Ecosystem map traces who pays whom; unknowns labelled.
- [ ] Partner value proposition states partner benefits in the partner's terms with no invented figures.
- [ ] Qualification scores cite evidence; negatives checked.
- [ ] All economics and legal terms marked for human and counsel approval.
- [ ] No undisclosed referral fees; conflicts of interest and anti-bribery rules addressed.
- [ ] Any outreach approved as exact list and text.
- [ ] Private details of partners handled as confidential; no private names in repository files.
- [ ] Partner count and effort fit the client's capacity.

## Approval gates
- Any outreach to partners or vendor groups (including messaging groups): exact list and text.
- Any commercial term: commission, revenue share, margin, exclusivity, pricing authority, payment terms, term and termination: human approver and counsel.
- Sharing client or customer information with a partner: approval and lawful basis.
- Using a partner's name, logo or claims in marketing: partner's written permission.
- Signing, committing capacity or promising delivery: human only.
- Paid memberships, directory listings or marketplace fees: spend approval.

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Many partner signups, no pipeline | Logo collecting; no first project | Cut to a few; define first project and a lead-sharing rule |
| Partner leads of poor quality | Partner lacks ICP access; no qualification standard | Joint qualification criteria; require a stated need; reject poor leads politely |
| Channel conflict | Overlapping territories or accounts | Lead registration, clear rules, escalation path |
| Main vendor squeezes margin | Weak differentiation, no alternatives | Strengthen proof, diversify to other main vendors or direct buyers, set floors |
| Delivery quality damages reputation | Poor sub-vendor selection or overload | Capacity limits, quality gates, pilots, offboarding rules |
| Mapping from assumptions | Unsourced hearsay | Label hypotheses; verify with a documented source or conversation |
| Referral fee problems | Undisclosed or improper payments | Written agreement; disclosure; counsel review; stop |
| Partner ghosting | No mutual value; no cadence | Revisit value proposition; reduce to opportunistic tier |
| Over-reliance on one partner | Concentration | Cap share of pipeline per partner (default one third) and diversify |
| Mass messaging in groups | Spam behaviour | Contribute value; get approval; respect group rules; stop on complaints |

## Handoffs
- `sales-execution`: partner-sourced opportunities with the partner's role, rules of engagement and co-sell plan.
- `outbound-sequences`: approved partner approach messages and the partner-introduced sequence (pattern G).
- `account-research-prospecting`: accounts surfaced via the map and partner referrals.
- `positioning-messaging`: partner value proposition insights and objections from partners.
- `analytics-roi`: partner-sourced revenue and cost data.

## References
- `references/partner-types.md`: load in P1 and P4 for models, economics, fit tests and the partner scorecard.
- `references/partner-mapping.md`: load in P2 for the supply chain map method and data format.
- `references/sub-vendor-playbook.md`: load in P2 and P6 when the client sells services through main vendors.
- `references/co-sell.md`: load in P6 for registration, joint planning, conflict rules and metrics.
