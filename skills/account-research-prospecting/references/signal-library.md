# Signal library

Load in P2. A signal is a dated, observable event that raises the probability an account needs the offer now. Choose 3 to 6 signals; weight by evidence of past conversion; expire them by freshness window. Strength and windows below are defaults `(default)` to be recalibrated from the client's own win and loss data.

## Signal record (use for every observed signal)
```json
{"signal_type":"hiring","detail":"Posted 3 roles for X","source_url":"https://...","observed_at":"YYYY-MM-DD","event_date":"YYYY-MM-DD","evidence":"short quote","confidence":"Confirmed|Likely|Unverified","strength":1-5}
```
Rules: `observed_at` is when the agent read it; `event_date` is when it happened; never fill a date you did not see. A signal with no source URL does not count.

## Signal catalog
| Signal | What it indicates | Where to read (free first) | Freshness window | Strength (default) | False-positive risk |
|---|---|---|---|---|---|
| Hiring in the function the offer serves | Budget and capacity gap in that area | Careers page, job boards, public job posts | 60 days | 4 | Backfill or evergreen posts; check posting date and repeat reposts |
| Hiring a new leader (head of function) | New owner, will re-evaluate vendors | Press, company announcements, public profiles | 90 days (first 100 days matter) | 5 | Internal promotion with no mandate change |
| Funding round | Cash and pressure to grow | Press releases, regulator filings, news | 120 days | 4 | Money not earmarked for the offer's function |
| Leadership change (CEO, CFO, CRO and similar) | Strategy reset, vendor review | News, filings, public profiles | 120 days | 4 | Cosmetic change |
| Tech change (new platform adopted, migration, stack signal) | Integration and adjacent-tool demand | Careers text, public tech pages, docs, job requirements, integration marketplaces | 180 days | 3 | Stack inference from job text can be wrong; label Inferred |
| Expansion (new office, market, product line, acquisition) | Capacity and process needs | News, company blog, filings | 120 days | 4 | Announced but unfunded |
| Tender, RFP or empanelment notice | Explicit, time-boxed buying event | Public tender portals, procurement notices, sector bulletins | Until closing date | 5 | Eligibility not met; wired for an incumbent; deadline too close to respond |
| Content engagement (public posts or comments on the topic, webinar sign-up where first-party) | Awareness and interest | The client's own analytics, public posts | 30 days | 3 | Curiosity is not intent; engagement from students or competitors |
| Event or conference participation | Active in the space | Speaker lists, exhibitor lists | 90 days | 2 | Attendance for networking only |
| Regulatory or compliance deadline | Forced spend | Regulator notices, sector circulars | Until deadline | 4 | Already solved internally |
| Public pain statement (executive interview, earnings call, annual report priorities) | Declared priority | Reports, transcripts, interviews | 180 days | 4 | Aspirational language only |
| Competitor or incumbent news (outage, price rise, sunset, acquisition) | Switching window | News, status pages, community forums | 90 days | 4 | Incumbent retains the account |
| Review or community posts complaining about incumbents | Active dissatisfaction | Public review sites, forums | 60 days | 3 | Poster may be a non-buyer |
| Growth trajectory (headcount growth visible on public profiles, new regions) | Scaling stress | Public profile counts, careers | 90 days | 2 | Noisy; use only to corroborate |
| First-party intent (pricing page visit, demo request, reply to prior outreach) | High intent | Client's analytics, CRM | 14 days | 5 | Bot traffic, competitors; verify identity before acting |

## Choosing signals
1. List the client's closed-won deals, if any. For each, note which signals preceded the win and how many days before. If no deal history exists, mark all weights `assumption` and plan an A/B of signal types in the first campaign.
2. Keep signals that are observable at scale from public or first-party data, have a clear reason linking them to the offer, and can be dated.
3. Prefer signals that name a buyer or a deadline (tender, new leader, hiring) over soft signals (engagement, events).
4. Require at least one strong signal (strength 4 or above) for Tier A. Soft signals alone cap an account at Tier C; `signal: none found` caps at Tier B.
5. Combine: an account with two independent signals within 90 days outranks one with a single stronger signal (default rule, tune with data).

## Signal decay
`effective_strength = strength x decay`, with decay 1.0 inside the window, 0.5 for up to twice the window, 0 beyond. Recompute at list refresh. Remove expired signals; never keep them as "evidence of need".

## Interpreting each signal into an angle
| Signal | Opening angle (never a claim you cannot source) |
|---|---|
| New leader | "New in role; the first 90 days often involve reviewing X. Here is a short note on Y." |
| Hiring | "You are building the X team; a way to get ahead of the gap while hires ramp." |
| Funding or expansion | Ask about the plan the money funds; offer something specific to the stage. |
| Tender or RFP | Respond to the notice formally through the stated channel; do not cold-pitch around procurement rules. |
| Tech change | Integration, migration risk or adjacent capability. |
| Content engagement | Reference the topic they engaged with; offer a resource, not a pitch. |

## Anti-patterns
- Treating a news mention as a buying signal without a link between the event and the offer.
- Counting several articles about one event as several signals; one event is one signal.
- Inferring intent from a job title alone.
- Using personal life events or private data as signals. Forbidden.
- Relying on a single data vendor's "intent score" as the only evidence; it is a lead, not proof (`gtm-frameworks/references/intent-signal-scoring.md`).
