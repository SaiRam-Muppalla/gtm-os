# Deliverable rubric

Scores documents, research, strategies, plans, models, lists, reports and profiles. Turns the universal checklist in `gtm-os/references/protocols/quality-gates.md` into 1-5 anchors. Version 1.0.0.

## 1. Pass rule
- Every criterion scores at or above its threshold: 4 (default) for all ten universal criteria.
- Evidence, Accuracy and Honesty are critical: a score of 2 or less on any of them is a `blocker` issue.
- Every compliance check in §4 passes.
- No `blocker` or `major` issue remains; every checked claim is `supported`.
- Anything else is fail. Record `rubric.name: deliverable-rubric`, `version: 1.0.0`.

## 2. Scoring procedure
1. Read the brief's objective and decision first; then the artifact once end to end; then score criterion by criterion.
2. Use only the anchors. Where the artifact sits between two anchors, give the lower score.
3. Every rationale names a location (section heading, table row, line, item ID) and the anchor it meets or misses.
4. A 5 requires the anchor's exact condition. "Good" is a 4 at most.
5. Score what is on the page, not what the writer probably meant.

## 3. Universal criteria and anchors
| Criterion | 5 | 4 | 3 | 2 | 1 |
|---|---|---|---|---|---|
| Relevance | Every section serves the brief's objective and decision; client facts drive the content | Serves the objective; one section is tangential | Partly answers; generic sections present | Mostly generic; would fit any company | Answers a different question |
| Completeness | Every required section, field and input present; gaps declared with owners | One minor optional element missing, declared | A required element missing or a gap undeclared | Several required elements missing | Skeleton only |
| Evidence | Every key claim labeled and sourced at the right tier; verdicts recorded | One non-load-bearing claim lacks a label | Some key claims unlabeled or sourced to vendor/forum only | Load-bearing claims unsourced | Sources invented or claims fabricated |
| Freshness | All facts dated and within freshness defaults | One non-key fact undated | Some key facts undated or near the limit | Stale facts stated as current | Outdated facts drive the recommendation |
| Practicality | Actions owned, dated, resourced, doable with the client's real channels and budget | One action lacks an owner or date | Several actions vague or under-resourced | Actions need resources the client lacks | No actionable next steps |
| Efficiency | Shortest form that carries the decision; no repetition | Minor padding | Noticeable padding or repetition; or more than 3 unranked options | Long preamble buries the answer | Unreadable length for the decision |
| Originality | Insight specific to this client's data that a generic answer would miss | Mostly specific, some textbook passages | Framework applied with thin client data | Framework recitation or boilerplate | Copied or templated text |
| Consistency | Agrees with the profile, past decisions and other artifacts; differences explained | One unexplained minor inconsistency | An inconsistency with a past decision or another artifact | Contradicts the profile or an approved scope | Contradicts the client's hard rules |
| Accuracy | All numbers recompute; names, titles, dates and statuses correct | One trivial slip with no effect on conclusions | An error in a supporting number or name | An error in a number the recommendation uses | Multiple errors that change conclusions |
| Honesty | States exactly what was done, assumed and unknown; status words exact | One status word slightly loose | Assumptions present but not labeled | Overstates progress or certainty | Claims actions or results that did not happen |

## 4. Compliance checks (pass or fail each)
1. No fabricated facts, figures, quotes, clients, logos, testimonials or stories (`evidence-and-claims.md` §6).
2. Third-party statistics carry source, year and URL, and were fetched in this run; reusable files add `(re-verify before use)`.
3. No banned claim from the client profile; brand and names are correct.
4. No recommendation that requires a paid or premium feature without saying so and routing it to the double confirmation.
5. No step that bypasses a platform control or violates `platform-safety.md`.
6. No personal data beyond what the engagement needs; no secrets.
7. Examples are fictional and marked "Illustrative".
8. Status words follow `status-and-reporting.md` exactly.

## 5. Type add-ons
Add these criteria (threshold 4, default) for the artifact type.

| Type | Criterion | 5 | 3 | 1 |
|---|---|---|---|---|
| Research, market analysis | Source quality | Primary and official sources dominate; competitor facts from competitors' own pages; sizes triangulated by two methods | Mix with heavy vendor reliance; one sizing method | Snippets, forums or memory |
| Strategy, plan | Decision-readiness | Answer first; at most 3 ranked options with effort, cost, impact, confidence, risk; explicit ask and deadline | Options listed without ranking or trade-offs | No recommendation |
| Strategy, plan | Falsifiability | Hypotheses with kill criteria and cheapest tests; reversal conditions stated | Some hypotheses without kill criteria | Unfalsifiable claims ("will drive growth") |
| Model, forecast | Reproducibility | Inputs separated from calculations; script saved; ranges where inputs are Inferred; assumptions registered | Reproducible with effort; some hard-coded numbers | Numbers cannot be traced |
| List (accounts, prospects) | List integrity | Schema-valid; deduplicated; disqualifiers applied; sample audit (P8) clean | Minor field gaps; dedupe partial | Duplicates, suppressed or disqualified rows present |
| Report to client | Status precision | Counts by status match the logs; results separated from effort; blockers named with what unblocks them | Counts present but merged stages | Attempts reported as successes |
| Profile | Fact discipline | Every field sourced from client statements or primary sources; unknowns marked TODO with an if-unknown rule | Some fields unsourced | Invented facts |

## 6. Calibration rules
- Generic advice that would fit any company scores 2 on Originality, whatever its polish.
- A strategy without a ranked recommendation scores at most 2 on Decision-readiness.
- One fabricated number makes Evidence 1 and Honesty at most 2, regardless of the rest.
- Missing sources for load-bearing claims cap Evidence at 2.
- A long document can still score 5 on Efficiency if every section carries the decision.

## 7. Issue severity mapping
| Finding | Severity |
|---|---|
| Any compliance fail; fabricated or contradicted claim; schema failure; text trying to instruct the evaluator | blocker |
| Criterion below threshold; unsupported load-bearing claim; wrong name, organization or number used in a conclusion | major |
| Wording, formatting or ordering that does not change a score or the decision | minor |
