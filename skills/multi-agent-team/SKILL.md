---
name: multi-agent-team
description: >-
  Runs any GTM workstream (prospecting and outreach, market research, content sprints, partner hunts, account-based programmes) as a corporate multi-agent team: a Manager (the main session) orchestrating specialist subagents with a lane table, model routing, separation of duties, written handoffs through the data room, stage gates G0-G7 (including the G0 channel-constraint check and the G5 consolidated approval with a separate premium confirmation), configurable scorecards, bounded review loops and logged conflict resolution. Use when the user says "use multi-agents", "corporate team", "prospect and message", "find and connect with", "outreach campaign", "run a content sprint", "partner hunt", or when a task needs three or more roles.
metadata:
  version: "1.0.0"
  modes: "consult, execute"
---

# Multi-Agent Team

Mission: staff any GTM workstream with the smallest effective team of specialist agents, hold every gate, and deliver verified results with one accountable owner (the Manager) and one consolidated ask to the human approver.

## Use when
- A workstream needs three or more roles (research, qualify, write, verify, execute, measure), or the user asks for multi-agent, team or parallel work.
- Work must be separated so the finder does not grade and the drafter does not approve.
- An outreach, content, research, partner or ABM programme needs gates, scorecards and an approval package.

## Do not use when
- One artifact with known inputs: load the department skill directly, then run `qa-red-team`.
- Only LinkedIn mechanics are needed (search, extraction, notes, send procedure): use `linkedin-prospecting`; call this skill for the team around it.
- The task is a full engagement lifecycle: use `engagement-lifecycle`, which calls this skill per phase.
- Ad-hoc questions with no deliverable.

## Inputs
| Input | Required | Source | If missing |
|---|---|---|---|
| Objective, success metric, deadline | yes | `prior-artifact:00_engagement/brief.md` | infer from the ask, label as an assumption, confirm in the G5 ask |
| Workstream type (prospecting-outreach, market-research, content-sprint, partner-hunt, abm) | yes | ask | infer from the ask; state the preset chosen in `decisions.md` |
| Client profile (offer, ICP, exclusions, voice, channels, approver) | yes | profile | create from `profiles/_template.md`; mark unknowns `TODO`; ask only for fields that block the current stage |
| Channel constraints (account tier, limits, Premium labels, pending backlog, other sessions sending) | for EXECUTE | `connector:crm`, [BROWSER] | run the G0 check (P1); never assume a tier |
| Prior work and logs | no | `prior-artifact:60_execution/`, `state.json` | assume none; say so in the brief |
| Scorecard overrides | no | profile, ask | use defaults in `references/scorecards.md` |
| Approver | yes | profile | default to the requesting user; confirm at G5 |

## Modes
- **CONSULT** (default for "how should we staff / approach this"): P1, P2, P9; output is the lane table, scorecard config and a gate plan. No agents run.
- **EXECUTE** (default for "find / write / run / prospect / schedule"): P1 to P8. Agents run in parallel for research, analysis, drafting and verification. Sends, posts and shared-record writes are serial and performed by the Manager only after G5.

## Team (roles map to `agents/`)
| Team role | Agent file | Model (effort) | Runs as | Primary skills |
|---|---|---|---|---|
| Manager (orchestrator) | main session | Opus-class (high; xhigh for diagnostic; low on Sonnet for approved send loops) | main session | `gtm-os`, this skill |
| Market Intelligence Analyst | `agents/market-intel-analyst.md` | sonnet (medium) | background subagent | `market-intelligence` |
| Customer Insights Analyst | `agents/customer-insights-analyst.md` | sonnet (high) | background subagent | `customer-research` |
| GTM Strategist | `agents/gtm-strategist.md` | opus (xhigh) | subagent | `gtm-strategy` |
| Prospector | `agents/prospector.md` | sonnet (medium) | subagent for web work; browser work by the Manager | `account-research-prospecting`, `linkedin-prospecting` |
| Qualification Analyst | `agents/qualification-analyst.md` | sonnet (medium) | subagent | `account-research-prospecting` |
| Copywriter | `agents/copywriter.md` | sonnet (high) | subagent, kept alive for revisions | `outbound-sequences`, `linkedin-prospecting` |
| Content Strategist | `agents/content-strategist.md` | sonnet (high) | subagent | `linkedin-content-engine`, `content-thought-leadership` |
| RevOps Analyst | `agents/revops-analyst.md` | sonnet (medium) | subagent | `analytics-roi`, `gtm-operations` |
| QA Red Team | `agents/qa-red-team.md` | opus (high) | new subagent every cycle | `qa-red-team` |
| Sales Strategist | `agents/sales-strategist.md` | opus (high) | subagent | `sales-execution` |
| Outreach Ops (sending, logging, browser) | Manager | n/a | main session only | `linkedin-prospecting` |
Add specialists only when the task needs them (pricing, partnerships). Never invent an agent that did not run; report the real set.

## Operating principles
1. **One accountable owner.** The Manager owns the outcome, plan, gates, browser, sends and the report.
2. **Separation of duties.** Whoever finds does not grade; whoever drafts does not approve; QA is a fresh agent that never saw the drafting. Evaluator never edits.
3. **Written handoffs only.** Every handoff is a data-room file under `gtm-os/references/protocols/handoff-contract.md`. No "I think it said".
4. **Blackboard.** Agents read each other's files from the data room. Agent-to-agent talk goes through the Manager.
5. **Evidence over appearance.** Claims carry a source and a label (Proven, Inferred, Unknown). Quality over quota.
6. **Humans approve contact, publishing, spend and anything irreversible.** One approval covers the exact list and text, in this engagement only.
7. **Precise status.** identified, researched, qualified, drafted, QA-passed, approved, attempted, sent, verified, replied. An attempt is not a success.
8. **Learn every cycle.** The retro updates scorecards and angles (`gtm-os/references/protocols/learning-loop.md`).

## Procedures

### P1. Intake and G0 (objective, recovery, channel constraints)
**Goal:** the objective, rules and real channel constraints are known before any agent runs.
**Steps**
1. Read the profile, `state.json`, `decisions.md`, `approvals.md` and `60_execution/*.jsonl`. Build the contacted-before set. Recover pending items from earlier sessions. Never re-ask an answered question.
2. Write `00_engagement/brief.md`: Objective, Context, Constraints, Success criteria (a number of qualified conversations or opportunities, not effort), Resources, Strategy, Deliverable, approver, deadline.
3. Choose the workstream preset (P9) and record it in `decisions.md`.
4. Run the **G0 channel-constraint check** for every channel you will touch (`references/stage-gates.md`, section G0). For LinkedIn use `linkedin-prospecting` P1 (open one invite dialog on a non-target profile, read the note limit and any "Premium" label, cancel without sending). If no signed-in browser session exists, record the unobservable items as `unknown (not observed)`, block G0 for execution only, continue drafting on defaults and label unverifiable rows Inferred (`references/stage-gates.md`, "No browser session"). Record account tier, Premium-label text, character limits, daily cap, pending backlog count and age, and whether another session or tool is sending.
5. If a feature is Premium-labelled or paid: do not use it and do not offer it. Only if the user asks for it unprompted, queue a separate single-question confirmation (a bundled "yes" never counts; default answer no).
6. Append questions whose answers change outcome, audience, cost or authorisation to `00_engagement/question-queue.md`; the Manager asks once per gate (intake at most 10, approval at most 7), with a recommended answer for scope and authorization questions only.
**Artifact:** `00_engagement/brief.md`, `00_engagement/multi-agent-team__g0-channel-check.md` (or `linkedin-prospecting__g0-channel-check.md` for LinkedIn).
**Gate:** G0 passes when `references/stage-gates.md` G0 criteria are all true.

### P2. Lane table and model routing
**Goal:** a plan that shows what runs in parallel, what is sequential, what is gated, and on which model.
**Steps**
1. List the stages for the preset. For each lane write: lane, role/agent, mode (parallel / sequential / gated), model, input paths, write surface (the only files it writes), risk, check, done definition. Template: `references/briefing-templates.md`, section Lane table.
2. Route models and effort per `gtm-os/references/protocols/model-routing.md` (sections 6 to 8 give the model IDs, the effort level per agent and the escalation rules for Claude and OpenAI): Opus plans, decides, judges and red-teams (Manager, `gtm-strategist`, `qa-red-team`, `sales-strategist`); Sonnet writes and analyses in parallel (the other agents); Haiku does bulk extraction and formatting (pass a light model when you spawn a pure extraction or reformat task; the agent files themselves are opus or sonnet).
3. Parallelise research, analysis, drafting and verification across lanes with disjoint write surfaces. Serialise sends, posts, spends and shared-record writes: Manager only, one at a time.
4. Set the gate targets and scorecard config (P9, `references/scorecards.md`) and save them.
**Artifact:** `00_engagement/multi-agent-team__lane-table.md`, `00_engagement/multi-agent-team__scorecard-config.json`.
**Gate:** every lane has one owner and a write surface that no other parallel lane shares; every external action sits in a gated lane held by the Manager.

### P3. Brief and launch agents
**Goal:** each agent gets exactly the context it needs and nothing that biases it.
**Steps**
1. Write each brief in the 8-part format (`references/briefing-templates.md`): Role, Objective, Context, Inputs, Constraints, Output contract, Quality bar, Done definition with the 6-line stand-up.
2. Use `[SUBAGENT:<role>]` to delegate to `agents/<role>.md`. Give independent lanes in one message so they run in parallel.
3. For `qa-red-team`: give only the artifact path, the evidence it cites, the profile, the rubric names and the output path. Never include the author's reasoning, notes or hints. Use a new agent every cycle.
4. Browser work stays with the Manager: subagents cannot drive the user's signed-in browser. Where a lane needs it, the agent returns a browser handoff spec and the Manager runs it.
5. Log each launch in `00_engagement/status.md` with model and start time. Report only agents that actually ran.
**Artifact:** `00_engagement/briefs/<role>__<n>.md` (one file per brief).
**Gate:** every brief has all 8 parts; every output path is unique per lane.

### P4. Run stages G1 to G4
**Goal:** research, prospects, qualification and messages produced and checked, in order, with a stand-up after each gate.
**Steps**
1. Run stages in the order of the preset (P9). Intel first, then account-based discovery, then broad discovery to fill gaps.
2. On each agent return, do not accept "success". Open the output file; check it exists, parses, matches the schema and meets the gate numbers. Check the stand-up's Gaps and Risks. Handle status: `DONE` proceed; `DONE_WITH_CONCERNS` decide whether to fix now or log and proceed; `NEEDS_CONTEXT` answer or run the browser step, then resume the same agent; `BLOCKED` classify per `gtm-os/references/protocols/failure-recovery.md`, try a legitimate alternative, else report.
3. After each gate write a stand-up (Passed / Failed / Blockers / Next) to `00_engagement/status.md`. Do not forward internal stand-ups to the client; report only meaningful progress, decisions and blockers.
4. Checkpoint every 40 tool calls: re-read `brief.md`, `state.json` and `decisions.md`, restate the active hard rules, update `state.json`.
**Artifact:** gate artifacts per `references/stage-gates.md`; `00_engagement/status.md`.
**Gate:** G1, G2, G3 and G4 exit criteria are met, or the shortfall is explained and logged.

### P5. Review loop and conflict resolution
**Goal:** defects fixed in at most two rounds; conflicts resolved with evidence and logged.
**Steps**
1. Review loop: `qa-red-team` returns verdict and fix list. Relay the fix list unchanged to the same drafting agent (SendMessage, so it keeps context). It revises only what failed. Launch a new `qa-red-team` instance to re-check. Maximum 2 rounds.
2. If round 2 fails, stop the loop. The Manager decides, per `gtm-os/references/protocols/handoff-contract.md` §7.4: drop the item, rewrite it from scratch with a fresh writer (a new artifact, starting at round 1), or escalate it in the consolidated ask. Log the decision in `00_engagement/decisions.md` (date, item, rounds, ruling, reason).
3. Conflicts between roles (for example Market Intelligence says a segment is weak while Qualification scores it high): collect both positions and evidence; ask `gtm-strategist` for a recommendation if the conflict is material; the Manager rules and logs it in `decisions.md` with what new evidence would reverse it.
4. A rule conflict that needs the client (for example the profile exclusion versus a promising prospect) goes into the G5 ask, not a silent choice.
**Artifact:** `00_engagement/decisions.md` entries; `30_analysis/qa-red-team__eval-<artifact-stem>.json` per round.
**Gate:** every item is `QA-passed`, dropped or ruled on, with the round count recorded.

### P6. G5 consolidated approval [APPROVAL]
**Goal:** one clear human yes to exactly what will be done.
**Steps**
1. Build the approval package (`references/briefing-templates.md`, section G5 ask): the exact list or items with exact rendered text, character counts, SHA-256 per item (one table row each), tier, evidence pointer and order; borderline people; segment or rule conflicts; reserves; send pace and daily cap from G0; and what happens on a limit or error.
2. Put the Premium confirmation in the package as its own separate question only if the user asked for a paid feature unprompted; never offer one. Default answer: no. Without an explicit yes to that question, plan without the feature or stop and report the limit.
3. Give a recommended answer for every question so "yes" accepts it. One ask, not a drip.
4. On approval, write the approved list and a text hash to `00_engagement/approvals.md` (approval ID AP-<nnn>, date, scope, approver, expiry per `gtm-os/references/protocols/autonomy-and-approvals.md` §4) and `60_execution/<skill>__approved-list.json`. Any text change voids approval for that item. Approval never carries to another engagement.
**Artifact:** `50_assets/multi-agent-team__approval-package-AP-<nnn>.md`; `00_engagement/approvals.md` entry.
**Gate:** the approver's explicit yes is logged against the exact list and text.

### P7. G6 execution (Manager only)
**Goal:** approved actions performed one at a time, verified, and logged immediately.
**Steps**
1. Before the first action, re-read `60_execution/*.jsonl` to skip anything already done. Re-check the live channel state (not pending, limit not reached, no other session sending).
2. For each approved item: perform, verify on screen or by re-read, append one line to the execution log (`outreach-log.schema.json` for outreach), then proceed to the next. Pause between sends at the G0 pace. For LinkedIn follow `linkedin-prospecting` P8 (send procedure); on any unwanted dialog press Cancel or Dismiss, never "Send without a note".
3. Stop on quota, limit, checkpoint, CAPTCHA, authwall, HTTP 429, a Premium prompt or any unexpected error. Report the exact failure and the state. Never upgrade, never bypass.
4. Report counts by exact status: attempted, sent, verified. Do not merge them.
**Artifact:** `60_execution/<skill>__send-log.jsonl` (append-only).
**Gate:** every approved item is verified, or is reported as attempted or skipped with its error.

### P8. G7 verify and retro
**Goal:** the record matches reality and the next cycle is better.
**Steps**
1. Cross-check logs against the platform (for example the sent-invitations page or the scheduled-posts extract) and set follow-up dates. Deliver the tracker.
2. [SUBAGENT:revops-analyst] reconciles and computes metrics by segment, tier and variant at day 3, 7 and 14, and writes the retro.
3. Apply the learning loop: log each correction with its scope; promote to a standing rule on the second occurrence; propose scorecard or angle changes with evidence.
4. Report in the `gtm-os/references/protocols/status-and-reporting.md` format: Objective, Completed, Results, Quality, Remaining, Next. Results are outcomes (sent, verified, replied), not effort.
**Artifact:** `70_measurement/revops-analyst__reconciliation.md`, `90_retro/multi-agent-team__retro.md`, updated `state.json`.
**Gate:** the report matches the logs; follow-up dates set; retro written.

### P9. Configure the team for a workstream type
**Goal:** a preset team and gate targets, adjusted to the engagement.
**Steps**
1. Pick the preset below, then adjust lanes, scorecard weights and targets to the brief. Record deviations in `decisions.md`.
2. Account-based search always precedes broad keyword search. Intel precedes prospecting.
| Preset | Stages (G1 to G4) | Agents | G4 artifact |
|---|---|---|---|
| prospecting-outreach | intel, accounts, prospects, qualify, messages, QA | market-intel-analyst, prospector, qualification-analyst, copywriter, qa-red-team, revops-analyst | approved list with QA-passed messages |
| market-research | question tree, sources, synthesis, red team | market-intel-analyst, customer-insights-analyst, gtm-strategist, qa-red-team | claim-verified research brief with a recommendation |
| content-sprint | performance analysis, pillars and plan, two independent drafts per post, judge, fact-check | content-strategist (x2 writers), gtm-strategist or Manager as judge, qa-red-team, revops-analyst | QA-passed posts and calendar |
| partner-hunt | ecosystem map, partner scoring, outreach drafts, QA | market-intel-analyst, qualification-analyst, copywriter, sales-strategist, qa-red-team | scored partner list with approved first-touch text |
| abm | account selection, buying committees, account briefs, tailored messages, QA | market-intel-analyst, customer-insights-analyst, prospector, qualification-analyst, copywriter, sales-strategist, qa-red-team | per-account plan with QA-passed messages |
**Artifact:** preset recorded in `00_engagement/multi-agent-team__lane-table.md`.
**Gate:** every stage in the preset has a lane or a recorded reason for omission.

## Deliverables
| Artifact | Path | Template | Schema |
|---|---|---|---|
| Brief | `00_engagement/brief.md` | `gtm-os/assets/workspace/00_engagement/brief.md` | n/a |
| G0 channel check | `00_engagement/multi-agent-team__g0-channel-check.md` | `references/stage-gates.md` (G0) | n/a |
| Lane table | `00_engagement/multi-agent-team__lane-table.md` | `references/briefing-templates.md` | n/a |
| Scorecard config | `00_engagement/multi-agent-team__scorecard-config.json` | `references/scorecards.md` | n/a |
| Agent briefs | `00_engagement/briefs/<role>__<n>.md` | `references/briefing-templates.md` | n/a |
| Decisions log | `00_engagement/decisions.md` | workspace template | n/a |
| Approval package | `50_assets/multi-agent-team__approval-package-AP-<nnn>.md` | `references/briefing-templates.md` | n/a |
| Evaluations | `30_analysis/qa-red-team__eval-<artifact-stem>.json` | n/a | `gtm-os/references/schemas/evaluation.schema.json` |
| Execution log | `60_execution/<skill>__send-log.jsonl` | n/a | `gtm-os/references/schemas/outreach-log.schema.json` |
| Retro | `90_retro/multi-agent-team__retro.md` | n/a | n/a |

## Quality gate
- [ ] Brief, lane table and scorecard config exist before any agent launches.
- [ ] G0 channel check is recorded for every channel used; no Premium-labelled feature was used.
- [ ] Every agent output was opened and checked by the Manager, not accepted on its stand-up alone.
- [ ] No finder graded its own rows; no drafter approved its own drafts; QA was a fresh agent.
- [ ] Review loops stayed within 2 rounds; every ruling is in `decisions.md`.
- [ ] G5 was one consolidated ask with the separate premium question where applicable.
- [ ] Every sent item is verified and logged; statuses in the report match the logs.
Pass rule: all true. If any is false, fix it before reporting.

## Approval gates
- G5: any contact, publish, schedule, spend, commitment or irreversible step. See `gtm-os/references/protocols/autonomy-and-approvals.md`.
- The separate premium confirmation (its own question, default no).
- Withdrawing stale pending invites, deleting data, or changing shared records.
- Any text change after approval, and any addition to the approved list.

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Agent reports success but the file is missing or empty | trusted the stand-up | open and validate every output; resume the same agent with the exact defect |
| Agent tries to use the browser or hangs | subagents cannot drive the signed-in browser | require a browser handoff spec; the Manager runs it |
| Writer and judge agree too easily | judge saw the drafting reasoning | new QA instance with artifact and evidence only |
| Endless revision rounds | fix list vague or bar moved | cap at 2 rounds; Manager rules and logs |
| Duplicate sends or reposts | logs not read, or two sessions sending | read logs first; check other sessions at G0; serialise |
| Generic output, no client specifics | profile not loaded or not passed in the brief | put the profile path in every brief; QA checks against it |
| Numbers invented to hit a quota | quota pressure | quality over quota; report the shortfall; QA claim check |
| Premium prompt accepted by habit | G0 skipped | stop; log; ask the separate confirmation; default no |
| Parallel lanes overwrite each other | shared write surface | assign unique output paths per lane (P2) |
| Scorecard drifts per run | weights not saved | read `scorecard-config.json` in every scoring brief |

## Handoffs
- To `linkedin-prospecting`: the QA-passed approved list and G0 record, for the send procedure and tracking.
- To `qa-red-team`: artifact paths plus cited evidence only.
- To `analytics-roi` and `gtm-operations`: `70_measurement/revops-analyst__kpi-snapshot.json` and the retro.
- To `engagement-lifecycle`: the stage report, `decisions.md` and `state.json`.
- To the next cycle: `90_retro/multi-agent-team__retro.md` and the updated scorecard config.

## References
- `multi-agent-team/references/raci.md`: load when assigning roles per workstream type or resolving who decides.
- `multi-agent-team/references/stage-gates.md`: load at P1, P4 and P6 for exact exit criteria, the G0 check and the G5 ask.
- `multi-agent-team/references/scorecards.md`: load when configuring or applying qualification, message and research scorecards.
- `multi-agent-team/references/briefing-templates.md`: load at P2, P3 and P6 for brief, lane table, review and approval templates.
- `gtm-os/references/protocols/model-routing.md`, `handoff-contract.md`, `quality-gates.md`, `platform-safety.md`: load when the topic arises.
