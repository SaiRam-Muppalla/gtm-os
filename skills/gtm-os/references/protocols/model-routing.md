# Model routing and lane planning

Which model tier and effort level does which work, how to plan lanes before delegating, and what must be serialized. Version 1.1.0 (model and effort matrix added 2026-11-30, sections 6 to 9).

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

## 6. Model catalog (verified 2026-11-30)
Evidence: **Proven** = read on the vendor's official page in this run (through a fetch agent, not by the repo author); **Inferred** = derived from Proven facts; **Unknown** = not stated. Model lines change every few months: run `scripts/gtm_model_router.py status` (section 11) to see whether the registry is current; it refreshes itself every 3 months. Update `model-matrix.json` (policy) only when a tier's flagship changes.

### 6.1 Anthropic Claude
| Tier | API ID (alias) | Input / output per 1M tokens | Default effort | Use |
|---|---|---|---|---|
| Fable 5.2 (top) | `claude-fable-5-2` | $8 / $40 | high | Hardest, long-horizon reasoning, only when Opus 5.5 at xhigh falls short |
| Opus 5.5 | `claude-opus-5-5` (`opus`) | $4 / $20 | **medium** | Reasoning tier: plan, decide, judge, red-team |
| Sonnet 5.5 | `claude-sonnet-5-5` (`sonnet`) | $2 / $10 | high | Writing, analysis and routine execution tier |
| Haiku 5.5 | `claude-haiku-5-5` (`haiku`) | from $0.10 / $0.50 | **medium** | Light tier: extraction, formatting, classification |

All four: 1M context, 128K max output, effort levels low, medium, high, xhigh, max (Proven). Opus 5.5 and Haiku 5.5 default to medium, so omitting effort runs them one level lower than Sonnet 5.5; always set effort explicitly (Proven).

### 6.2 OpenAI
| Tier | API ID | Input / output per 1M tokens | reasoning.effort | Use |
|---|---|---|---|---|
| GPT-6.2 Astra (flagship) | `gpt-6.2-astra` | $8 / $40 | low, medium, high, xhigh, max; rejects `none`; start `medium` | Reasoning tier |
| GPT-6.2 Sol | `gpt-6.2-sol` | $2 / $10 | low, medium, high, xhigh, max; rejects `none`; start `medium` | Writing and analysis tier |
| GPT-6.1 Terra | `gpt-6.1-terra` | $1 / $5 | none, low, medium (default), high, xhigh, max | Routine execution, computer use, visual reasoning |
| GPT-6 Luna | `gpt-6-luna` | $0.10 / $0.50 | none, low, medium (default), high, xhigh, max | Bulk mechanical work |

All four: about 1.05M context, 128K max output (Proven). Notes (Proven): Astra and Sol ignore `temperature`, `top_p` and logprobs; on Luna, Chat Completions function calling works only with effort `none`; prompts over 272K input tokens cost 2x input and 1.5x output. Older GPT-5.x models are listed as previous generation; do not use them for new engagements.
For Astra and Sol the effort set comes from models.dev (Proven, read 2026-11-30); OpenAI's own pages only state that `none` is rejected. A pro variant (`reasoning.mode` = `pro`) is offered by some gateways; it is not part of the default assignments.

## 7. Effort ladder (what each level is for)
| Level | Claude meaning (Proven) | GTM-OS use |
|---|---|---|
| low | most efficient, some capability loss; suits simple tasks and subagents | clicking, copying fields, extraction, reformatting |
| medium | balanced speed, cost and quality for agentic work | routine research, scoring to a fixed rubric, tracker building |
| high | spends as many tokens as the task needs | drafting that a rubric judges, synthesis, QA, deal strategy |
| xhigh | long-horizon, many-step work | full strategy, diagnostics, anything the whole engagement depends on |
| max | no token constraint | only for one-off decision-grade work or to find a ceiling; never a default |

OpenAI uses the same names for `reasoning.effort` (`none` sits below `low` and is for non-reasoning mechanical work). Map levels one to one.
Rules: (1) set effort per task, not per engagement; (2) effort changes cost more than the tier does, so raise it only where a rubric or a failed gate shows it is needed; (3) at `high` and above give the model a large `max_tokens` (64K at xhigh or max) because the cap covers thinking plus output; (4) Claude `thinking: disabled` is rejected on Opus 5.5 and, at xhigh or max, on Haiku 5.5.

## 8. Assignment: which agent runs on what
Claude column = Claude model. OpenAI column = the mapped model from 6.2 (reasoning = Astra, writing = Sol, click/routine = Terra, bulk = Luna). Use the same effort on either vendor.

| Agent or work | Claude model | OpenAI model | Effort | Escalate to | Why |
|---|---|---|---|---|---|
| Manager: plan, lane table, gates, approvals, final report | Opus 5.5 | gpt-6.2-astra | high | xhigh for a diagnostic or full build; max never by default | Errors here propagate everywhere |
| Manager: serial send, post and verify loops (after approval) | Sonnet 5.5 | gpt-6.1-terra | low | medium if the page layout changed | Basic clicks against an approved, hash-bound list; the approval check is mechanical |
| `gtm-strategist` | Opus 5.5 | gpt-6.2-astra | xhigh | Fable 5.2 at high if two xhigh rounds fail QA | Sets the strategy everything follows |
| `sales-strategist` | Opus 5.5 | gpt-6.2-astra | high | xhigh for large or multi-threaded deals | Commercial judgment on live deals |
| `qa-red-team` | Opus 5.5 (fresh run) | gpt-6.2-astra | high | xhigh for client-facing or decision-grade work | Judging never goes below the reasoning tier |
| `customer-insights-analyst` | Sonnet 5.5 | gpt-6.2-sol | high | Opus at high if ICP evidence conflicts | Synthesis from messy evidence |
| `copywriter` | Sonnet 5.5 | gpt-6.2-sol | high | two writers plus an Opus judge for flagship messages | Strict length and claim rules; QA bounces weak drafts |
| `content-strategist` | Sonnet 5.5 | gpt-6.2-sol | high | same as copywriter | Posts are judged against a rubric |
| `market-intel-analyst` | Sonnet 5.5 | gpt-6.2-sol | medium | Opus at high for the sizing logic | Research to a clear contract |
| `qualification-analyst` | Sonnet 5.5 | gpt-6.2-sol | medium | none | Scores against a written scorecard |
| `prospector` | Sonnet 5.5 | gpt-6.2-sol | medium | none | Web lookups and evidence capture |
| `revops-analyst` | Sonnet 5.5 | gpt-6.2-sol | medium | code for any number | Tracker building; arithmetic goes to `[CODE]` |
| Bulk extraction, dedupe, JSON conversion, classification to fixed rules | Haiku 5.5 | gpt-6-luna | low | Sonnet at medium after two failed gates | Mechanical, verified by code |

Rules that override the table:
1. Anything that judges, decides, approves or red-teams runs on the reasoning tier at high or above. Never drop it for cost.
2. Escalate one step (effort first, then tier, then Fable) only after the same gate fails twice, and log the change with the reason. Stop at the first level that passes. Fable 5.2 is allowed only when the Manager records why Opus 5.5 at xhigh was not enough.
3. De-escalate when two runs in a row pass with no fix list; never de-escalate a gate that failed in this engagement.
4. A task spawned for pure extraction or formatting is passed Haiku or Luna explicitly at spawn (the agent files are opus or sonnet).
5. Cost check: before a large fan-out, multiply expected tokens by the section 6 prices and put the estimate in the lane table. Opus 5.5 costs twice Sonnet 5.5; Astra costs four times Sol.

### 8.1 Setting it
- **Claude Code agent files:** `model:` (alias, tracks the latest of that tier) and `effort:` in the frontmatter. The Manager can override per spawn. Whether a given Claude Code version honours the `effort:` frontmatter key is **Unknown**; if it is ignored, pass the level in the spawn brief.
- **Claude API:** `model` = the ID in 6.1, `output_config.effort` = the level.
- **OpenAI API:** `model` = the ID in 6.2, `reasoning: { effort: "<level>" }` on the Responses API.
- **Machine-readable copy:** `skills/gtm-os/references/model-matrix.json` (same table, for runtimes that do not read Markdown tables). Keep the two in sync.
- **ChatGPT app or Codex CLI:** the model-picker names there are **Unknown** here. Pick the entries that match the tier (flagship for reasoning, balanced for writing, fast for clicks) and use the highest thinking option only for the reasoning rows.

## 9. Sources and freshness
- Claude: https://platform.claude.com/docs/en/build-with-claude/effort and https://platform.claude.com/docs/en/about-claude/models/overview
- OpenAI: https://developers.openai.com/api/docs/models and https://developers.openai.com/api/docs/guides/latest-model
- Rankings cross-check (section 10): https://arena.ai/leaderboard
- Search snippets and third-party blogs disagreed about OpenAI's current line (some named GPT-5.6, others GPT-6.x); only the official pages above were used.
- Re-verify when a new model is announced or every 90 days, whichever comes first, and bump the version at the top of this file.

## 10. Leaderboard cross-check (Arena snapshot, 22-24 Nov 2026)
Source: https://arena.ai/leaderboard (landing page plus the Text, WebDev and Agent pages), read through a fetch agent. Treat the figures as **Inferred** support for the choices above, not as proof for GTM work: the boards measure preference votes and general agent sessions, not outbound copy, ICP work or QA. The three boards use different scales; never compare scores across them.

| Model (effort) | Agent index | Text | WebDev |
|---|---|---|---|
| Fable 5.2 | #1, 1449 (max) | #8, 1502 (max) | #1, 1822 (xhigh) |
| Opus 5.5 | #2, 1342 (max); #7, 1275 (high) | #5, 1507 (high) | #2, 1820 (max) |
| Sonnet 5.5 | #5, 1292 (max); #15, 1202 (high) | not in top 15 | #3, 1773 (xhigh); #14, 1715 (high) |
| GPT-6.2 Astra | #8, 1275 (max) | not in top 15 | #7, 1761 (max) |
| GPT-6.2 Sol | #11, 1241 (max) | not in top 15 | #8, 1755 (max) |
| GPT-6.1 Terra | #13, 1230 (max) | not in top 15 | 1686 (max, cost table) |
| Haiku 5.5, GPT-6 Luna | no usable score on the page (Luna max 1100, low 1010 in the cost table) | n/a | n/a |

What it changes:
1. **Tier gap holds on agentic work.** At the same effort (high), Opus 5.5 (1275) beats Sonnet 5.5 (1202) by 73 points. Keep judging and strategy on Opus. Fable 5.2 leads every board it appears on, which supports keeping it as the escalation tier.
2. **Effort is worth about as much as a tier step.** Moving to max adds 67 points for Opus 5.5 and 90 for Sonnet 5.5, and Sonnet 5.5 at max (1292) scores above Opus 5.5 at high (1275). That backs rule 2 in section 8 (raise effort before tier), but max spends far more tokens, so use it only on a failed gate.
3. **OpenAI mapping holds.** Astra (max 1275) sits near Opus 5.5 at high; Sol and Terra sit below Sonnet 5.5 at max. For equal quality on OpenAI expect to run one effort level higher than the Claude row. Treat this as a starting point and tune on your own evals.
4. **Text preference favours Opus over Sonnet** (Sonnet is not in the top 15). That is chat preference, not our message rubric, so keep the copywriter on Sonnet at high but use the Opus judge for flagship messages and executive summaries, as already required.
5. **Other vendors rank high** (Gemini 4 entries appear in the top 5 of the Agent and Text boards; Neon and Hydrogen are marked preliminary). They are out of scope here; add a third vendor block to `model-matrix.json` only if asked.
6. **Gaps:** Haiku 5.5 and Luna have no readable score, the confidence-interval plots did not render, and the methodology page was not read.

## 11. Model router (tool)
`scripts/gtm_model_router.py` (standard library, Python 3.8+, any OS) turns sections 6 to 8 into a decision for the harness and models actually in front of you. Facts live in `skills/gtm-os/references/model-registry.json`; policy lives in `model-matrix.json`.

| Command | Use |
|---|---|
| `status` | registry age, next refresh boundary, source health |
| `detect [--probe]` | which harness is running (Claude Code, Codex, Hermes, OpenCode), its configured model and effort, gateways, and the models it can reach. `--probe` also asks the providers and local gateways for their model lists |
| `models [--vendor v] [--tier t] [--latest]` | registry models with tier, effort values, defaults and prices |
| `route --agent <name> [--vendor anthropic or openai or auto] [--harness h] [--models a,b] [--allow-max]` | model and effort for an agent or lane, with reasons and fallbacks |
| `feedback --agent <name> --result pass or fail [--fix-list]` | log a gate result; the next `route` steps effort or tier up after two fails in a row and down after two clean passes (floors and caps from the matrix) |
| `refresh`, `ensure-fresh` | rebuild the registry; `ensure-fresh` only when due |
| `import-arena <file>` | load a leaderboard snapshot (arena.ai refuses scripted access, so it is imported, not scraped) |

How it decides:
1. Candidates are the models the harness can reach. Detected or given lists win over assumptions; with nothing detected it assumes the harness vendor's latest line and says so in `reasons`.
2. Each model has a tier: curated family (Fable, Opus, Sonnet, Haiku, Astra, Sol, Terra, Luna), else output-price band (bulk up to $1, routine up to $6, writing up to $12, reasoning up to $25, top above, per 1M tokens), else name words, else `writing` at low confidence. Unknown gateway models (for example Hermes aliases) are routed this way and flagged.
3. Within the wanted tier it prefers models the registry knows, then the highest Arena agent score, then newest, then the model the harness is already configured for. If the tier is empty it moves to the nearest tier and says so.
4. Effort is clamped to what the model supports (never above, cheaper first). Gateways that bake effort into the model name (`agy/claude-opus-5-5-high`) return the nearest variant with `effort_mode: in-model-name`.
5. `max` is never returned unless `--allow-max` is passed.

Self-updating registry:
- `created_at` is stored inside the registry and never changes (2026-11-30 for the shipped file). Refresh boundaries are `created_at` plus 3, 6, 9, ... calendar months (28 Feb 2027, 30 May 2027, 30 Aug 2027, ...). The registry is due when its last refresh is before the current boundary.
- A new install or upgrade (no per-user registry, or a different tool version) refreshes immediately. The Claude Code plugin does this from a `SessionStart` hook (`hooks/hooks.json`) in a detached background process, so a session never waits on the network. Other harnesses run `python3 scripts/gtm_model_router.py ensure-fresh --background --quiet` from a start script or a scheduled task.
- The per-user copy is `~/.gtm-os/model-registry.json` (override with `GTM_OS_HOME`). Maintainers refresh the shipped copy with `refresh --target seed`.
- Sources, in priority order for each field: Claude docs, OpenAI docs, models.dev, OpenRouter. Disagreements are kept in `conflicts`. A refresh that fails validation (fewer than 20 models, no Claude or OpenAI models, bad effort values) leaves the existing file untouched. After a failed attempt it waits 6 hours before retrying.

Safety: only allowlisted hosts are contacted over HTTPS (local gateways only with `--probe`); provider keys are read from the environment only for `--probe`, sent only to their own provider and never printed or stored; credential files (`auth.json`, `.env`) are never opened. Limits: harness model names and effort setting keys differ between versions, the Hermes parser reads only the `model:` block, and tiers for unfamiliar models are heuristics until the registry or an Arena import covers them.
