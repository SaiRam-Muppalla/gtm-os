# Voice-of-customer mining from public sources

Use in P3. Goal: verbatim language, triggers, struggles, workarounds, objections and switching reasons that feed ICP, personas, JTBD and messaging. Read `gtm-os/references/protocols/platform-safety.md` first. Public pages only. No logins, no CAPTCHA or rate-limit bypass, no scraping beyond a site's terms; if a source needs login, stop and request approval.

## 1. Source map
| Source type | Yields | Bias to state in the report |
|---|---|---|
| Public software and service review sites (category review platforms, marketplaces, app stores) | Reasons for choice and churn, missing features, comparisons | Skews to extremes; vendors solicit reviews |
| Public forums and Q&A threads, subreddits, public community boards | Raw struggle language, workarounds, "what do you use for X" threads | Skews to enthusiasts and complainers |
| Public video and podcast comments and transcripts | Vocabulary, objections to alternatives | Entertainment skew |
| Job posts for the target roles | Responsibilities, tools, pain verbs, metrics the role owns, committee shape | Employer language, not user language |
| Competitor case studies and testimonials | Claimed outcomes and customer titles | Curated; use for claims map, not for pain |
| Support docs, public tickets and changelogs of alternatives | Gaps and recurring problems | Product view |
| The client's own call transcripts, tickets, NPS free text | Highest-fit language | Supplied by the client; handle as private data |
Use at least 4 types. Report the source mix.

## 2. Query design
1. List the job in plain words (from P1 and any JTBD), the category name, 3 named alternatives, and "do nothing" phrases ("spreadsheet", "manual", "in-house").
2. Start with one simple query per source ("<alternative> alternatives", "<job> how do you handle", "<tool> problems"). Do not chain long boolean strings: they return little.
3. Widen or narrow one term at a time. Record every query and its yield in the log so failed queries are not repeated.
4. For job posts: search the target title plus the category; capture responsibilities and tools; note seniority and company type.

## 3. Capture schema (one JSON object per line)
```json
{"id":"V-0001","source_type":"review|forum|video-comment|job-post|case-study|support|client-transcript",
 "url":"","date":"YYYY-MM-DD","segment_guess":"","role_guess":"",
 "quote":"exact text, max 400 chars","rating_or_context":"",
 "codes":{"trigger":"","struggle":"","workaround":"","desired_outcome":"","objection":"","alternative":"","switch_reason":"","vocabulary":[]},
 "verified_exact":true}
```
Rules: quote is an exact substring of the saved page text; keep the original spelling; no names, handles or emails; one idea per item; save the fetched page text or a hash so the check can be re-run.

## 4. Coding and saturation
- Codebook: trigger (what changed), struggle (what hurts), workaround, desired outcome (progress wanted), objection (reason not to buy), alternative, switch reason (push, pull, anxiety, habit), vocabulary (distinct terms).
- Saturation default: stop when the last 20 items add no new code, or at 150 items per segment.
- Recency default: last 24 months; flag older items as stale.
- Dedupe: same author posting the same text in multiple places counts once; near-duplicate marketing copy is excluded.

## 5. Synthesis outputs
`voc-synthesis.md` sections:
1. Source mix and coverage; bias note.
2. Language bank: top 20 customer phrases with counts and example IDs, plus the company terms that customers never use.
3. Triggers ranked by count, each with a detection signal if observable.
4. Struggles and workarounds ranked by frequency and intensity.
5. Objections and anxieties ranked, each with item IDs.
6. Alternatives and switching reasons (push, pull, anxiety, habit).
7. Role and committee clues from job posts.
8. Hypotheses to test in interviews, and gaps.
Label each finding `k items / n sources`; findings with fewer than 3 independent items are `single-source`.

## 6. Use and limits
- Use the vocabulary in headlines and subject lines; do not attribute exact quotes in external copy and do not publish identifiable quotes without written permission.
- Paraphrasing is allowed in copy; not allowed in the evidence file.
- Reviews of a competitor describe that product's gaps; do not state them as facts about the competitor in outward copy (see claim rules in `positioning-messaging`).
- Disclose to the client that public evidence under-represents quiet satisfied buyers; plan interviews for them.
- Refresh monthly: collect only items newer than the last run; log new codes.

## 7. Verification (CODE)
Run after capture: for each item, confirm `quote` occurs in the saved text; set `verified_exact`; delete items that fail; record the pass count. Report "n verified of N captured".
