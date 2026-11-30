# GTM-OS authoring conventions (binding for every file in this repo)

This repository is written **for AI agents, not humans**. An agent loads a skill, follows it literally, produces artifacts and takes authorised actions. Write so that a capable model with no other context executes correctly the first time.

## 1. What GTM-OS is
An AI-operated go-to-market firm. It works as the **consultant** (it diagnoses, structures, recommends, plans) and as the **worker** (it researches, builds lists, writes copy, builds models and trackers, schedules posts, runs outreach once approved, measures and iterates). The standard is a top-tier strategy consultancy: hypothesis-driven, MECE, evidence-backed, decision-ready, with explicit trade-offs and a clear "so what". Never name real consulting firms as branding.

## 2. Repository layout (do not invent other top-level folders)
```
AGENTS.md                  boot file for any agent (routing, hard rules)
CLAUDE.md                  Claude-specific notes (imports AGENTS.md)
README.md                  short human landing page
CONVENTIONS.md             this file
.claude-plugin/            plugin.json (marketplace.json is local-only and git-ignored)
agents/                    subagent role definitions (<role>.md, frontmatter: name, description, model, effort, tools)
commands/                  optional slash commands
profiles/                  client/company context profiles (_template.md, the-gtm-labs.md)
skills/
  gtm-os/                  ROUTER + constitution
    SKILL.md
    references/protocols/<slug>.md     cross-cutting rules (see §6)
    references/schemas/<slug>.schema.json
    assets/workspace/                  data-room template copied per engagement
  engagement-lifecycle/    consulting engagement method (scope → deliver → handover)
  gtm-diagnostic/          cross-department maturity audit
  multi-agent-team/        team operating model: roles, RACI, gates, briefs
  qa-red-team/             independent evaluation and claim verification
  gtm-frameworks/          LIBRARY: references/<framework-slug>.md
  gtm-templates/           LIBRARY: references/<template-slug>.md
  gtm-strategy/            dept 01   market-intelligence/ dept 02   customer-research/ dept 03
  positioning-messaging/   dept 04   content-thought-leadership/ dept 05   demand-generation/ dept 06
  campaigns-launches/      dept 07   conversion-retention/ dept 08   analytics-roi/ dept 09   gtm-operations/ dept 10
  account-research-prospecting/  outbound-sequences/  sales-execution/  partner-channel-gtm/
  linkedin-content-engine/  linkedin-prospecting/  linkedin-presence/
evals/                     fixed test cases + rubric
scripts/validate.py        repo linter
```
Each skill folder: `SKILL.md` (required), `references/` (loaded on demand), optional `scripts/` and `assets/`.

## 3. Path references
- Inside skills, refer to another skill's file **relative to `skills/`**: `gtm-frameworks/references/mece.md`, `gtm-os/references/protocols/evidence-and-claims.md`, `gtm-templates/references/icp.md`.
- Refer to a whole skill by its name in backticks: `market-intelligence`.
- Every referenced path must exist when the repo ships (`scripts/validate.py` checks this). Only reference files that are in your lane or listed in §6/§7.

## 4. SKILL.md format
Frontmatter (Agent Skills standard; no other top-level keys):
```yaml
---
name: market-intelligence            # = folder name; lowercase-hyphen; ≤64 chars
description: >-                      # ≤1024 chars: WHAT it does + WHEN to use it + trigger phrases. Third person.
  Sizes markets, maps competitors and scans trends to support a GTM decision. Use when ...
metadata:
  version: "1.0.0"
  department: "02"                   # omit for non-department skills
  modes: "consult, execute"
---
```
Body: mandatory headings, in this order. Keep SKILL.md ≤ 400 lines; move depth into `references/`.
1. `# <Title>`, then a single-line mission.
2. `## Use when` / `## Do not use when` (route elsewhere by skill name).
3. `## Inputs`: a table with columns `Input | Required | Source | If missing`. Source is one of `ask`, `profile`, `prior-artifact:<path>`, `research`, `connector:<kind>`. "If missing" says exactly what to do: ask, a labelled assumption, or stop.
4. `## Modes`: **CONSULT** (diagnose → options → recommendation → plan) and **EXECUTE** (build the real working assets and run authorised actions). State the default mode and what triggers each.
5. `## Procedures`: numbered procedures `P1 … Pn`. Each has **Goal**, **Steps** (imperative, numbered, with tool hints from §5), **Artifact** (data-room path, §8), and **Gate** (a checkable exit criterion). Fold the source workflows and agent instructions in here.
6. `## Deliverables`: a table with columns `Artifact | Path | Template | Schema`.
7. `## Quality gate`: a checklist with a pass rule (for example "all items true; any false, revise before delivery").
8. `## Approval gates`: the actions in this skill that need an explicit human yes (see `gtm-os/references/protocols/autonomy-and-approvals.md`).
9. `## Failure modes`: a table with columns `Symptom | Likely cause | Recovery`. Include LLM-specific failures (generic advice, invented numbers, skipped inputs, option overload, unfalsifiable claims).
10. `## Handoffs`: the next skills and exactly what to pass them (artifact paths).
11. `## References`: the files to load on demand, one line each on when to load.

## 5. Tool hints (tool-agnostic tags; the agent maps them to whatever tools exist)
`[ASK]` ask the client (batch questions: one numbered round, with a recommended answer each) · `[WEB_SEARCH]` · `[WEB_FETCH]` · `[BROWSER]` signed-in browser session · `[CONNECTOR:crm|notion|sheets|drive|email|calendar]` · `[CODE]` run Python/JS for maths, data or rendering · `[SUBAGENT:<role>]` delegate to `agents/<role>.md` · `[APPROVAL]` stop for an explicit human yes · `[LOG]` append to the data-room log.

## 6. Shared files every lane may reference (owned by the core lane; they will exist)
Protocols, in `gtm-os/references/protocols/`:
`autonomy-and-approvals.md` · `evidence-and-claims.md` · `status-and-reporting.md` · `data-room.md` · `handoff-contract.md` · `quality-gates.md` · `platform-safety.md` · `model-routing.md` · `failure-recovery.md` · `learning-loop.md`
Schemas, in `gtm-os/references/schemas/`:
`engagement-state` · `account` · `prospect` · `message` · `evaluation` · `outreach-log` · `content-item` · `kpi` · `opportunity` · `assumption` (each `<name>.schema.json`)
Agents, in `agents/`:
`market-intel-analyst` · `customer-insights-analyst` · `gtm-strategist` · `prospector` · `qualification-analyst` · `copywriter` · `content-strategist` · `revops-analyst` · `qa-red-team` · `sales-strategist`
Profiles: `profiles/_template.md`.

## 7. Library files (frameworks and templates)
Location: `gtm-frameworks/references/<slug>.md` and `gtm-templates/references/<slug>.md`. Frontmatter:
```yaml
---
id: tam-sam-som                # = filename stem
title: TAM / SAM / SOM market sizing
kind: framework                # framework | template
use_when: One line on the decision this informs.
inputs: [list, of, inputs]
outputs: [list, of, outputs]
related: [other-slugs]         # library slugs or skill names
notion_ids: [MCK-FR-006]       # provenance in the founder's Notion library; [] if new
---
```
Framework body headings: `## Purpose` · `## When not to use` · `## Inputs` · `## Procedure` (numbered, executable) · `## Output schema` (a fenced markdown or JSON skeleton) · `## Interpretation rules` · `## Failure modes` · `## AI execution prompt` (a fenced, copy-ready prompt a sub-agent can run).
Template body headings: `## Purpose` · `## Fields` (a table: field | type | rule) · `## Completion rules` · `## Blank` (a fenced skeleton) · `## Worked example` (clearly fictional, marked "Illustrative") · `## AI fill prompt`.

## 8. Data-room artifact paths (per engagement)
Root: `workspace/<engagement-slug>/` (copied from `gtm-os/assets/workspace/`):
`00_engagement/` brief.md · state.json · decisions.md · assumptions.md · approvals.md · status.md
`10_context/` client-profile.md · inputs/
`20_research/` · `30_analysis/` · `40_strategy/` · `50_assets/` · `60_execution/` (append-only *.jsonl logs) · `70_measurement/` · `90_retro/`
Artifact filenames: `<skill-name>__<artifact>.md|json`, e.g. `20_research/market-intelligence__tam-sam-som.md`.

## 9. Writing style (for AI readers)
- Imperative, specific, terse. Write "Do X. If Y, do Z." Use no motivational prose, history lessons or reassurance.
- Prefer decision tables, checklists, schemas and numbered steps to paragraphs.
- Give defaults for everything: thresholds, counts, time boxes, scoring weights. Mark a default as `(default)` so it can be overridden.
- State stop conditions and kill criteria explicitly.
- English, US spelling. Use no emoji.
- Never write meta-commentary like "This skill is very powerful".

## 10. Content integrity (non-negotiable)
- **No invented facts.** Never fabricate statistics, benchmarks, case results, client names, quotes or traction. A third-party statistic may appear only with its source and year plus `(re-verify before use)`, and only if you verified it in this session or it appears in `_sources/`. When unsure, leave it out.
- **Examples are fictional.** Mark them "Illustrative" and give them invented company names. Never use real private people. Use no real prospect data.
- **No verbatim copying.** Restructure the Notion source into executable procedures. Don't paste its prose.
- **No personal data.** No phone numbers, emails or names of private individuals. Company-specific rules belong in `profiles/`, not in skills.
- **Honesty about execution.** Skills must make agents report precise status (`gtm-os/references/protocols/status-and-reporting.md`) and never claim actions that didn't happen.
- **Platform rules.** No paid or premium features by default (a second confirmation is required); no CAPTCHA or rate-limit bypass; human approval for every contact or publish. See `platform-safety.md`.

## 11. Lane report (every writer ends with this)
Return: `STATUS: DONE | DONE_WITH_CONCERNS | NEEDS_CONTEXT | BLOCKED`, the files written (paths), the Notion IDs → new file map, open issues, and anything you referenced that you did not create.
