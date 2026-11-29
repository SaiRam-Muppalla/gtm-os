# Quality gates

The universal checklist every significant deliverable passes before it goes to the client, to approval or to the next skill. Skills add their own checks; they never remove these. Version 1.0.0.

## 1. When to run
- Before delivering any client-facing, decision-grade or approval-bound artifact.
- At every gate exit in `engagement-lifecycle` and `multi-agent-team`.
- The author runs it as a self-check; `qa-red-team` runs it independently (`qa-red-team/references/deliverable-rubric.md` turns it into 1-5 scores).

## 2. Universal deliverable checklist
| # | Criterion | Check | Fails if |
|---|---|---|---|
| 1 | Relevance | Answers the objective and decision in `00_engagement/brief.md` for this client | Generic content that would fit any company; answers a different question |
| 2 | Completeness | Every required section, field and input from the skill's output contract is present | Missing sections; `[[TODO]]` left undeclared; inputs silently skipped |
| 3 | Evidence | Every key claim carries a label and a source; per-claim verdicts recorded where cited | Unlabeled numbers; claims sourced to snippets, memory or another LLM |
| 4 | Freshness | Facts are within the freshness defaults (`evidence-and-claims.md` §8) and dated | Stale roles, limits or statistics stated as current |
| 5 | Practicality | Next actions are specific, owned, dated and doable with the client's real resources and channels | "Leverage synergies"; actions needing tools, budget or access the client lacks |
| 6 | Efficiency | The shortest form that carries the decision; no padding or repeated content | Long preambles; restated instructions; option overload (more than 3 options without a ranking) |
| 7 | Originality | Insight specific to this client's facts, beyond textbook advice | Framework recitation without client data; boilerplate |
| 8 | Consistency | Agrees with past decisions, the profile, the approved scope and other artifacts | Contradicts `decisions.md` or the profile without saying so |
| 9 | Accuracy | Numbers recompute with `[CODE]`; names, titles, organizations, dates and statuses are correct | Arithmetic in prose; wrong names; status words that overstate progress |
| 10 | Honesty | States what was actually done, what is Unknown and what was assumed | Claims of actions not taken; hidden assumptions; inflated certainty |

## 3. The so-what test
For each finding, write the chain and keep only findings that reach an action:
```
Finding (with label) -> So what (why it matters for the objective) -> Implication (what changes) -> Action (owner, date, success measure)
```
- A finding that stops at "So what" goes to an appendix or is cut.
- The executive summary contains only findings that reach "Action".
- Every recommendation names the trade-off it accepts and the condition under which it would be reversed (kill criterion).

## 4. Decision-ready test
A deliverable is decision-ready when a busy executive could act on page one alone:
- [ ] The answer comes first (recommendation, then support: `gtm-frameworks/references/pyramid-principle.md`).
- [ ] At most 3 options, ranked, with effort, cost, impact, confidence and risk stated.
- [ ] The decision being asked for is explicit, with a deadline.
- [ ] Risks are sorted into real, overblown and unspoken (`qa-red-team/references/red-team-method.md`).
- [ ] Open questions are listed with who can answer them.

## 5. Pass rules
1. Pass = all 10 checklist items true, the so-what test applied, and the decision-ready test passed for strategy and recommendation artifacts.
2. Any item false: revise before delivery. Do not deliver with a known failure unless the approver accepts it in writing; then label the artifact and log the decision.
3. Maximum 2 revision rounds (default; `handoff-contract.md` §7). After round 2, the orchestrator decides and logs it.
4. Never lower the bar to declare completion. Never relabel a failed check as "minor" to pass.
5. Skill-specific quality gates are added to this list; a skill cannot waive a universal item.

## 6. Recording
- Self-check: append the checklist result to the artifact's footer or the stand-up (`Quality:` line).
- Independent check: `qa-red-team` writes an evaluation valid against `gtm-os/references/schemas/evaluation.schema.json`.
- The operational report's `Quality` line cites the evaluation ID and verdict.

## 7. Artifact-type additions
| Artifact | Add these checks |
|---|---|
| Research and market analysis | Sources tiered; market sizes triangulated by two methods or labeled Inferred; competitor claims sourced to the competitor's own pages |
| Strategy and plans | Hypotheses and kill criteria stated; resource and capacity check; 30/60/90 actions owned |
| Models and forecasts | Inputs separated from calculations; assumptions registered; ranges, not point estimates, where inputs are Inferred; the script saved beside the model |
| Lists (accounts, prospects) | Deduplicated; disqualifiers applied; schema-valid; sample of 10 rows (default) re-checked against sources |
| Messages and posts | `qa-red-team/references/message-rubric.md` passes; character counts computed; no paid-feature dependence |
| Visual assets (decks, carousels) | Rendered and visually checked; cohesive palette; text legible at target size; image provenance recorded |
| Reports to the client | Status words exact; counts match logs; Objective / Completed / Results / Quality / Remaining / Next |
