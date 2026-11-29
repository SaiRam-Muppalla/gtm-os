---
id: seven-s
title: 7S alignment check for a GTM operating model
kind: framework
use_when: Check whether strategy, structure, systems, shared values, staff, skills and style of a GTM function reinforce each other, before or after a change such as growth, a new tool or a restructure.
inputs: [stated strategy, structure and reporting lines, systems and processes, culture and norms, staffing, skills present vs required, how leadership actually decides]
outputs: [seven element summaries, ranked misalignments, minimum changes, alignment outlook]
related: [root-cause-analysis, resource-allocation, gtm-operations, mece]
notion_ids: [MCK-FR-004]
---

# 7S alignment check

## Purpose
Find the tensions between the seven elements that cause operational friction and ensure a proposed fix does not move the misalignment elsewhere. Origin: a well-known management-consulting structuring tool in the public domain of management practice, applied here to GTM operations; use it as a general tool, never as proprietary material of any firm.

## When not to use
- A single recurring process failure: use `root-cause-analysis` (faster, more specific).
- Distributing budget or headcount: use `resource-allocation`.
- Tactical choices (which creative, which keyword).
- When inputs are unavailable and cannot be asked for; guesses make the output meaningless.

## Inputs
Seven short factual descriptions, from interviews, documents and system evidence (not aspiration):
Strategy (priorities, segments, motions), Structure (teams, lines, ownership), Systems (processes, tools, approvals, reporting), Shared values (norms, incentives actually rewarded), Staff (roles, numbers, load), Skills (present vs needed), Style (how leaders actually decide).

## Procedure
1. Write each element as 1 to 3 factual statements, each tagged Evidence, Self-reported or Assumption.
2. Examine the pairs that interact most: strategy-structure, strategy-skills, structure-systems, systems-staff, shared values-incentives, style-systems, skills-staff. Ask of each: reinforcing, neutral or in tension?
3. Record each tension as "Element A versus Element B: tension, causing symptom" with the symptom taken from the pain points.
4. Rank by operational impact on named pain points (default scoring: impact 1 to 3 x breadth 1 to 3).
5. For each significant tension, name the element that should change and the smallest change.
6. Re-check each change against all seven elements; if it creates a new tension, redesign or sequence it.
7. Do not change more elements than necessary; sequence changes with growth.
8. State the alignment outlook: largely aligned with isolated gaps, or multiple reinforcing misalignments needing sequenced change.
9. Re-run every two quarters (default) and after growth or restructure.

## Output schema
```markdown
# 7S check: <function> (<date>)
| Element | Current state (facts) | Evidence tag |
Misalignments (ranked): n. <A> vs <B>: <tension>, causing <symptom>; impact score
Recommended changes: change, element changed, expected effect, re-check result across 7 elements, friction cost
Alignment outlook: <statement>
Open questions / assumptions:
```

## Interpretation rules
- Several tensions after growth is normal; use the ranking to find the one driving current pain.
- The diagnostic value is in relationships between elements, not in seven independent lists.
- Present style findings as operating behavior and effect, never as personal criticism.
- Treat informal decision-making as a finding about systems when no documented process exists.

## Failure modes
- Seven isolated checklists with no pairs examined.
- Changing every element at once.
- Writing aspiration (the values poster) instead of rewarded behavior.
- Using it on a narrow process bug.
- Not re-checking the fix against all seven.
- Personality critique under "style".

## AI execution prompt
```
You are applying a 7S alignment check to a GTM function (a general management structuring tool; do not describe it as proprietary to any firm). Ask for any missing element description; do not invent. Then: (1) summarise each element in 1 to 3 factual statements tagged Evidence, Self-reported or Assumption; (2) identify tensions between interacting pairs, each as "A versus B: tension, causing symptom"; (3) rank by impact on the stated pain points; (4) for each significant tension recommend the minimum change, naming the element; (5) re-check every change against all seven elements and report any new tension; (6) give an alignment outlook and the friction cost of each change. Output sections: Element Summary, Misalignments (ranked), Recommended Changes, Alignment Outlook, Open Questions.
```
