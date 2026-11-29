# Demand generation playbooks

Notion sources: MCK-PB-007 (predictable lead generation engine), MCK-WF-008 (demand planning), MCK-WF-009 (funnel design), MCK-AG-015 and AG-016 (agent methods). Upgraded with creation vs capture, signals and dark social, scoring, and capacity logic. Agent roles: `revops-analyst`, `gtm-strategist`, `copywriter`, `qa-red-team`; the sales leader and approver are human.

Contents: 1 Predictable engine build · 2 Target arithmetic worked method · 3 Channel fit and test plan · 4 Create-vs-capture plays · 5 Dark-social playbook · 6 Nurture design · 7 12-week plan builder · 8 Speed-to-lead and handoff · 9 Fix cycle · 10 Failure points

## 1. Predictable engine build (12 to 16 weeks)
Suitable: B2B with a defined sales process and measurable cycle; considered-purchase B2C. Not suitable: impulse purchases, or no follow-up process.
Prerequisites: working definition of lead, MQL, SQL; at least one channel or a budget to start; basic tracking; confirmed sales capacity; leadership buy-in for a multi-month build.

| Phase | Weeks | Owner role | Steps | Exit gate |
|---|---|---|---|---|
| 1 Diagnose and define | 1-2 | revops-analyst | Baseline (SKILL P1), audit (`audit.md`), tracking spec (P2), definitions and SLAs (P3), target model (P4) | Sales signs definitions; target model with ranges |
| 2 Strategy | 2-3 | gtm-strategist | Create vs capture split (P5), signal map (P6), channel fit scoring, scoring model v1 (P7) | Split justified; scoring reviewed by sales |
| 3 Design | 3-5 | copywriter, revops | 2 or 3 funnel specs, nurture tracks, 12-week plan, assets list | Funnels pass template checks; capacity respected |
| 4 Build and test | 5-6 | revops, ops | Forms, tracking, routing, alerts, dashboards; pre-launch test | Test lead traverses every stage; approvals logged |
| 5 Launch and hold | 7-12 | all | Launch with budget caps; weekly ops check; no strategic changes | Minimum 4 to 6 weeks of clean data per funnel |
| 6 Diagnose and fix | 13-16 | revops-analyst | Funnel diagnosis, one fix per funnel, re-measure | Decision per funnel: scale, fix, pause, stop |
Predictability (stable month-on-month volume within the client's own variance band) usually takes two to three fix cycles; do not promise a date. Stable means two consecutive periods within the band; then document the baseline and consider one more funnel.

## 2. Target arithmetic worked method (`[CODE]`)
Illustrative numbers (fictional "Fernbrook Ledger"; replace with client data):
1. Revenue target for the period R = 600,000; ACV = 20,000, so new customers = 30.
2. Win rate (opportunity to won) = 0.25, so opportunities = 120 and required pipeline value = 120 x 20,000 = 2,400,000 (the pipeline target is four times revenue; this is the coverage ratio 1 / win rate).
3. SQL to opportunity = 0.6, so SQLs = 200. SAL to SQL = 0.5, so SALs = 400. MQL to SAL = 0.8, so MQLs = 500. Lead to MQL = 0.3, so leads = about 1,667.
4. Period = 2 quarters = 26 weeks, so about 7.7 SQLs per week; check sales capacity (for example, 2 AEs each able to hold 6 first meetings a week = 12, so capacity is not binding).
5. Cost: allowable CAC = 9,000 (policy); SQL-to-customer = 30 / 200 = 0.15, so cost per SQL ceiling = 9,000 x 0.15 = 1,350. Marketing share of CAC set by the client.
6. Sensitivity: if the win rate is 0.20 instead of 0.25, required opportunities = 150. Show low, base, high.
7. Time lag: with a 90-day median cycle, leads created in weeks 14 to 26 will mostly close after the period; the period target depends on pipeline that already exists or is created in the first half. Flag this explicitly.
Source-note: the Notion example applies a 2 percent lead-to-customer rate to 100 customers to get 5,000 and calls them qualified leads; with that rate they are total leads. Keep stage rates tied to the stage they measure.

## 3. Channel fit and test plan
Score each channel 1 to 5: buyer intent match, ICP reach, cost efficiency at the client's scale, time to signal, team fit. Prioritize by combined score with a rationale, not by familiarity.

| Channel type | Job | Typical time to signal | Notes |
|---|---|---|---|
| Search (organic content, comparison pages, paid search) | Capture | Weeks (paid), months (organic) | Needs existing category demand |
| Founder and expert social presence | Create | Months | `linkedin-content-engine` executes |
| Communities, forums, newsletters, podcasts | Create | Weeks to months | Earned; follow rules |
| Events, webinars, workshops | Create then capture | Weeks | Strong for self-reported attribution |
| Partners and referrals | Create and capture | Months | `partner-channel-gtm` |
| Outbound to in-market accounts | Capture | Days to weeks | `outbound-sequences`, `linkedin-prospecting` |
| Review sites and marketplaces | Capture | Months | Reputation work |
| Paid social and retargeting | Create (reach) and capture (retarget) | Weeks | Needs `[APPROVAL]`; LinkedIn paid features are off by default |

Test card (one per test): hypothesis; channel; audience; offer; metric and minimum sample or duration (default 4 to 6 weeks); budget cap; kill criterion; decision rule (scale if above plan for two consecutive periods and quality holds; fix; pause; stop). Sequence tests so that each can be read separately: not two new channels in the same ICP segment in the same week.

## 4. Create-vs-capture plays
Creation plays (build future pipeline): founder POV series; original data study; community presence; a useful free tool; events and workshops; partner co-created content; customer education. Track: branded search trend, direct traffic trend, ICP engagement, inbound mentioning content, self-reported attribution, prompt-audit mentions.
Capture plays (harvest present intent): comparison and alternative pages; pricing context; demo and consult pages with short forms; retargeting of high-intent visitors; outbound to accounts with triggers; review profiles; email to engaged contacts.
Rules: every creation asset names the capture path it feeds; every capture asset states the creation source of its audience; do not gate creation assets that are meant to be shared; gate only assets with high stand-alone value and the right commitment match; keep one ungated version of each anchor.

## 5. Dark-social playbook
Observation: much sharing and decision-making happens in private spaces that referrers and last-click attribution do not see.
1. Add the free-text field "How did you hear about us?" to forms, demo bookings and discovery calls. Code answers into categories monthly (podcast, community, colleague, search, AI assistant, event, other).
2. Compare coded answers to CRM source; the gap measures hidden influence. Report both views.
3. Make assets shareable: a single quotable claim, a clean URL, a chart that stands alone, a summary someone can paste into a chat.
4. Be present where private recommendations originate: a few ICP communities with real contribution, podcasts, peer newsletters, partner webinars.
5. Equip customers and employees to share by making sharing easy and appropriate; no incentives that breach platform rules; no hidden promotion.
6. Do not penalise channels that influence but do not show in last-click: judge creation channels by leading indicators and cohort pipeline, not by CPL.

## 6. Nurture design
Method: one track per intent bucket; short; each message has one job.
| Track | Entry | Content | Length | Exit |
|---|---|---|---|---|
| Problem-aware | Content download, event attendance, low-score MQL | Diagnose the pain; a useful framework or checklist; a customer-language story | 4 to 6 touches over 3 to 4 weeks | Reply or higher intent signal moves to solution track |
| Solution-aware | Comparison view, guide use | Compare approaches fairly; proof; implementation realities | 4 to 6 touches over 3 weeks | Demo request or reply; else park |
| Evaluation-ready | Pricing view, demo no-show, stalled SQL | Objections, security, ROI worksheet, next-step offer | 3 to 5 touches over 2 weeks | Meeting booked or park |
Rules: plain-text, personal tone, one call to action; reasons to reply (a question); segment by persona; suppress current customers and open opportunities; unsubscribe honored immediately; re-entry only on a new signal; cap total emails per contact per week. Measure per track: reply rate, meeting rate, progression to the next track; open rate is unreliable and not used for decisions. Sending needs `[APPROVAL]`.

## 7. 12-week plan builder
1. Confirm 2 to 4 themes, each mapped to an awareness stage and a funnel.
2. Map themes to channels; add production list items with effort in days; compare to capacity.
3. Assign owner and cadence to each item; unassigned items are at risk.
4. Lay out weeks 1 to 12: no more than one major theme launch per channel per week; space items feeding the same capture mechanism so each gets a readable result; place events and launches first.
5. Define per theme: primary metric, checkpoint (week 6), underperformance threshold that triggers reallocation (default: below half of plan on the lead metric with at least 4 weeks of data).
6. Consolidate risks (capacity, missing owner, unmapped theme) for sign-off.

## 8. Speed-to-lead and handoff
- Measure first-touch time per lead (capture timestamp to first logged human touch); report median and the 90th percentile by tier, not only the mean.
- Alert on breach; reassign automatically after the escalation time.
- Handoff packet to sales: contact, score and reasons, signals with dates, pages and content consumed, form answers, self-reported attribution, ICP tier, suggested first message angle.
- SAL review weekly; every rejection reason-coded.
- If response time worsens, escalate to sales leadership before touching marketing; it is a common fixable cause of falling SQL rate (hypothesis, test with a before/after cohort).

## 9. Fix cycle
1. Run funnel diagnosis. 2. Choose the weakest stage by impact. 3. One change; write hypothesis, expected effect, measurement window, kill criterion. 4. Hold the rest constant. 5. Read after the window with intervals. 6. Keep, revert or iterate. 7. Log. Repeat monthly or every 6 weeks. After two stable periods, add one funnel.

## 10. Failure points
Too many funnels in cycle one; several simultaneous changes; reacting to one good or bad month; lead target ignoring sales capacity; measuring only top-of-funnel; gating everything; ignoring creation; no follow-up discipline; attribution disputes with no shared definitions; paid spend started before tracking works.
