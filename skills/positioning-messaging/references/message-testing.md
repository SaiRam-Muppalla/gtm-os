# Message testing

Use in P9. Principle: a message is a hypothesis; test comprehension and belief before testing preference, and test on the real audience. Frameworks: `gtm-frameworks/references/experiment-design.md`. Sending, publishing and ad spend need `[APPROVAL]`; platform rules in `gtm-os/references/protocols/platform-safety.md` apply. Numbers below are defaults, marked `(default)`; override with power calculations from experiment-design when volume allows.

## 1. Choose the test
| Question | Test | Audience | Cost | Output |
|---|---|---|---|---|
| Do people understand what we do and for whom? | 5-second test | Target buyers who have not seen the brand | Low | Recall and comprehension scores |
| Do they believe it? | Claim believability test | Target buyers | Low | Believability and proof gaps |
| Which angle gets responses? | A/B on outbound | Approved prospect list | Medium | Reply and positive-reply counts |
| Which claim earns clicks and qualified leads? | A/B on ads or landing page | Paid or owned traffic | Medium to high | CTR, qualified conversion |
| What language wins and loses deals? | Win/loss language analysis | Closed deals | Low | Phrase and objection log |
| Is the whole story coherent? | Message walkthrough with 3 to 5 buyers | Target buyers | Medium | Objections raised unprompted |

## 2. 5-second test
1. Show the homepage hero, deck slide 1 or ad for 5 seconds. Then hide it.
2. Ask in order: "What does this company do?", "Who is it for?", "What is different about it?", "What do you remember?"
3. Recruit at least 8 respondents per segment who match the ICP (default; a friends-and-family panel is not valid). Use a human panel or the client's network via an approved channel.
4. Score each answer 0 (wrong), 1 (partial), 2 (correct) against the intended meaning, using two independent scorers.
5. Pass rule (default): average at least 1.5 on "what" and "who", and at least half of respondents name the intended difference. Fail on "who" means the segment is not visible; fail on "different" means the pillar is buried.
6. Log verbatim answers (no names) and the language respondents use; feed them to the language bank.

## 3. Claim believability test
1. Show one claim plus its proof. Ask: "How believable is this?" (1 to 5), "What would make you doubt it?", "What proof would you want?"
2. Any claim with average below 3.5 (default) or repeated doubt themes is set to `exception: on_hold` until proof is added.
3. Record doubts as objections in the matrix.

## 4. A/B on outbound
Applies to cold or warm outreach sent by `outbound-sequences` after approval.
1. One variable per test: angle (pain-led vs outcome-led vs switching-led), first line, or call to action. Hold segment, persona, channel, send time and length constant.
2. Randomize assignment from one qualified list (same ICP tier). Avoid reusing contacts across tests within 30 days (default).
3. Minimum sample: 100 sends per variant (default floor); below that report direction only and do not declare a winner. For lists under 200, run sequential rounds and pool, or use qualitative reading of replies.
4. Primary metric: positive-reply rate (replies that continue the conversation), not opens. Secondary: meeting booked, negative-reply rate, unsubscribe or complaint count. Opens are unreliable on modern mail clients; do not use them as a decision metric.
5. Decision rule written before sending: for example "ship variant B if its positive-reply count exceeds A by the margin set in the test plan and negative replies are not higher". Use the interval method in experiment-design.
6. Guardrails: stop a variant if complaints or platform warnings appear. Never evade rate limits; keep daily volumes within `platform-safety.md`.
7. Log each send in the append-only `60_execution/` outreach log (`gtm-os/references/schemas/outreach-log.schema.json`). Status words: prepared, approved, sent, replied. Never report "sent" until the platform confirms.

## 5. A/B on ads and landing pages
1. Test claims, not colors: one pillar per variant; same offer, audience and budget.
2. Set budget and duration up front; spend needs `[APPROVAL]`; paid-tier features need a second separate confirmation.
3. Metrics in order: qualified conversion (matches ICP), cost per qualified conversion, click-through rate. A claim that gets clicks from non-ICP traffic is a loss.
4. Do not stop early on the first good day; run to the planned duration or sample unless a guardrail triggers.
5. Record variants, spend, impressions, clicks, conversions, qualified conversions with source and date.

## 6. Win/loss language analysis
1. Capture, within 48 hours of each closed deal: alternative chosen, the buyer's deciding reason in their words, the objection that nearly stopped them, the message they quote back, a message that confused or failed.
2. Code monthly: reasons, phrases, objections. Count by frequency.
3. Minimum 10 outcomes (default) before conclusions; otherwise label `thin`.
4. Map to the matrix: pillars cited by winners, objections cited by losers. Retire or rework claims that appear in losses and never in wins.

## 7. LLM-simulated panels
An LLM role-playing buyers can pre-screen wording for clarity and obvious objections. It cannot show that real buyers will understand, believe or respond. Label every such result "simulated pre-screen" and never use it as evidence or in client claims about performance.

## 8. Test plan template
```
Test ID: MT-<nn>
Hypothesis (falsifiable):
Pillar and persona:
Variants (one variable): A= / B=
Audience and source (list, panel, traffic):
Sample and minimum per variant:
Primary metric / secondary / guardrails:
Decision rule (written before launch):
Approvals needed and status:
Start / end:
Result (counts):
Verdict: ship | revise | reject | no decision
Ledger and matrix updates:
Next test:
```
## 9. Reading results
- No decision is a valid result; say so and plan the next round.
- Compare counts with the decision rule, not impressions.
- A winning variant that beats another only on a weak segment is segment-specific; record the segment.
- Re-test a winner once before making it the default (default).
