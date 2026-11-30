# List building

Load in P3 and P4. The list is a product: small, scored, sourced, current, and compliant.

## Build sequence
1. **Define the universe:** segment definition from the ICP: industry, size, geography, tech or process traits. Express each trait as a testable rule.
2. **Source accounts by signal first, by lookalike second:**
   - Signal-led: accounts showing a chosen signal in its window.
   - Lookalike: accounts resembling closed-won customers on firmographic and behavioural traits (only when wins exist; label otherwise `assumption`).
   - Referral-led: accounts named by partners (`partner-channel-gtm`) or customers; mark the source and ask the referrer's permission before naming them.
3. **Account-based first, then people:** research the organization, then find roles. Keyword people search alone yields a lower share of well-fitting people than starting from named priority organizations (field observation from one GTM Labs engagement: 13 of 14 versus 36 of 65 landed in the top tiers; treat as anecdotal).
4. **Buying committee:** per `gtm-frameworks/references/buying-committee-mapping.md`.
5. **Score and tier:** ICP fit by intent per `gtm-frameworks/references/icp-fit-scoring.md` and `intent-signal-scoring.md`.
6. **Dedupe and hygiene:** `references/dedupe-and-hygiene.md`.
7. **Jurisdiction tag:** every person gets a `jurisdiction` and a `contact_basis` field (see `outbound-sequences/references/compliance.md`) before release.

## Negative filters (apply before scoring; log the rule that fired)
| Filter | Default rule |
|---|---|
| Out of ICP | Fails any must-have trait in the ICP |
| Excluded geography or sector | Client-defined; default includes sanctioned regions |
| Government affiliation | Exclude unless the client's profile permits |
| Existing customer or open opportunity | Route to account management; do not prospect |
| Prior contact inside suppression window | Default 90 days; permanently if opted out or replied "no" |
| Competitor or competitor's reseller with no buying role | Exclude |
| Role is student, intern, retired, or unrelated function | Exclude |
| Inactive or stale | No sign of activity or role verification inside the freshness window |
| Insolvency, litigation or distress that makes a sale unlikely | Exclude or hold; cite source |
| Cannot be contacted lawfully by any approved channel | Hold |
| Sole trader or individual subscriber in a regime requiring consent (see compliance) | Hold unless consent basis exists |
| Data quality failure | Missing source URL, missing role, unverifiable existence |

Apply cheap filters first (geography, size, sector), then expensive ones (research-based). Record removal counts per rule; a rule that removes nearly everything signals an ICP or query problem, not a market problem.

## Tiering
| Tier | Criteria (default) | Research depth | Outreach style | Owner |
|---|---|---|---|---|
| A | Fit at or above 75 and intent at or above 70, or a strategic account named by the client | Deep brief, committee map, account plan | Hand-crafted multi-threaded, human reviews every message | Strategist plus human closer on hand-off |
| B | Fit at or above 60 and intent at or above 40 | Medium brief | Personalised first line plus segment angle | Copywriter, QA sample |
| C | Fit at or above 60, soft signals only | Light | Templated sequence with variable fields, low volume | Automated within approved list |
| Hold | Below thresholds or not lawfully contactable | none | Nurture content only, re-score at refresh | Revops |

Thresholds are `(default)`; calibrate after the first 50 outcomes. Sizing defaults: Tier A up to 10 percent, Tier B up to 30 percent of the list (effort caps, not quotas).

## List size and cadence rules
- Size to capacity, not ambition: default one human-reviewed Tier A account per 2 hours of research budget; Tier B per 30 minutes; Tier C per 5 minutes.
- Prefer a list the team can follow up properly within 14 days. Overlong lists produce unworked accounts.
- One primary contact thread per account in the first wave (multi-thread only after the first touch pattern is approved) to avoid saturating one organization; Tier A may run a coordinated multi-thread plan with human approval.
- Refresh: signals weekly, people quarterly, whole list monthly.

## Quality checks before release
- Random sample of 10 records or 20 percent, whichever is larger: verify the signal URL still shows the claimed event and the person still holds the role.
- Name and organization spelled as the source writes them.
- No two people from the same account on the same first-wave sequence unless the plan says so.
- Every person has jurisdiction and contact basis; unknown means hold.

## List summary skeleton
```
Objective / Universe definition / Sources used / Counts: raw, removed by rule, kept, by tier
Signal mix / Jurisdiction mix / Data freshness date / Known gaps / Assumptions / Next step
```
