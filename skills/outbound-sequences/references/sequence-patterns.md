# Sequence patterns

Load in P3. Patterns are starting points; the data from the first 50 sends calibrates them.

## Principles
1. One reason to contact, one ask, per touch. Each follow-up adds new information, a new angle, or a lower-friction ask.
2. Multi-channel means different channels at different moments, not the same text everywhere.
3. Stop on any reply, opt-out, bounce, role change, or booking. Never send a scripted follow-up to someone who has replied.
4. Fewer touches to better-qualified accounts; cap total touches (default 6, over 21 days).
5. The best sequence is the one that starts with a real signal and a real reason it matters to the recipient.

## Pattern catalog
| Pattern | Use when | Touches (day) | Channels |
|---|---|---|---|
| A. Signal-led, Tier 1 | Strong signal (new leader, tender, funding) | D0 email (human-reviewed), D1 LinkedIn view or follow, D3 LinkedIn note, D7 email with a useful asset, D12 phone or warm intro, D18 email with a lower-friction ask | Email, LinkedIn, phone, introducer |
| B. Signal-led, Tier 2 | Moderate signal | D0 email, D3 LinkedIn note, D7 email (new angle), D14 email (breakup) | Email, LinkedIn |
| C. Template, Tier 3 | Soft signal, segment-level | D0 email, D5 email, D12 email (breakup) | Email or LinkedIn only |
| D. Warm introduction | A mutual contact agreed to introduce | Intro request to introducer (draft for them, no forwarding without consent), after intro D0 reply from the closer or sender, D4 follow-up | Email, introducer |
| E. Content-engagement response | Person engaged with the client's content or event | D0 reply or note referencing the specific interaction, D4 resource, D10 invitation to talk | LinkedIn, email |
| F. Tender or RFP | Public notice | Respond through the official procurement channel; one clarification message to the named contact if permitted; no off-channel lobbying | Procurement portal, email |
| G. Partner-referred | Via `partner-channel-gtm` | Partner-approved intro note, D3 follow-up, D10 status to the partner | Partner, email |
| H. Event follow-up | Met at an event | D0 within 2 days, D5 resource, D12 ask | Email, LinkedIn |
| I. Re-engagement | Prior conversation went quiet | D0 new trigger-based note, D7 breakup | Email |

## Touch anatomy
| Touch | Purpose | Content |
|---|---|---|
| 1 | Open | Signal, relevance, one ask (a question or a 15-minute conversation), under 120 words (default) |
| 2 | Add value | A short, useful, specific resource or observation; no ask or a smaller ask |
| 3 | New angle | A different pain or proof point, tied to the brief |
| 4 | Break-up | Closing the loop politely; leaves the door open; opt-out reminder |
Timing: weekday mornings in the recipient's time zone; first two follow-ups at 3 to 5 business-day spacing; spacing widens later (defaults).

## Copy rules (all touches)
- Subject: under 6 words, honest, lower case or plain case, no fake reply or forward prefix, no false urgency.
- Opening: the signal or the reason you chose them, stated plainly. No "Hope you are well", no flattery.
- Body: who you are in one clause; what you do that matters to them; one proof point only if it is real and approved; one ask.
- Ask: yes/no or short-answer questions beat meeting requests for Tier 3; Tier 1 may ask for a conversation.
- Length: first email under 120 words, LinkedIn note within the platform limit (about 200 characters on free accounts; plan for 200), follow-ups under 80 words (defaults).
- Voice: peer to peer, plain, first person, matches the client's voice rules.
- No invented claims, logos, numbers or case results; use `[PLACEHOLDER: real proof]`.
- No links in touch 1 (default); at most one link later; no attachments.
- Close with sender name and role; required identification and opt-out block per `references/compliance.md`.
- Check each message against the AI-tell list in `references/personalisation-tiers.md`.

## A/B design
1. One variable per test (subject, opening angle, ask, proof point, length, send time). Keep all else equal.
2. Randomise within a segment and tier; do not compare across different segments.
3. Primary metric: positive reply rate; secondary: meetings booked. Do not use opens.
4. Sample size: plan at least 100 delivered per arm for a decision on reply rate (default). Below 30 per arm, report as anecdotal. Use a two-proportion test with [CODE]; declare a winner only when the difference is meaningful and the test is predeclared (see `gtm-frameworks/references/experiment-design.md`).
5. With low volumes (typical for Tier 1 and 2), run sequential tests across weeks, keep a written log, and make qualitative judgements explicit; do not pretend significance.
6. Pre-register: hypothesis, variable, metric, sample, stop rule, decision rule, owner.
7. Winner becomes the control; test the next variable.
8. Never test anything that misleads recipients.

## Thresholds and actions (defaults; recalibrate with the client's data)
| Measure | Healthy | Action if below |
|---|---|---|
| Positive reply rate (Tier 1 and 2) | Client baseline set after first 50 sends | Review list fit, signal freshness, angle before changing copy |
| Reply rate overall | Track against own baseline | Same |
| Opt-out rate per touch | Low single digits at most | Revisit relevance and list quality |
| Meetings per positive reply | Most positive replies should convert to a booked call within 14 days | Check scheduling friction and reply SLA |
Public benchmarks for cold-email reply rates vary widely by source and method; do not quote any in client deliverables unless fetched with source and year and labelled `(re-verify before use)`.

## Exit and escalation rules
Exit on: reply of any kind, unsubscribe or opt-out, hard bounce, spam complaint, role change, meeting booked, account becomes customer or opportunity, signal invalidated. Escalate Tier 1 positive replies to the human closer within 4 working hours (default).

## Sequence file skeleton
Use `gtm-templates/references/outbound-sequence.md`. Include: objective, segment, pattern, touches with delay and channel, exit rules, variants, test plan, compliance basis, volume per day, owner.
