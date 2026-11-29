---
id: issue-trees
title: Issue trees
kind: framework
use_when: A question is too broad to research directly and must be split into independently answerable sub-questions before any data is gathered.
inputs: [core-question, decision-and-decider, existing-hypotheses, time-and-data-constraints]
outputs: [issue-tree, evidence-map, research-sequence]
related: [mece, hypothesis-driven, tam-sam-som, five-forces, pestle, competitive-benchmarking, market-intelligence]
notion_ids: [MCK-FR-003]
---
# Issue trees

## Purpose
Decompose one decision question into a MECE branching structure whose leaves are answerable by a named analysis or source. Run it before research starts so that every research task maps to a leaf and every leaf has an owner, evidence type and kill test. Use two tree types: a **diagnostic tree** (why is X happening) and a **decision tree** (should we do X).

## When not to use
- The question is already answerable with one lookup. Look it up.
- The decision is fixed and only needs a plan. Use `gtm-templates/references/workplan.md`.
- You need structure of an argument, not of a question. Use `gtm-frameworks/references/pyramid-principle.md`.

## Inputs
| Input | Rule |
|---|---|
| Core question | One sentence, ends in "?", names an action and a scope (segment, geography, horizon). |
| Decision and decider | Who acts on the answer and by when. |
| Hypothesis | One lead hypothesis, stated as "yes, because ...". If none, write one before building (see `gtm-frameworks/references/hypothesis-driven.md`). |
| Constraints | Time box, data access, budget. They cap tree depth. |

## Procedure
1. Rewrite the core question until it is binary or choice-based. Reject "what should we do about growth".
2. Pick the tree type. Decision tree for go/no-go. Diagnostic tree for causes.
3. Choose the split logic (default order): (a) formula split (market = buyers x spend), (b) process split (awareness > consideration > purchase), (c) segment split (by customer type), (d) force split (see `five-forces.md`). Use one logic per level.
4. Build level 1 with 3 to 5 branches. Run the MECE test: (i) overlap test: can one fact sit in two branches? If yes, redraw. (ii) gap test: if every branch were answered, would the core question be answered? If no, add a branch.
5. Split each branch until each leaf is answered by one named analysis, source or short test. Stop at depth 4 (default). Stop earlier when a leaf is answerable.
6. Tag every leaf with: evidence needed, source type (see `market-intelligence/references/source-playbook.md`), effort (S/M/L), impact if unfavorable (H/M/L), and a kill flag (Y if an unfavorable answer ends the analysis).
7. Sequence: run leaves with kill flag Y and low effort first. Then high impact. Parallelize leaves with disjoint evidence types.
8. Update after each answered leaf. Add a branch for a new consideration. Do not force it into an existing branch. Log each change.
9. Stop when the core question is answered or a kill leaf returns unfavorable.

## Output schema
```markdown
# Issue tree: <core question>
Decision / decider / date: ...
Lead hypothesis: ...
| ID | Branch path | Leaf question | Evidence needed | Source type | Effort | Impact | Kill | Status | Answer | Confidence |
|----|-------------|---------------|-----------------|-------------|--------|--------|------|--------|--------|------------|
Sequence: 1) ... 2) ...
Change log: date | change | reason
```
Status values: identified (open), researched (evidence gathered), completed (answered); a dropped leaf keeps its status with `exception: cancelled`. Confidence values: High, Medium, Low (see `market-intelligence/SKILL.md` confidence labels).

## Interpretation rules
- A leaf with no named source is not a leaf. Split it again or drop it.
- If two leaves need the same data pull, merge their research tasks, not the leaves.
- An unfavorable kill leaf is a result, not a failure. Report it and recommend stopping.
- Deliver the tree as the first artifact of any market assessment. Never present answers without it.

## Failure modes
| Symptom | Cause | Recovery |
|---|---|---|
| Branches overlap | Mixed split logics on one level | Re-split with one logic per level |
| Tree is a checklist | No decision logic linking leaves to the core question | Add the "if all yes then ..." statement at the root |
| 40+ leaves | No depth cap or no priority | Cap depth at 4, drop leaves with impact L and effort L |
| Tree confirms the hypothesis only | Confirmation bias | Add one leaf per branch that would disprove the hypothesis |
| Answers invented to fill leaves | Pressure to complete | Mark leaf `open` with `Unknown`; list the source that would answer it |

## AI execution prompt
```text
Build an issue tree for this core question: {core_question}. Decision and decider: {decision}. Constraints: {constraints}. Lead hypothesis: {hypothesis or "none: propose one first"}.
Rules: rewrite the question to be answerable; choose decision or diagnostic type; level 1 has 3 to 5 MECE branches (state your overlap test and gap test); split to depth 4 max with one split logic per level; every leaf gets evidence needed, source type, effort S/M/L, impact H/M/L, kill flag. Output the markdown table from the output schema, then the research sequence (kill-flag and low-effort leaves first). Do not answer any leaf with invented data; write Unknown and name the source that would answer it.
```
