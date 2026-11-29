# Content and thought leadership audit

Sources: MCK-AU-005, upgraded. Differences from the source: scores are evidence-based (the agent reads artifacts and data), not self-assessed; scale is 0 to 4; dimensions added for POV rigor, distribution, editorial operations, repurposing and AI-search readiness.

## Scope
Assess the content function end to end: strategy and governance, pillars tied to ICP pains, POV and authority, production and editorial operations, distribution, repurposing, AI-search readiness, measurement. Read only; makes no changes. Evidence sources: strategy docs, calendar or tracker, a sample of last 1 to 2 quarters of published assets per channel, analytics exports (the client's own figures, unverified by the audit), CRM attribution fields, sales-call mentions, the prompt-based visibility check. Score "Unknown" when no evidence exists; exclude Unknown from the average and list it as a finding.

## Dimensions
Scoring anchors apply to every row: 0 absent, 1 ad hoc, 2 defined but inconsistent, 3 consistent, 4 consistent and improved from evidence.

| # | Dimension | What good looks like | Evidence | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|---|
| D1 | Strategy and governance | Written strategy; named owner; objectives traced to pillars; quarterly review | Strategy doc, review notes, owner name | None | Notes only | Doc exists, not followed | Followed; owner and reviews happen | Reviews change decisions; documented learning |
| D2 | Pillars tied to ICP pains | 3 to 5 MECE pillars each mapped to verbatim ICP pains and an objective | Pillar doc, pain map, content-to-pillar mapping of last quarter | No pillars | Topics by habit | Pillars named but generic or overlapping | Each asset maps to one pillar and pain | Pillars pruned by performance and new pain evidence |
| D3 | POV and authority | 2 to 4 documented theses, contrarian and evidenced, owned by named experts; posts distinguishable from marketing copy | POV register, sample posts, evidence tables | No stance | Opinions unrecorded | Stance exists, thin evidence | Theses with evidence and counter-arguments | Theses reviewed against kill criteria; inbound references them |
| D4 | Production and editorial ops | Pipeline with stages, SLAs, roles; capacity-checked calendar; backlog hygiene | Calendar, status history, cycle times | Ad hoc | Calendar without owners | Calendar, frequent slips | Cadence held within capacity | Cycle time and slippage tracked and improving |
| D5 | Distribution | Distribution brief per anchor; seeding, amplifiers, owned list; engagement discipline | Briefs, sprint logs, share and reply data | Publish and leave | Publish on one channel | Some seeding, unplanned | Brief and sprint for every anchor | Distribution tests drive channel changes |
| D6 | Repurposing | Anchors yield 5 or more native derivatives with `parent_id` | Calendar, derivative inventory | None | Copy-paste cross-posts | Some derivatives, unplanned | Planned family per anchor | Family performance guides anchor choice |
| D7 | Voice and quality | Consistent client voice; claims verified; no AI tells or bait | Content sample read, claims tables | Inconsistent or generic | Voice drifts | Voice guide, uneven use | Voice consistent; claims logged | Voice guide updated from performance |
| D8 | AI-search readiness | Crawl access; answer-first pages; entity clarity; freshness; mention strategy; prompt audit | GEO audit per `ai-search-visibility.md` | Blocked or unindexed | Indexed, unstructured | Some answer-first pages | Anchors extractable and fresh; audit run | Audit repeated; fixes tied to citation change |
| D9 | Measurement and learning | 2 to 3 non-vanity metrics per funnel job; baseline; cadence; kill decisions | Dashboards, monthly reviews, decision log | Counts posts | Impressions only | Metrics, rare review | Monthly review with actions | Experiments run; losers killed; attribution includes self-reported |
| D10 | Content-to-pipeline link | Content tied to leads and opportunities, including dark-social signals | CRM source fields, form "how did you hear" answers, sales feedback | No link | Anecdotes | Last-touch only | Multi-signal view of assisted and sourced | Content cohorts compared by pipeline value |

Overall score: mean of scored dimensions (state n scored). Weight D2, D3, D5 and D10 at 1.5 and the rest at 1.0 when the objective is pipeline; state the weights used.

## Red flags
- No named strategy owner.
- Cadence fell sharply with no recorded reason.
- Thought-leadership posts indistinguishable from product copy.
- Posts that begin with a statistic that cannot be traced to a primary source.
- No distribution plan: assets live only where first published.
- Single-use content; no repurposing.
- No performance review; vanity metrics only.
- Expert never gives input (ghostwritten, generic).
- Pillars are formats ("educational", "behind the scenes") instead of pain-based themes.
- Heavy reliance on gated content with thin ungated demand creation.
- Robots rules block search crawlers unintentionally.
- Engagement bait or pods in use (also a platform-safety risk).

## Maturity levels
| Average (0 to 4) | Level | Meaning |
|---|---|---|
| 0.0 to 0.9 | Ad hoc | Reactive, no system |
| 1.0 to 1.9 | Developing | Pockets of structure, depends on individuals |
| 2.0 to 2.9 | Established | Strategy, process and calendar exist and are mostly followed |
| 3.0 to 3.5 | Advanced | Strategy, production, distribution and measurement connected |
| 3.6 to 4.0 | Leading | Self-improving system with a differentiated, evidenced position |
A level is capped one step below the average's band if D3 or D10 scores 1 or lower.

## Findings format
```markdown
| ID | Dimension | Score (0-4 / Unknown) | Finding | Evidence (path, date) | Risk if unaddressed | Fix | Effort (S/M/L) | Impact (H/M/L) | Priority | Owner | Label (Proven/Inferred/Unknown) |
```
Sort by impact then effort. Top 3 findings get a one-paragraph recommendation each. Do not report a score without evidence.

## 30/60/90 roadmap skeleton
- Days 0 to 30 (stabilise): name the strategy owner; document pillars (draft) and ICP pains; stand up the 4-week calendar; baseline metrics; fix crawl blocks and obvious broken pages; capture the first expert session.
- Days 31 to 60 (structure): run full pillar and POV build (`SKILL.md` P3, P4); write distribution briefs for the next 3 anchors; set capacity and cadence; agree metrics and the review cadence; GEO fixes on the top 5 pages.
- Days 61 to 90 (compound and measure): publish anchors with sprints; repurposing packs; first prompt audit; first monthly review with a kill or scale decision; re-score this audit.
Each item: owner, due date, success check.

## AI audit prompt
```
You are auditing a client's content function. Do not accept self-scores. For each dimension D1-D10, request or read the named evidence, score 0-4 against the anchors, cite the evidence path or URL and date, and mark Unknown where evidence is missing. Do not invent data. Compute the weighted average, state n scored, apply the cap rule, and map to a maturity level. List red flags found. Produce findings in the table format, sorted by impact then effort, label each Proven/Inferred/Unknown, then a 30/60/90 roadmap with owners and due dates. Close with the single most important action for the next 30 days. Save to 30_analysis/content-thought-leadership__audit.md.
```
