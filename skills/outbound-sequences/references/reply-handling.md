# Reply handling

Load in P8. Every reply gets a class, a next action, an owner and a deadline. Humans handle commitments; the agent classifies, drafts and schedules.

## Classification
| Class | Signals | Next action | Owner | SLA (default) |
|---|---|---|---|---|
| Positive: wants to talk | Agrees to meet, asks for times, asks for a call | Draft a reply with 2 or 3 time options via the calendar flow; create the opportunity at stage 1 (`sales-execution/references/pipeline-stages.md`); hand to the human closer for Tier 1 | Agent drafts, human approves for Tier 1 | 4 working hours |
| Positive: wants information | Asks for a deck, case, pricing | Send only approved materials; do not quote price or terms without approval; propose a call to tailor | Agent drafts, human approves price or terms | 1 working day |
| Interested, later | Timing is wrong, gives a date | Set a follow-up on the stated date; add to nurture; keep suppression clean | Agent | 1 working day |
| Referral | Points to a colleague | Thank, ask for the intro or permission to mention their name; start a new sequence for the referee only with approval and mention of the referrer | Agent drafts, human approves | 1 working day |
| Question | Asks who you are, how you got their data | Answer truthfully with the source and basis; offer opt-out; handle as a privacy request if they ask for data details | Agent drafts, human approves if legal | 1 working day |
| Objection | Price, incumbent, no budget, no need, timing, trust | Use `sales-execution/references/objection-handling.md`: acknowledge, clarify, respond once, offer a low-friction next step; never argue twice | Agent drafts, human approves for Tier 1 | 1 working day |
| Not now | Polite deferral | Thank; set a re-check date (default 90 days); stop sequence | Agent | 1 working day |
| Negative: not interested | Clear no | Thank in one line (or no reply if preferred); add to suppression for this offer; stop | Agent | Same day |
| Unsubscribe or opt-out | Any wording incl. "remove me", "stop", "do not contact", foreign-language equivalents | Add to global suppression immediately; confirm once; never message again; log time | Agent | Within 2 working days, and always within the legal limit |
| Complaint or hostile | Anger, legal threat, spam accusation | Stop all contact, suppress, escalate to the Manager and human owner; do not argue | Human | Same day |
| Wrong person | "Not my area" | Ask for the right contact once; suppress this person for the offer; update the record | Agent | 1 working day |
| Out of office | Auto-reply with dates | Pause sequence; resume after return date plus 1 working day | Agent | n/a |
| Auto-reply or noise | Ticket systems, receipts | Ignore for metrics; do not count as a reply | Agent | n/a |
| Bounce | Delivery failure | Hard: suppress; soft: retry once then suppress; update record; check batch bounce rate | Agent | Same day |

## Reply drafting rules
- Match the sender's voice; short; answer the actual question first.
- Offer a low-friction next step; propose specific times only through the approved calendar flow.
- Never commit price, scope, discount, timeline or contract terms; hand to a human.
- Never claim capabilities, customers or results not in the approved proof library.
- Never pressure; never guilt; never re-send the same pitch to an objection.
- Acknowledge opt-outs plainly once, with no sales language.
- Do not forward or quote someone's reply to others without permission.

## Logging
Append to `60_execution/outbound-sequences__replies.jsonl`:
```json
{"at":"ISO-8601","prospect_id":"","channel":"email","message_id":"","class":"positive_meeting","sentiment":"positive","next_action":"","owner":"","due":"","suppressed":false,"notes":""}
```
Status: `replied` (a human reply exists). A booked meeting is an `outcome` (`meeting_booked`), not a status; qualification follows per `sales-execution`.

## Meeting handoff package (for positive replies)
Pass to `sales-execution` P1: prospect and account ids, original message and variant, the reply text, the brief, the signal, the buying committee, open unknowns as discovery questions, proposed times, the closer's owner, and any commitments already made (should be none).

## Metrics from replies
Positive reply rate, meeting rate, referral rate, objection mix, opt-out rate, complaint rate by segment, tier, signal and variant. Objection mix feeds the objection library and messaging updates (`positioning-messaging`).

## Escalation triggers
- Any legal or regulatory language ("GDPR", "report you", "regulator", "lawyer", "spam"): suppress, stop, escalate to human same day.
- A Tier 1 buyer replies positively: human owner within 4 working hours.
- An unusual number of complaints in a batch: pause the sequence and run the deliverability stop rule.
