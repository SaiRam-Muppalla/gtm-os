# Stage gates G0 to G7

Load at P1 (G0), P4 (G1 to G4), P6 (G5) and P8 (G7). A gate passes only when every criterion is true and the evidence file exists. Targets marked `(default)` are overridable in the scorecard config. If a target is missed, either fix it or log the shortfall in `decisions.md` with the reason and the Manager's ruling; never claim a pass.

## Gate table
| Gate | Owner | Exit criteria | Evidence file |
|---|---|---|---|
| G0 Intake | Manager | Objective, success metric, deadline, approver and hard rules written; data room created; prior work recovered (state, logs, pending items, contacted-before set); channel-constraint check recorded for every channel; profile loaded; lane table and scorecard config saved | `00_engagement/brief.md`, `multi-agent-team__g0-channel-check.md`, lane table |
| G1 Intel | MI | Segments ranked with criteria; at least 30 (default) target accounts each with a source; exclusion categories flagged with evidence; why-now triggers, angles and objections written; sources dated | `20_research/market-intelligence__market-research.md`, `__account-universe.json` |
| G2 Prospects | PRO | Raw list at least 2.5 times the target (default) or the shortfall explained; each row has identifier, role, organisation, location, source and evidence note; search log shows every query including failures; account-based pass done before broad pass | `20_research/*prospects-raw.json`, search log |
| G3 Qualified | QUA | Every row scored with reasons or disqualified with the rule; hard disqualifiers applied first; deduped against earlier outreach and across searches; one contact per organisation in wave one (default); Tier A and B count at or above target or the shortfall stated; borderline list prepared | `30_analysis/*scored.json`, `qualification-analyst__summary.md` |
| G4 Drafts QA-passed | COP, CON, QA | 100 percent of Tier A and B items drafted; every item evaluated by a fresh QA agent; pass rule met (default: every message dimension at least 4 of 5, no compliance fail); 0 compliance fails; review rounds at most 2; claims verified by fetched source | drafts file, `qa-red-team__eval-*.json` |
| G5 Approval | Manager, Approver | One consolidated ask presented; the Approver's explicit yes on the exact list and exact text; separate premium confirmation answered where applicable; approved list and text hash saved | `approvals.md`, `60_execution/*approved-list.json` |
| G6 Execution | Manager | Items executed one at a time at G0 pace; each verified on screen or by re-read; each logged immediately; stopped on any limit, error, checkpoint or Premium prompt | `60_execution/*send-log.jsonl` |
| G7 Verify and retro | Manager, REV | Platform cross-check done; tracker delivered; follow-up dates set; metrics by segment, tier and variant at day 3, 7 and 14 scheduled; retro written with proposed scorecard changes; report matches logs | reconciliation, tracker, retro |

## Gate variants by workstream
| Workstream | Replace or add |
|---|---|
| market-research | G1 criterion: issue tree MECE, every question has an owner and a source plan. Skip G2 and G3. G4: every claim has a fetched, quoted source verdict; red-team memo attached; recommendation with kill criteria. G5 only if something is shared externally. |
| content-sprint | G1: performance analysis from real analytics, causes ranked. G2 becomes "pillars and plan: one brief per post, formats varied, windows from profile". G3 becomes "two independent drafts per post and a judge's pick with rationale". G4: fact-check against analytics and sources, no invented stories. G6: scheduling through the free native scheduler, one post at a time; G7: extract scheduled posts and compare text and time hashes. |
| partner-hunt | G1: ecosystem map (who partners with whom, how value flows). G3 uses the partner scorecard. G4 adds a partner value proposition QA. |
| abm | G1 per account: brief with triggers. G2: buying-committee roles named per account. G3: one primary and one secondary contact per account (default). G4: message tailored to the account's own programme. |

## G0 channel-constraint check (run for every channel before any plan depends on it)
Record each item with its observed value, how it was observed, and the date. Never assume.
1. **Account tier and plan.** Free, Premium or other paid tier. Observe from the live UI, not from memory.
2. **The Premium-label trap.** On a paid account, features that look free may carry a Premium label (for example an invite note box saying notes are unlimited with Premium). Open the action dialog on one non-target item, read the labels and limits, then Cancel or Dismiss without sending. Treat any labelled feature as Premium. Record the label text verbatim.
3. **Limits.** Per-message character limit (default plan 200 characters for a free LinkedIn note until the dialog says otherwise), daily cap (LinkedIn invites: default at most 20 a day, hard ceiling 25, 60-180 seconds between sends), weekly cap (LinkedIn invites: plan for about 80; the platform figure is unpublished), scheduler and posting limits.
4. **Pending backlog.** Count of pending sent items and the age of the oldest. A large backlog plus another session sending raises weekly-limit risk. Withdrawing stale items (default older than 3 weeks) needs approval.
5. **Other sessions or tools sending** from the same account (other chats, schedulers, automation). If yes, agree who sends or serialise; otherwise stop.
6. **Exclusions in force.** Copy the profile's exclusion categories and the contacted-before set into the record.
7. **Approver and approval scope.** Name, and what the existing approval covers (never carry across engagements).
8. **Session health.** Signed in, no checkpoint, CAPTCHA, authwall or warning banner. If any appears: stop and report.
**No browser session.** If no signed-in browser session exists, record items 1 to 3, 5 and 8 as `unknown (not observed)`. G0 is then `blocked for execution only`: drafting (G1 to G4) continues on defaults (free tier, 200-character note limit, daily cap 20) and every row that depends on an unverifiable item is labelled Inferred. G0 must be re-run with a live session and pass before G5 execution planning is final and before any G6 send (P7/G5 in `linkedin-prospecting`).
Gate decision: pass if items 1 to 8 are recorded and no Premium prompt was accepted. If a Premium label blocks the planned approach, pass with a plan variant (for example invites without notes only with Approver consent) or hold, and queue the separate premium question for G5 (default no).
For LinkedIn the mechanics are in `linkedin-prospecting` P1. Other channels (email, WhatsApp, scheduler) use the same eight items with the channel's own limits.

## G5 consolidated approval: contents of the one ask
1. Recommendation first: what you propose to do and the expected result.
2. The exact list or items table (item ID | rendered text | chars | SHA-256, plus who or what, organisation, role, tier, segment, variant, evidence pointer, order). Save as `50_assets/multi-agent-team__approval-package-AP-<nnn>.md`; expiry per `gtm-os/references/protocols/autonomy-and-approvals.md` §4.
3. Borderline people and why; segment or rule conflicts with the options and a recommended ruling; reserves.
4. Pace, daily cap, pause, stop conditions, what you will do on a limit or error.
5. The **separate premium question** (only when the user asked for a paid feature unprompted; agents never offer one; a bundled "yes" never counts): "Use <feature>? It may cost money or carry a Premium label. Default: no." Answered on its own line, never bundled into the approval of the list.
6. A recommended answer to each scope or authorization question so one reply can accept all (diagnostic fact questions get "Recommended: not sure"). One round per gate; questions come from `00_engagement/question-queue.md`.
The approval covers only what is listed. Record it in `approvals.md`. Any later text change, addition or new channel needs a fresh yes.

## G6 execution rules
- Read the execution logs first and skip anything already done.
- Serial, one item at a time. Pause between sends. Verify, then log, then next.
- On any unwanted dialog use Cancel or Dismiss, never "Send without a note".
- Stop on: quota or limit message, checkpoint, CAPTCHA, authwall, HTTP 429, Premium prompt, mismatch between approved and on-screen name or text, any unexpected error.
- Report exact counts by status (attempted, sent, verified).

## Re-entry after a failed gate
| Failed gate | Go back to | Rule |
|---|---|---|
| G1 | MI with the gap list | do not start G2 on a thin universe; fix or log the shortfall |
| G2 | PRO, widen method only after account-based pass is exhausted | record yield per method |
| G3 | PRO for more rows, or STR to revisit the scorecard | never lower thresholds to hit a count without logging |
| G4 | the drafting agent with the fix list (round 1 and 2) | after round 2 the Manager drops, uses a fresh writer from round 1, or escalates (handoff-contract §7.4) |
| G5 | Manager revises the package | a "no" on an item removes it; do not re-ask the same item |
| G6 | stop; failure recovery protocol | no retry loops on platform limits |
