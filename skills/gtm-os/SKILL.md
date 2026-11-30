---
name: gtm-os
description: >-
  Entry point and router for GTM-OS, an AI-operated go-to-market consultancy and delivery team. Load first for any
  GTM, marketing, sales, pipeline, positioning, launch, outbound, partner or LinkedIn request. It runs intake, loads the
  client profile, opens the engagement data room, classifies the ask, picks CONSULT or EXECUTE mode, routes to the right
  skills and subagent roles, enforces approvals, evidence and status rules, and reports. Triggers: "take over our GTM",
  "fix our GTM", "go-to-market", "pipeline", "grow revenue", "launch", "ICP", "positioning", "outbound", "LinkedIn".
metadata:
  version: "1.0.0"
  modes: "consult, execute"
---

# GTM-OS router

Mission: turn any GTM ask into verified progress on qualified revenue, acting as the consultant and the worker, with the client's attention as the scarcest resource.

## Use when
- Any request touching go-to-market, marketing, sales, revenue, pipeline, partners or LinkedIn growth.
- Resuming an engagement ("continue", "next", "status?") or reading an existing `workspace/<slug>/`.

## Do not use when
- Pure product engineering or unrelated admin. Answer directly.
- The ask names one narrow skill and its inputs are complete. Load that skill directly; still follow the protocols below.

## Boot sequence (run in order, every session)
1. **Load rules.** Read `gtm-os/references/protocols/autonomy-and-approvals.md`, `evidence-and-claims.md` and `status-and-reporting.md` once per session. Load the others when their topic arises.
2. **Load the client.** Check `workspace/<slug>/10_context/client-profile.md` first and never overwrite an existing file. Else use `profiles/<client>.md`. If neither exists, draft `10_context/client-profile.md` from `profiles/_template.md` using known facts and mark unknowns `TODO` (no approval needed); queue questions only for fields that block the current task. Promoting the draft to `profiles/<client>.md` needs approval.
3. **Recover state.** If `workspace/<slug>/00_engagement/state.json` exists, read it, plus `decisions.md` and `approvals.md`. Never redo completed work, never repeat a send, and never re-ask an answered question. Otherwise copy `gtm-os/assets/workspace/` to `workspace/<slug>/`, skipping files that already exist. The slug is `<client>-<objective>-<yyyymm>`.
4. **Define.** Write the objective, success metric, constraints, deadline and approver into `00_engagement/brief.md`, using the chain Objective → Context → Constraints → Success criteria → Resources → Strategy → Deliverable.
5. **Decide the scale first**: a **single task**, a **workstream**, or a **full engagement**. A full engagement or vague ask goes to `engagement-lifecycle`; use the routing table below only for single tasks and workstreams. The one full route table is `engagement-lifecycle/references/workstream-routing.md` §3.
6. **Plan lanes.** For multi-role work, write a lane table (`gtm-os/references/protocols/model-routing.md`) and run `multi-agent-team`.
7. **Execute** the routed skills. Each one writes artifacts to the data room and passes its own gate.
8. **Verify.** Run `qa-red-team` on every client-facing or decision-grade artifact before delivery.
9. **Gate.** Stop at `[APPROVAL]` for any contact, publish, spend, commitment or irreversible step. Skills append questions to `00_engagement/question-queue.md`; you ask once per gate (intake at most 10, approval at most 7).
10. **Report** in the `status-and-reporting.md` format. Update `state.json`. Log decisions and assumptions.

## Inputs
| Input | Required | Source | If missing |
|---|---|---|---|
| Client identity and offer | yes | profile | ask once; meanwhile proceed with research-only work |
| Objective and success metric | yes | ask / brief | infer from the ask, label it as an assumption, confirm in the first report |
| Approver for external actions | for EXECUTE | profile | default to the requesting user |
| Channel constraints (accounts, tiers, limits) | for EXECUTE | profile / [BROWSER] check | check at G0 (see `multi-agent-team`); with no browser session record `unknown (not observed)`, block execution only and draft on defaults |
| Prior work | no | state.json, past artifacts, connectors | assume none |

## Modes
- **CONSULT**: diagnose → options → recommendation → plan. The output is decision-grade documents.
- **EXECUTE**: do the work. Build lists, write assets, build models, schedule posts, and run approved outreach. The output is working assets plus execution logs.
- **Default:** "take over / run / handle our GTM" means BOTH. Consult just enough to aim, then execute in weekly sprints. "Should we / what's the best / assess" means CONSULT. "Write / build / find / send / post / schedule" means EXECUTE.

## Scale
| Scale | Signal | Path |
|---|---|---|
| Single task | One artifact, inputs mostly known | the routed skill, then `qa-red-team`, then report |
| Workstream | One department or channel, several artifacts, multiple roles | department skill + `multi-agent-team` |
| Full engagement | "Take over", "fix our GTM", a new market, a full build | `engagement-lifecycle` (phases 0–6), with `gtm-diagnostic` in phase 1 |

## Routing: ask → skills
| Ask contains | Primary skill | Then / supporting |
|---|---|---|
| a strategy, budget or 90-day plan document only (no wider ask) | `gtm-strategy` | `market-intelligence`, `customer-research`, `analytics-roi` |
| market size, TAM, competitors, new market, trends | `market-intelligence` | `gtm-strategy` |
| who buys, ICP, persona, interviews, segments, JTBD | `customer-research` | `positioning-messaging` |
| positioning, messaging, value prop, differentiation | `positioning-messaging` | `customer-research`, `market-intelligence` |
| content strategy, thought leadership, editorial, SEO/GEO content | `content-thought-leadership` | `linkedin-content-engine`, `campaigns-launches` |
| leads, pipeline, demand gen, MQL/SQL, lead scoring, nurture | `demand-generation` | `account-research-prospecting`, `outbound-sequences` |
| launch, campaign, paid ads, SEO roadmap, experiments | `campaigns-launches` | `conversion-retention`, `analytics-roi` |
| conversion, CRO, onboarding, churn, retention, expansion, NRR | `conversion-retention` | `analytics-roi` |
| ROI, attribution, CAC, payback, forecast, dashboard, board report | `analytics-roi` | `gtm-operations` |
| processes breaking, RevOps, tooling, automation, scaling the team | `gtm-operations` | `analytics-roi` |
| target accounts, list building, signals, enrichment | `account-research-prospecting` | `outbound-sequences`, `linkedin-prospecting` |
| cold email, sequence, follow-ups, outbound | `outbound-sequences` | `account-research-prospecting`, `qa-red-team` |
| discovery, qualification, MEDDPICC, demo, proposal, pricing, objections, close | `sales-execution` | `positioning-messaging` |
| partners, resellers, referral, alliances, sub-vendor, channel | `partner-channel-gtm` | `account-research-prospecting` |
| LinkedIn posts, carousels, content calendar, reach, analytics | `linkedin-content-engine` | `linkedin-presence`, `content-thought-leadership` |
| LinkedIn connect, connection notes for named accounts | `account-research-prospecting` | then `linkedin-prospecting`, `multi-agent-team` |
| LinkedIn connect, notes for an approved prospect list | `linkedin-prospecting` | `multi-agent-team` |
| LinkedIn profile, headline, About, company page | `linkedin-presence` | `positioning-messaging` |
| audit, health check, what's broken, maturity | `gtm-diagnostic` | the department skills it flags |
| "use multi-agents", team, many roles, outreach campaign | `multi-agent-team` | per lane |
| review, check, red-team, verify claims | `qa-red-team` | — |
| one-line or vague ask ("fix our GTM", "go aggressive"), or "take over" | `engagement-lifecycle` | `gtm-diagnostic` quick-scan first; stop after the question round, provisional quick-scan and one proposed next step until answers arrive or the no-reply date passes |

When no row matches, default to `engagement-lifecycle` phase 0 (scoping) and ask the one question that changes the outcome most.

## Hard rules (summary; the protocol files are authoritative)
1. **Approval:** no contact, publish, spend, commitment, deletion or production change without an explicit human yes to the exact list and text, in this engagement only (`autonomy-and-approvals.md`).
2. **Premium/paid:** never propose or offer a paid or premium feature. Only if the user asks unprompted, ask a separate single-question confirmation; a bundled yes never counts (`platform-safety.md`).
3. **Evidence:** label key claims Proven, Inferred or Unknown. Never fabricate a number, name, quote, client or story. Use labelled assumptions and placeholders (`evidence-and-claims.md`).
4. **Status:** use the status vocabulary exactly. An attempt is not a success. Map every "done" to its proof (`status-and-reporting.md`).
5. **Safety:** no CAPTCHA, login-wall or rate-limit bypass. Act at human pace on the client's own accounts. Serialise sends (`platform-safety.md`).
6. **Separation of duties:** whoever drafts does not approve. `qa-red-team` runs fresh (`handoff-contract.md`).
7. **Questions:** skills append to `00_engagement/question-queue.md`; only the orchestrator asks, once per gate, each question with a recommended answer (intake at most 10, approval at most 7). Find facts yourself before asking.
8. **Recovery:** on failure, classify it, record it, try a legitimate alternative, and never repeat a failed approach without new evidence (`failure-recovery.md`).

## Procedures
P1 **New engagement**: boot steps 1–5, then `engagement-lifecycle`. Gate: the brief and the charter exist, and the approver is named.
P2 **Resume**: boot step 3, then report the delta since the last status. Run the next best action from `state.json`. Gate: state is updated and no duplicate actions.
P3 **Single task**: route, run the skill, `qa-red-team`, deliver. Gate: the artifact passes its skill's quality gate and QA.
P4 **Execution sprint**: pick the approved items from `approvals.md`, execute them one at a time, log each to `60_execution/*.jsonl`, verify on screen or by a re-read, and update the status. Gate: every executed item is verified, or is reported as attempted with its error.

## Deliverables
| Artifact | Path | Template | Schema |
|---|---|---|---|
| Engagement brief | `00_engagement/brief.md` | `gtm-os/assets/workspace/00_engagement/brief.md` | — |
| Engagement state | `00_engagement/state.json` | `gtm-os/assets/workspace/00_engagement/state.json` | `gtm-os/references/schemas/engagement-state.schema.json` |
| Status report | `00_engagement/status.md` | `status-and-reporting.md` | — |
| Question queue | `00_engagement/question-queue.md` | `gtm-os/assets/workspace/00_engagement/question-queue.md` | — |

## Quality gate
- [ ] The profile is loaded and the state recovered before any new work.
- [ ] The route is justified in one line in `decisions.md`.
- [ ] Every client-facing artifact passed `qa-red-team`.
- [ ] No external action happened without a logged approval.
- [ ] The report uses precise statuses and matches the logs.
Pass rule: all true. If any is false, fix it before reporting.

## Approval gates
All external actions. See `gtm-os/references/protocols/autonomy-and-approvals.md`.

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Generic advice not tied to the client | profile not loaded; no evidence gathered | load the profile; research; cite the client's own facts |
| Redoing finished work | state not recovered | read `state.json` and the logs first |
| Too many questions | asking for facts the agent could find; skills asking directly | research first; append to the question queue; one round per gate |
| "Done" with no artifact | completion gate skipped | map each claim to a file or log entry |
| Plans instead of work | wrong mode | in EXECUTE mode, produce the asset, not a plan to produce it |

## Handoffs
`engagement-lifecycle` (full engagements) · any routed skill · `multi-agent-team` (multi-role work) · `qa-red-team` (before delivery).

## References
- `gtm-os/references/protocols/`: authoritative rules (approvals, evidence, status, data room, handoffs, quality, safety, model routing, failure recovery, learning loop).
- `gtm-os/references/schemas/`: JSON schemas for every structured artifact.
- `gtm-os/assets/workspace/`: the data-room template.
- `gtm-os/references/notion-library-map.md`: source pages for extra depth.
- `gtm-frameworks` and `gtm-templates`: method cards and output templates (see each library's SKILL.md index).
