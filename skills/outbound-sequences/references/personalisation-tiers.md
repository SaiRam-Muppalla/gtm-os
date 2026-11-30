# Personalisation tiers

Load in P4. Personalisation is a claim about a real person or account: it must be true, relevant and sourced. Scale personalisation by account value, not by what the tool can fake.

## Tier definitions
| Tier | Applies to | What is personalised | Effort (default) | Source requirement |
|---|---|---|---|---|
| 1: Hand-built | Tier A accounts | Opening built on a specific signal or the person's own public statements; the problem framed in their words; tailored proof; a specific ask; reviewed by a human before approval | 15 to 30 min per message | Every claim cites a fetched URL and quote in the brief |
| 2: Segmented plus one line | Tier B accounts | Segment angle plus one verified, specific line about the account or role | 3 to 5 min | One sourced fact per message |
| 3: Templated with fields | Tier C accounts | Name, company, role, one signal field (for example "your open role for X") | Under 1 min via template | Merge fields come from verified columns; render test passes |
Never promote a message to a higher tier label than the work done. Never imitate Tier A with generic flattery.

## Personalisation hooks (ranked by strength)
1. A dated company event tied to the offer (tender notice, expansion, hiring in the function, new leader).
2. The person's own public statement on the topic (post, talk, interview): quote or summarise accurately.
3. A shared context that is real: mutual contact (with consent), same event, same community.
4. A role-level pain that is common in the segment, stated as a question, not a claim about them.
5. Competitor or incumbent news that affects them.
Weak hooks to avoid: congratulating on generic milestones, "love what you are doing", location compliments, school ties without relevance.

## Field rules
| Field | Rule |
|---|---|
| first_name | Use the name as written by the person or company; if uncertain, use full name or omit |
| company | Use the common trading name unless a legal name is required |
| role | Use only if verified within 30 days |
| signal_line | One sentence max, from the brief, with a source URL stored in the message record |
| proof_point | From the client's approved proof library only; else placeholder |
| ask | One only |
Do not use inferred personal attributes (age, ethnicity, health, family, politics). Do not mention that you "saw their profile" in a way that feels surveillance-like; reference the public statement itself.

## Writing procedure per message
1. Read the brief; pick one hook with a source.
2. State why you are writing in one sentence; make the connection to the offer explicit, not implied.
3. Add one proof or specific value statement (real or placeholder).
4. Ask one question with low friction.
5. Remove every sentence that does not change what the reader does.
6. Check: could this message be sent to 100 other people unchanged? If yes for Tier A or 2, rewrite.
7. Run the render and fact checks.

## AI-tell checklist (reject if any are present)
- Opening with a compliment or "I came across your profile" with no concrete reason.
- Em-dash pairs, triple lists, "game-changer", "unlock", "leverage", "synergy", "delve", "streamline", "in today's fast-paced".
- Rhetorical question stacks; invented urgency; "quick question" followed by a pitch.
- Vague claims: "we help companies like yours grow".
- Overlong paragraphs; more than 3 short paragraphs in touch 1.
- Overly formal or overly casual relative to the client's voice rules.
- Placeholder remnants and unresolved merge fields.

## Illustrative examples (fictional companies; marked Illustrative)
Tier A (Illustrative; fictional "Northbeam Logistics" announced a new regional hub):
Subject: northbeam's new regional hub
"Hi Asha, I saw that Northbeam opened the second hub in Pune this quarter [source: company newsroom, dated]. Teams opening hubs usually hit a training backlog for new floor leads. We run short, on-site skills sprints for exactly that. Is onboarding at the new hub something you are planning for this half? If it is not on your list, I will leave it there. Ravi, Example Co, <address>. Reply 'stop' and I will not write again."
Tier C (Illustrative template):
Subject: {role_function} hiring
"Hi {first_name}, I noticed {company} is hiring for {role_title} [posting dated {date}]. We help teams in {segment} with {specific outcome}. Worth a short chat about how others handled the ramp? {sender_name}. Reply 'stop' to opt out."
These examples are fictional; do not reuse the facts.

## QA rubric for messages (1 to 5; pass is every score 4 or above and zero compliance failures)
Relevance to their actual situation; personalisation accuracy (verifiable); clarity of what the client does; credibility (no invented claims or numbers); voice (peer to peer, plain, no hype, no flattery, no AI tells); ask (low friction, single); mechanics (length, correct name and organization, brand, identity and opt-out present, links within policy).

## Message record
Store per message: prospect id, channel, touch, variant id, text, personalisation fields with source URLs, compliance basis, QA scores, approval id, status, timestamps. Conforms to `gtm-os/references/schemas/message.schema.json`.
