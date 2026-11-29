---
id: root-cause-analysis
title: Root cause analysis (5 whys and fishbone)
kind: framework
use_when: A specific operational problem recurs and the fix must target the cause that stops recurrence, not the visible symptom.
inputs: [specific problem instance, examples, prior fix attempts, actors and systems at each stage, constraints]
outputs: [problem statement, why-chain, cause map, root causes with predictions, corrective action, recurrence metric]
related: [seven-s, resource-allocation, hypothesis-driven, issue-trees, gtm-operations]
notion_ids: [MCK-FR-018]
---

# Root cause analysis

## Purpose
Trace a recurring problem to the layer where a change would prevent recurrence. Origin: continuous-improvement and quality practice (Toyota Production System, Lean, Six Sigma); not a consulting-firm method.

## When not to use
- Whole-model coherence: `seven-s`.
- Budget or headcount distribution: `resource-allocation`.
- A one-off with no recurrence risk and trivial cost.
- A vague complaint ("things are always late"): get a specific instance first.

## Inputs
1. A precise instance: what happened, when, how noticed, cost.
2. 2 or more instances if available, with system timestamps or artifacts.
3. Prior fixes and outcomes (worked, partly, failed).
4. People, teams, tools involved at each step (map from `gtm-operations` P1).
5. Constraints on the fix.

## Procedure
1. State the problem as an observable fact with date and measure ("Q3 launch email sent two days after the agreed date").
2. Why #1: record the immediate cause, with evidence (log, message, document).
3. Ask why of that cause. Repeat for at least five iterations or until no new distinct cause appears. At each step test: if this cause were absent, would the problem have been avoided? Discard restatements of the symptom.
4. Where causes are plural, group them in a fishbone: process, information, tools, capacity, incentives and ownership, external. Do not force a single chain.
5. Reject causes that stop at a person's attitude or speed; ask what process, information, tool or incentive allowed it.
6. Choose root causes: the points where change prevents recurrence. Write each with a prediction: "if X had existed, this instance would not have occurred".
7. Validate: check a second instance, or a system query, or a counterfactual (an instance where X existed and the problem did not occur). Label Proven or Inferred.
8. Compare with prior fixes: a failed fix aimed elsewhere supports the root cause lying elsewhere; a fix aimed here that failed means re-open the chain.
9. Recommend the smallest corrective action targeting the root cause; add a verification metric (recurrence count, cycle time) with baseline and review date no later than 90 days.
10. Recurrence test: could the problem still happen in a similar way with the fix in place? If yes, the analysis stopped too early.

## Output schema
```markdown
# Root cause analysis: <problem>
Problem statement (fact, date, measure, cost):
Why-chain: 1. <cause> (evidence) ... 5+. <cause>
Fishbone (if plural): process | information | tools | capacity | incentives/ownership | external
Root cause(s): <statement>; prediction: "if ... then ..."; label Proven|Inferred
Prior fixes vs root cause: <consistency>
Corrective action: <specific mechanism>, owner, date; why it prevents recurrence
Verification: metric, baseline, review date, success threshold
```

## Interpretation rules
- Several root causes can coexist; state them together.
- A correlation (it happens on Mondays) is a lead, not a cause, until the mechanism is shown.
- The right fix is usually a missing checklist, field, owner, trigger or handoff, rarely a reminder.
- If no clear cause emerges, collect more instances; do not proceed on a weak diagnosis.

## Failure modes
- Stopping at two whys.
- Blaming individuals.
- Analysing a generalised complaint.
- Treating a coincidence as a mechanism.
- Ignoring failed prior fixes.
- Corrective action that only reduces visibility.

## AI execution prompt
```
You are running a root cause analysis (continuous-improvement method; not a consulting-firm method). Ask for a specific instance with date, measure, prior fix attempts, actors and systems if not provided; refuse generalised complaints. Then: (1) state the problem as an observable fact; (2) build a numbered why-chain of at least five whys with evidence per step, discarding restatements; (3) group plural causes in a fishbone; (4) reject person-blame and continue to the process, information, tool, capacity or incentive cause; (5) state root causes each with an "if X had been in place" prediction and a Proven or Inferred label; (6) cross-check against prior fixes; (7) recommend a specific corrective action and a verification metric with baseline and review date; (8) apply the recurrence test. Output: Problem Statement, Why-Chain, Root Cause(s), Corrective Action, Verification. Never invent incidents.
```
