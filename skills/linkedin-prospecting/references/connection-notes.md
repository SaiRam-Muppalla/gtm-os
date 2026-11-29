# Connection notes

Load at P5-P6. Template: `gtm-templates/references/connection-note.md`.

## 1. Limit
- Free accounts: plan for 200 characters including sign-off and spaces. Premium reportedly allows more (about 300) but notes under Premium are out of default scope. The G0 check (open one invite dialog, read the limit and any Premium label, cancel) is the source of truth for the actual limit and quota. Third-party sources disagree on the number of free personalised notes per month (3 vs 10); do not assume. (re-verify before use)
- If the dialog says the personalised-note quota is used or points to Premium: stop; separate confirmation; default is to wait or to send no-note invites only if the client approves that variant.

## 2. Structure (in this order)
1. Their programme or work (one verifiable detail from their own public profile or organisation page).
2. What the client does that fits (one clause, plain words, only supplied facts).
3. A soft, low-friction ask (a view, a short exchange, to stay connected). No meeting request, no link, no deck.
4. Sign off with the sender's first name.

## 3. Rules
- Peer to peer, plain, specific. No flattery, no hype, no "I came across your impressive profile".
- Do not invent mutual connections, shared events, numbers, clients, results or traction. The founder's personal track record is stated as personal, never as the company's, and only if supplied.
- Correct brand name as in the client profile; never a retired name.
- No links, emojis, hashtags or attachments.
- Do not refer to anything private or inferred (family, health, politics).
- One note per person; one contact per organisation in wave 1.
- Regional spelling and names correct; use the name as shown on the profile.

## 4. Variants
Two per segment, one variable different:
| Variant | Ask style |
|---|---|
| Q | Ends with a question about their work ("How are you handling X?") |
| S | Ends with a statement of fit and an open door ("Happy to share what we are seeing.") |
Assign alternately in the order of the approved list. Record `variant` per message.

## 5. Illustrative notes (fictional people and organisations; not for reuse)
- "Hi Asha, saw Northwind Foundation's new rural skilling pilot in Kurnool. We run hands-on tech workshops in tier-2 colleges. Would love to compare notes on what is working. - Ravi" (count with [CODE]; keep under 200)
- "Hi Dev, your note on placement gaps at Lakeview Trust caught my eye. We help colleges close that with on-campus labs. Open to a short exchange? - Ravi"
Replace every detail with a verified one for a real run. These examples are fictional and must not be sent.

## 6. QA rubric (1-5 each)
| Criterion | 5 means |
|---|---|
| Relevance | Directly about their actual programme or role. |
| Personalisation accuracy | The detail is verifiable from the evidence on file. |
| Clarity | The reader knows in one read what the client does. |
| Credibility | No invented claim, number or connection. |
| Voice | Peer to peer, plain, no hype, no AI tells, no flattery. |
| Ask | Low friction; one thing. |
| Mechanics | Within the limit, correct name, organisation, brand, sign-off. |
Pass: every score at least 4 and no compliance failure. Compliance failures: a link in the note; a Premium reference; invented fact; a sender claim not supplied; an excluded person; a note over the limit.
Evaluator output per note: scores, pass/fail, fix list, evidence pointer for the personalisation. A fresh agent evaluates every cycle; maximum 2 rounds then the Manager decides.

## 7. Character count [CODE]
```python
note = "Hi Asha, ... - Ravi"
print(len(note))  # must be <= 200; LinkedIn counts every character including spaces and line breaks
```
Count the final text exactly as pasted. If the dialog shows its own counter, it wins.

## 8. Failure modes
| Symptom | Cause | Recovery |
|---|---|---|
| Notes read the same | Template filling | Require a different evidence detail per person; reject duplicates. |
| Pitch in a note | Ask too heavy | Cut to one soft ask. |
| Flattering opener | Habit | Delete the first clause; start with their work. |
| Evidence thin | Hidden profile | Hold the person or send the generic-but-true variant only if approved. |
