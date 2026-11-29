---
id: mece
title: MECE problem structuring
kind: framework
use_when: A broad GTM question (where to grow, why a metric moved, which segments exist) must be split into non-overlapping, complete branches before analysis.
inputs: [single-sentence question, business context, existing categorization, attribute candidates for the cut]
outputs: [MECE tree with one-line definitions, overlap and gap test log, sample items per branch]
related: [hypothesis-driven, issue-trees, growth-opportunity-mapping, prioritization-matrices, gtm-strategy]
notion_ids: [MCK-FR-001]
---

# MECE problem structuring

## Purpose
Split a question into branches that do not overlap (mutually exclusive) and together cover the whole space (collectively exhaustive), so analysis neither double-counts nor misses a category. Use it to build segment structures, diagnostic trees for metric drops, option lists and report skeletons. It structures thinking; it is not the analysis.

## When not to use
- The question is still vague: sharpen it first (step 1).
- You need a causal drill-down with quantified branches: use `issue-trees`.
- The space has no natural cut attribute and forcing one distorts it: use a plain list and say it is not MECE.
- Fewer than 3 items exist: no structure needed.

## Inputs
| Input | Required | If missing |
|---|---|---|
| Question the structure answers | Yes | Draft it, confirm with the client, then proceed |
| Business context and current categorization | Yes | Ask; compare the new cut to the current one |
| Real or illustrative sample items (customers, causes, channels) | Yes, 5 per test | Ask for 5 real examples; if none, label items Illustrative |

## Procedure
1. Write the question as one sentence with a measurable end (e.g. "Which customer groups should we target in the next 12 months to maximize qualified pipeline?").
2. Pick the cut attribute for level 1. Prefer one that drives a decision: need or trigger, buyer type, firmographic size, channel, funnel stage, lifecycle stage. Use one attribute per level.
3. Draft 3 to 5 branches. Add an explicit "Other" branch only to hold residue, and cap it at a small share; if it grows, redraw the cut.
4. Write a one-line membership rule for each branch ("belongs here if...").
5. Overlap test: take 5 sample items; assign each to exactly one branch. Any item with two homes means redraw rules or attribute.
6. Gap test: list 5 plausible items you would expect to see; any with no home means add a branch or widen a rule.
7. Go one level deeper only where a decision needs it; keep each parent to 3 to 5 children.
8. Name one real or Illustrative example per leaf.
9. Compare with the client's existing categories; explain differences.
10. Hand the tree to analysis (`hypothesis-driven`, `prioritization-matrices`). Revisit the tree if evidence breaks a rule.

Common GTM cuts (defaults):
| Question | Level-1 cut |
|---|---|
| Where to grow | Lenses: existing/new customers x existing/new offer (see `growth-opportunity-mapping`) |
| Why did conversion drop | Who comes in, what they experience, what is offered, external factors |
| Which segment | Need or trigger, then size band, then channel reachability |
| Where does budget go | Fixed, discretionary by horizon, contingency |

## Output schema
```markdown
Question: <one sentence>
Cut attribute (level 1): <attribute>
| Branch | Membership rule | Example item | Sub-branches (if any) |
|---|---|---|---|
Overlap test: <5 items, each with its single branch>
Gap test: <5 expected items, each with its branch or "ADDED branch X">
Existing categorization comparison: <differences and reason>
Assumptions: <labelled>
```

## Interpretation rules
- A tree is a hypothesis about the space; it earns trust only after both tests pass on real items.
- If the tests cannot be run cleanly, the cut is at the wrong level; change the attribute, not the data.
- Do not weight branches by size unless sized evidence exists (`tam-sam-som` for market size).
- More than 5 top-level branches: group them.

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Branches look MECE but one item fits two | Mixed attributes (e.g. size and industry on one level) | Split into two levels with one attribute each |
| "Other" holds most items | Wrong cut | Choose the attribute that actually varies |
| Tidy tree, no decision follows | Question too vague | Rewrite the question to name the decision |
| 8 to 12 top branches | No grouping | Group into 3 to 5 parents |
| Invented segment sizes | Pressure to quantify | Leave size as Unknown and request the data |
| Tree frozen after contradicting evidence | No revisit step | Re-run overlap and gap tests when new data arrives |

## AI execution prompt
```
Structure the following question using MECE. Question: {{QUESTION}}. Context: {{CONTEXT}}. Existing categories: {{EXISTING_OR_NONE}}.
1. Restate the question as one sentence; confirm it if it changes meaning.
2. Choose one cut attribute for level 1 and justify it by the decision it supports.
3. Propose 3 to 5 branches with one-line membership rules.
4. Run the overlap test on 5 sample items and the gap test on 5 expected items; show the table; fix the tree until both pass.
5. Output using the Output schema. One example per leaf (real if supplied, else marked Illustrative).
6. Do not invent statistics, market sizes or company facts; ask me or mark Unknown. Label assumptions.
```
