# Data room

Where every engagement artifact lives, how files are named, and how logs and state are written. Version 1.0.0.

## 1. Create
1. Slug: `<client>-<objective>-<yyyymm>`, lowercase, hyphenated (for example `quillfield-outbound-202611`).
2. If `workspace/<slug>/` exists, recover it (read `state.json`, `decisions.md`, `approvals.md`, the logs). Never recreate it.
3. Otherwise copy `gtm-os/assets/workspace/` to `workspace/<slug>/`, skipping files that already exist. Fill `00_engagement/brief.md` and `state.json`. The primary client profile is `10_context/client-profile.md`: check it first, never overwrite an existing file, draft it from `profiles/_template.md` or `profiles/<client>.md` if absent (no approval). Promoting it to `profiles/<client>.md` needs approval.

## 2. Layout
| Folder | Holds | Main writer |
|---|---|---|
| `00_engagement/` | `brief.md`, `state.json`, `decisions.md`, `assumptions.md`, `approvals.md`, `status.md`, `question-queue.md`, charters | Orchestrator |
| `10_context/` | `client-profile.md` (primary copy), `inputs/` (client files as received, never edited) | Orchestrator |
| `20_research/` | Raw research: market maps, account universes, raw prospect lists, search logs, interview notes | Research roles |
| `30_analysis/` | Scored lists, models, diagnostics, claim ledgers, QA evaluations | Analyst roles, `qa-red-team` |
| `40_strategy/` | Recommendations, plans, positioning, message strategy, decision memos | Strategy roles |
| `50_assets/` | Ready-to-use assets: messages, posts, decks, templates, approval packages | Writer roles |
| `60_execution/` | Append-only `*.jsonl` execution logs, compliance records | Orchestrator (sends) |
| `70_measurement/` | KPI sets, trackers, dashboards, `experiment-log.jsonl` | Analyst roles |
| `90_retro/` | Retros, correction log, proposed rule and skill changes | Orchestrator |

## 3. File naming
- Artifacts: `<skill-name>__<artifact>.<md|json|jsonl|csv|pdf>`, e.g. `20_research/market-intelligence__tam-sam-som.md`.
- Use the skill that produced the file. Variants: `__<artifact>-<qualifier>` (e.g. `__eval-messages-r2.json`; approval packages are always `50_assets/<skill>__approval-package-AP-<nnn>.md`).
- Lowercase, hyphens inside names, double underscore between skill and artifact. No spaces, no dates in names unless the artifact is periodic (`__weekly-report-2026-w48.md`).
- QA evaluations: the path the calling skill's deliverables table names; else `30_analysis/qa-red-team__eval-<target-slug>-r<round>.json`.
- Shared logs that several skills append to keep a fixed name: `70_measurement/experiment-log.jsonl`.

## 4. File formats
| Kind | Format |
|---|---|
| Collections (accounts, prospects, messages, content items, KPIs) | `.json` containing a JSON array; each element validates against the named schema in `gtm-os/references/schemas/` |
| Logs | `.jsonl`, one JSON object per line, each valid against its schema; UTF-8; no trailing commas |
| Narrative artifacts | `.md`, pyramid structure, sources listed at the end |
| Models | `.csv` or `.xlsx` with the computing script saved beside it (`__<artifact>.py`) |
Validate every `.json` and `.jsonl` write against its schema with `[CODE]` (jsonschema, Draft 2020-12). Never hand off a file that fails.

## 5. Append-only rules
Applies to every `.jsonl` file, `decisions.md`, `approvals.md` and the log section of `status.md`.
1. Append; never edit or delete an existing line or entry.
2. Correct by appending a new line with `supersedes: <id>` and a note.
3. Write the log line for an action before starting the next action.
4. IDs are monotonic within the file (`log-001`, `log-002`; `D-001`, `D-002`).
5. If a log file is damaged, copy it to `<name>.corrupt-<timestamp>.jsonl`, start a new file that continues the IDs, and record a blocker.

## 6. state.json update rules
Schema: `gtm-os/references/schemas/engagement-state.schema.json`. Template: `gtm-os/assets/workspace/00_engagement/state.json`.
1. Single writer: the orchestrator. Sub-agents propose changes in their stand-up; they never write `state.json`.
2. Read, modify, validate, then write. Increment `version` by 1; set `updated_at` and `updated_by`. If validation fails, do not write; fix first.
3. Update after: every gate change, every approval change, every blocker opened or closed, every batch of executed actions, and every checkpoint (about every 40 tool calls).
4. Gate entries: `EG0`-`EG6` for `engagement-lifecycle` phases; `G0`-`G7` per workstream for `multi-agent-team` (set `workstream`). A `passed` gate needs `evidence_path`, `checked_by` and `decided_at`; a `waived` gate needs a `decision_id`.
5. `counts_by_status` is recomputed from the files with `[CODE]`, never typed by hand.
6. After any context loss: re-read `state.json`, `brief.md`, `decisions.md`, `approvals.md` and the latest logs; restate the active rules in `status.md` before acting.

## 7. Log formats
### decisions.md
```
## D-<nnn> | <YYYY-MM-DD> | <short title>
- Decision: <what was decided>
- Options considered: <A; B; C>
- Evidence: <paths or sources>
- Decided by: <role or approver>
- Reversible: yes | no
- Affects: <artifacts, gates, items>
- Supersedes: <D-id or none>
```
Log: routing choices, scorecard settings, conflict resolutions, gate waivers, compliance determinations (dated, with jurisdiction), and every case where the orchestrator overrode an agent.

### assumptions.md
One entry per assumption: a heading `## A-<nnn> | <short title>` followed by a fenced `json` block valid against `gtm-os/references/schemas/assumption.schema.json`. Update an entry by appending a new block with the same ID under a heading suffixed `(update <YYYY-MM-DD>)`; the latest block wins.

### approvals.md
```
## AP-<nnn> | requested <YYYY-MM-DD HH:MM TZ> | <scope one line>
- Package: <50_assets/<skill>__approval-package-AP-nnn.md> (<N> items, hashes inside; expiry per `autonomy-and-approvals.md` §4)
- Questions asked: <numbered list as sent>
- Approver: <name or role from profile>
- Reply (verbatim): "<exact text>"
- Result: granted | partially granted (items ...) | denied
- Window: <start> to <end>; pace <n per day>; channel <channel>; account <account>
- Paid feature: no | yes (confirmation 1 at <time>; confirmation 2 at <time>)
- Status changes: <expired | revoked | consumed, with time>
```

### status.md
Top section "Current": the latest operational report (`status-and-reporting.md` §6), overwritten each session. Bottom section "Log": stand-ups and gate notes, appended with a timestamp and an anchor (`### g3`, `### eg1`) that `state.json` gates can point to.

### Execution logs
`60_execution/<skill-name>__outreach-log.jsonl` (or `__send-log`, `__publish-log`, `__replies`): one line per attempt or observed outcome, valid against `gtm-os/references/schemas/outreach-log.schema.json`.

### Experiment log
`70_measurement/experiment-log.jsonl`: shared by `campaigns-launches`, `conversion-retention` and any skill that runs a test. One line per experiment event (registered, launched, stopped, analyzed). Fields: `exp_id`, `at`, `event`, `skill`, `hypothesis`, `primary_metric`, `design`, `n_per_arm`, `decision_rule`, `guardrails`, `result` (effect with interval, or "inconclusive"), `decision` (ship, iterate, drop), `learning`, `brief_path`. Record the decision rule at registration, before launch. Log failed and inconclusive tests too. Method: `gtm-frameworks/references/experiment-design.md`.

## 8. Standard artifact paths
| Artifact | Path | Schema |
|---|---|---|
| Account universe or list | `20_research/<skill>__account-universe.json` or `__accounts-raw.json` | account |
| Raw prospects | `20_research/<skill>__prospects-raw.json` | prospect |
| Search log | `20_research/<skill>__search-log.jsonl` | none (query, method, rows seen, kept, worked or failed) |
| Scored prospects or accounts | `30_analysis/<skill>__prospects-scored.json`, `__accounts-scored.json` | prospect, account |
| QA evaluation | per calling skill; default `30_analysis/qa-red-team__eval-<target>-r<n>.json` | evaluation |
| Messages | `50_assets/<skill>__messages.json` | message |
| Content items | `50_assets/<skill>__briefs.json`, `__drafts.json`, `__posts.json` | content-item |
| Approval package | `50_assets/<skill>__approval-package-AP-<nnn>.md` | none (per-item table: item ID, rendered text, chars, SHA-256; `autonomy-and-approvals.md` §5) |
| Outreach, send or publish log | `60_execution/<skill>__outreach-log.jsonl` | outreach-log |
| Opportunities | `60_execution/sales-execution__opportunities.jsonl`; snapshot `70_measurement/sales-execution__pipeline.json` | opportunity |
| KPIs and trackers | `70_measurement/<skill>__kpis.json`, `__tracker.json` | kpi |
| Retro | `90_retro/<skill>__retro.md` | none |
| Correction log | `90_retro/gtm-os__corrections.md` | none (`learning-loop.md`) |

### Canonical artifact table (consumers use these exact paths)
| Artifact | Canonical path |
|---|---|
| Client profile (primary) | `10_context/client-profile.md` |
| Question queue | `00_engagement/question-queue.md` |
| ICP | `40_strategy/customer-research__icp.md` |
| Messaging architecture | `40_strategy/positioning-messaging__messaging-architecture.md` |
| Strategy document | `40_strategy/gtm-strategy__strategy-document.md` |
| Final account list | `30_analysis/account-research-prospecting__accounts-final.json` |
| Integrated GTM plan (full engagements) | `40_strategy/engagement-lifecycle__gtm-plan.md` |
| Approval package | `50_assets/<skill>__approval-package-AP-<nnn>.md` |
| Scored prospects | `30_analysis/<skill>__prospects-scored.json` |

For any artifact not listed, use the path in the producing skill's Deliverables table.

## 9. Hygiene
- No secrets in the data room: no passwords, tokens, cookies or API keys. Refer to them as "client-held credential for <system>".
- Personal data: only the fields the engagement needs. No phone numbers or personal emails unless the client supplied them with a basis. Delete or anonymize at close when the profile or the client says so.
- Client inputs in `10_context/inputs/` are read-only originals; work on copies elsewhere.
- Handoffs reference files by path; never paste large file contents into briefs.
