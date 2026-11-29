# Scorecards (configurable per engagement)

Load when configuring the team (P2, P9), when scoring (Qualification Analyst, QA Red Team), and when proposing changes at the retro. Every number below is a default (default); override it per engagement in `00_engagement/multi-agent-team__scorecard-config.json` and record the reason in `decisions.md`. Agents must read the config file before scoring; if the file is absent they use these defaults and say so.

## Configuration file
```json
{
  "engagement": "<slug>",
  "version": 1,
  "updated": "<yyyy-mm-dd>",
  "qualification": {
    "dimensions": [
      {"id": "icp_fit", "label": "ICP fit", "max": 25, "rule": "<what earns full marks for this client>"},
      {"id": "authority", "label": "Authority", "max": 20, "rule": "..."},
      {"id": "need_trigger", "label": "Need or trigger", "max": 20, "rule": "..."},
      {"id": "geography", "label": "Geography", "max": 15, "rule": "..."},
      {"id": "reachability", "label": "Reachability", "max": 10, "rule": "..."},
      {"id": "strategic_value", "label": "Strategic value", "max": 10, "rule": "..."}
    ],
    "penalties": [{"id": "unclear_role", "points": -10}, {"id": "off_segment", "points": -10}, {"id": "inactive", "points": -5}],
    "unknown_default": "half of max, confidence low",
    "hard_disqualifiers": ["<copied from the profile exclusions>", "already connected, pending or contacted before", "competitor sales role with no buying role", "student", "no verifiable evidence"],
    "tiers": {"A": 75, "B": 60, "C": 0},
    "wave_one_rule": "one contact per organisation"
  },
  "message_qa": {"scale": [1, 5], "pass_min_each": 4, "dimensions": ["relevance", "personalization_accuracy", "clarity", "credibility", "voice", "ask", "mechanics"], "limits": {"max_chars": 200}, "compliance_fail_overrides": true, "max_rounds": 2},
  "gates": {"accounts_min": 30, "raw_multiple": 2.5, "tier_ab_min": "<target>", "daily_cap": 25},
  "research_qa": {"source_age_max_months": 18, "claim_verdict_pass": ["supported"], "min_independent_sources_per_key_claim": 2},
  "content_qa": {"pass_min_each": 4, "no_repeat_format_in_a_row": true},
  "partner": {"dimensions": []}
}
```
Weights in `qualification.dimensions[].max` must sum to 100; `tiers` thresholds descend. Validate with code before saving.

## Default 1: qualification (100 points)
Define each dimension's full-marks rule from the client profile, not from this file. Defaults:
| Dimension | Max | Full marks means | Zero means |
|---|---|---|---|
| ICP fit | 25 | role and organisation match a priority segment in the ICP | outside every segment |
| Authority | 20 | decides or strongly influences the purchase, partnership or budget the offer needs | no influence found |
| Need or trigger | 20 | a dated, sourced trigger: programme or hiring that needs the offer, new role, expansion, tender or RFP, funding | no trigger evidence |
| Geography or market fit | 15 | inside the client's priority geography or a programme that reaches it | outside and unreachable |
| Reachability | 10 | channel open (for example Connect available), mutual links, active in the last 90 days | closed or dormant |
| Strategic value | 10 | ecosystem node who refers others, repeatable revenue, brand value | one-off, no referral potential |
Penalties (default): unclear or weak current role -10; off-segment focus (for example a topic adjacent to the ICP but not the buyer's remit) -10; inactive profile -5.
Tiers (default): A at or above 75; B 60 to 74; C below 60 (hold, do not draft).
Unknown evidence: score the dimension at the unknown-default and mark it `unknown`; never score it as full marks. Report the count of unknowns per row.
Hard disqualifiers (apply before scoring; each needs the evidence): the profile's exclusion categories; already connected, pending or contacted before; competitor salesperson with no buying role; student; no verifiable evidence of the role. Unsure cases are `borderline` and go to the approver at G5.
Client rules that change dimensions or exclusions live in the profile, not here. For example a client may exclude government-affiliated people or may weight a priority region; copy those into the config.

## Default 2: message QA (outreach)
Score each message 1 to 5 on each dimension. Pass = every dimension at least 4 and no compliance fail. Full rubric text: `qa-red-team/references/message-rubric.md`.
| Dimension | 5 | 3 | 1 |
|---|---|---|---|
| Relevance | tied to the person's actual programme or work | generic to the segment | irrelevant |
| Personalisation accuracy | every personal detail verifiable in the evidence line | one detail unverifiable | false or invented |
| Clarity | the reader knows what the sender does in one read | vague | confusing |
| Credibility | only claims the profile supports | one soft overreach | invented claim or number |
| Voice | sounds like the sender, peer to peer, plain | slightly stiff or salesy | AI tells, hype or flattery |
| Ask | one low-friction ask | two asks or heavy ask | pitch dump or no ask |
| Mechanics | within the limit, correct name, organisation and brand, no links in notes | one small error | over limit or wrong name |
Compliance fails (any one fails the message): banned claim from the profile; excluded category of person; Premium or paid feature required; link in a note where the rule forbids; fabricated fact, mutual connection or traction; engagement bait; contact before approval.

## Default 3: research QA
| Dimension | Pass rule (default) |
|---|---|
| Source quality | primary source preferred; every key claim has a source dated within the age limit |
| Claim verification | every key claim has a fetched, quoted passage and verdict `supported`; `partial`, `contradicted`, `not found`, `unreachable` are fixed or removed |
| Triangulation | every sizing or ranking figure has 2 independent sources or a labelled assumption |
| MECE structure | segments or options do not overlap and cover the decision |
| So what | each finding ends in an implication and a next action |
| Honesty | labelled Proven, Inferred, Unknown; nothing invented |
Pass: every dimension passes and no key claim is `contradicted`. See `qa-red-team/references/deliverable-rubric.md` and `claim-verification.md`.

## Default 4: content QA
| Dimension | Pass rule (default) |
|---|---|
| Evidence basis | the post cites the pillar and the performance finding or audience pain it responds to |
| Truth | every claim is sourced or confirmed by the client; no invented story or number |
| Voice | matches the profile's voice samples; no AI tells |
| Hook and value | a hook that does not bait; one idea; a reason to forward |
| Variety | no same format twice in a row; hashtags at most 3 (default) |
| Mechanics | within platform limits; links formatted per profile; schedule inside the profile's windows |
Score 1 to 5 each; pass = every dimension at least 4 and no compliance fail.

## Default 5: partner scorecard (100 points)
| Dimension | Max | Notes |
|---|---|---|
| Customer overlap with the ICP | 25 | evidence of shared buyers |
| Reach into target segments | 20 | channel or access the partner controls |
| Fit of incentives | 20 | what the partner earns, and whether the offer complements theirs |
| Credibility and capacity | 15 | delivery record visible in public sources |
| Ease of working together | 10 | contact path, process maturity |
| Strategic value | 10 | brand, network effects |
Tiers as in default 1.

## Default 6: team health (for the retro)
| Metric | Definition | Action threshold (default) |
|---|---|---|
| First-pass QA rate | items passing QA round 1 divided by items drafted | below 70 percent: fix the brief or the voice samples |
| Rounds to pass | average review rounds | above 1.5: tighten the Copywriter's brief |
| Account-based yield | Tier A and B rows from account-based search divided by rows from that method | compare with the keyword method; shift effort to the better one |
| Verification rate | executed items verified divided by items executed | below 100 percent: investigate before the next send |
| Rework rate | items changed after approval | above 0: find the process leak |

## Tuning rules
- Change a weight only with evidence from a retro (acceptance or reply by tier and dimension), at least 20 observations (default) per comparison; record the evidence and scope in `decisions.md`.
- A correction seen once is logged with its scope; seen twice it becomes a standing rule in the config. Do not generalise from one instance.
- Never lower a threshold to reach a numeric target. Report the shortfall instead.
