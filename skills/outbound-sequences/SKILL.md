---
name: outbound-sequences
description: >-
  Designs and runs approved multi-channel outbound sequences (email, LinkedIn, phone, WhatsApp where opted-in or lawful) with tiered personalisation, short specific copy, A/B design, deliverability controls, jurisdiction-aware compliance and reply classification. Use when the client needs outreach copy, cadences, follow-ups, reply handling, deliverability setup or an outreach compliance check. Triggers: "write a cold email sequence", "outreach cadence", "follow-up plan", "classify replies", "email deliverability", "can we message these people", "A/B test outreach". Never mass-blasts; every send needs approval of the exact list and text.
metadata:
  version: "1.0.0"
  modes: "consult, execute"
---

# Outbound Sequences

Mission: earn replies from qualified accounts with short, specific, truthful messages across lawful channels, and route every reply to the right next action. The goal is qualified opportunities, not send volume.

## Use when
- A scored account and prospect list exists (from `account-research-prospecting`) and needs messaging.
- The client needs cadence design, copy, A/B tests, deliverability setup or reply handling.
- A contact decision needs a compliance check by jurisdiction and channel.

## Do not use when
- No qualified list or no value proposition: run `account-research-prospecting` and `positioning-messaging` first.
- The task is LinkedIn connection-note mechanics, invite pacing or in-browser sending: use `linkedin-prospecting` (this skill sets the sequence; that skill executes LinkedIn steps).
- The task is a content calendar or posts: use `content-thought-leadership` or `linkedin-content-engine`.
- The reply has become a live sales conversation: use `sales-execution`.
- The task is bulk newsletters, purchased lists or blast campaigns: refuse; offer a signal-based alternative. GTM Labs does not build mass-blast tools.

## Inputs
| Input | Required | Source | If missing |
|---|---|---|---|
| Scored accounts, prospects, briefs | Yes | prior-artifact:30_analysis/account-research-prospecting__accounts-final.json, `30_analysis/account-research-prospecting__prospects-final.json` | Run `account-research-prospecting` P1 to P7 |
| Value proposition and proof points (real) | Yes | prior-artifact:40_strategy/positioning-messaging__messaging-architecture.md or profile | [ASK]; never invent proof; use `[PLACEHOLDER: real proof]` |
| Voice rules and sender identity | Yes | profile | [ASK]; default plain, peer-to-peer, no hype |
| Sending infrastructure (domain, mailbox provider, tool) | For email | ask, connector:email | Run P2 audit; do not send until it passes |
| Jurisdiction per prospect, contact basis | Yes | prospects file | Hold prospects with unknown jurisdiction |
| Suppression and opt-out list | Yes | connector:crm or prior log | Treat as empty and flag; block release until confirmed |
| Volume and capacity (who handles replies, how fast) | Yes | ask | Default: 20 new first-touch emails per mailbox per day (default), reply SLA 1 working day |
| Meeting booking method and closer availability | Yes | ask, connector:calendar | [ASK]; human closer owns the final meeting |

## Modes
- **CONSULT** (default when no sequence exists): choose channels, personalisation tiers, cadence, test plan and compliance posture; output a sequence design.
- **EXECUTE** (when the list and approvals exist): draft messages, run QA, request approval, then send the approved items one at a time through the approved tools, log, classify replies and run follow-ups. Sending only after P6 approval.

## Procedures

### P1. Intake and channel decision
**Goal:** Pick lawful, effective channels per segment and prospect.
**Steps**
1. Read the list summary and per-prospect `jurisdiction`, `contact_basis`, `channels_permitted`.
2. Apply `references/compliance.md` to every prospect: decide per channel Allowed, Allowed with conditions, or Blocked. Hold unknowns.
3. Choose channels per tier (defaults): Tier A email plus LinkedIn plus phone or warm intro, human-reviewed; Tier B email plus LinkedIn; Tier C email only or LinkedIn only. WhatsApp only where there is opt-in or a lawful, existing relationship (see compliance); never cold.
4. Write the objective: reply rate is a means; target meetings with fit, then qualified opportunities (`sales-execution/references/pipeline-stages.md`).
**Artifact:** `40_strategy/outbound-sequences__sequence-design.md`
**Gate:** Every prospect has a channel decision with a reason; Blocked and Hold prospects are listed with the rule.

### P2. Deliverability readiness
**Goal:** Ensure email will land and stay lawful before any send.
**Steps**
1. Run the audit in `references/deliverability.md`: sending domain separate from the primary domain where appropriate, SPF, DKIM, DMARC aligned, one-click unsubscribe headers for marketing mail, TLS, reverse DNS, complaint monitoring, warm-up plan.
2. Set volume caps and ramp (defaults in the reference). Plan for the monitoring dashboard (Postmaster tools or equivalent).
3. Verify addresses only with permitted methods; remove role accounts and risky catch-alls from Tier A and Tier B.
4. Do not buy or rent lists. Do not use deceptive headers, spoofed domains or rotating domains to evade filters.
**Artifact:** `60_execution/outbound-sequences__deliverability-checklist.md`
**Gate:** All required controls pass or the email channel is switched off. Mark each control Pass, Fail or Unknown; Unknown blocks.

### P3. Sequence design
**Goal:** Define the touch pattern, timing and branching.
**Steps**
1. Load `references/sequence-patterns.md`. Select a pattern by tier and signal type (new leader, hiring, tender, content engagement, referral, partner-introduced).
2. Set touches (default max 4 email touches and 2 non-email touches over 21 days), spacing, and exit rules (reply, opt-out, bounce, meeting booked, role change).
3. Define the A/B plan: one variable per test, minimum samples, stop rules (see `references/sequence-patterns.md` and `gtm-frameworks/references/experiment-design.md`).
4. Define what each touch adds: new information or a new angle, never "just checking in".
**Artifact:** `50_assets/outbound-sequences__sequence-<segment>.md` (use `gtm-templates/references/outbound-sequence.md`)
**Gate:** Each touch has a purpose, a channel, a delay, an exit condition; at most one ask per touch; at most one test variable per test.

### P4. Draft copy
**Goal:** Produce short, specific, truthful messages in the client's voice.
**Steps**
1. Load `references/personalisation-tiers.md`. For each prospect assign a personalisation tier and fill only the fields the brief supports with a source.
2. Apply copy rules: under 120 words for first email (default), subject under 6 words and honest, one ask, one proof point that the client can support, no invented claims, no flattery, no false urgency, no fake "Re:" or "Fwd:", no deceptive sender names, no AI tells.
3. Draft with [SUBAGENT:copywriter]; keep the same agent for revision rounds. Humanise per voice rules (use the `humanizer` skill if available).
4. Store each message in the `message` schema (`gtm-os/references/schemas/message.schema.json`) with fields: `prospect_id`, `channel`, `touch`, `variant`, `text`, `personalization` source URLs, `status`.
5. Every merge field must resolve; run a render test with [CODE] on all records; fail on empty or placeholder values.
**Artifact:** `50_assets/outbound-sequences__messages.json`
**Gate:** 100 percent of messages pass the render test; each personalised claim traces to a source in the prospect's brief.

### P5. QA and compliance review
**Goal:** Independent check before any human sees the approval package.
**Steps**
1. [SUBAGENT:qa-red-team] (a fresh agent that did not draft) scores each message 1 to 5 on: relevance, personalisation accuracy, clarity of the offer, credibility, voice, ask friction, mechanics (length, name, organization, brand, unsubscribe and identity block). Pass requires every score at least 4 and zero compliance failures.
2. Fact-check each personalisation line against the source; delete any line without evidence.
3. Compliance check per `references/compliance.md`: lawful basis, identification, opt-out, physical address where required, jurisdiction rules, channel rules.
4. Fix and re-check, maximum 2 rounds. If round 2 fails, stop: drop the item, rewrite it from scratch with a fresh writer (a new artifact, starting at round 1), or escalate it in the consolidated ask (`gtm-os/references/protocols/handoff-contract.md` §7.4). Log the decision.
**Artifact:** `30_analysis/outbound-sequences__qa-eval.json` (`gtm-os/references/schemas/evaluation.schema.json`)
**Gate:** All messages pass; failures documented; no message advances without a QA pass.

### P6. Approval package and approval
**Goal:** Get explicit human approval of the exact list and exact text.
**Steps**
1. Assemble one consolidated ask with a per-item table (item ID | rendered text | chars | SHA-256): the exact recipient list (names, organizations, channel, jurisdiction, contact basis), exact text per message or per variant with merge values rendered, send schedule, volume per day, borderline people, and any rule conflicts.
2. State what is not approved: anything outside the list, channel or window. State the stop rules.
3. [APPROVAL] per `gtm-os/references/protocols/autonomy-and-approvals.md`. Record in `00_engagement/approvals.md` with timestamp, scope (approval ID AP-<nnn>, list hash, text hash) and expiry (default in `autonomy-and-approvals.md` §4).
4. Any change to the list or text after approval requires a fresh approval for the changed items.
**Artifact:** `50_assets/outbound-sequences__approval-package-AP-<nnn>.md`
**Gate:** Approval recorded with scope; scope hashes match what will be sent.

### P7. Execute (serialised) and log
**Goal:** Send exactly what was approved, one at a time, and verify.
**Steps**
1. Recheck suppression and role verification immediately before each send. Skip and log if the person is suppressed, replied, or changed role.
2. Send within the approved window and caps. Space sends; respect per-mailbox caps in `references/deliverability.md`. LinkedIn steps follow `linkedin-prospecting`. Phone and WhatsApp follow compliance conditions.
3. After each send verify delivery state in the sending tool (sent, not just queued). Status moves: approved, attempted, sent, verified.
4. [LOG] append to `60_execution/outbound-sequences__send-log.jsonl`: `at`, `prospect_id`, `channel`, `message_id`, `variant`, `approval_id`, `text_hash`, `approved_text_hash` (full SHA-256), `hash_match`, `contact_basis`, `status`, `exception`, `error` (fields per `outreach-log.schema.json`; `sent` and `verified` lines require `approval_id`, `hash_match: true` and a valid `contact_basis`). Never log message bodies with personal data beyond what the schema holds.
5. Stop immediately on any of: bounce rate above 2 percent in a batch (default), any spam complaint, a platform warning, a rate limit or a login wall. Report; never bypass, never upgrade to paid tiers.
**Artifact:** `60_execution/outbound-sequences__send-log.jsonl`
**Gate:** Every send has a verified status; no send occurred outside the approval scope; stop rules honored.

### P8. Reply handling
**Goal:** Classify every reply and take the right next action within the SLA.
**Steps**
1. Poll replies at least daily. Load `references/reply-handling.md` and classify: positive, interested-but-later, referral, question, objection, not-now, negative, unsubscribe, out-of-office, auto-reply, bounce, hostile, wrong person.
2. Apply the action table: unsubscribes and negatives to suppression within the deadline; positives to a human with a draft reply and a proposed meeting; objections to `sales-execution/references/objection-handling.md`.
3. Draft replies; a human approves any reply that makes a commitment, shares price or terms, or addresses a complaint. Routine scheduling replies may be pre-approved by rule in `approvals.md`.
4. Book meetings only through the approved calendar flow; the human closer runs the final closing meeting.
**Artifact:** `60_execution/outbound-sequences__replies.jsonl`
**Gate:** Every reply classified with next action and owner; no suppression request older than the deadline unprocessed.

### P9. Measure and learn
**Goal:** Improve the next cycle.
**Steps**
1. Compute per segment, tier, signal, variant: verified sends, reply rate, positive reply rate, meetings booked, qualified opportunities, opt-outs, complaints, bounces (the count of verified sends is `Verified sends`; do not call unverified sends "sent"). Report numerators and denominators; flag samples below 30 per cell as directional only (default).
2. Compare to the thresholds in `references/sequence-patterns.md`; decide continue, change, or stop per cell.
3. Write the retro: what worked by signal and angle, failed angles, copy changes, list-quality issues; feed `account-research-prospecting` weights and `learning-loop.md`.
**Artifact:** `70_measurement/outbound-sequences__results.md`
**Gate:** Every claim has the underlying counts; at least one decision logged (keep, change, kill) per variant.

## Deliverables
| Artifact | Path | Template | Schema |
|---|---|---|---|
| Sequence design | `40_strategy/outbound-sequences__sequence-design.md` | `gtm-templates/references/outbound-sequence.md` | none |
| Sequence per segment | `50_assets/outbound-sequences__sequence-<segment>.md` | `gtm-templates/references/outbound-sequence.md` | none |
| Messages | `50_assets/outbound-sequences__messages.json` | none | `gtm-os/references/schemas/message.schema.json` |
| QA evaluation | `30_analysis/outbound-sequences__qa-eval.json` | none | `gtm-os/references/schemas/evaluation.schema.json` |
| Deliverability checklist | `60_execution/outbound-sequences__deliverability-checklist.md` | none | none |
| Approval package | `50_assets/outbound-sequences__approval-package-AP-<nnn>.md` | none | none |
| Send log | `60_execution/outbound-sequences__send-log.jsonl` | none | `gtm-os/references/schemas/outreach-log.schema.json` |
| Reply log | `60_execution/outbound-sequences__replies.jsonl` | none | `outreach-log.schema.json` |
| Results and retro | `70_measurement/outbound-sequences__results.md` | none | none |

## Quality gate
All must be true; if any is false, revise before delivery.
- [ ] Every recipient has a documented channel decision under the governing law and platform rules.
- [ ] No message contains an unsourced factual claim about the prospect or an unsupportable claim about the client.
- [ ] Each message has one ask, an honest subject, sender identity and a working opt-out where required.
- [ ] Deliverability checklist has no Fail or Unknown on a control that blocks sending.
- [ ] QA was done by an agent that did not draft; every score is 4 or above.
- [ ] Approval covers the exact list and text; hashes match.
- [ ] Volumes sit inside caps; stop rules are written.
- [ ] Suppression list matched immediately before each send.
- [ ] Statuses distinguish drafted, approved, attempted, sent, verified, replied.
- [ ] Reports show counts, not adjectives.

## Approval gates
- Every send, on every channel: the exact list and the exact text [APPROVAL]. Existing approvals cover only that scope and engagement.
- Any change to sender domain, mailbox, DNS records or sending tool configuration: [APPROVAL].
- Any paid feature (paid LinkedIn tiers, InMail, boosts, paid enrichment, paid sending tools): never by default; explicit instruction plus a second separate confirmation.
- Replies that commit price, terms, scope, timelines, or respond to complaints or legal matters: human approval.
- Phone calls and WhatsApp messages: explicit approval per list and a recorded lawful basis.
- Withdrawing or deleting pending invitations or records: [APPROVAL].

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Low replies, high opens | Weak offer or irrelevant angle; open metrics are unreliable | Judge by replies and meetings, not opens; rewrite angle from the brief's strongest signal |
| Spam folder placement | Authentication gaps, high volume, link-heavy copy | Stop; run `references/deliverability.md` audit; cut volume; remove links and images |
| Generic or flattering copy | Template output; no source for the hook | Delete the hook without evidence; use Tier C template honestly |
| Invented proof or numbers | Model filling gaps | Replace with `[PLACEHOLDER: real proof]` and [ASK] |
| Same person contacted twice | Dedupe or suppression not re-run | Re-run suppression before each send; add person key check |
| Reply ignored for days | No SLA or owner | Daily poll; assign owner in the reply log |
| Over-automation of replies | Autonomous commitments | Human approval gate for commitments; classify first |
| Opt-out missed | Opt-out in a thread the parser did not read | Scan replies for opt-out phrases in multiple languages; process within deadline |
| A/B result declared on tiny sample | No stopping rule | Report as directional; follow `gtm-frameworks/references/experiment-design.md` |
| Platform warning or rate limit | Pace too high | Stop; reduce cadence; never bypass |
| Mass-blast pressure | Volume target from client | Reframe to qualified opportunities; present capacity math; refuse blast tactics |

## Handoffs
- `sales-execution`: positive replies with the thread, the brief, the signal, and proposed meeting times; objections classified.
- `linkedin-prospecting`: LinkedIn steps of the sequence and approved text for execution.
- `account-research-prospecting`: bounce, role-change and suppression data; per-signal reply rates.
- `analytics-roi`: send log and replies for funnel and ROI reporting.
- `qa-red-team`: approval package for any high-stakes batch.

## References
- `references/sequence-patterns.md`: load in P3 for cadences, timing, A/B design and thresholds.
- `references/personalisation-tiers.md`: load in P4 for tier rules, copy rules and examples.
- `references/deliverability.md`: load in P2 and P7 for authentication, warm-up, caps and monitoring.
- `references/compliance.md`: load in P1 and P5 for jurisdiction and channel rules.
- `references/reply-handling.md`: load in P8 for classification and next actions.
- `gtm-templates/references/outbound-sequence.md`: load in P3.
- `multi-agent-team`: load for the drafting, QA and approval role split.
