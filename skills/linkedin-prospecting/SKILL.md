---
name: linkedin-prospecting
description: >-
  Finds, qualifies and contacts target people on LinkedIn at human pace with human-approved, personalised connection notes: account-based search first, simple 2-4 word searches, read-only extraction of result cards, scoring and tiering, 200-character notes with an independent QA rubric, one consolidated approval, a serialised verified send procedure, pending-backlog hygiene, post-acceptance follow-ups and acceptance tracking by segment and variant. Use when asked to "find and connect with", "prospect on LinkedIn", "write connection notes", "send invites", "follow up with new connections", or "track LinkedIn outreach". Free features only; never Premium, InMail or Sales Navigator without a separate second confirmation.
metadata:
  version: "1.0.0"
  modes: "consult, execute"
---

# LinkedIn Prospecting

Mission: build a small, well-qualified list at priority accounts, send approved personal connection notes one at a time, and turn acceptances into conversations, with every action verified and logged.

## Use when
- The client needs named people at target organisations contacted on LinkedIn (buyers, partners, funders, hiring leads, ecosystem nodes).
- Connection notes, follow-ups or acceptance tracking are needed.
- A pending-invite backlog or a weekly invite limit needs managing.

## Do not use when
- The task is account research or the ICP itself: use `account-research-prospecting` first and `customer-research` for ICP; return here with the account list.
- Multi-step sequences across email and other channels: use `outbound-sequences`.
- Live sales conversations, proposals: use `sales-execution`.
- Posts, profile or company page work: use `linkedin-content-engine` or `linkedin-presence`.
- Mass or automated outreach, scraping at scale, or anything needing Premium: refused by guardrail.

## Hard guardrails (apply to every procedure)
1. No Premium or paid feature by default: Premium, Sales Navigator, InMail, Boost, paid ads, Premium-only search filters, "unlimited notes". The user's request to use one is not enough: ask a second, separate confirmation as its own question. If any dialog, button or note box carries a Premium label, treat that feature as Premium (it can appear on free-looking features of a Premium account).
2. No CAPTCHA, login-wall (authwall) or rate-limit bypass. On HTTP 429, authwall, checkpoint, CAPTCHA, "invitation limit reached" or an account warning: stop, report, never upgrade.
3. A human approves the exact list and the exact note text before any invite or message. An approval covers only the approved list and text in this engagement.
4. One action at a time, verified on screen, logged immediately. Never batch-click. On any unwanted dialog press Cancel or Dismiss; never "Send without a note".
5. Human pace and low volume (default at most 20 invites a day, hard ceiling 25, about 80 a week, 60-180 seconds between sends (`gtm-os/references/protocols/platform-safety.md` section 4); LinkedIn's weekly cap is unpublished and reported around 100 for free accounts, see `references/send-procedure.md`).
6. Never invent facts, achievements, mutual connections or traction in a note. One verifiable detail from the person's own public profile. No links in notes. No pods, no engagement bait, no fake claims.
7. Respect client exclusion rules (for example government-affiliated people, competitors, students, people already contacted). They live in the profile or brief; apply them as hard disqualifiers.
8. Personal data stays in the engagement data room; no sharing outside the engagement. Follow `gtm-os/references/protocols/platform-safety.md`.

## Inputs
| Input | Required | Source | If missing |
|---|---|---|---|
| Objective and target count of conversations (not invites) | yes | ask | Propose a default (for example 30 qualified people, 10 conversations) with a recommended answer. |
| ICP and segments (role, org type, geography, trigger) | yes | `profile`, `prior-artifact:10_context/client-profile.md` | Ask; run `customer-research` if absent. |
| Priority organisations list | strongly | `prior-artifact:30_analysis/account-research-prospecting__accounts-final.json` | Build a first list with `market-intelligence`/`account-research-prospecting`; do not start with keyword search. |
| What the client offers and the sender's true credentials | yes | `profile`, ask | Ask; use no claim the client has not supplied. |
| Sender name and sign-off | yes | ask | Ask. |
| Exclusion rules and prior outreach list | yes | `profile`, `prior-artifact:60_execution/` logs | Ask; treat "unknown" as exclude-and-confirm. |
| Signed-in browser session for the sending account | yes for P3, P8; G0 needs it | [BROWSER] | Ask the owner to sign in; never ask for the password. If none is available, use the no-browser path in P1 step 6: drafting continues, execution is blocked. |
| Approver | yes | ask | Ask. |

## Modes
- CONSULT (default for "how should we approach", "audit our outreach"): P1-P4, a segment strategy and a draft message plan. No contact.
- EXECUTE (when the list and notes are approved or the user says "send"): P1-P11. Sends only after the P7 approval.

## Procedures

### P1. Intake and G0 channel check
**Goal:** the channel's real constraints are known before any work.
**Steps**
1. [ASK] one numbered round (objective, segments, exclusions, sender sign-off, approver, daily cap, any other session sending from this account), each with a recommended answer.
2. Recover prior work: read earlier `60_execution/*outreach-log*.jsonl`, trackers and `90_retro/`; build the contacted-before set. Do not re-ask what was answered.
3. G0 Premium-label check [BROWSER]: open ONE person's profile that is not a target (or a low-priority one), click Connect, choose "Add a note", read what the dialog says about note limits and any "Premium" text, then press Cancel or the close icon WITHOUT sending. Record: note allowed (yes/no), character limit shown, any Premium label, text of the label.
4. If the note box is blocked or carries a Premium label: stop. [APPROVAL] ask the guardrail question as its own separate confirmation ("Use a Premium feature? It may cost money.") Default answer: no. Without a yes, plan invites without notes only if the client approves that variant; otherwise report the limit.
5. Check the pending-invite count: open "Manage invitations" > Sent. Record count and the oldest age. Check whether another session or tool is sending from the same account.
6. No-browser path. If no signed-in browser session exists, do not stop the engagement:
   - Record every G0 item (note allowed, character limit, Premium label and its text, pending count, oldest age, other sessions) as `unknown (not observed)`. Never fill an item from memory or from the free-tier default and call it observed.
   - G0 is `blocked` for execution only (P3 live extraction, P8, P9, P10 sends). Drafting continues on the defaults: free tier, 200-character notes, no links, no Premium feature.
   - Label every row or claim that cannot be checked without the browser (current role, Connect availability, degree, pending state) as Inferred, not Proven.
   - Ask once, through `00_engagement/question-queue.md`, for a signed-in session.
   - Before the P7 approval is presented and before any send (gate G5), G0 must be re-run in a browser session and pass, and every Inferred Tier A/B row must be re-verified on its profile. Until then the approval package is marked `draft: G0 not observed`.
**Artifact:** `00_engagement/linkedin-prospecting__g0-channel-check.md` (tier, note limit, Premium label yes/no with text, pending count, oldest age, other sessions, daily cap chosen).
**Gate:** G0 record complete; note limit known (default 200 characters until the dialog says otherwise); no Premium prompt accepted; daily cap set. On the no-browser path the gate is `blocked for execution` with all items `unknown (not observed)`, and P5-P6 may proceed as drafts.

### P2. Account-based target list
**Goal:** priority organisations ranked by fit and trigger.
**Steps**
1. Take the account list from `30_analysis/account-research-prospecting__accounts-final.json` (produced by `account-research-prospecting`). If absent, [WEB_SEARCH] to build 30 or more candidate organisations with a source for each, a segment label, a trigger (programme launch, funding, new role, expansion, tender) and an exclusion flag.
2. Rank accounts by ICP fit, trigger strength and reachability. Mark each exclusion (for example government-affiliated) with the evidence.
3. Choose the first search tranche: the top 10-15 accounts.
**Artifact:** `20_research/linkedin-prospecting__target-accounts.json`.
**Gate:** every account has a source, segment, trigger or "none found", and an exclusion verdict.

### P3. Search and extract [BROWSER] [CODE]
**Goal:** a raw list of people, with evidence, at the priority accounts first.
**Steps**
1. Load `references/search-strategy.md`. Run simple searches of 2-4 words: "<org> programme manager", "<org> partnerships", then role + domain + city. Never use boolean or OR strings. Log each string and its result count and quality.
2. On each results page, scroll at human pace, then run `scripts/people-search-extract.js` in the page (read-only). If it returns `ok:false`, stop and read the error; never use rows from a degraded run.
3. Follow `references/extraction.md` to validate rows against the screen (first 3 rows), dedupe by slug, and add the evidence line for each person.
4. Open a profile only for Tier A/B candidates in P4 and only to verify role, org and Connect availability.
5. After the account-based pass, run broad keyword searches only to fill gaps. Record the yield of each method.
**Artifact:** `20_research/linkedin-prospecting__prospects-raw.json` and `20_research/linkedin-prospecting__search-log.jsonl`.
**Gate:** at least 2.5 times the target list size or the shortfall explained; each row has slug, name, role, org, location, degree, button state and evidence; the log shows every string tried.

### P4. Qualify and tier
**Goal:** a ranked list where every row is justified.
**Steps**
1. [SUBAGENT:qualification-analyst] scores each row on the 100-point rubric in `references/search-strategy.md` (ICP fit 25, authority 20, need or trigger 20, geography 15, reachability 10, strategic value 10; penalties for unclear role, off-segment, inactive profile). Weights are defaults; override from the client profile.
2. Apply hard disqualifiers first: client exclusion rules, already 1st-degree, Pending, contacted before, competitor sales staff without a buying role, students, no verifiable evidence. When unsure mark `borderline` and ask.
3. Dedupe against prior outreach and across searches. Keep at most one contact per organisation in the first wave (default) to avoid spamming one team.
4. Tiers: A at or above 75, B 60-74, C below 60 (hold). Verify Tier A/B on the profile page before drafting: current role, Connect available, not pending.
**Artifact:** `30_analysis/linkedin-prospecting__prospects-scored.json` (per `gtm-os/references/schemas/prospect.schema.json`).
**Gate:** every row scored with reasons; hard disqualifiers applied; Tier A/B at least the target count or the shortfall stated; `borderline` rows listed for the approver.

### P5. Draft connection notes
**Goal:** one personalised note per Tier A/B person within the limit.
**Steps**
1. Load `references/connection-notes.md` and `gtm-templates/references/connection-note.md`. Write one message strategy per segment (angle, proof, ask) first.
2. [SUBAGENT:copywriter] drafts one note per person: their programme or work → what the client does that fits → soft, low-friction ask; one verifiable detail from the person's evidence; sign-off with the sender's first name; no links; at most 200 characters (or the limit found in G0).
3. Create 2 variants per segment for acceptance testing (for example a question ask vs a statement ask). Assign variants alternately, recorded per person.
4. Count characters with [CODE], including the sign-off and line breaks.
**Artifact:** `40_strategy/linkedin-prospecting__message-strategy.md` and `50_assets/linkedin-prospecting__messages.json` (per `message.schema.json`).
**Gate:** 100 percent of Tier A/B have a draft; every draft within the limit; every personal detail has an evidence pointer.

### P6. Independent QA
**Goal:** no weak or false note reaches the approver.
**Steps**
1. [SUBAGENT:qa-red-team] (a fresh agent that did not draft) scores each note 1-5 on relevance, personalisation accuracy, clarity, credibility, voice, ask, mechanics (rubric in `references/connection-notes.md`) and checks compliance.
2. Pass rule: every score at least 4 and no compliance failure. Failed notes return to the same copywriter with the fix list. Maximum 2 rounds; then the Manager decides and logs it in `00_engagement/decisions.md`.
3. Verify every personalisation claim against the evidence line; verify name and organisation spelling; verify brand name.
**Artifact:** `50_assets/linkedin-prospecting__qa-eval.json` (per `evaluation.schema.json`).
**Gate:** 100 percent pass; 0 compliance fails; round count recorded.

### P7. Consolidated approval [APPROVAL]
**Goal:** one clear yes on exactly what will be sent.
**Steps**
1. Precondition: G0 observed and passed (no `unknown (not observed)` item). If not, stop here and use the no-browser path in P1.
2. Write the approval package `50_assets/linkedin-prospecting__approval-package-AP-<nnn>.md` (next free AP number; see `gtm-os/references/protocols/autonomy-and-approvals.md` section 4 for the format and the 14-day default expiry). Its per-item table has one row per note with these columns: item ID | rendered text | chars | SHA-256, then person, organisation, role, degree, tier, segment, variant, evidence link, send order, reserve flag. Compute chars and SHA-256 with [CODE] on the exact UTF-8 text with line endings normalised to `\n`. List `borderline` people, rule conflicts and reserves separately.
3. If G0 found a Premium label: ask the separate Premium confirmation as its own question (default no).
4. Present the package and wait for the approver. Record the AP ID, scope, date, expiry and the per-item hashes in `00_engagement/approvals.md`. Any text change voids approval for that note (new hash, new AP row).
**Artifact:** `50_assets/linkedin-prospecting__approval-package-AP-<nnn>.md`, `00_engagement/approvals.md` entry and `60_execution/linkedin-prospecting__approved-list.json` (item ID, slug, AP ID, SHA-256).
**Gate:** explicit approver yes on the exact list and text; scope, expiry and daily cap stated.

### P8. Serialised send [BROWSER]
**Goal:** approved invites sent one at a time, each verified.
**Steps**
1. Follow `references/send-procedure.md` exactly: open the profile, confirm name and role match the approved row, Connect (or More > Connect), Add a note, paste the approved text, check on screen that name and text match and the count is within the limit, Send, confirm the button changes to Pending.
2. Log each outcome immediately before the next profile, with the log fields in `references/send-procedure.md` section 4 (`approval_id`, `approved_text_hash` = the full SHA-256 from the approval package, `text_hash` = SHA-256 of the text actually pasted, `hash_match`, `contact_basis`).
3. Pause between sends (default 60-180 seconds, varied) and stop at the day's cap.
4. Stop on any limit message, warning, CAPTCHA, Premium prompt or unexpected dialog (Cancel or Dismiss), and report.
**Artifact:** `60_execution/linkedin-prospecting__outreach-log.jsonl` (per `outreach-log.schema.json`), one line per attempt.
**Gate:** every line has status `sent` only with on-screen verification ("Pending" seen), otherwise status `attempted` with `exception: failed` and an `error`; every line has `hash_match: true` before the click (else stop); no unapproved contact.

### P9. Verify and keep the account healthy
**Goal:** the log matches reality; backlog under control.
**Steps**
1. Open Sent invitations; cross-check each logged send appears with the right person.
2. Track pending backlog and weekly count; apply the hygiene rules in `references/send-procedure.md` (stale invites older than 3 weeks are candidates for withdrawal, which needs approval).
3. Update statuses: attempted → sent → verified.
**Artifact:** `60_execution/linkedin-prospecting__sent-verification.md`.
**Gate:** the sent list and the log reconcile; discrepancies explained.

### P10. Follow-up after acceptance
**Goal:** convert acceptances into conversations without pitch-dumping.
**Steps**
1. Check accepted invitations at days 3, 7, 14 (human pace). Load `references/follow-up.md`.
2. For each acceptance draft a short thank-you or relevant first message in the person's context; pass the QA rubric; [APPROVAL] approve the exact text before sending; send one at a time via "Message" (a free action on a 1st-degree connection).
3. At most one follow-up per person unless they reply; never InMail; never a link-dump or a calendar link in the first message.
4. Route replies and meetings to `sales-execution`.
**Artifact:** `50_assets/linkedin-prospecting__followups.json`, `60_execution/` log lines.
**Gate:** each follow-up approved; replies and next steps logged.

### P11. Track and learn
**Goal:** acceptance and reply rates by segment, tier and variant; a changed playbook.
**Steps**
1. Load `references/tracking.md`. Compute acceptance at days 3, 7, 14, then replies, meetings, opportunities, by segment, tier, variant, search method and account-based vs keyword.
2. Label results with n; do not conclude on n under 10 per cell (default).
3. Retro: which segment or angle converted, which search strings worked or failed, which QA fails repeated. Update the playbook per `gtm-os/references/protocols/learning-loop.md`.
**Artifact:** `70_measurement/linkedin-prospecting__tracker.json` and `90_retro/linkedin-prospecting__retro.md`.
**Gate:** tracker complete; retro lists rules to change with evidence.

## Deliverables
| Artifact | Path | Template | Schema |
|---|---|---|---|
| G0 channel check | `00_engagement/linkedin-prospecting__g0-channel-check.md` | none | none |
| Target accounts | `20_research/linkedin-prospecting__target-accounts.json` | none | `account.schema.json` |
| Raw prospects and search log | `20_research/linkedin-prospecting__prospects-raw.json`, `...search-log.jsonl` | none | `prospect.schema.json` |
| Scored prospects | `30_analysis/linkedin-prospecting__prospects-scored.json` | none | `prospect.schema.json` |
| Message strategy and notes | `40_strategy/linkedin-prospecting__message-strategy.md`, `50_assets/linkedin-prospecting__messages.json` | `gtm-templates/references/connection-note.md` | `message.schema.json` |
| QA evaluation | `50_assets/linkedin-prospecting__qa-eval.json` | none | `evaluation.schema.json` |
| Approval package | `50_assets/linkedin-prospecting__approval-package-AP-<nnn>.md` | none | none |
| Approved list | `60_execution/linkedin-prospecting__approved-list.json` | none | none |
| Outreach log | `60_execution/linkedin-prospecting__outreach-log.jsonl` | none | `outreach-log.schema.json` |
| Tracker and retro | `70_measurement/linkedin-prospecting__tracker.json`, `90_retro/linkedin-prospecting__retro.md` | none | `kpi.schema.json` |

## Quality gate
All true; any false, revise before delivery.
- [ ] G0 record exists with note limit and Premium-label result; no Premium feature used.
- [ ] Account-based search ran before keyword search; every search string and result is logged; no boolean strings used.
- [ ] Every scored row has reasons; hard disqualifiers applied; deduped against prior outreach.
- [ ] Every note within the character limit, no links, one verifiable detail with an evidence pointer.
- [ ] QA by a fresh agent: every score at least 4, 0 compliance fails.
- [ ] Approval package exists with item ID, text, chars and SHA-256 per note and covers the exact list and text; Premium question (if any) asked separately.
- [ ] Every log line carries `approval_id`, `approved_text_hash`, `hash_match` and `contact_basis`.
- [ ] Every send was one at a time, verified on screen and logged; statuses follow the vocabulary (`status-and-reporting.md`).
- [ ] Daily cap and pause respected; pending backlog recorded.
- [ ] Tracker states n for every rate.

## Approval gates
- Exact list and exact note text (P7). One consolidated ask.
- Any Premium-labelled or paid feature: separate second confirmation.
- Each follow-up message text (P10).
- Withdrawing stale invites (account-level change).
- Raising the daily cap above the agreed default.
- Contacting a `borderline` person.
- Any contact outside the approved list or scope (needs new approval).

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Search returns nothing | Boolean or long string | Use 2-4 simple words; narrow stepwise; log. |
| Extractor returns `ok:false` | Markup changed or page not rendered | Read the error; scroll; re-run; if still failing, read cards by eye and note the failure. Never guess. |
| Keyword list full of poor fits | Skipped account-based pass | Redo from target accounts. |
| Note over limit | Counted without sign-off or line breaks | Recount with [CODE]; shorten. |
| Generic note | No evidence line | Re-read the profile; pick one verifiable detail; else drop the person. |
| Invented mutual connection or claim | Writer filled a gap | Remove; QA fails it as credibility. |
| Note box shows Premium label | Free-looking feature gated | Stop; separate confirmation; default no. |
| "Invitation limit reached" | Weekly cap, large pending backlog, parallel sender | Stop; report; do not upgrade; reduce pending with approval. |
| Dialog appears mid-send | LinkedIn prompt | Cancel or Dismiss; never "Send without a note"; log and report. |
| No browser session | Session not signed in or not available | P1 step 6: G0 `unknown (not observed)`, execution blocked, drafts continue, rows Inferred. |
| Log says sent but not Pending | Attempt not verified | Status stays `attempted`; check Sent invitations before any retry to avoid duplicates. |
| Low acceptance | Wrong segment, weak detail, ask too heavy | Check tracker by segment and variant; change one variable at a time. |
| Over-contacting one organisation | No dedupe by org | Enforce one per organisation in wave one. |

## Handoffs
- To `outbound-sequences`: accepted connections and segment angles (`70_measurement/linkedin-prospecting__tracker.json`).
- To `sales-execution`: replies and meetings with the evidence file (`50_assets/linkedin-prospecting__followups.json`).
- To `linkedin-content-engine`: topics that prospects respond to, and requests for content.
- To `analytics-roi`: tracker and retro.
- To `qa-red-team`: independent review when the client asks for an audit.

## References
- `references/search-strategy.md`: load at P2-P4 for search strings, account-based method, rubric weights.
- `references/extraction.md`: load at P3 for the extractor, validation and evidence rules.
- `references/connection-notes.md`: load at P5-P6 for note structure, examples, the QA rubric.
- `references/send-procedure.md`: load at P8-P9 for the serialised steps, pacing, limits and hygiene.
- `references/follow-up.md`: load at P10.
- `references/tracking.md`: load at P11 for the tracker and metrics.
- `scripts/people-search-extract.js`: run in the browser at P3.
