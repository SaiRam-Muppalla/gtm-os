# Audit: market and competitive intelligence (department 02)

## Scope
Assess how well the organization sizes its market, tracks competitors and alternatives, scans external change, and uses the results in pricing, positioning, targeting and resourcing decisions. Covers: sizing method and freshness, competitor coverage (including do nothing and in-house build), evidence quality, monitoring cadence, win/loss, trend scanning, entry-decision discipline, ownership and decision linkage. Scores are evidence-based; the auditor records the evidence file and date for every score. A score without evidence is capped at 1.

## Dimensions
| Dimension | What good looks like | Evidence | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|
| 1 Sizing method | Bottom-up and top-down with variance, ranges, confidence labels, capacity-derived SOM | Latest sizing file, model, assumptions log | No sizing | A single headline figure, no method | Method documented, top-down only or no ranges | Both methods, ranges, assumptions logged; stale over 12 months or SOM not capacity-based | Both methods reconciled, SOM from capacity, alternatives modeled, refreshed within 6 months |
| 2 Sizing freshness and use | Refresh cadence; numbers drive targets and budget | Dates, budget docs | Never refreshed | Over 24 months old | 12 to 24 months | Under 12 months, referenced in plans | Under 6 months, triggers defined, targets traceable to SOM |
| 3 Competitor coverage | Direct, indirect, adjacent, do nothing, in-house build; tiered | Competitor list | None | Direct vendors only, from memory | Direct and indirect, untiered | Tiered incl. non-vendor options, rationale recorded | Tiered, reviewed quarterly, emerging entrants tracked |
| 4 Evidence quality | Facts, claims, inferences separated; graded sources; captured pages | Matrix, pricing captures | No records | Marketing copy as fact | Some sources cited, ungraded | Graded evidence, dated, archived | Graded, archived, re-verified before use, caps on weak evidence enforced |
| 5 Benchmark rigor | Weighted dimensions from buyer criteria, anchors, robustness check | Matrix file | None | Feature list | Scored, unweighted or self-chosen dimensions | Weighted, anchors, buyer-derived | Weighted, anchors, evidence-adjusted range, refreshed quarterly |
| 6 Monitoring and response | Watchlist, cadence, severity, change log, owned responses | Watchlist, change log, digests | None | Ad hoc checking | Periodic but undocumented | Watchlist and log in place, cadence kept | Cadence kept, Sev 1 response within 2 business days, digest read by decision makers |
| 7 Win/loss | Coded outcomes incl. do nothing and in-house; buyer interviews; quarterly synthesis | CRM fields, interview notes | None | Rep-entered picklist only | Some interviews, no synthesis | Coded outcomes, interviews, quarterly synthesis | Findings linked to shipped changes with measured effect |
| 8 Trends and structure | PESTLE with actions and triggers; five forces with facts | PESTLE, forces files | None | Anecdotal trend list | Generic factors | Specific, scored, actioned | Triggers monitored; AI-era substitution and discovery shifts assessed |
| 9 Entry and expansion decisions | Documented assessment with kill criteria and pilot thresholds set in advance | Decision memos | Gut feel | Slides without analysis | Assessment without kill criteria | Kill criteria and conditions measurable | Thresholds set before pilots, post-pilot model update recorded |
| 10 Ownership and linkage | Named owner; decisions cite current intelligence | Role definitions, decision docs | No owner | Owner in name only | Owner, intermittent linkage | Owner, most pricing and positioning decisions cite intelligence | All major decisions cite intelligence with date and confidence |

## Red flags
- A market size with no formula, source or date.
- TAM presented as revenue target.
- SOM equal to a round percent of SAM.
- Competitor list contains only vendors; no do nothing, no in-house build.
- Competitor "pricing" from sales anecdote or old blog post.
- Scores for competitors with no evidence grade.
- CRM loss reasons dominated by "price" with no interviews.
- Watchlist URLs that return errors or have not been checked in over 90 days.
- Entry into a market launched with no pre-set pilot thresholds.
- Intelligence produced and never cited in a decision.

## Maturity levels
Sum the ten dimension scores (max 40). Level: 0 to 10 Ad hoc; 11 to 20 Developing; 21 to 28 Established; 29 to 35 Advanced; 36 to 40 Leading (thresholds are defaults). Cap at Developing if Dimension 4 scores 1 or below, regardless of sum.

## Findings format
```markdown
### Finding <n>: <short statement>
- Dimension: <1 to 10 name>
- Score: <0-4> (evidence file: <path>, date: <date>)
- Evidence: <what was observed, source, grade>
- Impact if unaddressed: <specific consequence, quantified if evidence exists, with confidence label>
- Root cause: <why>
- Recommendation: <action, owner role, date>
- Effort / Impact / Priority: <S/M/L> / <H/M/L> / <P1-P3>
```
Sort by priority then by dimension weight. List unanswered diagnostic questions as gaps (score 1 cap).

## 30/60/90 roadmap skeleton
- Days 1 to 30 (baseline): name an owner; inventory sizing, competitor and trend artifacts; run P1 on the live decision; stand up the watchlist with baseline snapshots (P4); add do nothing and in-house build to the competitor set; fix any dimension scored 0 or 1 on evidence quality.
- Days 31 to 60 (close gaps): rebuild sizing bottom-up with variance (P2); build the weighted matrix with anchors (P3); capture pricing and hiring intelligence (P5); start win/loss coding and the first 5 interviews after approval (P6).
- Days 61 to 90 (embed): schedule cadences (after approval); first monthly digest; require decision memos to cite current intelligence; set kill criteria and pilot thresholds as a standing step in entry decisions (P8); re-score this audit.

## AI audit prompt
```text
Audit the market and competitive intelligence function of {client} using the ten dimensions in references/audit.md. Ask for the evidence files named per dimension in one numbered round. For each dimension: read the evidence, assign a 0 to 4 score using the anchors, cite the file and date, and cap at 1 if no evidence is provided. Do not accept self-reported scores without evidence. Identify red flags, compute the maturity level, write findings in the findings format sorted by priority, and produce a 30/60/90 roadmap tied to market-intelligence procedures P1 to P10. Output to 30_analysis/market-intelligence__audit.md. Record unanswered questions as gaps. Never assume a missing artifact exists.
```
