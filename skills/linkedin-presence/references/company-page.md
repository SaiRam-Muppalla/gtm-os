# Company page: setup and positioning

Load when creating or editing a LinkedIn company page. Free features only. Creating a page is an account-level change: [APPROVAL] first.

## 1. Preconditions
- The owner has a real, complete personal profile (pages created from empty profiles can be refused; check on screen).
- The brand name, logo, tagline, website and positioning are supplied by the client (`profiles/`). Use only the current brand name; never a retired name.
- Decide the page's role: credibility for buyers, home for company posts, employer-brand page, or a light placeholder. Most early-stage companies need a credible light page plus the founder's personal posting; page posts get less reach than personal posts in many reports, so do not make the page the main channel by default. (Directional; Socialinsider/Ordinal-type benchmarks differ; re-verify before use.)

## 2. Fields
| Field | Rule |
|---|---|
| Name | Exactly the brand name. |
| Public URL | Brand name or a short variant; consistent with the website. |
| Tagline | One line: who you help + outcome, in the client's words. |
| Logo and banner | Supplied assets; correct sizes shown by the editor; banner states the offer in large type. |
| Industry, size, type | Honest, from the client's real status (do not inflate headcount). |
| Website | The live site. |
| About | Problem → what you do → who it is for → how to start. Service categories buyers search for; abstract away internal delivery details. Keyword-aware, plain. Status honesty: if a product is concept stage, say so. |
| Specialities / services | 3-5 categories matching the personal profile topics. |
| Custom button | Use a free option (visit website / contact) only; skip anything labelled Premium. |
| Featured / pinned post | A strong, true post that matches the About. |
| Admins | Founder plus one backup (approval needed to add). |
| Location | Real. |

## 3. Positioning rules
- Present service categories, not internal delivery mechanics.
- No client logos, case results, user counts or revenue unless supplied and permitted. Use placeholders: `[CLIENT TO SUPPLY: proof]`.
- Same topics as the founder profile and the posting plan.
- One brand voice; humanized; no hype.

## 4. Launch checklist
1. Spec approved (`40_strategy/linkedin-presence__company-page-spec.md`): every field's exact text.
2. Create the page; fill fields one by one; save; reload; compare to the spec; screenshot.
3. Link the founder's profile Experience entry to the page (approved).
4. Publish 1-2 starter posts through `linkedin-content-engine` (approved text), not before the page is complete.
5. Invite the team to follow only through personal requests by the founder; no paid invites, no bulk invite tools, no fake follower growth.
6. Log in `60_execution/linkedin-presence__change-log.jsonl`.

## 5. Failure modes
| Symptom | Cause | Recovery |
|---|---|---|
| Page creation blocked | Profile incomplete or account flags | Stop; report; do not create alternate accounts. |
| Page reads as an internal brochure | Delivery detail exposed | Rewrite as service categories and outcomes. |
| Inflated size or claims | Template filler | Use the real figures or leave the field honest. |
| Page and profile disagree | Topics not shared | Run the consistency audit. |
