---
id: pyramid-principle
title: Pyramid principle (answer-first, SCQA, MECE grouping, so-what test)
kind: framework
use_when: Structuring any recommendation, memo, readout or steerco update so the decision-maker gets the answer first and can check the logic underneath it.
inputs: [audience, question the reader needs answered, findings with evidence, decision needed]
outputs: [governing thought, SCQA introduction, key-line pyramid, action titles, decisions-needed list]
related: [mece, issue-trees, hypothesis-driven, engagement-lifecycle, decision-memo, steerco-update, executive-report]
notion_ids: []
---

## Purpose
Turn finished analysis into a communication a busy decision-maker can act on after reading one sentence and verify by reading down. Adapted from Barbara Minto's Pyramid Principle. The structure is: one governing thought at the top, 2–5 supporting key-line points below it, evidence below each point. Every level answers the question the level above raises ("why?", "how?" or "what are they?").

## When not to use
- The analysis is not finished, so no answer exists yet. Go back to `hypothesis-driven`; never dress up an open question as an answer.
- Exploratory brainstorming or open-ended workshop material, where options must stay unranked.
- Drafts written in the client's own voice (posts, notes, emails): use the voice rules of the relevant content skill.
- Legal, contractual or compliance text that must follow a mandated structure.

## Inputs
| Input | Rule |
|---|---|
| Audience | The named reader role and what they already know. |
| Reader's question | The one question they need answered (from the charter's key question, the steerco agenda, or the ask). |
| Findings | Each with evidence references and a Proven / Inferred / Unknown label. |
| Decision needed | What the reader must decide, by when, and the consequence of delay. If none, say "for information". |

## Procedure
1. Name the reader and their question in one line each. If you cannot, ask before writing.
2. Write the governing thought: the answer to that question, as one complete sentence of at most 25 words, with a committing verb. Test: a reader who stops here knows what to do or decide.
3. Write the SCQA introduction, at most 4 sentences:
   - Situation: a fact the reader already accepts.
   - Complication: what changed or what is wrong (evidence-backed).
   - Question: the question the complication raises (usually the reader's question).
   - Answer: the governing thought.
4. Choose the key-line logic:
   - Inductive (default for recommendations): 2–5 parallel points of the same kind (all reasons, or all actions, or all options), which together support the governing thought.
   - Deductive (use only when the reader must follow a chain): a premise, a second premise, and the conclusion. Never more than 3 steps.
5. Write the key-line points. Make them MECE (`mece`): no overlap; together they fully support the governing thought; one kind of point per group. Order them by importance, by time or by structure, and say which.
6. Support each key-line point with evidence: data cuts, sources, examples, each labeled. Push detail down; never up.
7. Run the so-what test on every point at every level: ask "so what?" until the sentence states a consequence for the reader's objective. A point that cannot pass is either moved to the appendix or deleted.
8. Run the vertical test: read each point and check the points under it answer the question it raises. Run the horizontal test: points in one group are of one kind and do not overlap.
9. Convert every heading and slide title into an action title (the takeaway, not the topic). Read only the titles in order; they must form the argument.
10. Close with "Decisions needed": numbered, each with a recommended answer, deadline and consequence of delay; or "For information, no decision needed".

## Output schema
```markdown
# <Action title = governing thought, ≤ 25 words>
For: <reader role> · Question: <reader's question> · Decision needed by: <YYYY-MM-DD | none>

<Situation.> <Complication.> <Question.> <Answer.>

## <Key-line point 1 as an action title>
- <Evidence 1, with source and label>
- <Evidence 2, with source and label>

## <Key-line point 2 as an action title>
- ...

## <Key-line point 3 as an action title>
- ...

## Decisions needed
1. <Decision> — Recommended: <answer>. Deadline: <date>. If delayed: <consequence>.

## Appendix
<detail, method, data tables>
```

## Interpretation rules
- If the governing thought needs "and" to join two claims, there are two messages: split the document or pick the one the reader asked about.
- If there are more than 5 key-line points, group them into 2–4 higher-level points; more than 5 means the grouping is not finished.
- A key-line point without evidence underneath is an assertion: label it Inferred or Unknown, or cut it.
- Ordering signals meaning: by importance for recommendations, by time for plans, by structure (for example funnel stage) for diagnoses. State the order used.
- The pyramid is a test of the thinking, not only the text. If it will not hold together, the analysis has a gap: return to the hypothesis tracker.
- Bad news goes in the governing thought when it is the answer. Never bury a miss below the fold.

## Failure modes
| Symptom | Likely cause | Fix |
|---|---|---|
| Opening with background or method | Writing in the order the work was done | Move the answer to line one; method to the appendix. |
| Topic titles ("Market overview") | No so-what applied | Rewrite as takeaways. |
| Key-line points mix reasons, actions and facts | Horizontal test skipped | Regroup by one kind. |
| Overlapping points | Not MECE | Redraw boundaries with `mece`. |
| A confident governing thought on Unknown evidence | Over-claiming | Label it Inferred or Unknown; state what would confirm it. |
| A model invents supporting numbers to fill the pyramid | Pressure to complete the structure | Leave the slot as "Unknown: <data needed>"; never fabricate. |
| Ten decisions requested | No prioritization | Ask for the 1–3 decisions that unblock the most work. |

## AI execution prompt
```text
You are structuring a client-facing deliverable with the pyramid principle.
Inputs: reader role = {reader}; reader's question = {question}; findings (each with evidence and a Proven/Inferred/Unknown label) = {findings}; decision needed = {decision_or_none}.
Steps:
1. Write the governing thought: one sentence, at most 25 words, a committing verb, answering the reader's question.
2. Write a SCQA introduction of at most 4 sentences.
3. Choose inductive (default) or deductive logic and write 2-5 key-line points that are MECE and of one kind; state the ordering used.
4. Under each point list the supporting evidence with its source and label. Do not add any fact, figure or example that is not in the findings; if support is missing, write "Unknown: <data needed>".
5. Apply the so-what test to every line; move or delete lines that fail.
6. Turn every heading into an action title; check that the titles alone tell the argument.
7. End with numbered "Decisions needed", each with a recommended answer, deadline and consequence of delay, or "For information, no decision needed".
Output in the markdown skeleton provided. Use US spelling, no hype words, no emoji.
```
