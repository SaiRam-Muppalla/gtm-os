# Repurposing: one asset into many

Goal: one anchor produces a planned family of native derivatives across a 14-day sprint, each able to stand alone, each tracked with `parent_id`. Repurposing is the multiplier; copy-paste is not repurposing.

## 1. Choose anchors worth repurposing
Anchor types and typical yield (guide, not a rule):
| Anchor | Source of depth | Typical derivatives |
|---|---|---|
| Expert capture session (recorded talk) | Real opinion and stories | Article, 3 to 5 social posts, a clip set, newsletter, FAQ entries |
| Original data cut or study | Own data | Report, chart cards, one-chart posts, press note, sales slide, FAQ answers |
| Teardown or case (consented) | Real customer or public example | Carousel, short video, objection-handling email |
| Tool, calculator or template | Useful artifact | Landing page, walkthrough video, social demo, nurture email |
| Webinar or talk | Live Q&A | Clips, transcript article, Q&A post series, email recap |
Do not anchor on a thin idea. Minimum anchor test: it contains at least 5 distinct claims or insights, 1 evidence item and 1 true story or example.

## 2. Extraction sheet (build before deriving)
```markdown
# Extraction: <parent_id>
Core thesis (T-id): <...>
Distinct claims (numbered, each one sentence): 1..n
Evidence items (source, year, verified): ...
Quotable lines (verbatim from expert): ...
True stories or examples (expert-confirmed): ...
Objections raised and answers: ...
Visualisable data or process: ...
Questions this answers (natural language): ...
Terms defined: ...
```
Rule: derive only from the sheet. If a derivative needs a claim not on the sheet, add it with evidence first.

## 3. Map to channel-native derivatives
Rebuild the hook, structure, length and CTA for each channel; do not paste.
| Derivative | Native rules | Hand to |
|---|---|---|
| Long-form article or guide (web) | Answer-first sections, question headings, freshness date, internal links (see `ai-search-visibility.md`) | this skill |
| LinkedIn text post | One idea, a scroll-stopping first line from a real claim, reasons to forward, at most 3 hashtags | `linkedin-content-engine` |
| LinkedIn carousel (document) | Large type, few words per slide, one idea per slide, 1080 by 1350 | `linkedin-content-engine` |
| Newsletter section | Standalone value, one link, a reply prompt | `demand-generation` (nurture) |
| Short video or clip | Hook in first seconds, captions, one point | `linkedin-content-engine` or video skills |
| Podcast or guest-spot pitch | Thesis plus 3 talking points | this skill (approval before outreach) |
| Sales assets | One-pager, objection card, email snippet | `sales-execution` |
| Community answer | Direct answer to a real question first, no link-drop | this skill (follow community rules) |
| FAQ and glossary entries | Question headings, 30 to 80 word answers | this skill |
| Slide or webinar | One thesis per talk | this skill |

## 4. Sprint schedule (default)
Day 0 anchor + owned list; day 1 expert post; day 2 carousel or chart; day 4 community answer or newsletter; day 6 clip; day 8 objection piece; day 10 sales asset; day 12 recap or Q&A; day 14 metrics and learning. Spread derivatives so the same idea does not appear twice on one channel in one day, and never use the same format twice in a row on one account.

## 5. Rules
1. Each derivative states one idea and works without the anchor; link back only where natural.
2. Never repeat identical text across channels; change hook, example order and CTA.
3. Reuse evidence, not wording.
4. Keep claims identical in substance across derivatives; a corrected claim is corrected everywhere (use the claims table).
5. Credit sources and customers as agreed; consent for customer material.
6. Recycle evergreen winners: refresh the insight with a new hook, format or data after at least 90 days (default); do not re-post unchanged.
7. Track each derivative in `calendar.csv` with `parent_id`; measure parent and derivatives together (family performance) as well as individually.
8. Stop deriving from an anchor when the last 3 derivatives each earned below the account's median on the lead metric.

## 6. Output
`50_assets/content-thought-leadership__repurposing/<parent_id>.md` with the extraction sheet, a derivative table (id, channel, format, hook, date, owner, status), and the sprint log.

## 7. Failure modes
| Symptom | Cause | Recovery |
|---|---|---|
| Derivatives read like the article cut up | No per-channel rebuild | Rewrite hook and structure from the extraction sheet |
| Same claim worded differently, now inconsistent | No claims table | Reconcile to the table; correct all |
| Thin anchor gives 2 derivatives | Anchor fails minimum test | Deepen with expert session or data |
| Derivatives published before anchor approved | Missing dependency check | Block by `parent_id` status |
| Over-posting same topic | No spacing | Apply the sprint schedule and format rule |

## 8. AI prompt
```
Build a repurposing pack. Input: the approved anchor, its thesis brief and claims table. First write the extraction sheet using only content from the anchor. Then draft derivatives for the listed channels: each must have a new hook, native structure and length, one idea, and a CTA suited to the channel. Do not add facts that are not on the sheet. Output the derivative table and the drafts. Mark every draft status "drafted" and list claims used per draft. Do not publish or contact anyone.
```
