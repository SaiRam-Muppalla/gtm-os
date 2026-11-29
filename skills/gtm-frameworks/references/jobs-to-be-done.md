---
id: jobs-to-be-done
title: Jobs-to-be-Done (JTBD)
kind: framework
use_when: Decide what customers are really trying to achieve, why they switch, and which segments share a job, before writing an ICP, positioning or product priorities.
inputs: [interview transcripts, voc corpus, churn and win/loss notes, support tickets, customer tiers]
outputs: [job statement, forces of progress, triggers, old way, success criteria, evidence strength]
related: [customer-research, positioning-messaging, icp-fit-scoring, customer-journey-mapping, buyer-persona, icp]
notion_ids: [MCK-FR-013]
---

# Jobs-to-be-Done

## Purpose
Describe the progress a customer wants in a specific circumstance, independent of any product. Use the result to segment by job, to choose triggers for targeting, to write positioning in the customer's terms and to set product priorities. Origin: associated with Clayton Christensen's work on innovation, extended by JTBD practitioners (Ulwick, Moesta and others). It is not a consulting-firm framework.

## When not to use
- No direct customer evidence exists and none can be gathered: write a labelled hypothesis only, do not publish it as a finding.
- The question is market size, pricing or channel choice.
- Only demographic targeting is needed for a low-stakes campaign.
- A single anecdote is the only source.

## Inputs
| Input | Required | If missing |
|---|---|---|
| At least 5 transcripts or 60 VOC items for the segment | Yes for "validated" | Label the output "assumed" or "partial" |
| Trigger circumstance per customer | Yes | Probe in interviews (`customer-research` P4) |
| The old way: what they did before | Yes | Same |
| Customer's own success definition | Yes | Same |
| Churn or poor-fit accounts | Preferred | Note the gap |

## Procedure
1. Gather evidence across customers: switch stories, VOC items, win/loss, tickets. Tag each with a source ID.
2. Find the triggering circumstance for each switch (what changed or broke, when, who noticed). Group similar triggers.
3. Write the draft job statement: "When [circumstance], I want to [progress], so that [outcome]." Keep it free of product, feature and category words.
4. Split the job into functional (task done), emotional (how they want to feel or avoid feeling) and social (how others see them).
5. Record the forces: push (what is wrong with the old way), pull (what attracts to a new way), anxiety (fears about switching), habit (inertia and attachment). Count how many sources mention each.
6. Record the old way (workaround, competitor, manual process) and why it fell short.
7. Record the customer's success criteria in their words; separate them from the vendor's definition of a won deal.
8. Test the statement against all sources: does it hold for most, and does it still hold if the product changes? If it only makes sense with one feature, rewrite it from the customer's situation.
9. Cluster customers by job. Customers with the same job and different firmographics form one segment; same firmographics with different jobs form two.
10. Grade evidence: validated (3 or more independent sources, at least 2 segments checked or the segment stated), partial (2 sources), assumed (0 to 1 source).

## Output schema
```markdown
## Job: <short name>  | segment: <name> | evidence: validated|partial|assumed (k of N sources)
Statement: When ..., I want to ..., so that ...
Functional: ...
Emotional: ...
Social: ...
Trigger events: | event | observable signal | where detectable |
Old way and shortfall: ...
Forces: push (k of N) ... | pull (k) ... | anxiety (k) ... | habit (k) ...
Success criteria (customer words): "..."  [source IDs]
Counter-evidence: ...
Implications: ICP criteria | positioning angle | message pillar | product priority
```

## Interpretation rules
- A good statement is true for more than one customer and survives product changes.
- Evidence strength decides use: validated feeds positioning and ICP weights; partial feeds hypotheses to test; assumed is never presented as a finding.
- Strong anxiety or habit forces explain stalled deals; messaging should address them with proof, not more features.
- Triggers are the best targeting signals; require an observable signal for each.
- Re-run when the product, price or competitor set changes materially, and at each ICP review.

## Failure modes
| Symptom | Cause | Fix |
|---|---|---|
| Statement names the product or a feature | Written backward from the product | Rewrite from the situation |
| Functional, emotional and social merged | Vague writing | Split into three lines |
| One interview generalized | No counts | Report k of N; label partial |
| Job assumed identical across a firmographic segment | Segmenting by demographics | Cluster by job and trigger |
| Statement used once and never revisited | No cadence | Tie to the ICP review date |
| Invented customer quotes | Gap filling | Use only exact quotes with source IDs |

## AI execution prompt
```
Apply Jobs-to-be-Done to the evidence supplied (transcripts, VOC items, win/loss, tickets), each with a source ID. Do not use outside knowledge about the customers.
1. Extract the triggering circumstance and old way per source.
2. Write the job statement "When [circumstance], I want to [progress], so that [outcome]" with no product or feature words.
3. Split functional, emotional, social. Count push, pull, anxiety, habit as k of N sources, with exact quotes and source IDs.
4. List customer success criteria in their words.
5. Test the statement against every source; list sources that contradict it.
6. Grade evidence: validated (3+ independent sources), partial (2), assumed (0-1).
7. List observable trigger signals and where each could be detected.
8. Output in the schema. If evidence is thin, say so first and recommend interviews (customer-research P4).
US English, no hype, no emoji.
```
