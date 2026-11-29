# Launch tiers (T1 / T2 / T3)

Load at P3 (assign tier) and P9 (readiness). A tier sets effort, lead time, approvals and checklist depth. All thresholds are defaults `(default)`; override with client facts and log the override.

## Tier scoring rubric
Score each dimension 0-3 using the anchors, add the scores (maximum 18).

| Dimension | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Strategic importance | Housekeeping | Supports a goal | Moves a quarterly goal | Defines the year or the company |
| Revenue or pipeline at stake | Negligible | Minor | Material to a segment | Material to the company |
| Audience breadth | One existing segment | Several existing segments | New segment or market | Multiple new markets or category |
| Novelty to the market | Incremental tweak | Notable improvement | New capability | New category or position |
| Cross-functional load | Marketing only | Marketing plus one team | Three or more teams | External partners, legal, press |
| Reputational or compliance risk | None | Low | Material (regulated claims, data) | High (safety, finance, health, children) |

| Total | Tier |
|---|---|
| 13-18 | T1 |
| 7-12 | T2 |
| 0-6 | T3 |

Override rule: a score of 3 on reputational or compliance risk raises the tier by one level and adds legal review regardless of total.

## Tier profile
| Aspect | T1 | T2 | T3 |
|---|---|---|---|
| Typical examples | New product or category, major rebrand, market entry | Significant feature, new offer, segment push | Small feature, update, content refresh |
| Planning lead time `(default)` | 10-12 weeks before launch | 5-8 weeks | 1-3 weeks |
| Team | Named launch owner, channel leads, exec sponsor, legal/compliance | Launch owner, 2-3 channel owners | One owner |
| Message work | Full message house, proof, objection handling, FAQ, narrative | Message house, proof, FAQ | One-line proposition, CTA |
| Channels | Owned, earned (press, analysts, partners, creators), paid, events, sales enablement | Owned, light earned, selective paid | Owned only |
| Soft launch or beta | Required | Recommended | Not needed |
| Experiments | 2-4 pre-registered | 1-2 | 0-1 |
| Readiness review | Formal, red-team pre-mortem, executive go/no-go | Owner plus approver | Owner self-check |
| Approvals | Plan, budget, assets, legal, go-live, spend | Plan, assets, spend, go-live | Publish approval |
| Monitoring | Daily first week, twice weekly to week four, weekly | Daily first three days, then weekly | Weekly for two weeks |
| Close-out | Written report, retro within 14 days | One page retro within 14 days | Log entry |

## T1 checklist
Mark each `closed` (evidence path) or `waived` (reason, owner).
**Strategy**
- [ ] Objective, primary metric, guardrails, owner, approver, budget signed.
- [ ] Message house locked; proof points sourced; claims reviewed by `qa-red-team`.
- [ ] Segment-specific messages and objection answers written.
- [ ] Pricing and packaging final (owner: `gtm-strategy`/client); no open commercial question.
**Product and ops**
- [ ] Release date confirmed with product; feature flags and rollback plan in place.
- [ ] Support, sales and success enabled: FAQ, talk track, demo script, known issues, escalation path.
- [ ] Sales enablement session held or recorded; battlecard updated if competitive.
- [ ] Billing, onboarding and activation path tested end to end by someone outside the team.
**Assets and channels**
- [ ] Asset list complete; every asset `approved`; accessibility checks (alt text, captions, contrast).
- [ ] Hero page live in staging, mobile checked, speed checked against the Core Web Vitals "good" thresholds.
- [ ] Email lists segmented, consent verified, sender authentication and daily volume limits verified.
- [ ] Press, analyst, partner and creator briefs ready; embargo terms agreed; contact approvals recorded.
- [ ] Paid: ad account review complete, creative approved by platform, pixel/conversion events verified, caps set, spend approval recorded.
- [ ] SEO/GEO: launch page indexable, internal links, schema where relevant, FAQ and answer-ready sections, entity facts consistent across site and profiles.
**Measurement**
- [ ] UTM plan generated; every URL tested; analytics events and conversions verified; dashboard live.
- [ ] Baseline captured for every primary and guardrail metric.
- [ ] Experiments registered; SRM and tracking checks scheduled.
**Risk**
- [ ] Pre-mortem completed; top five risks have mitigation and a trigger.
- [ ] Incident plan: owner, comms holding statement drafted, pause procedure for paid and scheduled posts.
- [ ] Legal and compliance sign-off (claims, privacy, endorsements and disclosures, regional rules verified with counsel).
**Go-live**
- [ ] Runbook with minute-level sequence for launch day; roles on call; rollback criteria.
- [ ] Executive go/no-go recorded in `00_engagement/approvals.md`.

## T2 checklist
- [ ] Objective, metric, guardrails, owner, approver.
- [ ] Message house and FAQ; claims sourced.
- [ ] Channel roles assigned; asset list complete and approved.
- [ ] Landing page or announcement page live, tracked, mobile checked.
- [ ] Email segments, consent, send schedule; support and sales briefed in writing.
- [ ] UTM plan and conversion tracking verified; baseline captured.
- [ ] Paid (if any): structure, caps, approval record, kill rules.
- [ ] One or two experiments registered with decision rules.
- [ ] Readiness review by owner and approver; go-live approval.
- [ ] Monitoring and decision rules written; close-out date set.

## T3 checklist
- [ ] One-line objective and metric; owner.
- [ ] Message and CTA written; claims sourced.
- [ ] Assets approved; UTM applied; link check passed.
- [ ] Support or sales notified if customer-facing.
- [ ] Publish approval recorded; check result after publish and log it.

## Lead-time defaults `(default)` (override with client facts)
| Item | Typical lead time |
|---|---|
| Message house and proof gathering | 1-3 weeks |
| Landing page design, build, QA | 2-4 weeks |
| Video or demo production | 3-6 weeks |
| Written asset draft, edit, approval | 1-2 weeks |
| Legal or compliance review | 1-3 weeks, book the slot early |
| Ad account and creative platform review | allow several working days; confirm current platform policy via `[WEB_SEARCH]` |
| Email list preparation and warm-up (new sending domain) | 2-4 weeks |
| SEO content indexing and ranking lag | weeks to months; do not promise rankings by launch date |
| Press and analyst briefings under embargo | 2-4 weeks before announce |
| Partner and creator coordination | 3-6 weeks |

## Tier-specific stop rules
- T1: if the readiness checklist has any blocking item open 5 working days before launch, move the date; do not launch with a known broken conversion path.
- Any tier: if tracking of the primary metric cannot be verified, delay paid and scheduled sends; owned announcement may proceed only with the approver's recorded waiver.
