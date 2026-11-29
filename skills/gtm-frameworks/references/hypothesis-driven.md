---
id: hypothesis-driven
title: Hypothesis-driven problem solving
kind: framework
use_when: A decision or diagnosis is needed under time pressure and analysis must be aimed at the evidence that could change the answer.
inputs: [decision question, available evidence, time and resource for testing, structure of the option space]
outputs: [hypothesis log, tested conclusion, remaining uncertainties, next test]
related: [mece, issue-trees, experiment-design, prioritization-matrices, gtm-strategy]
notion_ids: [MCK-FR-002]
---

# Hypothesis-driven problem solving

## Purpose
Form a specific, falsifiable answer early, then collect only the evidence that would confirm, reject or refine it. Use it to pick a segment, motion or cause of a metric change quickly, and to keep research tied to a decision.

## When not to use
- No basis exists for any starting view and the space is unexplored: do exploratory research first (`market-intelligence`, `customer-research`), then return.
- The decision is irreversible and evidence is thin: add a cheap test or discovery sprint before committing.
- The hypothesis cannot be stated so it could be wrong: reframe it.

## Inputs
| Input | Required | If missing |
|---|---|---|
| Decision question | Yes | Write it; confirm |
| Evidence at hand (even partial) | Yes | List as Unknown; start with the hypothesis and a data request |
| Time and budget for tests | Yes | Default: 2 weeks, no spend |
| MECE option space | Recommended | Build with `mece` first |

## Procedure
1. Write the question as one sentence ending in a decision.
2. State the hypothesis: "We should/will X because Y, which holds if Z." It must name a segment, mechanism or cause, not a theme.
3. Decompose: list 2 to 4 conditions that must all be true (the supporting branches). Map each to a branch in the MECE tree where possible.
4. For each condition, name the cheapest evidence that would confirm or kill it, the source, the owner and the date. Define a kill threshold before looking at data (e.g. "refuted if fewer than N of 20 interviewed buyers name this pain unprompted").
5. Gather only that evidence. Prefer first-party data (CRM, calls, product data) over third-party claims. Label each item Proven, Inferred or Unknown.
6. Test: for each condition mark supported, refuted, partly supported or untested. Include the strongest disconfirming evidence found, not only supporting evidence.
7. Decide: all conditions supported, proceed; one refuted, refine the hypothesis and loop to step 3 (maximum 3 loops by default, then escalate); evidence missing and cost of error high, run the cheapest test.
8. Write the recommendation with its evidence, its remaining assumptions and the "fails if" statement. Keep the hypothesis log open; revisit at each review.

## Output schema
```markdown
Question: <decision question>
| # | Hypothesis | Must be true | Evidence needed (source, owner, date) | Kill threshold | Result (supported, refuted, refined, untested) | Evidence label | Next step |
Working answer: <one sentence>
Fails if: <observable condition>
Remaining assumptions: <list with verification tasks>
```

## Interpretation rules
- A surviving hypothesis is provisional. State confidence and what would reverse it.
- Refuted hypotheses are findings; keep them in the log with the reason.
- If the kill threshold was set after seeing the data, discard the result and re-test.
- Agreement with leadership opinion is not evidence.
- Treat model-generated "facts" as unverified until sourced (`gtm-os/references/protocols/evidence-and-claims.md`).

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Hypothesis too vague to test | Theme not claim | Add segment, mechanism and a measurable condition |
| Only supporting evidence cited | Confirmation bias | Require the strongest disconfirming item per condition |
| Endless research | No kill threshold or deadline | Set thresholds and a date; decide on what exists |
| Hypothesis changed silently | No log | Log every refinement with reason |
| Invented evidence to close the loop | Pressure for an answer | Mark Unknown; propose the cheapest test |
| Stuck after 3 loops | Wrong option space | Rebuild the MECE structure |

## AI execution prompt
```
Apply hypothesis-driven problem solving. Decision question: {{QUESTION}}. Evidence available: {{EVIDENCE_OR_NONE}}. Time and resource for testing: {{LIMITS}}.
1. Restate the decision question in one sentence.
2. State an initial hypothesis as a falsifiable claim with a mechanism; label it a hypothesis.
3. List the 2 to 4 conditions that must be true. For each: the cheapest evidence, its source, a kill threshold set now, and an owner and date.
4. Ask me for any evidence not yet supplied. When I provide it, mark each condition supported, refuted, partly supported or untested, citing the evidence and including the strongest counter-evidence.
5. If refuted or partly supported, refine and repeat (max 3 loops).
6. Output the hypothesis log, the working answer, a "fails if" statement and remaining assumptions.
7. Never invent data. If evidence does not exist, say the hypothesis is unresolved.
```
