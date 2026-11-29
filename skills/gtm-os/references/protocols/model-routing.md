# Model routing and lane planning

Which model tier does which work, how to plan lanes before delegating, and what must be serialized. Version 1.0.0.

## 1. Model tiers
Map each tier to whatever the runtime offers. In Claude Code agent frontmatter: reasoning = `opus`, writing = `sonnet`, light = `haiku`.

| Tier | Use for | Why |
|---|---|---|
| Reasoning (strong) | Planning, problem structuring, strategy, option scoring, sales strategy, judging, red teaming, QA verdicts, conflict resolution, final synthesis, anything that sets a decision | Errors here propagate to everything downstream |
| Writing (fast) | Drafting messages, posts, sections, briefs; research summaries; enrichment notes; bulk writing to a fixed spec | High volume against a clear contract |
| Light | Extraction, formatting, JSON conversion, dedupe, classification against fixed rules, schema filling, counting | Mechanical; verified by code |

## 2. Routing table (defaults)
| Work | Tier | Default agent |
|---|---|---|
| Engagement plan, lane table, gate decisions | Reasoning | orchestrator |
| GTM strategy, positioning choice, prioritization | Reasoning | `gtm-strategist` |
| Account plans, deal strategy, pricing logic, MEDDPICC reviews | Reasoning | `sales-strategist` |
| QA evaluation, claim verification verdicts, red team | Reasoning | `qa-red-team` |
| Market maps, sizing, competitor research | Writing (reasoning for the sizing logic) | `market-intel-analyst` |
| ICP, personas, interview synthesis | Writing | `customer-insights-analyst` |
| Prospect discovery and evidence capture | Writing | `prospector` |
| Scoring, tiering, dedupe decisions | Writing; light for mechanical dedupe | `qualification-analyst` |
| Messages, sequences, notes | Writing | `copywriter` |
| Content plans and posts | Writing | `content-strategist` |
| KPIs, trackers, attribution, models | Writing; code for numbers | `revops-analyst` |
| Extracting rows from pages, reformatting, JSON conversion | Light | any role, then validate with `[CODE]` |
Escalation: if a lower-tier run fails the same gate twice, rerun on the next tier up and log it. Never route judging or QA below the reasoning tier.

## 3. Lane table (write it before delegating)
Save in `00_engagement/brief.md` §7 (or the path in `state.json.lane_table_path`).

| Lane | Work | Mode | Agent and tier | Inputs | Write surface | Risk | Check |
|---|---|---|---|---|---|---|---|
| L1 | Market map and account universe | parallel | market-intel-analyst, writing | brief, profile | `20_research/market-intelligence__*` | stale sources | schema-valid; 10-row source check |
| L2 | ICP and personas | parallel | customer-insights-analyst, writing | brief, inputs | `30_analysis/customer-research__*` | invented pains | every pain quoted from a source |
| L3 | Prospect discovery | sequential after L1 | orchestrator in browser + prospector | L1 accounts | `20_research/linkedin-prospecting__prospects-raw.json` | platform limits | search log; stop conditions |
| L4 | Scoring | sequential after L3 | qualification-analyst, writing | L1-L3 | `30_analysis/...__prospects-scored.json` | quota-chasing | reasons per row; disqualifiers |
| L5 | Drafting | sequential after L4 | copywriter, writing | L2, L4 | `50_assets/...__messages.json` | invented claims | message rubric |
| L6 | QA | gated after L5 | qa-red-team, reasoning, fresh | L5 + evidence | `30_analysis/...__eval-*.json` | evaluator bias | pass rule |
| L7 | Approval | gated | orchestrator to approver | L5, L6 | `00_engagement/approvals.md` | scope creep | exact list and hashes |
| L8 | Execution | gated, serial | orchestrator only | approved package | `60_execution/...jsonl` | duplicates, limits | hash match; on-screen verify |
Illustrative rows; write the real lanes for the engagement.

Column rules:
- **Mode:** `parallel` (no dependency, disjoint write surfaces), `sequential` (consumes another lane's output; name it), `gated` (cannot start before a gate or an approval).
- **Write surface:** the exact paths the lane may write. Two lanes never share a write surface.
- **Risk:** the most likely failure of that lane.
- **Check:** the test the orchestrator runs on the output (`handoff-contract.md` §5).

## 4. Parallelism rules
1. Parallelize research, analysis and verification. Run at most 4 parallel lanes (default) so the orchestrator can check each output.
2. Serialize sends, spends and shared-record writes. Only the orchestrator performs them, one at a time, each logged and verified before the next.
3. One shared brief (`00_engagement/brief.md`) and one state (`state.json`). Agents read them; only the orchestrator writes `state.json`.
4. Give each agent only the context its task needs: paths, rules, contract.
5. Never pretend agents ran. If the runtime has no sub-agents, run lanes sequentially and report it (`handoff-contract.md` §11).
6. Use two independent writers plus a judge only where quality matters more than cost (posts, flagship messages, executive summaries). The judge picks or merges and records why.

## 5. Cost and time discipline
- Time-box each agent task (default 40 tool calls) and checkpoint at the limit.
- Do the cheapest decisive step first: one fetch that settles a question beats ten searches.
- Stop a lane when it stops producing new information (two loops with no new qualified items, default) and record why.
