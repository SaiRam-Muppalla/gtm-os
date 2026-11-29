# Message and content rubric

Scores outbound messages (connection notes, DMs, emails, comments, call scripts) and content items (posts, carousels, threads). Version 1.0.0.

## 1. Pass rule
- Messages: every one of the 7 criteria in §2 scores 4 or more, and every compliance check in §3 passes.
- Content items: every criterion in §5 scores 4 or more, and every applicable compliance check passes.
- Score each item separately. Write per-item results in the evaluation's `items`; also store the scores on the item as `qa_scores` (criterion to integer) when the calling skill asks.
- Record `rubric.name: message-rubric` (or `content-rubric`), `version: 1.0.0`.

## 2. Message criteria and anchors
| Criterion | 5 | 4 | 3 | 2 | 1 |
|---|---|---|---|---|---|
| Relevance | Ties to the recipient's actual program, role or stated priority from evidence | Ties to their role and segment, specific enough to be about them | Segment-level only | Generic pitch | Wrong person or irrelevant |
| Personalization accuracy | One detail, verifiable in the person's own evidence, dated within 30 days (default) | Verifiable detail, slightly older or from the company rather than the person | Detail inferred from headline only | Detail not found in evidence | Detail false or invented |
| Clarity | What the sender does, in one plain sentence a stranger understands | Clear with one vague term | Needs a second read | Jargon or several ideas competing | Cannot tell what is offered |
| Credibility | Every claim supported by the profile or a source; no superlatives | One soft unsupported adjective | A claim needing a source lacks one | Unsupported numbers or proof | Invented clients, results or traction |
| Voice | Matches the profile's voice; peer to peer; plain; no AI tells or flattery | One stock phrase | Several stock phrases or slight salesiness | Hype, flattery or obvious AI text | Off-brand or disrespectful |
| Ask | One low-friction ask fitted to the stage (connect, question, resource) | Low friction, slightly vague | Ask too big for a first touch, or two asks | Pitch dump or meeting demand | No ask, or a pressuring ask |
| Mechanics | Within the character limit computed with [CODE]; correct name, organization, brand and sign-off; channel rules met | One cosmetic slip (spacing) | Close to the limit with clumsy truncation, or a minor format breach | Wrong brand or sign-off; link where none is allowed | Over the limit, wrong name or wrong organization |

## 3. Compliance checks (pass or fail each)
Universal, every channel:
1. No invented facts, figures, clients, logos, outcomes or familiarity ("as we discussed", "loved meeting you" without a real meeting).
2. No paid or premium feature used or implied (InMail, Sales Navigator, Boost) unless double-confirmed.
3. Recipient is not suppressed, opted out, already contacted in the window, or excluded by a profile rule.
4. `contact_basis` is recorded and is not `none` or `unknown`; `jurisdiction` is known for email, SMS, WhatsApp and phone.
5. Brand name, sender name and organization match the profile; no retired names.
6. No banned claim from the profile.
7. No deception: no false urgency, fake scarcity, misleading subject or disguised commercial intent.
8. No sensitive inference about the person (health, family, beliefs, finances).

Channel-specific:
| Channel | Checks |
|---|---|
| LinkedIn connection note | Length at or under the recorded limit (default 200) by [CODE]; no links; sign-off per profile; one verifiable detail; no attachment of a pitch |
| LinkedIn DM to a connection | Relevant to why they connected; no pitch dump in the first message; no links in the first message unless requested (default) |
| Email | Truthful From and subject; physical postal address where required (US); working opt-out; notice of source where required; one-click unsubscribe header for marketing mail (`outbound-sequences/references/compliance.md`) |
| WhatsApp or SMS | Opt-in or a recorded lawful basis exists; business-registered sender; otherwise blocked |
| Comment on someone's post | Adds substance to their post; no pitch; no link; approved text |
| Phone script | Identity and purpose stated at the start; opt-out honored; no automated or AI voice for cold calls |

## 4. AI tells and banned phrasing
Score Voice at most 3 if two or more appear, at most 2 if four or more:
- Openers: "I hope this finds you well", "I came across your profile", "I was impressed by", "Quick question", "I wanted to reach out".
- Vocabulary: delve, leverage, synergy, unlock, game-changer, cutting-edge, revolutionize, seamless, robust, elevate, empower, journey, landscape, "in today's fast-paced world".
- Structure: three-part lists of adjectives, stacked rhetorical questions, a summary sentence that restates the message, heavy dash use, exclamation marks in a first touch, emoji in B2B first touches (default).
- Flattery: "amazing work", "huge fan", "inspiring" without a specific, verifiable reason.
- Fake specificity: "companies like yours", "I noticed you're growing" without a cited signal.

## 5. Content criteria (posts, carousels, threads)
| Criterion | 5 | 3 | 1 |
|---|---|---|---|
| Hook | First line earns the next line with a concrete, specific promise or tension | Generic but on-topic opener | Clickbait or no hook |
| Value | Reader learns or can do something specific after reading | Some value, mostly opinion without support | No value; pure promotion |
| Specificity and evidence | Concrete examples, real numbers with sources, or clearly labeled opinion | Vague examples | Invented numbers or stories |
| Voice | Reads as the account owner's own voice per the profile and past posts | Neutral corporate voice | AI tells throughout |
| Audience fit | Matches the pillar, the profile's topics and the stated audience | Loosely related | Off-topic for the account |
| CTA | Asks for a forward, save or reply that fits the objective; no bait | Generic "thoughts?" | Engagement bait ("comment YES") |
| Format and mechanics | Format fits the idea; text within platform limits; visuals rendered and checked; at most 3 hashtags (default); links handled per the platform rules | Minor format issues | Broken format, unreadable visuals, or untested assets |
Anchors 4 and 2 sit between the stated anchors; give the lower score when unsure.

Content compliance checks: no engagement bait, pods or comment-for-link schemes; no invented stories, quotes or numbers; no mislabeled post types to borrow reach; image provenance recorded; no copied text from other creators; schedule time and text approved together.

## 6. Batch checks
- Near-duplicates: if two recipients' messages differ only in the name, Relevance is at most 3 for both unless the segment strategy declares a template tier.
- One per organization when the strategy says so; flag extras.
- Variant integrity: each variant tests one difference; variants are assigned as the plan says.
- Count check: the number of items in the batch equals the number of Tier A/B (or in-scope) records the brief says need drafts.
