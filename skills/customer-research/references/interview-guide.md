# Customer interview guide

Use in P4. Method family: switch interviews and JTBD timeline interviews as practiced by JTBD researchers; adapt, do not cite as a McKinsey method. Source lineage: MCK-AG-009, MCK-FR-013. Humans (or the client) conduct interviews unless the client has approved an agent-run channel; the agent prepares, analyzes and never contacts anyone without `[APPROVAL]`.

## 1. Choose who to interview
| Group | Why | Default count per priority segment |
|---|---|---|
| Recent buyers, best-fit | Triggers, decision criteria, alternatives | 3 |
| Recent buyers, poor-fit or churned | Disqualifiers, expectations gap | 2-3 |
| Lost deals (chose a competitor or nothing) | Win/loss language, objections | 2-3 |
| Committee roles beyond the champion (finance, technical, user) | Role-level objections | 1 each if reachable |
Recency rule (default): purchase or cancellation within the last 180 days; older memories are reconstruction. Stop at saturation or 12 per segment.

## 2. Recruiting and consent
1. Source candidates from CRM. Exclude people in active disputes or renewals unless the client owner approves.
2. Screener: role in decision, purchase or switch date, alternatives considered, willingness to be recorded.
3. Consent script (read aloud): purpose, recording, storage, who sees it, quotes are anonymized, right to skip or stop. Record consent in the log.
4. Incentive or payment: needs approval and a budget line; never promise outcomes.
5. `[APPROVAL]` before any invitation is sent. Draft invites; the client sends.

## 3. Guide (45 minutes)
Open: "Tell me about the last time you looked for a way to handle <job area>." Do not name the product until the interviewee does.
| Block | Minutes | Questions (ask in this order; follow the timeline, not the script) |
|---|---|---|
| Context | 5 | Role, team, what the work looks like; what they own |
| First thought | 8 | When did you first think something had to change? What was happening that day? What did you do about it? |
| Passive looking | 7 | What did you try or notice before actively shopping? Which options did you see? Where? |
| Active looking | 8 | Who else was involved? What did each person need to see? What did you compare? What almost stopped you? |
| Decision | 7 | What tipped it? What would have made you pick another? Who signed off and what did they ask? |
| After | 7 | What changed after? What is still not solved? What are you doing instead for that? |
| Close | 3 | What did I not ask that I should have? Who else should I talk to? |
Probes: "Tell me more", "What happened next?", "What did that look like?", "How did you feel about it?", "What did it cost you?" Silence after an answer for 3 seconds before the next question.

## 4. Four forces coding
For each switch record: **push** (what is wrong with the old way), **pull** (what attracts to the new), **anxiety** (fears about the new), **habit** (inertia and attachment to the old). A strong switch story names all four. Missing anxiety usually means the interview stayed at the surface; probe for it.

## 5. Forbidden questions
- "Would you buy..." and "How much would you pay for..." (hypotheticals).
- "Do you like..." and "Wouldn't you say..." (leading).
- "Why" chains that invite rationalization; ask "what happened" instead.
- Feature walkthroughs before the story is told.

## 6. Analysis pipeline (EXECUTE)
1. Save transcripts as text; segment into turns with IDs `<interview>-T<nn>`. If audio only, `[APPROVAL]` plus a transcription tool; record the tool used and check names are removed.
2. Code each transcript with the codebook: trigger, struggle, old way, push, pull, anxiety, habit, alternative, decision criterion, objection, outcome, vocabulary.
3. Run two coding passes with different sub-agents; compare; reconcile; record the number of disagreements and how they were resolved.
4. Build themes: frequency = sources raising the theme out of sources analyzed; intensity 1 to 3; a theme needs at least 2 sources to be called a pattern, otherwise `single-source`.
5. Verify quotes by exact string match with `[CODE]`; delete any failure.
6. Hypothesis check per theme (confirmed, partial, contradicted). Report contradictions first.
7. Write the findings file:
```
Sources: N (segments, roles, dates)
Question answered: <text>
Themes: | theme | k of N | intensity | quotes (turn IDs) | segment skew |
Forces summary: push / pull / anxiety / habit, with k of N each
Language gaps: | customer phrase | our term | note |
Hypothesis check: | hypothesis | verdict | evidence |
Open questions and next interviews:
Limits: sample size, recruiting bias, recency
```

## 7. AI-era rules
- LLM summaries are drafts; the quote check and the two-pass comparison are the control.
- Never feed transcripts containing personal data to tools the client has not approved.
- Synthetic interviewees (an LLM role-playing a buyer) may be used to rehearse a guide; their output is never evidence and is never cited in findings.
- Keep raw transcripts in `10_context/inputs/` with access limited to the engagement.
