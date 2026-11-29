---
profile: <client-slug>
status: drafted          # drafted | approved
last_updated: <yyyy-mm-dd>
confirmed_by: TODO(name of the person who confirmed this profile)
---

# Company context profile: <Client name>

Agents load this file first, before any task. Copy it to `profiles/<client-slug>.md`. Fill every field from facts the client stated or documents the client supplied. Never fill a field from guesses. Every field has an "If unknown" rule: follow it literally. Replace each hint in angle brackets. Keep entries short and checkable.

Conventions
- `TODO(<question>)` marks an unknown. Put the exact question to ask beside it.
- `[stated]` the client said it; `[doc:<path>]` from a supplied document; `[assumption]` a labelled assumption the client has not confirmed.
- Never store personal contact data of private individuals.

## 1. Identity
| Field | Value | If unknown |
|---|---|---|
| Legal and brand name (exact spelling, the only brand to use) | <...> | Ask. Until answered use no brand name in any outward text. |
| Retired or forbidden names | <...> | Ask once; if none, write "none stated". |
| One-line description (what the company is) | <...> | Ask. Do not infer from the website alone. |
| Tagline (only if the client uses one) | <...> | Leave blank; do not invent. |
| Stage (idea, concept, pre-revenue, early revenue, scaling) | <...> | Ask. Treat as the earliest plausible stage until answered. |
| Founder or primary operator (name, role) | <...> | Ask. |
| Website and public pages | <...> | Ask; do not guess URLs. |
| Markets served (geography, sector) | <...> | Ask. Do not assume India-only or global; state "unknown". |

## 2. Offer and pricing (real only)
| Field | Value | If unknown |
|---|---|---|
| Offers (name, what the buyer gets, status: live / pilot / concept) | <...> | Ask. Never describe a concept as a live product. |
| Pricing and packaging (real numbers or model only) | <...> | Write `TODO(pricing)`. Never state, imply or invent a price, discount or range. Use value-based method placeholders. |
| Delivery model (who does the work, how) | <...> | Ask. |
| Differentiators the client states | <...> | Ask. List only what the client stated. |
| Competitors and alternatives the client names | <...> | Research with `market-intelligence`; label as Inferred until the client confirms. |

## 3. ICP and anti-ICP
| Field | Value | If unknown |
|---|---|---|
| Priority segments (role, organisation type, size, geography, trigger) | <...> | Run `customer-research`; mark the output `[assumption]` until confirmed. |
| Buyer, influencer, blocker roles | <...> | As above. |
| Anti-ICP (who is a poor fit and why) | <...> | Ask. Default: none stated; apply only the exclusions in section 6. |
| Qualification weights overrides | <...> | Use defaults in `multi-agent-team/references/scorecards.md`. |

## 4. Proof assets (real only; never invented)
| Asset | Value | Permission to use publicly | If unknown |
|---|---|---|---|
| Customers, logos, case studies | <...> | <yes/no/which> | Write "none supplied". No client name, logo or result appears in any output. |
| Numbers (revenue, users, results, savings) | <...> | <...> | Write "none supplied". Never state or estimate. |
| Credentials, certifications, press, awards | <...> | <...> | Write "none supplied". |
| Personal track record of the founder (separate from company claims) | <...> | <...> | Keep it labelled as personal. Do not attribute it to the company. |
| Testimonials and quotes | <...> | <...> | None. Never write a quote. |

## 5. Voice samples and style
| Field | Value | If unknown |
|---|---|---|
| Voice samples (3 to 5 real posts, messages or paragraphs the client wrote, as file paths in `10_context/inputs/`) | <paths> | Ask for them. Until supplied, write plain, direct, peer-to-peer prose and flag that the voice is unverified. |
| Sign-off and first-person form (for example "I" vs "we") | <...> | Ask. Default "I" for founder-sent notes; sign with the first name only after the client confirms it. |
| Tone rules (do and do not) | <...> | Default: plain, specific, no hype, no flattery, no AI tells. |
| Spelling variant | <...> | Default US spelling in repo files; ask for outward copy. |

## 6. Banned claims, hard rules and exclusions
| Field | Value | If unknown |
|---|---|---|
| Banned claims (statements never to make) | <...> | Default list applies: no revenue, client, user or traction figures; no unsupported superlatives; no claim a concept is live. |
| Categories of people or organisations never to contact (for example government-affiliated people, competitors, students, existing customers, specific sectors) | <...> | Ask. Treat "unknown" as exclude-and-confirm for any borderline person. Never assume a category is allowed. |
| Named individuals or organisations never to contact | <...> | Ask. Write "none stated" if none. |
| Prior outreach to exclude (paths to logs or lists) | <...> | Look in `60_execution/` of earlier engagements; ask for any external list. |
| Compliance or legal constraints (for example anti-spam rules for target countries) | <...> | Ask when sending email or messaging into a new country. Default: no bulk or automated outreach. |
| Standing hard rules from the client | <...> | Ask once. Always applied in addition: humans approve contact and publishing; no paid or Premium features without a separate second confirmation; no fabrication; no CAPTCHA or limit bypass. |

## 7. Channels, accounts, tiers and limits
| Channel | Account owner | Tier or plan (free or paid, from G0, observed) | Limits known (characters, daily, weekly) | Other sessions or tools sending | If unknown |
|---|---|---|---|---|---|
| LinkedIn (personal) | <...> | <...> | <...> | <...> | Run the G0 channel check in `multi-agent-team`; assume free tier and 200-character notes until observed. |
| LinkedIn (company page) | <...> | <...> | <...> | <...> | As above. |
| Email | <...> | <...> | <...> | <...> | No email outreach until the sending domain, authentication and consent basis are confirmed. |
| Other (WhatsApp, X, community) | <...> | <...> | <...> | <...> | No use until the client names the channel and rules. |
Paid or premium features: default "not permitted". A request to use one needs a separate second confirmation in that engagement.

## 8. Approver
| Field | Value | If unknown |
|---|---|---|
| Approver for external actions (name, role) | <...> | Default to the person making the request; confirm at G5. |
| Approval channel and turnaround | <...> | Ask. Default: in-chat, one consolidated ask. |
| Delegates (if any) | <...> | None. Do not accept approval from anyone not named. |

## 9. Time zone and posting windows
| Field | Value | If unknown |
|---|---|---|
| Client time zone | <...> | Ask. Do not schedule anything until known. |
| Posting windows (weekday and weekend, local time) | <...> | Propose weekday afternoons as a labelled assumption; re-verify with current platform research before use. |
| Capacity (posts per week, outreach per day) | <...> | Default: one post a day at most; at most 20 invites a day (hard ceiling 25, about 80 a week); ask the client for real capacity. |
| Blackout dates | <...> | Ask once. |

## 10. Standing context
| Field | Value | If unknown |
|---|---|---|
| Current goals and success metric | <...> | Ask at intake; write in `brief.md`. |
| Past decisions that bind (paths) | <...> | Read `decisions.md` of earlier engagements. |
| Do-not-repeat list (failed approaches) | <...> | Read `90_retro/`. |
| Open questions for the client | <list of `TODO(...)` from the sections above> | Collect into one numbered round with recommended answers. |
