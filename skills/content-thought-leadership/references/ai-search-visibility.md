# AI search visibility (GEO / AEO)

Goal: make the client's pages retrievable, extractable and credibly attributed when AI answer engines (Google AI Overviews and AI Mode, ChatGPT search, Perplexity, Claude and others) answer ICP questions. Treat this as good SEO and clear writing plus earned mentions, not a separate trick.

## 1. Verified facts (checked in this build session; re-verify before relying on them)
| Fact | Source | Date seen |
|---|---|---|
| Google: structured data is not required for generative AI search, and there is no special schema.org markup to add. Keeping structured data still helps rich-result eligibility. | Google Search Central, "Optimizing your website for generative AI features on Google Search" (last updated 2026-07-10) | 2026-11-29 |
| Google: no requirement to break content into tiny pieces for AI; no ideal page length; do not write differently just for AI. | Same page | 2026-11-29 |
| Google: no new machine-readable files, AI text files or special markup are needed for Google Search; llms.txt neither helps nor harms Google visibility. | Same page | 2026-11-29 |
| Google: to appear in AI features a page must be indexed and eligible to show with a snippet; there are no additional technical requirements. | Google Search Central, "AI features and your website" (last updated 2025-12-10) | 2026-11-29 |
| Google: Search Console has a Generative AI performance report; AI Overviews and AI Mode traffic is also part of overall Web search traffic. No third-party tool has access to Google's internal ranking or AI systems. | Same pages | 2026-11-29 |
| OpenAI: OAI-SearchBot surfaces sites in ChatGPT search; sites opted out of it are not shown in ChatGPT search answers. GPTBot is for training and is a separate setting. ChatGPT-User is user-initiated fetching and does not decide search inclusion. Allow OAI-SearchBot (and its published IP ranges) to be eligible. | OpenAI crawler documentation (developers.openai.com/docs/gptbot) | 2026-11-29 |
Anything not in this table is Unknown unless you verify it with `[WEB_SEARCH]` or `[WEB_FETCH]` in the current session and add the source and date.

## 2. Triage of the founder-reviewed LinkedIn guide
The guide's statistics are Unknown; do not repeat any number from it. Its practices triage as follows.
| Guide practice | Status | Action |
|---|---|---|
| Short declarative sentences | Good writing; consistent with Google's advice to write for readers | Apply to all assets |
| Headings written as questions or direct answers | Reasonable and reader-friendly; not a Google requirement | Apply to FAQ and explainer pages where a heading is the real question; do not force every heading |
| 30 to 80 word direct answer at the start of each section | Reader-friendly "answer first"; the exact range is a heuristic, not a verified rule | Apply as default `(default)`; test; never pad or truncate to hit the count |
| Lists and tables | Helps scanning and extraction; low cost | Use where content is a real list or comparison |
| Visible freshness dates | Plausible for users and retrieval; Google guidance on dates not verified here | Show "Last updated" only when substance changed; never fake dates |
| Schema (FAQPage, Article, Organization with sameAs, VideoObject) | Google says not required for AI features. Article and Organization markup remain valid general SEO hygiene; Google has limited FAQ rich results in the past, so verify current eligibility before expecting a rich result | Low-cost hygiene: implement Organization and Article accurately; add FAQPage or VideoObject only if the visible page matches; do not expect an AI citation lift; label as hypothesis for non-Google engines |
| Natural-language URLs and metadata | Good practice | Apply |
| Alt text and transcripts | Accessibility plus text availability for any retriever | Apply |
| Hub-and-spoke internal linking | Standard SEO and topical structure | Apply to pillars (hub = pillar page, spokes = anchors and FAQs) |
Rule: do not claim structured data or answer blocks "get you cited". State only: they make the page clear and eligible; citation depends on relevance, authority and what other sources say about you.

## 3. Operating model (four levers, hypotheses labelled)
1. Retrievable: pages crawlable, indexable, fast, text present in rendered HTML (not only behind scripts or images), no accidental blocks of search crawlers.
2. Extractable: answer-first sections, definitions, steps, comparisons in lists or tables, one idea per section, no filler.
3. Entity-clear: the brand, people and products are named consistently; About, author and Organization pages state who and what; `sameAs` links to real profiles; claims match across the web.
4. Corroborated: other credible sources describe the brand accurately (reviews, community threads, industry publications, partner pages, original data that others cite). Earned and third-party mentions likely matter at least as much as owned pages (hypothesis: verify per engine with the prompt audit).

## 4. Procedure
1. **Crawl and access check** `[WEB_FETCH]`/`[BROWSER]`: robots.txt, meta robots, canonical, status codes, rendered text. Check that search-oriented crawlers (for example OAI-SearchBot) are not blocked unintentionally. Separate decisions: allowing search access and allowing training are different settings; ask the client before changing either (`[APPROVAL]`, production change). Confirm other engines' crawler names from their own documentation before editing rules.
2. **Page selection:** top 10 pages by business value (pillar hubs, comparison, pricing context, FAQs, definitions, data studies).
3. **Extractability audit** per page, 0 or 1 each, record in a table:
   - Title and H1 state the topic in natural language.
   - Each section opens with a direct answer (default 30 to 80 words) before nuance.
   - Headings match real questions where appropriate.
   - Lists or tables for sequences and comparisons.
   - Definitions for terms the ICP uses; a short summary at top.
   - Specific claims carry source and year; own data labelled with method.
   - Visible author, role and last-updated date, accurate.
   - Internal links to hub and related spokes; descriptive anchor text.
   - Images have alt text; video has transcript; PDF content also exists as HTML.
   - Markup (if used) matches visible text and validates.
4. **Entity audit:** how name, description and category read across site, LinkedIn page, directories, review sites, Wikipedia or Wikidata where eligible (never create promotional entries), podcast and partner bios. Fix inconsistencies the client controls.
5. **Prompt-based visibility audit** (manual first; the founder's rule is evidence over appearance):
   - Build 20 prompts from real ICP questions (from the pain map, sales calls, community threads): 5 problem questions, 5 category or "best tool" questions, 5 comparison questions, 5 how-to questions.
   - For each target engine run each prompt 3 times at different times; record engine, mode, logged-in state, date, answer text, sources cited, whether the brand is mentioned, correctly described, recommended, or absent, and which competitors appear.
   - Report presence as counts out of runs with the sample size; call it a sample, not "share of voice"; never fabricate an index.
   - Note the source types engines cite (community threads, review sites, publications, vendor pages) to plan earned-mention work.
6. **Fix plan:** rank by effort and expected effect: access blocks, then answer-first rewrites of high-value pages, then entity fixes, then new assets to fill citation gaps (original data, definitive explainers, comparison pages written fairly), then earned-mention outreach (approval required).
7. **Authentic community and earned plays:** answer real questions in communities the ICP uses, disclose affiliation, follow rules; contribute data and quotes to journalists and newsletters (approval). No astroturfing, fake reviews, hidden self-promotion or mass-generated pages.
8. **Measure:** Search Console Generative AI performance report and Web performance data for Google; referral traffic from AI engines in analytics; self-reported attribution ("how did you hear about us" free text); re-run the prompt audit monthly at first, then quarterly; compare to the first audit only. Large swings between runs are normal; do not over-read a single run.
9. **Refresh:** update anchors when facts change; change the visible date only for substantive edits.
Artifacts: `30_analysis/content-thought-leadership__geo-audit.md` (access results, page table, entity table, prompt log), `40_strategy/content-thought-leadership__geo-plan.md` (ranked fixes, owners, dates).

## 5. Answer-first section pattern
```markdown
## <Question or direct-answer heading>
<30 to 80 word direct answer: the claim, the key condition, the number or step if any. Specific, no preamble.>
<Optional: supporting list or table.>
<Evidence line: source, year.>
<Nuance or exception in 1 to 3 sentences.>
```
Rules: one idea per section; define terms on first use; use the ICP's words; no keyword stuffing; do not split a coherent argument into fragments only to look extractable.

## 6. Schema notes (hygiene, not a promise)
- Organization: name, URL, logo, `sameAs` to profiles the brand actually controls.
- Article: headline, author (Person), datePublished, dateModified (true values), publisher.
- FAQPage: only for questions and answers visible on the page; check current Google eligibility for FAQ rich results first.
- VideoObject: for hosted videos with real name, description, thumbnail, upload date.
- Validate with a structured-data testing tool; markup must match visible content. Production changes need `[APPROVAL]`.

## 7. llms.txt
Google states it does not use llms.txt and it neither helps nor harms Google visibility. Whether other engines use it is Unknown here. Treat as optional, low-cost, no expected lift; do not promise a benefit.

## 8. Failure modes
| Symptom | Cause | Recovery |
|---|---|---|
| Client promised "citations in ChatGPT" | Overclaim | State levers and uncertainty; measure by prompt audit |
| Pages rewritten into fragments | Misreading "chunking" advice | Revert to coherent sections; answer-first only |
| Schema added, nothing changed | Expecting markup to drive citations | Keep as hygiene; focus on access, content, mentions |
| Visibility numbers presented as precise | Single run, tiny sample | Report n, repeat, label as sample |
| Fake freshness dates | Gaming | Date only substantive edits |
| Training bots blocked and search bots blocked together | Rules lumped | Separate rules; confirm with client; verify docs |
| Fake reviews or hidden self-promotion suggested | Astroturfing | Refuse; use disclosed participation |

## 9. AI prompt
```
Run an AI-search visibility audit for <client>. Follow content-thought-leadership/references/ai-search-visibility.md. First re-verify the facts in section 1 with web fetch and update dates; mark unverified claims as such. Check crawl access, audit the top 10 pages with the extractability checklist, audit entity consistency, build a 20-prompt set from real ICP questions, run it 3 times per engine where you have access, and log engine, date, answer, cited sources, brand presence and accuracy. Report counts with sample sizes. Produce a ranked fix plan. Do not change any live asset; do not invent metrics.
```
