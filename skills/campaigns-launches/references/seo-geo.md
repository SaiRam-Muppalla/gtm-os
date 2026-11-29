# SEO and AI-search (GEO) roadmap

Load at P5. Sources of rules: the source SEO agent (three lenses: technical, content, authority) and workflow, upgraded with AI-search practice. Verified in this session (2026-11-29): Google's published guidance on generative AI features in Search says the same SEO best practices continue to apply; no special markup, AI text file or llms.txt is needed for Google Search; pages must be indexed and snippet-eligible; use original, non-commodity content with clear structure; structured data is optional for AI features but still useful for rich results; the Search Console generative AI performance report exists; and it advises against rewriting or chunking content solely for AI, creating many query-variant pages, or seeking inauthentic mentions (source: developers.google.com/search/docs/fundamentals/ai-optimization-guide, re-verify before use). Other engines differ; test by observation, not assumption.

## Rules
1. Never invent volume, rank, traffic, referring-domain counts, or competitor metrics. If data is missing write `unknown` and the exact report and tool to pull.
2. Each recommendation traces to a finding with an evidence label (Proven, Inferred, Unknown).
3. No astroturfing: no fake reviews, sock-puppet community posts or paid mention schemes. Disclose affiliations.
4. Do not promise rankings or citations. Promise actions and measurement.

## Data to request (in this order)
Search Console (queries, pages, indexing, generative AI report if present), analytics organic landing pages and conversions, crawl export, XML sitemap, robots.txt, CMS and release constraints, top commercial pages, competitor list, existing content inventory, backlink export if available, branded search trend.

## Lens 1: Technical health
| Check | Evidence | Fix owner |
|---|---|---|
| Crawlable: robots.txt, no accidental noindex, canonical correctness | Crawl export, Search Console coverage | Developer |
| Indexable and snippet-eligible: key pages indexed, no snippet-blocking directives on pages you want cited | Search Console URL inspection | Developer |
| Rendering: key content present in server-rendered HTML, not only after script execution | Fetch raw HTML via `[CODE]` | Developer |
| Site speed and stability against Core Web Vitals "good" thresholds: largest contentful paint 2.5 s or less, interaction to next paint 200 ms or less, cumulative layout shift 0.1 or less, at the 75th percentile of visits (web.dev, re-verify before use) | Field data (CrUX or RUM) | Developer |
| Mobile usability, HTTPS, no intrusive interstitials | Browser tests | Developer |
| Information architecture: depth, internal links to money pages, orphan pages | Crawl | Content, developer |
| Structured data: valid and matching visible content (organization, product, FAQ only where the content really exists, article, breadcrumb) | Validator | Developer |
| Duplicate and thin pages, parameter handling, redirects, status codes | Crawl | Developer |
| Bot access policy: decide deliberately which AI crawlers may fetch the site (robots directives are opt-out controls; check each vendor's current documentation) | robots.txt, vendor docs | Founder decision `[APPROVAL]` |

## Lens 2: Content and intent coverage
1. Build a topic map from customer language (`customer-research`), sales questions, support tickets and Search Console queries. Cluster by job-to-be-done and funnel stage: informational, commercial investigation, transactional, post-purchase.
2. For each cluster record: owning page (or none), intent match, depth versus top-ranking competitors (observed by reading, not by guess), proof and first-hand material present, freshness date.
3. Gap types: missing page, wrong intent, thin, outdated, cannibalised (two pages for one intent), no proof, no clear answer in the first screen.
4. Create briefs for top items: target query cluster, searcher intent, the direct answer, unique value (data, experience, example), required sections, internal links, schema, owner, due.
5. Prefer fewer, better pages. Do not generate bulk variant pages.

## Lens 3: Authority and entity
- Entity clarity: one consistent description of the company, products, founders (with consent), category, locations across the site, social profiles, directories and third-party listings.
- Earned authority: original research, tools, templates and data others cite; expert contributions; digital PR with real news value; partner and customer co-publishing; credible reviews on platforms buyers use (collected ethically, never gated by sentiment).
- Link targets list: publications, communities, associations and partners where the audience reads; each with a reason and an approved pitch. Outreach requires `[APPROVAL]`.

## Lens 4: AI-search (GEO)
Goal: be retrieved, understood and cited when buyers ask AI answer engines.
| Lever | What to do | Evidence to record |
|---|---|---|
| Retrievable | Pages crawlable and fast, answer in plain HTML, clear titles and headings, current dates, stable URLs | Fetch test, index status |
| Extractable | Lead each section with a direct, self-contained answer; use definitions, comparisons, steps, tables with real data; keep one idea per section; cite your own sources | Page audit |
| Earned mentions | Be present where engines look: reputable third-party articles, review sites, community discussions (Reddit-type forums, with real participation and disclosure), video, reference sites where eligible | Mentions list with URLs and dates |
| Entity clarity | Consistent naming, "what we are" sentence, comparison pages that are honest about alternatives, an about page with verifiable facts | Consistency check |
| Freshness | Update pages with real changes and visible dates; remove stale claims | Update log |
| First-party data | Publish original numbers you own (`data-and-original-research` approach: real method, limits disclosed) | Dataset and methodology file |

### AI-search prompt audit (measurement)
1. Build 20-50 buyer questions across funnel stages and segments from real customer language; freeze the list.
2. Run each on the engines the audience uses (by hand or with approved tools; no automated scraping that violates terms), at fixed intervals (default monthly), logged signed-out or with a clean profile where possible.
3. Record: date, engine, exact prompt, whether the brand appears, whether it is cited with a link, which competitors and sources appear, sentiment, factual errors about the brand.
4. Compute presence rate = prompts where the brand is named / prompts run, and citation rate = prompts where a brand URL is cited / prompts run, using `[CODE]`; report with the number of prompts and the dates. Treat results as noisy samples: engines vary run to run, so repeat each prompt at least three times and report the range.
5. Track AI referral traffic in analytics by referrer where visible; treat as a floor, since many AI-originated visits arrive without a referrer. Never state "share of voice" without the prompt set and dates behind it.
6. Fix factual errors by correcting the sources the engines read (your pages, listings, reference entries), not by gaming.

## Scoring and sequencing
Score each item: impact 0-3 (commercial relevance), confidence 0-3 (evidence strength), effort 1-3 (1 days, 2 weeks, 3 months). Priority = impact x confidence / effort. Order by priority; critical technical blockers (not indexed, blocked, broken tracking) come first regardless. Impact 3 with effort 1 goes to the front.

| Phase | Typical content |
|---|---|
| 0-30 days | Blockers, indexation fixes, tracking, quick wins on top pages, entity cleanup, baseline (SEO and GEO prompt audit) |
| 30-90 days | Priority content briefs shipped, internal linking, comparison and answer pages, first earned-media targets, schema |
| 90+ days | Original research, authority programme, refresh cycle, review of the AI-search audit trend |

## Output format
```markdown
# SEO and GEO roadmap: <client>   Data window: <dates>   Evidence: <list>
## Situation (one paragraph; Proven / Inferred / Unknown)
## Findings by lens (id, finding, evidence label, source)
## Scored opportunities (id, impact, confidence, effort, priority, one-line justification)
## Roadmap (0-30, 30-90, 90+; owner, deliverable, metric)
## Measurement (queries, pages, conversions, AI prompt audit baseline and cadence)
## Data gaps and the exact reports to pull
```

## Failure modes
| Symptom | Cause | Recovery |
|---|---|---|
| Keyword lists with volumes from nowhere | Model recall | Delete; pull from Search Console or approved tool |
| Hundreds of near-duplicate pages | Programmatic reflex | Cap to pages with distinct intent and value |
| "Add llms.txt" as a headline fix | Hype | Treat as optional and unproven for Google; do not prioritise |
| GEO plan without a baseline | No prompt audit | Run the audit first |
| Tactics ahead of fundamentals | Skipped technical lens | Return to lens 1 |
