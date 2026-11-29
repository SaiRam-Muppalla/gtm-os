# Content and thought leadership playbooks

Notion sources: MCK-PB-006 (thought leadership engine), MCK-WF-007 (content strategy creation), MCK-AG-012/013/014 (agent method). Upgraded with a thesis engine, distribution-first rules and editorial operations. Roles are agent roles (`agents/content-strategist.md`, `copywriter`, `qa-red-team`) plus the human expert and approver.

Contents: 1 Thought-leadership engine · 2 Thesis brief template · 3 Content strategy build · 4 Distribution brief · 5 Capacity and effort defaults · 6 First 90 days · 7 Editorial operating rhythm · 8 Failure points

## 1. Thought-leadership engine (standing programme)
Suitable: B2B services, SaaS with a visible founder, consultancies, professional services. Needs at least one real expert who gives 1 to 3 hours a week. Not suitable if no one can speak from experience (then run brand content, not thought leadership).

| Phase | Weeks | Owner | Steps | Exit gate |
|---|---|---|---|---|
| 1 Foundation | 1-2 | content-strategist + expert | Expertise map confirmed by expert; pain map from `customer-research`; consensus list; candidate theses; thesis test; score; select 2 to 4 | Expert signs off each thesis as their view; evidence table started |
| 2 Production system | 3-6 | content-strategist, copywriter | Capture session (30 min weekly or fortnightly: expert talks, agent drafts); thesis ladder per thesis; distribution briefs; calendar for 8 weeks | First 4 assets approved; calendar within capacity |
| 3 Distribution | 4+ | copywriter, expert | Publish anchor on primary channel; 14-day sprint (below); seed venues; sales enablement; expert replies to comments in the first hour | Every anchor has a completed sprint log |
| 4 Measurement | 8+ | content-strategist | Monthly review per thesis; quarterly thesis review (kill criterion, date) | Keep, fix or stop decision per thesis recorded |

14-day distribution sprint for each anchor (default): day 0 publish on primary channel and owned list; day 1 expert posts insights and replies to all comments; days 2-3 seed three venues (community, newsletter, partner), only where rules allow; day 4 sales shares with open deals if relevant; days 5-9 derivatives (carousel, short video, quote, thread); day 10 objection-handling follow-up using real comments; day 14 read metrics, log learning.

Success signals: unsolicited inbound referencing a thesis, invitations, sales-call mentions, rising engagement on signature topics vs the account's baseline, self-reported attribution naming the content, and (where measured) prompt-audit mentions. Set numeric targets only after a 4-week baseline.

Stop rules: see SKILL.md P11. Authority compounds; do not judge before 90 days unless leading indicators are flat and no inbound exists.

## 2. Thesis brief template
```markdown
# Thesis T-<nn>: <claim in one sentence>
Owner (expert): <name/role>        Confirmed as their view: yes/no (date)
Pillar / ICP pain: <pillar> / <verbatim pain>
Consensus (what most say or do): <...>
Our claim: Actually <Y>, because <Z>.
Mechanism (why it works): <causal explanation>
Evidence
| # | Item | Type (own data / customer pattern / public data / mechanism) | Source + year | Verified |
Counter-argument and answer: <strongest opposing view, steelmanned; our reply>
Scope and limits: <where the claim does not hold>
What to do instead: <decision change for the ICP this quarter>
Proof assets to build: <data cut, teardown, tool, case (with consent)>
Ladder: founding statement / evidence piece / objection piece / application / story (true, from expert) / reactive hooks
Kill criterion: <evidence or result that retires the thesis>   Review date: <date>
Thesis test: contrarian [ ] true [ ] useful [ ] ownable [ ] safe [ ]
```
Rules: a claim with fewer than two evidence items is a hypothesis, labelled so; no fabricated study; opinion is marked opinion; never attribute a view to a competitor you have not quoted accurately; re-check the consensus quarterly since a contrarian view becomes consensus.

## 3. Content strategy build (workflow)
Run SKILL.md P1 to P7 in order. Decision points:
1. After the pain map: do the objectives need changing because the audience cares about different problems? If yes, return to `gtm-strategy`.
2. After pillars: is the count (3 to 5) feasible for the capacity? If not, drop the lowest-scoring pillar.
3. After scoring: does the split need hiring, freelancers or a lower cadence? Present options with cost and trade-off; recommend one.
4. After governance: set a quarterly review (default) or faster if the market moves fast.

Dependencies: audience before pillars; pain map and competitor gap scan before pillars; pillars before channels; channels and costs before prioritisation; distribution brief before drafting; calendar after capacity.

Governance (default): strategy owner named; approver named; review quarterly; triggers for an unscheduled review: pivot, new product, sustained metric shift, new competitor narrative.

Competitor and gap scan (`[WEB_SEARCH]`, `[BROWSER]`): for 3 to 5 voices list recurring topics, formats, cadence, claims and gaps (questions the ICP asks that nobody answers well). Use only public material; label Inferred; no scraping of private data.

## 4. Distribution brief (fill before drafting)
```markdown
# Distribution brief: <content_id> <title>
Funnel job: create-demand | capture-demand | nurture
Audience segment and where they gather: <communities, newsletters, podcasts, creators, events>
Primary channel + publish slot: <...>
Seeding venues (3): <venue, rule check, who posts, native angle>
Amplifiers: expert / employees / customers / partners (ask and approval status)
Owned: email list send, site placement, sales enablement use
Dark-social hooks: quotable line, shareable chart, copy-link summary
Engagement plan: first-hour replies, who monitors, comments to seed with real questions
Paid boost trigger (only if approved): <condition, budget cap, approver>
Measurement: lead metric, window, baseline, success threshold
Risks: <platform rules, claim risk, timing clash>
```
Rules: rent attention from existing audiences before building new ones; follow each community's rules; never post-and-ghost; no engagement pods or comment bait.

## 5. Capacity and effort defaults
Use as `(default)`; replace with measured hours after four weeks.
| Format | Writer hours | Review hours | Expert hours |
|---|---|---|---|
| Short social post (from a thesis) | 1.0 | 0.25 | 0.25 |
| Carousel (derivative) | 2.0 | 0.5 | 0.25 |
| Newsletter issue | 3.0 | 0.5 | 0.5 |
| Article, 1,200 to 1,800 words | 6.0 | 1.0 | 1.0 |
| Data study or original research | 20 to 40 | 3.0 | 3.0 |
| Webinar or talk (prep, run, follow-up) | 8.0 | 1.0 | 3.0 |
| Short video (script, edit) | 4.0 | 0.5 | 1.0 |
Capacity check: for each owner and week, sum est_hours; if above available hours, flag shortfall = needed minus available; options: reduce cadence, move a format to fortnightly, reassign, extend deadlines. Worked arithmetic (illustrative): a writer with 10 hours a week and a target of 3 short posts (3.0 h) plus 1 article (6.0 h) needs 9.0 h plus review overhead; add a 1.5 h weekly planning and admin buffer and the plan is 10.5 h, so cut one post or move the article to fortnightly.

## 6. First 90 days (default shape)
| Weeks | Output | Gate |
|---|---|---|
| 1-2 | Baseline, audit, pain map, pillars, POV register | Expert sign-off; pillars MECE |
| 3-4 | Distribution briefs for first 3 anchors; calendar for 8 weeks; voice guide; claims tracker | Capacity check passed |
| 5-8 | Publish 3 anchors with sprints; 12 or more derivatives; GEO fixes on anchors; first prompt audit | Sprint logs complete |
| 9-12 | Monthly review; double down on best thesis; kill weakest asset type; plan quarter two; re-score audit | Decision log updated |

## 7. Editorial operating rhythm
- Weekly (20 min): status sweep, capacity, blockers, next two weeks, reactive slot decision.
- Fortnightly capture session with the expert (30 min): record talk, extract claims, draft.
- Monthly: performance per thesis and pillar; backlog prune; update the claims tracker; refresh the oldest anchor.
- Quarterly: strategy review; thesis review against kill criteria; re-run audit; update GEO prompt audit.
- Content refresh: every anchor reviewed every 6 months (default) or sooner if facts change; update visible date only when substance changes.
- Single source of truth: `calendar.csv`; no side spreadsheets.

## 8. Failure points
1. Quitting before 90 days. 2. Ghostwriting with no input from the expert. 3. Choosing topics because they are popular, not because the expert can win them. 4. Publishing with no distribution or follow-up. 5. No review cadence, so theses go stale. 6. Calendar built for an idealised team. 7. Counting posts instead of signal. 8. Converting every asset into a lead magnet and starving demand creation.
