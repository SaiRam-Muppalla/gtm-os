# Answer-first writing (house style for engagement deliverables)

Load before writing any client-facing engagement artifact: charters, memos, steerco updates, readouts, final reports. The structuring method is `gtm-frameworks/references/pyramid-principle.md`; this file adds the formatting and integrity rules GTM-OS deliverables must meet. Drafts written in the client's own voice (posts, notes, emails) follow their own skills, not this file.

## 1. The rule
Lead with the answer. The first sentence a reader sees states the conclusion, recommendation or decision needed. Everything after it supports, qualifies or details it. If you cannot write the first sentence, the analysis is not finished.

## 2. Shapes by artifact

| Artifact | First line | Maximum length (default) | Body order |
|---|---|---|---|
| Stand-up | What changed today, or "no change" | 10 lines | Done → findings → gaps → risks → next → asks |
| Sprint review | Goal met yes/partly/no + reason | 1 page | Shipped → metric reads → learned → decisions needed |
| Steerco update | RAG + governing thought | 1 page main body | Decisions → milestones → KPIs → risks → next fortnight → approvals |
| Decision memo | The recommendation and its so-what | 2 pages | SCQA → options → scoring → risks → ask |
| Diagnosis memo / readout | The binding constraint and what to do first | 2 pages | SCQA → findings → constraints → implications → unknowns |
| Final report | Objective met / partly / not met + headline result | 1 page | Objective / Completed / Results / Quality / Remaining / Next |
| Question round | How many answers are needed and the "all yes" shortcut | 10 questions | Numbered questions with recommended answers → no-reply default |

## 3. Governing thought test
A governing thought passes if all are true:
- [ ] It is a complete sentence with a verb that commits ("Focus outbound on the two tiers that convert", not "Outbound considerations").
- [ ] It answers the reader's actual question (from the charter's key question or the steerco's agenda).
- [ ] It is at most 25 words.
- [ ] A reader who stops after it knows what to do or decide.

## 4. Action titles
Every section heading, slide title and table caption states the takeaway, not the topic.
- Topic title (reject): "Pipeline analysis".
- Action title (accept): "Pipeline misses target because few reached accounts fit the ICP".
Read only the titles in order: they must form the argument.

## 5. Numbers, evidence and labels
1. Every number carries unit, period and source: "<n> qualified opportunities, Q3, CRM export 2026-10-02".
2. Client-reported figures carry `(self-reported)`. Modeled figures carry `(model, base case)`. A third-party figure carries source, year and `(re-verify before use)`, and appears only if it was verified in this session from a fetched source (`gtm-os/references/protocols/evidence-and-claims.md`).
3. Tag key findings `Proven`, `Inferred` or `Unknown` (`gtm-os/references/protocols/evidence-and-claims.md`).
4. No false precision: round to what the data supports. Ranges beat point estimates when inputs are assumptions.
5. Unknowns are stated, with how and when they will be resolved. Never fill a gap with a plausible number.

## 6. Status words
Use only the protocol vocabulary: identified, researched, qualified, drafted, QA-passed, approved, attempted, sent, verified, completed (then replied or converted for outreach). Never write "done", "launched" or "sent" for anything not verified in a log or on screen.

## 7. Format
- Tables for comparisons, lists for sequences, prose only for argument.
- One idea per paragraph; at most 4 sentences per paragraph.
- Bold only the decision or the number that matters, at most once per section.
- Dates as YYYY-MM-DD. US spelling. No emoji.
- Close every memo with "Decisions needed" (numbered, each with a recommended answer and deadline) or "No decision needed".

## 8. Asking the client
- One numbered round per gate. Recommended answer on each scope or authorization item, worded so "yes" accepts it; "not sure" on diagnostic fact items.
- Say what happens with no reply (research and analysis proceed on the recommendations; no contact, publishing or spend).
- Never ask what the data room, profile or public sources already answer.

## 9. Banned patterns

| Pattern | Example to reject | Replace with |
|---|---|---|
| Throat-clearing | "In today's fast-moving landscape…" | Start with the answer. |
| Meta-commentary | "This comprehensive analysis…" | Delete. |
| Hedge stacks | "It may potentially be worth considering…" | One calibrated label: "Inferred:" or "Unknown:". |
| Hype and superlatives | "game-changing", "world-class", "revolutionary" | The specific, evidenced claim. |
| Vague nouns | "leverage synergies", "optimize alignment" | Verb + object + owner + date. |
| Invented precision | "This will lift pipeline by 3.2x" | A labeled model range, or nothing. |
| Activity as result | "We sent many messages" | Counts, status words, outcome. |
| Generic advice | "Post consistently and engage your audience" | The client-specific action, routed to a skill and an owner. |

## 10. Rewrite checklist (run before every client-facing delivery)
- [ ] The first sentence is the answer or the decision needed.
- [ ] Titles alone tell the story.
- [ ] Supporting points are MECE and of one kind (all reasons, or all steps).
- [ ] Every number has unit, period, source and label.
- [ ] Every claim of completed work matches a log or artifact.
- [ ] Length is within the §2 limit; detail moved to an appendix.
- [ ] Decisions needed are numbered with recommendations and deadlines.
- [ ] No banned pattern from §9.

## 11. Before and after (Illustrative; fictional company "Tessaly Cloud")
Before: "Over the past two weeks the team has been working hard across several workstreams. We have made good progress on outbound and content, and we are seeing some encouraging early signs. There are some risks to consider."

After: "Amber: outbound is on track, but content misses its leading target. Decision needed by 2026-12-04: move one content slot a week to the account-research workstream (recommended), or hold for one more sprint. Outbound: 140 approved touches sent and verified, 11 replies, 4 meetings held (CRM, 2026-11-28). Content: 6 posts published, below the 8-post minimum read; no conclusion yet." All figures are fictional.
