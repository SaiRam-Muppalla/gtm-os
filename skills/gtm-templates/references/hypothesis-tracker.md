---
id: hypothesis-tracker
title: Hypothesis tracker
kind: template
use_when: Phase 1 of an engagement and every later phase, to record the 3–7 testable hypotheses, their pre-set thresholds, the analysis that tests each, and their verdicts.
inputs: [key question, issue tree, gtm-diagnostic constraints, data request, analysis outputs]
outputs: [hypothesis table, analysis plan, verdicts with evidence, implications for the recommendation]
related: [engagement-lifecycle, hypothesis-driven, issue-trees, mece, gtm-diagnostic, decision-memo]
notion_ids: []
---

## Purpose
Keep the diagnosis honest and focused: a small set of falsifiable claims, each with its test and threshold written before the data is seen, and a verdict backed by evidence. The tracker is the bridge from issue tree to recommendation: every finding in the diagnosis memo traces to a row here.

## Fields

| Field | Type | Rule |
|---|---|---|
| ID | string | `H<n>`; never reuse an ID. |
| Tree node | string | Issue-tree node ID the hypothesis tests. |
| Hypothesis | sentence | "We believe <specific claim>." One claim, no "and". |
| Because | text | The initial evidence that made it worth testing. |
| True if | text | Observable result and threshold, set before analysis. |
| False if | text | The falsifier, set before analysis. |
| Contrarian | boolean | True if it contradicts the client's own belief. At least one row true. |
| Decision it informs | text | Which option or plan choice changes if it is true. |
| Analysis | text | The single analysis that tests it. |
| Data and source | text | Data request item number or research source. |
| Skill and framework | text | Repo skill and framework that run the analysis. |
| Owner role | enum | One role from `agents/`. |
| Time box and due | date | Default 2 working days per analysis. |
| Prior confidence | enum | High, Medium, Low. |
| Status | enum | open, testing, supported, refuted, inconclusive, parked. |
| Verdict label | enum | Proven, Inferred, Unknown. |
| Evidence | list | Paths, URLs with access dates, data cuts. |
| Implication | sentence | The so-what for the objective. |
| Updated | date | Last change; history kept below the table. |

## Completion rules
1. 3–7 active hypotheses. Park the rest with a reason.
2. Write "True if" and "False if" before any analysis runs. A later change is logged in `00_engagement/decisions.md` with both results shown.
3. At least one hypothesis would change the recommended option if true; at least one is contrarian.
4. A verdict needs evidence references. A sub-agent's verdict is not final until the engagement lead checks the actual output.
5. Inconclusive rows end with a decision: one more time box with named data, or park with a labeled assumption.
6. Never delete rows; history matters for the retro.

## Blank
```markdown
# Hypothesis tracker: <client>
Key question: <...> · Updated: <YYYY-MM-DD>

| ID | Node | Hypothesis | Because | True if | False if | Contrarian | Decision it informs | Analysis | Data / source | Skill / framework | Owner | Due | Prior | Status | Label | Evidence | Implication |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | | | | | | | | | | | | | | open | | | |

## Parked
| ID | Hypothesis | Reason parked | Revisit if |

## Change history
| Date | ID | Change | Reason | Decision ref |
```

## Worked example
Illustrative. "Quenby Analytics" is fictional; all thresholds and results are invented.

```markdown
| ID | Node | Hypothesis | Because | True if | False if | Contrarian | Decision it informs | Analysis | Data / source | Skill / framework | Owner | Due | Prior | Status | Label | Evidence | Implication |
| H1 | 1.1 | We believe most reached accounts sit outside the ICP. | List was built from industry codes only. | ICP-fit share of Q3 reached accounts below 0.5 | Share 0.7 or above | no | Rebuild lists before writing new copy | ICP-fit scoring of 300 reached accounts | DR-3 CRM export | account-research-prospecting / icp-fit-scoring | qualification-analyst | 2026-12-06 | Medium | supported | Proven | 30_analysis/account-research-prospecting__fit-scores.json | Copy changes alone will not move pipeline; fix the list first |
| H2 | 1.3 | We believe meetings are fine and qualification is the bottleneck. | Sales says "lots of meetings, few deals". | Meetings met target while stage-2 rate fell | Meetings missed target | yes | Where WS effort goes first | Stage conversion by month | DR-1 CRM export | analytics-roi / funnel-analysis | revops-analyst | 2026-12-06 | Low | refuted | Proven | 30_analysis/analytics-roi__funnel.md | Meeting volume is the gap, as the diagnostic indicated |
```

## AI fill prompt
```text
Build or update the hypothesis tracker for {client}.
Inputs: key question "{key_question}"; issue tree {issue_tree_path}; gtm-diagnostic constraints {constraints_path}; data request {data_request_path}; analysis outputs so far {analysis_paths}.
Rules:
- Keep 3-7 active hypotheses, each one specific claim tied to an issue-tree node, with "because", "true if" and "false if" thresholds set now. Mark at least one contrarian and at least one that would change the recommended option.
- For each, name one analysis, its data source, the repo skill and framework, an owner role from agents/, a due date (default 2 working days) and a prior confidence.
- When updating verdicts, cite evidence paths; do not move thresholds. If an analysis is inconclusive, record the next step or park it with a labeled assumption.
- Never invent results or data. Keep all rows; log changes in the change history.
Output in the template skeleton.
```
