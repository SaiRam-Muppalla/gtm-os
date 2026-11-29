---
id: messaging-architecture
title: Messaging architecture and matrix
kind: template
use_when: Turn approved positioning into a master narrative, 3 to 5 pillars, proof, and a pillar to persona to proof to objection matrix that all channels reuse.
inputs: [positioning statement, persona cards, claim ledger, language bank, voice rules]
outputs: [master narrative, pillars with proof, persona variants, objection map, matrix, copy angles]
related: [positioning-messaging, positioning, buyer-persona, outbound-sequence, linkedin-post-brief, battlecard]
notion_ids: [MCK-AG-011]
---

# Messaging architecture and matrix

## Purpose
One hierarchy every writer draws from: the narrative sets the argument, pillars are the reasons to choose, proof makes pillars believable, persona variants change emphasis and not the argument, and the objection map pre-empts doubt. Produced by `positioning-messaging` P7 and P8; the copy angles hand off to `outbound-sequences` and `linkedin-content-engine`.

## Fields
| Field | Type | Rule |
|---|---|---|
| positioning_ref | path | Must exist and be approved |
| master_narrative | text | 2 sentences: shift, cost of the old way, new way, result; consistent with the statement |
| pillars[] | 3 to 5 | Mutually exclusive reasons to choose |
| pillar.name, claim | text | Claim in one sentence, customer language |
| pillar.job_or_trigger | text | Which job or trigger it answers |
| pillar.proof[] | ledger IDs | At least one Proven or flagged proof; else `exception: on_hold` |
| pillar.rep_line | text | One sentence a rep can say |
| personas[] | per persona | Lead pillar, emphasis rationale, top 3 objections with response and proof ID |
| matrix | table | Rows pillars, columns personas (and stage if needed): lead message (max 20 words), proof ID, objection, response, call to action, channel |
| copy_angles[] | records | id, persona, pillar, trigger situation, hook idea in customer language, proof ID, objection pre-empted, forbidden claims, channel fit |
| voice | text | 3 to 5 tone words, banned words, required customer terms |
| channel_notes | table | Channel, lead pillar, length, how much proof to include |
| claims_allowed, claims_forbidden | lists | From the claim ledger |
| review_date, owner | text | Default 6 months |

## Completion rules
1. 3 to 5 pillars: fewer means thin differentiation, more means no memorable message.
2. Pairwise overlap check: state in one line how each pillar pair differs.
3. Persona variants keep the same pillar set; change lead pillar, order, proof and wording only, with a one-line reason.
4. No empty matrix cell: write `on_hold` plus the missing evidence.
5. At least 3 distinct angles per priority persona (for example pain-led, outcome-led, switching-led).
6. No hype words; no unsourced numbers; no customer names without permission.
7. Positioning must be approved first; if it is generic or unproven, stop and revisit it.

## Blank
```markdown
# Messaging architecture: <offer> v<n> | positioning ref | owner | review
Master narrative (2 sentences):
## Pillars
| # | name | claim | job or trigger | proof IDs | rep line | status |
Overlap check:
## Persona variants
| persona | lead pillar | why | objection 1 / response / proof | objection 2 | objection 3 |
## Matrix
| pillar \ persona | <persona A> | <persona B> |
## Copy angles
| id | persona | pillar | trigger | hook idea | proof | objection | forbidden | channel |
## Voice rules
## Claims allowed / forbidden
```

## Worked example
Illustrative. Fictional company "Brightmoor Ledger". Not real data.
```markdown
Master narrative: Small freight firms still rebuild the month-end from dispatch exports by hand, and every re-key is a chance for a wrong driver payment. Brightmoor Ledger reconciles those exports into invoices directly, so the close takes hours, not days.
| # | name | claim | proof | status |
| 1 | No re-keying | Imports your existing dispatch export | L-03 | ready |
| 2 | Built by freight bookkeepers | Onboarding led by people who have run a freight close | L-05 (pending) | hold |
| 3 | Fewer pay errors | Driver pay reconciles to the trip record | L-09 (pending) | hold |
Personas: Operations Manager leads pillar 1 (measured on close time). Owner leads pillar 3 (fears a pay dispute).
Angle A-01 | Operations Manager | pillar 1 | trigger: new contract adds vehicles | hook: "your dispatch export is already the invoice" | proof L-03 | objection: "another tool to learn" | forbidden: any time-saved number until L-02 is measured | channel: outbound first touch
```

## AI fill prompt
```
Build the messaging architecture for <offer> from the approved positioning statement, persona cards, claim ledger and language bank. Produce: a 2-sentence master narrative consistent with the statement; 3 to 5 mutually exclusive pillars with proof IDs (mark pillars without Proven proof as hold); a pairwise overlap check; per-persona lead pillar with rationale and 3 objections with responses and proof IDs; the pillar x persona matrix with no empty cells; at least 3 distinct copy angles per priority persona; voice rules; claims allowed and forbidden. Do not invent proof, numbers or customers. If positioning is generic or unproven, say so and stop. US English, no hype, no emoji.
```
