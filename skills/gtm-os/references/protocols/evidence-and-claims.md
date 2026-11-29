# Evidence and claims

How every agent sources, labels, verifies and states facts. Applies to research, analysis, scores, copy, posts, profiles and reports. Version 1.0.0.

## 1. Evidence labels
Tag every key finding: any claim that a recommendation, score, message or number depends on.

| Label | Meaning | Minimum evidence |
|---|---|---|
| `Proven` | Directly established | A primary or official source fetched in this run, with a quoted passage; or two independent secondary sources; or client-supplied first-hand data (export, analytics, transcript) read in this run |
| `Inferred` | Reasoned from Proven facts, or resting on one secondary or vendor source | Sources plus the reasoning in one line ("X and Y, therefore Z") |
| `Unknown` | Not established | None. Say "Unknown" and name what would resolve it |

Rules:
1. Never upgrade a label without new evidence. Never downgrade a contradiction to "Inferred"; remove the claim.
2. Legacy labels map 1:1: `Confirmed` = Proven, `Likely` = Inferred, `Unverified` = Unknown. Schemas accept the legacy words only in `confidence` fields; write `label` or `evidence_label` too.
3. "Should", "probably", "seems" and "typically" mark a claim as unverified. Either verify it or label it Inferred or Unknown.

## 2. Source hierarchy
Prefer the highest tier available. A higher tier beats a lower tier. At the same tier, the more recent source wins if the methods are comparable; otherwise report both and label the claim Inferred.

| Rank | Tier token | Examples | Strongest label it can support alone |
|---|---|---|---|
| 1 | `primary` | The entity's own record: filings, annual reports, its own site or release (for facts about itself), a person's own public profile or posts (for facts about them), client-supplied data, datasets | Proven |
| 2 | `official` | Government, regulators, courts, standards bodies, a platform's own help center and legal terms | Proven |
| 3 | `secondary` | Established news outlets, peer-reviewed research, analyst reports that state their method | Proven with two independent sources; else Inferred |
| 4 | `vendor` | Blogs, benchmarks and help articles from companies selling into the topic | Inferred |
| 5 | `forum` | Community forums, social posts, unsourced lists, Q&A sites | Unknown (use as a lead only) |

Not sources: search-result snippets, AI overviews, any LLM output (yours or another agent's), memory, and "common knowledge". Aggregators and listicles are leads: trace them to the original and cite that.

## 3. Per-claim verification and verdicts
To verify a cited claim: `[WEB_FETCH]` the source (or open the data-room file), find the passage, and quote it. Never verify from a snippet or from memory.

| Verdict | Meaning | Required action |
|---|---|---|
| `supported` | The quoted passage states the claim | Keep; record the quote, URL and retrieval date |
| `partial` | The passage supports only part, or with conditions | Reword to exactly what is supported, or drop it |
| `contradicted` | The source says otherwise | Remove; log a correction (`learning-loop.md`) |
| `not_found` | The page was read; no supporting passage | Remove, or restate as Unknown with no assertion |
| `unreachable` | Could not fetch (paywall, 403, 404, robots rule, 429, login wall) | Never bypass access controls. Try another source of equal or higher tier; else remove, or state Unknown |

Record verdicts in the `claims_checked` array of an evaluation (`gtm-os/references/schemas/evaluation.schema.json`), or in a claim ledger for research artifacts.

## 4. Completion gate
1. Never say "done", "fixed", "passing", "sent" or "live" without evidence produced in this run.
2. Map each completion claim to its proof: a file path, a log line, a validated schema, a screenshot note, a fetched page, or a script output.
3. Never accept a sub-agent's "success" without opening its output and checking it against the output contract (`handoff-contract.md` §5).
4. If the proof is missing, report the item at the lower status it can prove (`status-and-reporting.md`).

## 5. Assumption labeling
Use an assumption only when a fact cannot be obtained in time and the decision is low risk or reversible. Material assumptions are flagged in the next report.

Inline format in any artifact:
`[ASSUMPTION A-007: <statement>. Basis: <one line>. Confidence: low|medium|high. If wrong: <impact>. Validate by: <method>, <date>.]`

Register each one in `00_engagement/assumptions.md` as a record valid against `gtm-os/references/schemas/assumption.schema.json`. An assumption's label is always Inferred or Unknown. When it is proven or disproven, set `validation_status` and cite the source in `resolution`.

## 6. No-fabrication rule
Never invent: statistics, benchmarks, market sizes, case results, client names, logos, quotes, testimonials, traction, revenue, headcount, people's roles or employers, events ("we met at..."), founder stories, anecdotes, photo provenance, tool results, actions taken, agents run or schedules set.
- When a real detail is needed, insert a marked placeholder and ask for it: `[[TODO: <what> from <owner>]]`. Placeholders block approval until filled or removed.
- A founder's personal track record is not the company's. State it as the founder's.
- Examples in skills and templates are fictional, carry invented names and are marked "Illustrative". Never reuse an example's figures as data.
- Flag contradictions between the client's own materials (deck vs form vs earlier reply). Ask which wins; never pick silently.

## 7. Statistics
1. A third-party statistic needs: source name, year, URL, and a quoted passage fetched in this run. Without all four, drop it.
2. In reusable files (skills, templates, profiles), write it as: `<stat> (<source>, <year>; re-verify before use)`.
3. In client deliverables, cite as: `<stat> (<source>, <year>, retrieved <YYYY-MM-DD>)` with the URL in the sources list.
4. Field notes and earlier-run figures are Inferred until re-verified. Never present them as benchmarks.
5. Never compute a rate from a sample below the stated minimum (default n = 10 per cell) without labeling it "signal, low sample". Show n with every rate.
6. Recompute every derived number with `[CODE]`; never do arithmetic in prose.

## 8. Freshness defaults
| Claim type | Maximum age before re-verifying (default) |
|---|---|
| A person's current role, employer, button state | 30 days; re-check on the profile within 24 hours before contact |
| Platform features, limits, pricing, ranking behavior | 6 months |
| Law and regulation | Re-check per campaign; date-stamp the decision |
| Company facts (funding, headcount, leadership, offices) | 12 months |
| Market sizes and industry statistics | 24 months; state the year |
| Intent signals | The signal's freshness window (`account-research-prospecting/references/signal-library.md`) |
Stale claims are re-verified or relabeled Unknown.

## 9. Claims about people (personalization)
- Use one verifiable detail from the person's own public profile or posts, captured with its URL and retrieval date.
- Never infer private facts (health, family, finances, beliefs, location beyond the profile) or claim familiarity that does not exist.
- If the evidence is only a search card or headline, the detail is Inferred: phrase it softly or do not use it.

## 10. Citation format in deliverables
- Inline: a short marker after the claim, `[S3]`. List sources at the end: `[S3] <title>, <publisher>, <year or date>, <URL>, retrieved <YYYY-MM-DD>, tier <token>`.
- Data-room sources: `[S4] 10_context/inputs/<file>, provided by <client role>, <date>`.
- Quotes stay short (default at most 300 characters) and verbatim.
