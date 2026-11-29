# Voice and humanizing

Load at P6 (writers) and P7 (QA). Goal: posts that read like the client wrote them, with no AI tells and nothing invented.

## 1. Build the voice kit (once per client)
1. [ASK] for 3-5 samples of the client's own writing (posts, emails, messages). Do not scrape other people.
2. Extract, with evidence from the samples: average sentence length, paragraph length, how they open and close, words they use and avoid, humour level, first-person usage, how they refer to the company and to themselves, language mix (for example English with local-language terms), punctuation habits.
3. Write the kit as 10 lines: 5 do, 5 do not, with one quoted example each from the samples.
4. If the client's voice is unknown, write plain, specific, first-person, and mark "voice unverified" in the draft record.
Store in `10_context/linkedin-voice-kit.md`.

## 2. Writing rules
- First person, plain words, concrete nouns. Short sentences mixed with a few longer ones.
- One idea per post. Cut the second idea into another post.
- Specifics beat adjectives: a place, a tool, a count the client supplied, a before and after.
- Say what happened and what you think. Do not announce lessons ("Here are 5 lessons I learned").
- No flattery, no hype, no urgency theatre.
- Never invent a person, quote, anecdote, number, result, client or photo provenance. If a post needs a story, write `[TRUE STORY NEEDED: <what moment, what detail>]` and [ASK].
- When the client's story is real but thin, write less; do not pad.

## 3. AI-tell checklist (fix every hit)
| Tell | Fix |
|---|---|
| Openers such as "In today's fast-paced world", "Let's dive in", "Here's the thing", "Game-changer" | Start with the concrete moment or claim. |
| Rule of three everywhere (three adjectives, three bullets, three-beat endings) | Use the number the content has. |
| "Not X, but Y" / "It's not about X, it's about Y" repeated | Use at most once per sprint; state the point directly. |
| Em-dash chains and colon-heavy sentences | Use full stops and commas. |
| Hype words: unlock, leverage, supercharge, elevate, robust, seamless, revolutionize, delve, tapestry, landscape | Replace with the plain verb or delete. |
| Vague authority: "studies show", "experts say", "many founders" | Cite a real source with year, or remove. |
| Symmetric lists of identical length and structure | Vary length; drop the weakest item. |
| Ending with a question to farm comments | End on the payoff, or ask a real question you want answered. |
| Emoji bullets, hashtag stacks, all-caps emphasis | Plain text, at most 3 hashtags. |
| Too-clean certainty, no tension | Add the real constraint, the doubt or the cost, only if true. |
| Every post the same shape | Rotate the pattern (see `post-formats.md`). |
Optional: run the `humanizer` skill (if installed in the runtime) on a draft, then re-run this checklist and the fact-check. Humanizing must never add facts.

## 4. Writer brief (copy-ready for [SUBAGENT:copywriter])
```
Role: LinkedIn writer for <client>. You write one post from the brief below. You have not seen any other draft.
Inputs: brief (path), voice kit (path), post-formats rules, supplied facts list.
Rules: use only facts in the supplied list; where a story or number is missing write [TRUE STORY NEEDED: ...]. No engagement bait, no
hype words, at most 3 hashtags, hook within 140 characters, https:// on links. Do not mention Premium or paid features.
Angle for this draft: <story-led | insight-led>.
Output JSON: { "text": "...", "claims": [ { "claim": "...", "source": "client-supplied | analytics | public-link:<url> | placeholder" } ],
 "hook_type": "...", "format": "...", "open_questions": [ "..." ] }
```

## 5. Judge rubric (for [SUBAGENT:content-strategist], 1-5 each)
| Criterion | 5 means |
|---|---|
| Hook | Specific, within 140 characters, earns the click on "see more". |
| Specificity | Concrete details the reader can picture or verify. |
| Usefulness | The reader can act on, save or forward it. |
| Reason to forward | A named person or situation for which it is worth sending. |
| Voice fit | Matches the kit; a reader who knows the client would believe they wrote it. |
| Accuracy | Every claim has a supplied source; no placeholders left. |
| Compliance | No bait, no Premium, no fake claim, no copying. |
Pass: every score at least 4 and no compliance fail. Output per post: scores for A and B, pick (A, B, or merge), merge instructions, reason in two lines. A merge is rewritten by the judge once and re-scored; two failed rounds go to the Manager and are logged in `00_engagement/decisions.md`.

## 6. Final read-aloud pass
Read the post aloud at normal pace. Cut any sentence you would not say to the target reader across a table. Check the first 140 characters on a phone-width preview. Confirm the post can be understood without the image or link.
