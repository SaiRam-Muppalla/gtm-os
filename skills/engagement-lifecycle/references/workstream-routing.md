# Workstream routing: ask → engagement type → skill sequence

Load in Phase 0 (classify), Phase 1 (route hypotheses to skills) and Phase 3 (map workstreams to skills and owner roles). Notation: `→` sequential, `∥` parallel, `[ ]` optional, `?` conditional on a diagnostic result.

## 1. Point task or engagement

| Signal in the ask | Route |
|---|---|
| One deliverable, one skill, and every input it needs already exists (for example "draft connection notes for these approved prospects", "build a battlecard against <competitor> from our positioning doc") | Point task: five-line mini-charter in `00_engagement/brief.md`, then run the skill. |
| One deliverable, but an upstream artifact is missing (an outbound sequence with no ICP; posts with no past-performance analysis) | Engagement-lite: Phase 0, build the missing upstream artifact first and say so, then the deliverable. |
| An outcome metric, more than one skill, a horizon over 2 weeks, or contact, publishing or spend at volume | Full engagement (all phases, compressed per `engagement-lifecycle/references/phases.md` §8). |
| Vague ask ("fix our GTM", "we need growth") | Phase 0 question round + `gtm-diagnostic` quick-scan, then classify with §2. Stop after the round, the provisional quick-scan and one proposed next step until answers arrive or the no-reply date passes. |

Proportionality rule: never run a full lifecycle on a point task. Never answer an engagement-sized ask with a single generic document.

## 2. Classify the engagement type

| Type | Signals | Primary metric (default) |
|---|---|---|
| Full GTM build | No written GTM plan; new company or product; "build our GTM", "go-to-market plan" | Qualified pipeline or new revenue by date |
| Launch | Dated product, feature or offer release | Launch-window qualified pipeline or activations |
| Pipeline rescue | Pipeline or bookings below target now; "pipeline is dry", "we're missing the quarter" | Qualified pipeline created per week |
| Repositioning | Losing to competitors; "buyers think we're the same as X"; category shift | Win rate against named competitors |
| Market entry | New region, segment or vertical under consideration | Go/no-go decision, then first qualified opportunities in the new market |
| Ops scale-up | Missed deadlines, rework, tool sprawl, team growth | Cycle time and on-time delivery of GTM work |
| LinkedIn growth | Founder or company LinkedIn presence, thought leadership, audience | Qualified conversations or inbound from LinkedIn (impressions are a leading metric only) |
| Outbound program | Build or fix outbound, ABM, partner or sub-vendor prospecting | Meetings held with ICP accounts, then qualified opportunities |

If two types fit, pick the one whose primary metric the client named; record the other as a workstream. If none fits, run as full GTM build with a narrowed scope.

## 3. Ask → route table

| Client ask (typical wording) | Type | Skill sequence | First artifact |
|---|---|---|---|
| "Fix our GTM" / "what should we do?" | classify | `engagement-lifecycle` P1 → `gtm-diagnostic` (quick-scan) → reclassify | question round + quick-scan |
| "Build our full GTM plan" (B2B SaaS) | Full GTM build | `gtm-diagnostic` → `market-intelligence` ∥ `customer-research` → `positioning-messaging` → `gtm-strategy` → [`demand-generation` ∥ `outbound-sequences` ∥ `content-thought-leadership`] → `analytics-roi` | charter |
| "We launch in 6 weeks" | Launch | `customer-research` (ICP check) → `positioning-messaging` → `campaigns-launches` ∥ `linkedin-content-engine` → `demand-generation` → `analytics-roi` | launch charter with dated milestones |
| "Pipeline is dry this quarter" | Pipeline rescue | `gtm-diagnostic` (quick-scan 03, 06, 08, 09) → `analytics-roi` (funnel) → `account-research-prospecting` → `outbound-sequences` ∥ `linkedin-prospecting` → `sales-execution` | funnel diagnosis |
| "Buyers can't tell us apart" | Repositioning | `market-intelligence` (benchmark) ∥ `customer-research` (win/loss, jobs) → `positioning-messaging` → `content-thought-leadership` → `campaigns-launches` (relaunch) → `sales-execution` (enablement) | competitive benchmark |
| "Should we enter <region/segment>?" | Market entry | `market-intelligence` (sizing, forces, PESTLE) → `customer-research` (segment ICP) → `gtm-strategy` (entry mode, go/no-go) → [`partner-channel-gtm`] → `positioning-messaging` (localize) → `demand-generation` ∥ `outbound-sequences` | market assessment |
| "Turn these interview notes into an ICP" | Point task | `customer-research` | ICP (`gtm-templates/references/icp.md`) |
| "Write our positioning" (inputs exist) | Point task | `positioning-messaging` | positioning (`gtm-templates/references/positioning.md`) |
| "Plan 10 days of LinkedIn posts" | LinkedIn growth (lite) | `linkedin-content-engine` (past-performance analysis first) → [`linkedin-presence`] | performance analysis |
| "Grow my LinkedIn" / "thought leadership" | LinkedIn growth | `linkedin-presence` → `content-thought-leadership` (point of view) → `linkedin-content-engine` → [`linkedin-prospecting`] → `analytics-roi` | profile and performance audit |
| "Find and connect with <role> at <accounts>" | Outbound program (lite) | `account-research-prospecting` → `linkedin-prospecting` → `qa-red-team` → approval | target account list |
| "Build an outbound sequence" | Outbound program (lite) | [`customer-research`?] → `outbound-sequences` → `qa-red-team` | sequence (`gtm-templates/references/outbound-sequence.md`) |
| "Set up outbound" / "ABM program" | Outbound program | `customer-research` → `account-research-prospecting` → `outbound-sequences` ∥ `linkedin-prospecting` → `sales-execution` → `analytics-roi` | ICP + account tiering |
| "Prep me for this discovery call" | Point task | `account-research-prospecting` → `sales-execution` | call plan (`gtm-templates/references/discovery-call-notes.md`) |
| "Qualify this deal" | Point task | `sales-execution` (`gtm-frameworks/references/meddpicc.md`) | MEDDPICC scorecard |
| "Write a proposal" | Point task | `sales-execution` | proposal (`gtm-templates/references/proposal.md`) |
| "What is our CAC and payback?" / "fix attribution" | Point task or ops scale-up | `analytics-roi` | CAC and payback model |
| "Report marketing ROI to the board" | Point task | `analytics-roi` | executive report (`gtm-templates/references/executive-report.md`) |
| "Our marketing ops are breaking" | Ops scale-up | `gtm-diagnostic` (full on 09, 10) → `gtm-operations` → `analytics-roi` → [`multi-agent-team`] | ops diagnosis |
| "Become a sub-vendor / partner of bigger firms" | Outbound program (partner) | `partner-channel-gtm` → `account-research-prospecting` → `outbound-sequences` ∥ `linkedin-prospecting` → `sales-execution` | partner ecosystem map |
| "Plan a campaign" | Point task or launch | `campaigns-launches` | campaign plan (`gtm-templates/references/campaign-plan.md`) |
| "Improve conversion" / "reduce churn" | Pipeline rescue or full build (narrow) | `analytics-roi` (funnel) → `conversion-retention` | funnel and journey diagnosis |
| "Size our market" | Point task | `market-intelligence` (`gtm-frameworks/references/tam-sam-som.md`) | sizing with labeled inputs |
| "Analyze competitors" | Point task | `market-intelligence` | competitive analysis (`gtm-templates/references/competitive-analysis.md`) |
| "Set our marketing budget" | Point task | `gtm-strategy` | budget (`gtm-templates/references/marketing-budget.md`) |
| "Run our GTM for us" (retainer) | Full build → retainer | full lifecycle; Phase 6 retainer mode | charter |

## 4. Engagement-type playbooks

Each block: horizon (default) · phase emphasis · skill sequence · workstreams with owner roles · KPIs (leading, lagging, guardrail) · specific gates · kill criteria (default) · typical approvals.

**4.1 Full GTM build.** 90 days. Heavy Phases 1–3. Sequence as §3 row 2.
Workstreams: (1) foundations: ICP, positioning, messaging — customer-insights-analyst, gtm-strategist, copywriter; (2) demand engine: channel plan and assets — content-strategist, copywriter; (3) direct pipeline: accounts and sequences — prospector, qualification-analyst, copywriter; (4) measurement — revops-analyst.
KPIs: leading = ICP accounts reached, meetings held; lagging = qualified pipeline value; guardrail = opportunity-to-close rate.
Gates: no channel spend or outreach before the ICP and positioning pass QA.
Kill: a channel below 0.5× its leading target after 2 reads.
Approvals: outreach lists and text, publishing, any spend.

**4.2 Launch.** 4–8 weeks to launch plus 4 weeks after. Light Phase 1; heavy Phase 3 (backward timeline from the launch date).
Workstreams: (1) message and proof — gtm-strategist, copywriter; (2) launch assets and channels — content-strategist; (3) sales readiness — sales-strategist; (4) launch measurement — revops-analyst.
KPIs: leading = launch-asset reach among ICP, sign-ups or demo requests; lagging = launch-window qualified pipeline; guardrail = support tickets or refund requests.
Gates: T−14 days, every asset QA-passed and approved; T−3 days, tracking verified end to end.
Kill: none before launch; post-launch, iterate weekly on the weakest channel.
Approvals: every publish, every send, any spend, the launch date itself.

**4.3 Pipeline rescue.** 6 weeks. Phase 1 is fast (quick-scan + funnel). First execution by day 5.
Workstreams: (1) funnel triage — revops-analyst; (2) fast pipeline: tiered accounts and sequences — prospector, copywriter; (3) deal acceleration on open opportunities — sales-strategist.
KPIs: leading = qualified meetings per week; lagging = qualified pipeline created; guardrail = ICP-fit share of new opportunities.
Gates: the stage with the largest shortfall is named with data before work starts.
Kill: any tactic below 0.5× target after the minimum read.
Approvals: lists and texts per batch.

**4.4 Repositioning.** 10–12 weeks. Heavy Phases 1–2 (evidence and option tests).
Workstreams: (1) competitive and customer evidence — market-intel-analyst, customer-insights-analyst; (2) positioning options and tests — gtm-strategist; (3) messaging and asset rollout — copywriter, content-strategist; (4) sales enablement — sales-strategist.
KPIs: leading = message-test results, sales adoption of new talk tracks; lagging = win rate against named competitors; guardrail = existing-customer retention.
Gates: the chosen position passes the competitor-substitution test and has at least one client-supplied proof point.
Kill: an option whose test result misses its pre-set threshold.
Approvals: message tests with real prospects, website changes, public announcements.

**4.5 Market entry.** 4 weeks to go/no-go, then 90 days. Heavy Phases 1–2; Phase 4 starts only after "go".
Workstreams: (1) assessment: sizing, structure, regulation — market-intel-analyst; (2) segment ICP and buyer evidence — customer-insights-analyst; (3) entry mode and partners — gtm-strategist, sales-strategist; (4) pilot pipeline — prospector, copywriter.
KPIs: assessment = go/no-go criteria met; pilot leading = meetings with new-market ICP accounts; lagging = first qualified opportunities; guardrail = cost to serve.
Gates: go/no-go decision by the sponsor against criteria written before the assessment.
Kill: any must-have go criterion unmet; pilot below 0.5× after the minimum read.
Approvals: the go decision, partner contact, local spend.

**4.6 Ops scale-up.** 60–90 days. Heavy Phase 1 (full audit of 09 and 10).
Workstreams: (1) intake, process and ownership — revops-analyst; (2) measurement and reporting — revops-analyst; (3) tooling consolidation, after the process is fixed — revops-analyst; (4) agent workforce design (`multi-agent-team`) — engagement lead.
KPIs: leading = share of work entering through the single intake, rework count; lagging = on-time delivery, cycle time; guardrail = output quality (QA pass rate).
Gates: the target process is documented and agreed before any tool change.
Kill: a process change that raises cycle time for 2 consecutive reads.
Approvals: process changes affecting other teams, tool purchases or cancellations, data migrations.

**4.7 LinkedIn growth.** 4–8 weeks in sprints of 10 days (default). Light Phases 1–3; Phase 1 is the past-performance analysis.
Workstreams: (1) profile alignment — content-strategist; (2) point of view and pillars — content-strategist; (3) content sprints — copywriter, content-strategist; (4) [account-based prospecting] — prospector, copywriter.
KPIs: leading = saves, comments from ICP-fit people, profile views from ICP accounts; lagging = qualified conversations or inbound; guardrail = no engagement bait, no invented stories.
Gates: past-performance analysis written before any post is planned; true stories supplied by the client, never invented.
Kill: a format or pillar below 0.5× the account's own median after 3 posts.
Approvals: every post's exact text and schedule; every connection note; free features only.

**4.8 Outbound program (including partner and sub-vendor).** 6–8 weeks to a running program.
Workstreams: (1) ICP and account tiering — customer-insights-analyst, qualification-analyst; (2) prospect research with evidence — prospector; (3) sequences and notes — copywriter; (4) [partner ecosystem map and partner qualification] — sales-strategist; (5) tracking — revops-analyst.
KPIs: leading = acceptance and reply rates by tier and variant; lagging = meetings held, qualified opportunities; guardrail = complaint or unsubscribe signals, platform warnings.
Gates: every message QA-passed; the exact list and text approved; sending serialized within platform limits.
Kill: a segment or variant below 0.5× the reply target after the minimum read; any platform warning pauses all sends.
Approvals: every list and text, every send batch, any paid feature (second confirmation).

## 5. Skill → owner role → output folder

| Skill | Owner role(s) in `agents/` | Main output folders |
|---|---|---|
| `gtm-diagnostic` | engagement lead, qa-red-team | `30_analysis/`, `40_strategy/` |
| `gtm-strategy` | gtm-strategist | `40_strategy/` |
| `market-intelligence` | market-intel-analyst | `20_research/`, `30_analysis/` |
| `customer-research` | customer-insights-analyst | `20_research/`, `30_analysis/` |
| `positioning-messaging` | gtm-strategist, copywriter | `40_strategy/`, `50_assets/` |
| `content-thought-leadership` | content-strategist, copywriter | `40_strategy/`, `50_assets/` |
| `demand-generation` | gtm-strategist, revops-analyst | `40_strategy/` |
| `campaigns-launches` | content-strategist, copywriter | `40_strategy/`, `50_assets/` |
| `conversion-retention` | revops-analyst, copywriter | `30_analysis/`, `50_assets/` |
| `analytics-roi` | revops-analyst | `30_analysis/`, `70_measurement/` |
| `gtm-operations` | revops-analyst | `30_analysis/`, `40_strategy/` |
| `account-research-prospecting` | prospector, qualification-analyst | `20_research/` |
| `outbound-sequences` | copywriter, qualification-analyst | `50_assets/`, `60_execution/` |
| `sales-execution` | sales-strategist | `50_assets/` |
| `partner-channel-gtm` | sales-strategist, market-intel-analyst | `40_strategy/`, `20_research/` |
| `linkedin-content-engine` | content-strategist, copywriter | `30_analysis/`, `50_assets/`, `60_execution/` |
| `linkedin-prospecting` | prospector, copywriter | `20_research/`, `50_assets/`, `60_execution/` |
| `linkedin-presence` | content-strategist | `50_assets/` |
| `qa-red-team` | qa-red-team | `30_analysis/` |
| `multi-agent-team` | engagement lead | `00_engagement/` |

The engagement lead is the main session: it owns the plan, every gate, every approval request and every external action.

## 6. Parallel versus serial
- Parallel: research, analysis, drafting variants, independent QA. Give each sub-agent only the brief and input paths it needs (`gtm-os/references/protocols/handoff-contract.md`).
- Serial: anything that sends, publishes, spends, or writes to a shared record (CRM, live calendar, shared sheet). One action at a time, verified, logged.
- Never claim a sub-agent ran unless it did; if the runtime has no sub-agents, run the roles sequentially and say so.
- Model choice per task: `gtm-os/references/protocols/model-routing.md`.

## 7. Handoff rules between skills
1. Every handoff names the artifact paths, not summaries.
2. A downstream skill never starts on an upstream artifact that has not passed its gate. If it must (time pressure), mark its output "provisional on <artifact>" and re-check when the upstream artifact passes.
3. When a skill finds a contradiction with an upstream artifact (for example interviews contradict the ICP), stop, log it in `00_engagement/decisions.md`, and ask the approver which wins.
