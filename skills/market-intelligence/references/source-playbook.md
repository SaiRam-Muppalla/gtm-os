# Source playbook: where to find evidence

Load before any evidence collection. Pick sources by question type, grade them with the hierarchy, record every source in the research log and in the `sources` field of the market research record.

## Source-quality hierarchy
| Grade | Source class | Examples | Use | Default confidence ceiling |
|---|---|---|---|---|
| S1 | Official primary, structured | Government statistics offices, business registers, regulator databases, legal texts, central banks, statutory filings | Counts, spend, regulation | High |
| S2 | Audited or legally required company disclosures | Annual reports, securities filings, annual accounts, prospectuses, earnings call transcripts | Revenue, segments, strategy statements | High |
| S3 | Industry bodies and standards bodies with disclosed method | Trade association member lists and surveys, professional body registers, standards organizations | Account counts, practice norms | High if method disclosed, else Medium |
| S4 | Independent research with disclosed method | Peer-reviewed or institutional reports, analyst reports with sample size and method | Top-down checks, trends | Medium |
| S5 | Observed first-hand public artifacts | Pricing pages, product docs, changelogs, job postings, review-site pages, app stores, integration directories, web archive captures, community threads | Competitor facts, buyer language | High for what is observed (existence, price shown); Medium or Low for inference |
| S6 | Unsourced or derivative | Blogs, reposts, aggregator summaries, AI-generated summaries, hearsay, memory | Leads only | Low; must be traced to S1 to S5 before use |
Rules: a lower-grade source never overrides a higher one without an explanation. An aggregator figure is a lead: find its origin. Always store URL, publisher, publication date, retrieval date and (for prices and pages) a capture or archive link. A claim from a vendor about itself is a claim, not a fact, unless S1 or S2 confirms it.

## Where to look by question type
| Question | First sources | Second sources | Cross-check | Notes |
|---|---|---|---|---|
| How many potential buyers exist (account count) | S1 business registers, statistics office business counts by size and industry code | S3 association and professional body registers, S5 directories | S4 reports on number of firms | Define the entity (legal entity vs site vs group). Dedupe subsidiaries. |
| How much do they spend | S2 annual reports of buyers or suppliers (category revenue), S1 national accounts or sector spend tables | S3 association surveys, S4 analyst figures | Own deal data, quotes | Distinguish category spend from addressable spend. |
| What do competitors charge | S5 pricing pages, archive history, marketplace listings | S5 review sites (pricing mentions), public RFP awards, procurement portals | Own lost-deal quotes, buyer interviews with approval | Unit conversion needs stated assumptions. |
| What do competitors offer | S5 product pages, documentation, changelog, integration directories, API docs | S5 reviews, demo videos, community threads | Trial use with approval | Docs are stronger evidence than marketing pages. |
| How big and healthy are competitors | S2 filings for public firms, S1 registers for private (accounts filed) | S5 funding announcements, job counts, app store ranks | S4 analyst estimates | Never invent revenue or customer counts: write Unknown. |
| Where are competitors heading | S5 job postings, product roadmap or changelog cadence, conference talks, patent and trademark filings | S2 management commentary | Win/loss mentions | Inference; label with confidence. |
| What buyers say and want | S5 review sites, community threads, forum posts, public social posts, support communities | Interviews (approval), win/loss | Survey (approval, may cost) | Quote short and attribute by role and source, not by person. |
| What is changing in regulation | S1 regulator and legislature pages, official gazettes | S3 professional body guidance | Legal counsel for claims | Legal facts need primary text; never rely on commentary. |
| Macro and economic conditions | S1 central bank, statistics office | S4 institutional forecasts | none | Date every figure. |
| Technology shifts | S5 developer docs, release notes, open-source repository activity, standards drafts, hiring | S4 research papers | Customer interviews | Separate capability announced vs capability adopted. |
| How buyers discover vendors | S5 search results for category queries; answer-engine outputs for the same queries; review-site rankings; community recommendations | Interviews | Win/loss "how did you find us" | Record query, date, engine and result; small samples are Low. |
| Which accounts show buying signals | S5 job postings for the relevant function, funding or expansion news, tender notices, regulatory deadlines, tech stack pages | S1 filings | CRM history | Signal strength per `gtm-frameworks/references/intent-signal-scoring.md`. |

## Source-specific guidance
- **Filings and annual reports (S2):** read the segment note, revenue by geography, risk factors, management discussion and the strategy section; quote page and section. Use for category revenue and stated priorities, not for competitor intent beyond what they state.
- **Government statistics (S1):** use official classification codes (industry, size band) to define the segment; record the table ID, release date and revision. Counts by size band are the foundation of bottom-up Accounts_total.
- **Industry associations (S3):** member directories give an account list; check what share of the market they cover and state the coverage as an assumption. Association surveys: read the sample and method before using.
- **Job postings (S5):** use the competitor's own careers page first. Record count by function and geography and date. Re-check after 30 days to separate real hiring from stale postings. Read requirements for tools, scale and customer type. Public postings only; never collect employee personal data.
- **Review sites (S5):** read the most recent, low-rating and verified reviews; code themes (what they love, hate, switch for). Note review count and date range; vendor-solicited reviews skew positive. Do not post reviews, do not create accounts to read gated content without approval, do not scrape in violation of terms.
- **Communities and forums (S5):** search by problem phrase, not vendor name; capture buyer language; note thread date and size; treat as qualitative.
- **Pricing pages (S5):** capture full page and archive link, record currency and region, and check by region if the page varies; capture the page in annual and monthly views; record fine print on limits.
- **Web archives (S5):** use to retrieve earlier pricing, messaging and tier structure; record the snapshot date; note that archives can be incomplete, so absence is not proof of absence.
- **App and integration marketplaces (S5):** listing counts, categories, ratings, last update date indicate ecosystem depth and maintenance.
- **Funding and press (S5):** confirm funding with a primary source (announcement by the company, regulator filing) before using; treat database summaries as leads.
- **Analyst reports (S4):** keep method, sample, date and definitions. If the buyer definition differs from yours, adjust or do not use.
- **AI answer engines as a research aid:** use for discovery and summarization only. Every claim must be re-traced to a fetched primary source before use. A model's answer is S6.

## Search technique
- Start with short plain queries (category + country, "alternatives to <name>", "<category> pricing"). Do not use long boolean or OR strings; they return little. Narrow by one term at a time. Record failed queries and what changed.
- Use the site's own search or sitemap for deep pages. Prefer the original document over a summary.
- When two sources conflict, record both, the dates, the definitions, and which you used and why.

## Evidence record (one row per source)
```json
{"source_id":"S-014","grade":"S5","publisher":"","title":"","url":"","published":"","retrieved":"YYYY-MM-DD","capture":"screenshot or archive link","used_for":"","claim_type":"fact|claim|inference","confidence":"High|Medium|Low|Unknown","notes":""}
```

## Prohibited
Scraping behind logins; bypassing CAPTCHAs, paywalls or rate limits; fake accounts or pretexting; contacting competitor staff to extract information; buying or using leaked or confidential documents; storing personal data of private individuals; paid databases or reports without approval (see `gtm-os/references/protocols/platform-safety.md`).
