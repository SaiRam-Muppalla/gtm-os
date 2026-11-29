# Paid media structure and spend control

Load at P6 and when operating an always-on programme. Source logic (channel filters, budget rationale, measurable structure, baseline, quarterly review, escalation) is kept and hardened with approval gates.

## Hard rules (non-negotiable)
1. The agent never spends money, enables a campaign, boosts or promotes a post, raises a cap or extends dates without a recorded `[APPROVAL]` that names amount, cap, dates and channels.
2. The agent never enables a paid or premium feature by default (premium tools, boosted placements, auto-applied recommendations, automated or expanded audience features, automated asset generation, bidding automation) and never accepts platform default prompts to turn them on. A paid or premium tier needs approval plus a second, separate confirmation.
3. New or edited campaigns are built `paused` or as drafts until approval is recorded.
4. No CAPTCHA, policy or review bypass; no cloaking, fake accounts, fake urgency, misleading claims or unlabelled endorsements. Comply with the platform's current advertising policies and local law; verify the current rules via `[WEB_SEARCH]` before launching in regulated categories (finance, health, housing, employment, politics, children).
5. Never state a cost, CPC, CPA, conversion rate or benchmark that the client's own data or a cited current source has not provided. Without baseline data, plan a measured test budget and say so.
6. Every change is logged in `60_execution/campaigns-launches__paid-changes.jsonl` with: timestamp, who approved, platform object id, field changed, old value, new value, reason, decision rule used.

## Spend Approval Request (format)
```markdown
SPEND APPROVAL REQUEST  id: SAR-<yyyy>-<nn>   Campaign: <campaign_id>
Platform(s): | Objective/metric: | Total approved amount (currency): | Daily cap: | Start/end: 
Structure: <campaigns / ad sets / budgets>
Audiences and exclusions: | Creative ids: | Landing pages: | Tracking verified: yes/no (evidence path)
Features requested beyond defaults (each separately): <none | list, each marked paid/premium: yes/no>
Kill rules: pause if <guardrail breach> or <metric> misses <threshold> after <minimum spend/time>
Scale rule: raise by at most <increment> when <condition>, max <ceiling>; any raise above the cap needs a new request
Expected learning (not a promise): <what we will know at the end>
Risks: | Approver: | Decision: approved | rejected | changes requested   Date:
```

## Channel evaluation (three filters in order)
| Filter | Question | Fail action |
|---|---|---|
| Audience | Is the target buyer present here with intent or attention? | Exclude; note why |
| Measurability | Can the primary metric be captured reliably (consent, tracking, offline conversion import)? | Fix tracking first or exclude |
| Sufficiency | Can the budget buy enough events (conversions or at least a key upstream event) per ad set to read a result in the time box? | Concentrate on fewer channels or ad sets; widen the primary event to an upstream proxy tied to the same outcome |

Role by channel type (typical, not fixed): search (capture of existing demand), paid social and video (reach, creation of demand, retargeting), display and programmatic (reach, remarketing), marketplaces and retail media (convert), sponsorships and newsletters (consideration), B2B social and account-based advertising (reach into target accounts). Verify current platform capabilities before relying on any feature.

## Budget allocation
1. Start with the economics: allowable cost per acquisition = unit value x margin x payback factor set by the client; compute with `[CODE]` and label inputs.
2. Split into **core** (channels with a proven or highly probable fit), **test** (new channels, creative and audiences) and **reserve** (unallocated until the first review). Default weights are a proposal for the client to set: core largest, test a minority, reserve held back until baseline.
3. Allocate by channel with rationale; no even split by default; shape by time (launch heavier, sustain lighter) per the campaign plan.
4. Minimum viable spend per ad set = enough budget to expect at least the client-specified number of primary events within the evaluation window, computed from a measured or assumed conversion rate (label assumption). If an ad set cannot reach it, merge or remove it.

## Account structure (keep measurable)
- One campaign per objective and funnel stage; ad sets or ad groups by audience or intent theme, not by every tiny variation; creatives inside as the test variable.
- Naming: `<campaign_id>|<channel>|<objective>|<audience>|<yyyymm>`; creatives `<asset_id>_<variant>`. Names must map to the UTM plan.
- Exclusions: existing customers (except for retention campaigns), employees, converted leads, overlap between prospecting and remarketing audiences.
- Frequency and placement controls set deliberately; brand-safety exclusions per client policy.
- Conversion tracking: one primary conversion event, deduplicated across browser and server signals, consent-aware; test events before spend; map offline outcomes (qualified lead, opportunity) back to the platform where the client approves data sharing and consent allows. Share no personal data without a recorded lawful basis.
- Fragmentation check: if more than a handful of ad sets are below the minimum viable spend, consolidate.

## Creative and testing
- Test one variable at a time (hook, offer, proof, format, landing page). Use `gtm-frameworks/references/experiment-design.md`; platform "A/B test" tools do not remove the need for a decision rule written before launch.
- Keep a creative queue: at least one new variant in testing at all times after baseline. Retire a creative only by a stated rule (for example frequency or fatigue indicator plus metric decline).
- All claims sourced; endorsements and AI-generated or altered media disclosed per platform and legal rules.

## Measurement
- Primary metric, one leading indicator, one guardrail (quality of what is bought, such as lead-to-opportunity rate or refund rate), minimum spend or time before conclusions.
- Platform-reported conversions are claims by the platform; reconcile weekly with analytics and CRM, report the gap, and state the attribution method on every number.
- For channels with a doubtful contribution use an incrementality check: audience holdout, geo split or pre/post with a control; design it with `experiment-design`; report as range, not point value, if power is low.
- Blended view: report cost per outcome across all paid channels against total new customers so that channel overlap does not flatter any single channel.

## Operating cadence (always-on programme)
| Cadence | Action | Output |
|---|---|---|
| Baseline | One full reporting period (default four weeks) with no structural changes beyond fixing errors | Baseline table by channel, campaign, audience |
| Daily (first week of any new campaign) | Spend pacing, disapprovals, tracking health, anomalies | Log entry |
| Weekly | Allocation cycle: compare to target; propose scale, hold, adjust or pause with the reason | Change proposals; approved ones logged |
| Monthly | Creative and audience review, test queue, reconciliation with CRM | Report and next tests |
| Quarterly | Structure, channel mix, tracking and policy health; escalate persistent misses to a fresh strategy exercise | Structural review |

Escalation: if the primary metric misses target across three consecutive review periods despite reallocation, stop incremental trimming and rerun P6 from the goal and unit economics upward.

## Decision rules (defaults; client overrides)
| Condition | Action |
|---|---|
| Channel at or better than target, headroom visible (impression share, audience size, stable cost), guardrails healthy | Propose scale in small increments; approval needed if above cap |
| Within tolerance, learning incomplete | Hold; no edits during the learning window |
| Misses target for two consecutive periods, enough volume to read | Restructure creative or audience; document |
| Guardrail breach (quality, complaints, policy warnings) | Pause immediately within standing authority; report |
| Tracking broken | Pause spend until verified |
| Platform account warning or disapproval | Stop edits; review policy; report; do not circumvent |

## Failure modes
| Symptom | Cause | Recovery |
|---|---|---|
| Spend started before approval | Draft published or default enabled | Pause at once; log; report; add control check at build step |
| Auto-apply or audience expansion silently on | Platform defaults | Audit settings; revert; log |
| Dozens of tiny ad sets | Over-segmentation | Consolidate to reach minimum viable spend |
| Judged after two days | No baseline or window | Enforce minimum spend or time; hold |
| Platform ROAS accepted as truth | No reconciliation | Reconcile with analytics and CRM; state method |
| Cheap leads, no revenue | Optimising to wrong event | Move optimisation event or guardrail to quality outcome |
