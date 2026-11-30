# Quick-scan: 25 questions, about 20 minutes, all 10 departments

Load for QUICK-SCAN depth. It produces a provisional heatmap and 1–3 constraint candidates fast enough to open an engagement or triage an ambiguous ask. Results are always confidence Low until full mode verifies them.

## 1. Rules

1. Pre-fill first. Before asking anything, answer every question you can from the profile (`10_context/client-profile.md`), the data room and outside-in research (website, public LinkedIn pages, job ads, review sites; `[WEB_SEARCH]`, `[WEB_FETCH]`). Show each pre-filled observation with its source as evidence, but never as a recommended answer: diagnostic fact questions carry "Recommended: not sure". The client confirms or corrects with the "Name it" hook.
2. One round. Append unanswered questions to `00_engagement/question-queue.md`; the orchestrator sends one numbered message `[ASK]` merged with the lifecycle question round, within the intake cap of 10: the top items by impact times uncertainty that the profile does not answer. The rest are scored E0 "not asked" and listed in the data request. Live call: about 40 seconds per question, 2 minutes to open and 2 to close. Async: the same list as a form; the client replies with option numbers.
3. "All yes" never lifts a fact item above E0: only an answer with the hook filled is E2, a bare confirmation is E1 at most, and an unanswered item stays E0. Every question has an evidence hook ("Name it: …"). An answer with the hook filled is E2; an answer without it is E1 (`gtm-diagnostic/references/scoring-model.md` §2). A pasted or shared artifact plus a dated use is E3.
4. Score each answer `min(option, cap)`. Keep the uncapped option as `claimed_level`.
5. Do not debate answers during the scan. Note contradictions and move on; they become "claims to verify".
6. Never contact anyone other than the client contact who asked for the scan.

## 2. Question bank

Options are the 0–4 anchors. "Window" means the refresh window in `gtm-diagnostic/references/scoring-model.md` §1.

**QS-01 · 01 Strategy · Written GTM strategy.** Which best describes your GTM strategy?
0 none written · 1 in founders' heads or scattered slides; people describe it differently · 2 written, but outside its window or not used to decide · 3 current, owned, and this quarter's activities trace to it · 4 as 3, and quarterly reviews have changed choices based on results.
Name it: document title and last review date.

**QS-02 · 01 Strategy · Targets.** How are your revenue and pipeline targets set?
0 no targets · 1 general ambitions · 2 numeric targets, not derived from a revenue goal · 3 derived from the revenue goal through funnel maths, with an owner · 4 as 3, and forecast versus actual is tracked and the maths recalibrated.
Name it: the current target and how it was derived.

**QS-03 · 01 Strategy · Priorities and budget.** How is GTM budget allocated?
0 no budget or plan · 1 by habit or last year's split · 2 a budget document not tied to priorities · 3 by priority and expected return, reviewed in-period · 4 as 3, with documented reallocations made from results.
Name it: the last reallocation and its reason.

**QS-04 · 02 Market · Market sizing.** What do you know about market size?
0 nothing · 1 a quoted or inherited figure · 2 sized once with a method, outside its window · 3 current bottom-up sizing with documented assumptions, used in a decision · 4 as 3, refreshed on cadence and checked against actual win data.
Name it: the figure, method and date.

**QS-05 · 02 Market · Competitive intelligence.** How do you track competitors?
0 we don't · 1 sales anecdotes · 2 a list or benchmark exists but is stale · 3 owned, refreshed on cadence, claims separated from verified facts, used in pricing or positioning · 4 as 3, with win/loss data feeding updates.
Name it: your top three competitors and where the benchmark lives.

**QS-06 · 03 Customer · ICP.** Which describes your ideal customer profile?
0 none · 1 informal ("anyone in X") · 2 written, not checked against won, lost or churned accounts · 3 validated against those accounts and used to qualify leads · 4 as 3, and ICP fit is shown in data to predict win rate or retention.
Name it: the ICP document and the accounts it was checked against.

**QS-07 · 03 Customer · Customer evidence.** How do you learn from customers?
0 no interviews or call reviews · 1 occasional calls; notes not analyzed · 2 analyzed once · 3 a regular cadence of interviews or call reviews with synthesized jobs, pains and triggers · 4 as 3, feeding messaging and roadmap decisions on record.
Name it: the date of the last synthesis and how many conversations it covered.

**QS-08 · 03 Customer · Buying committee.** How well do you know who buys?
0 unknown · 1 the buyer's title only · 2 personas written from assumption · 3 evidence-based roles (champion, economic buyer, blockers) used in sales and messaging · 4 as 3, tracked per deal stage.
Name it: the roles in your last three won deals.

**QS-09 · 04 Positioning · Clarity and differentiation.** How distinct is your positioning?
0 none stated · 1 everyone describes it differently · 2 a written statement where a competitor's name could be swapped in · 3 distinct, backed by proof, consistent across site, deck and sales talk · 4 as 3, and tracked (for example win rate against named competitors) and reviewed.
Name it: the positioning statement and one proof point.

**QS-10 · 04 Positioning · Messaging consistency.** How consistent is your messaging?
0 none · 1 everyone writes their own pitch · 2 a messaging document, partly used · 3 a messaging architecture used across all key assets and by sales · 4 as 3, with message tests driving refreshes.
Name it: the messaging document and the last asset updated from it.

**QS-11 · 05 Content · Strategy and cadence.** How does content get made?
0 no content · 1 sporadic · 2 pillars defined, cadence uneven · 3 pillars tied to the ICP, steady cadence, a calendar and an owner · 4 as 3, with performance-driven pruning and repurposing.
Name it: the pillars and last month's post count.

**QS-12 · 05 Content · Point of view and authority.** Does anyone publish a distinct point of view?
0 no · 1 generic content only · 2 a point of view drafted but not visible · 3 named experts publish it regularly and outsiders reference it · 4 as 3, with authority signals tracked (inbound mentions, invitations, sourced pipeline).
Name it: the author(s) and the last external reference.

**QS-13 · 06 Demand · Lead definitions and handoff.** How are leads defined and handed to sales?
0 no definitions · 1 informal judgment · 2 MQL/SQL defined but not shared or used by sales · 3 shared definitions and a handoff SLA that is tracked · 4 as 3, with sales feedback updating the scoring.
Name it: the definitions and the SLA.

**QS-14 · 06 Demand · Channel mix.** Where does pipeline come from?
0 no repeatable source · 1 founder network or referrals only · 2 several channels, chosen by habit · 3 channels chosen on evidence and tracked by cost per qualified opportunity · 4 as 3, with reallocation each period from results.
Name it: last quarter's top two sources and their qualified-opportunity counts.

**QS-15 · 06 Demand · Outbound and account-based motion.** How do you reach accounts directly?
0 we don't · 1 the founder sends ad hoc messages · 2 sequences exist, no targeting rules · 3 tiered ICP accounts, researched, sequenced, measured by reply, meeting and opportunity rates · 4 as 3, with a regular test cadence on lists and messages.
Name it: the sequence in use and last month's meetings booked from it.

**QS-16 · 07 Campaigns · Campaign process.** How are campaigns planned?
0 no campaigns · 1 each one differently · 2 a template, used sometimes · 3 a standard plan: objective before channels, one owner, backward timeline, measured · 4 as 3, with post-campaign reviews changing the next plan.
Name it: the last campaign and its objective.

**QS-17 · 07 Campaigns · Experimentation.** How do you test?
0 no tests · 1 changes without tests · 2 tests run, decision rules set after results · 3 hypotheses and decision rules set before launch, with an experiment log · 4 as 3, and the log is reused and test outcomes tracked over time.
Name it: the last test, its decision rule and result.

**QS-18 · 08 Conversion · Funnel stage conversion.** What do you know about stage-by-stage conversion?
0 unknown · 1 top-line only · 2 stage rates known, not reviewed · 3 stage rates reviewed on cadence, with a prioritized fix backlog · 4 as 3, and tests move them while a quality guardrail is watched.
Name it: your weakest stage and its rate (self-reported).

**QS-19 · 08 Conversion · Sales process and qualification.** How are opportunities run?
0 no process · 1 founder-led on intuition · 2 defined stages and a qualification framework, used inconsistently · 3 qualification (for example MEDDPICC) on every opportunity, with stage exit criteria · 4 as 3, with win/loss reviews updating the process.
Name it: the framework and the last win/loss review date.

**QS-20 · 08 Conversion · Retention and expansion.** How do you manage retention?
0 not tracked · 1 known anecdotally · 2 measured in aggregate · 3 by cohort and acquisition source, with lifecycle triggers and an at-risk routine · 4 as 3, and lifetime value by segment shapes acquisition targeting.
Name it: the retention figure, its period and source (self-reported).

**QS-21 · 09 Analytics · KPI definitions.** How are KPIs defined?
0 none · 1 they vary by report · 2 a KPI list with partial definitions · 3 a KPI tree linked to revenue, one definition each · 4 as 3, with governed definitions and a change log.
Name it: where the definitions live.

**QS-22 · 09 Analytics · Attribution and ROI.** How do you judge channel return?
0 no view · 1 platform-reported numbers · 2 a chosen model; spend not reconciled to invoices · 3 reconciled spend; CAC and payback by channel on fully loaded cost; model chosen deliberately · 4 as 3, plus incrementality tests such as holdouts.
Name it: last quarter's CAC and what cost it includes (self-reported).

**QS-23 · 09 Analytics · Reporting cadence and trust.** How does leadership get GTM numbers?
0 it doesn't · 1 on request · 2 regularly, but slow, manual or distrusted · 3 a fixed cadence, trusted, used in decisions · 4 as 3, with forecast ranges and tracked forecast accuracy.
Name it: the report, its cadence and days from period close to delivery.

**QS-24 · 10 Operations · Process and ownership.** How does GTM work get requested, owned and approved?
0 no process · 1 informal intake; depends on who is involved · 2 some documented processes, often bypassed · 3 one intake point, documented core processes, one accountable owner per activity, a clear approval path · 4 as 3, and recurring problems are fixed through root-cause analysis.
Name it: the intake point and one problem that recurred this quarter.

**QS-25 · 10 Operations · Tools, data and scaling readiness.** How ready are systems and team for growth?
0 no shared systems · 1 tool sprawl and manual copying · 2 tools mapped, partly integrated · 3 one source of truth for pipeline and work; integrated tools; onboarding documentation; automation with human approval gates and logs · 4 as 3, plus a capacity model reviewed before growth events.
Name it: the system of record and the tool count.

## 3. Scoring and output

1. Department score = mean of its questions' assessed scores (`gtm-diagnostic/references/scoring-model.md` §6 floor rule applies: `D = min(mean, weakest + 1.0)`). Confidence: Low for every department.
2. Run `gtm-diagnostic/references/heatmap-and-prioritization.md` §3–5 on these scores to produce the provisional heatmap and up to 3 constraint candidates.
3. Write `30_analysis/gtm-diagnostic__quick-scan.md`:

```
# Quick-scan: <client> (<date>) — provisional, self-reported, confidence Low
Governing thought: <1–2 sentences naming the likely constraint and the next step>
| Dept | Q-ids | Answers (claimed → assessed) | D | Band | Target | Gap | W | CS |
Constraint candidates: 1) ... 2) ... 3) ...
Claims to verify: <QS-id: claim, evidence needed>
Recommended full-mode scope: <departments; default the candidates plus 09>
Data request: <numbered list of artifacts, each tied to a QS-id>
Time spent: <minutes>; questions pre-filled: <n>/25
```

4. Recommend full mode for the constraint candidates and 09 (default), unless the charter already scopes something else.

## 4. Failure modes

| Symptom | Likely cause | Recovery |
|---|---|---|
| Scan takes over 40 minutes | Debating answers; not pre-filling | Pre-fill from sources; park debates as claims to verify. |
| Client answers "3" to everything | Social desirability; no evidence hook | Ask the "Name it" hook; cap by grade. |
| Quick-scan reported as a certified audit | Labels dropped | Keep "provisional, self-reported, confidence Low" in the title and readout. |
| Questions the profile already answers | Pre-fill skipped | Re-run step 1; never ask the client what the data room holds. |
