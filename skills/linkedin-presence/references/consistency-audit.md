# Consistency audit scorecard

Load at P2 (before) and P6 (after). Score each dimension 0-4 with quoted evidence from the current-state capture.

## Dimensions
| # | Dimension | What good looks like | Evidence to quote | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|---|
| 1 | Topic alignment | The same 3-4 topics appear in headline, About, Featured, experience and the last 20 posts | Headline, About lines, post topic labels | No overlap | One topic overlaps | Two overlap, others drift | Three overlap | All sections and at least 80 percent of posts sit within the topics (default threshold) |
| 2 | ICP clarity | The first screen names who it is for and the outcome | Headline, first 2-3 lines of About | Not stated | Vague audience | Audience or outcome, not both | Both, generic wording | Both, specific, ICP words |
| 3 | Headline | Role + whom + topics; keywords the ICP uses; no buzzwords | Headline | Job title or blank | Buzzwords | Partial | Good, one gap | Clear, searchable, true |
| 4 | About | Problem → approach → proof → next step; first lines carry the point | About | Empty | Generic bio | Story without next step | Complete, minor gaps | Complete, specific, voiced, with next step |
| 5 | Featured | At most 3 items, tied to topics and next steps; previews render | Featured items | None | Off-topic | Relevant, no next step | Relevant with next step | Relevant, next step, verified rendering |
| 6 | Experience and services | Current role matches headline; verified bullets; services as buyer categories | Experience, services | Missing | Outdated | Role only | Role + facts | Role + facts + services aligned |
| 7 | Proof and honesty | Every claim supplied or verifiable; personal vs company record separated | Claims list | Unverifiable claims | Several | One doubtful claim | Verified, thin | Verified, specific proof |
| 8 | Visuals | Photo, banner legible on mobile, on brand | Screenshots | Default | Poor | Acceptable | Good | Cohesive with carousels and page |
| 9 | Voice | Reads like the client; no AI tells | Text vs voice kit | Generic | Several tells | Some tells | Minor | Distinctive |
| 10 | Company page parity (if a page exists) | Brand, tagline, About, services match the profile and posts | Page vs profile | No page needed or missing without reason | Conflicts | Partial match | Mostly | Fully consistent |
| 11 | Activity match | Posting cadence and topics match the promise on the profile | Post dates and topics | None | Sporadic | Some | Regular | Regular and on-topic |
| 12 | Compliance | No Premium reliance, no bait, no mislabelled posts, no fake claims | Scan | Violations | Several | One | Clean, doubt | Clean |
Total /48. Maturity: 0-16 weak; 17-32 developing; 33-42 strong; 43-48 excellent (defaults). Mark dimensions that do not apply `n/a` and scale the total.

## Red flags (fix first)
- A claim the client cannot prove.
- Headline and posts about different things.
- A retired company name or the wrong brand.
- Featured links that need a login or show nothing.
- Premium-labelled elements relied on.
- Founder record presented as company record.

## Findings format
```markdown
# LinkedIn presence audit: <account>, <date>
Total: x/48 (maturity level) | Top 3 gaps by impact
| # | Dimension | Score | Evidence (quote) | Fix | Owner | Date |
Contradictions with posting plan or positioning: ...
Questions for the client (one numbered round, recommended answers): ...
```

## 30/60/90 roadmap skeleton
- Days 0-30: red flags, headline, About, Featured, photo and banner (one section at a time, approved).
- Days 31-60: experience and services, company page parity, recommendations requests, content sprint aligned to topics.
- Days 61-90: re-audit after the sprint, adjust topics from post performance, refresh Featured with the best-performing post.

## AI audit prompt
```
You audit a LinkedIn presence. Inputs: current-state capture (path), ICP and positioning (path), topics list, last 20 posts dataset (path).
For each of the 12 dimensions, quote the evidence, score 0-4 with the anchors above, and propose one fix that uses only supplied facts.
Never invent proof. Flag contradictions. Output the findings format. Do not edit the profile.
```
