# GTM-OS by The GTM Labs

> Forge your revenue engine. GTM-OS is an AI-operated go-to-market firm, packaged as agent skills.

GTM-OS turns a capable AI agent into a full GTM team that works as both the **consultant** and the **worker**. As consultant, it diagnoses, structures, recommends and plans to a top-tier strategy-consultancy standard. As worker, it researches, builds account lists, writes copy, builds models and trackers, schedules posts, runs outreach you have approved, then measures and iterates.

**This repository is written for AI agents, not humans.** Agents start at [`AGENTS.md`](AGENTS.md).

## What's inside

| Layer | What it is |
|---|---|
| `skills/gtm-os/` | Router and constitution: intake, routing, protocols (approvals, evidence, status, safety), JSON schemas, data-room template |
| `skills/engagement-lifecycle/` | The consulting method: scope → diagnose → design → plan → execute → measure → hand over |
| `skills/gtm-diagnostic/` | 10-department maturity audit, binding-constraint analysis, 30/60/90 roadmap |
| 10 department skills | Strategy · market intelligence · customer research · positioning · content · demand gen · campaigns · conversion & retention · analytics & ROI · GTM ops |
| Revenue execution | Account research & prospecting · outbound sequences · sales execution (discovery → MEDDPICC → close handoff) · partner & channel GTM |
| LinkedIn suite | Content engine (analytics → sprint → write → judge → schedule → verify) · prospecting (account-based, 200-character notes, serialised sends) · presence |
| `skills/multi-agent-team/`, `skills/qa-red-team/` | Team operating model (roles, RACI, gates G0–G7) and independent evaluation |
| `skills/gtm-frameworks/`, `skills/gtm-templates/` | Executable method cards and output templates |
| `agents/` | Subagent roles with model routing: Opus thinks and judges, Sonnet writes |
| `evals/` | Fixed test cases. A change ships only if it doesn't reduce the number of cases that pass 3 runs out of 3 |

## Non-negotiables built in
- Humans approve every contact, publish, spend and irreversible action, including the exact list and the exact text.
- No invented facts, figures, traction or stories. Every claim is labelled Proven, Inferred or Unknown.
- No paid or premium platform features by default, and a second confirmation is required to use one. No CAPTCHA, login-wall or rate-limit bypass.
- Status is reported precisely: an attempt is never reported as a success.

## Install
**Claude Code:** clone the repo and work inside it, or load it as a plugin directory with `claude --plugin-dir <path-to-clone>`. Claude Code reads `skills/`, `agents/` and `CLAUDE.md` directly. There is no public plugin marketplace entry; the marketplace manifest is kept private.
**Any agent runtime:** clone the repo and point the agent at `AGENTS.md`. Skills follow the open Agent Skills format (`skills/<name>/SKILL.md`).

**Claude apps:** upload individual skill folders as custom skills. Upload `gtm-os`, `gtm-frameworks` and `gtm-templates` alongside any department skill, because the others reference them.

## Validate
```bash
pip install pyyaml jsonschema
python3 scripts/validate.py
```

## Provenance
The ten department skills restructure and upgrade the founder's 102-resource Notion GTM Knowledge Library. The mapping is in `skills/gtm-os/references/notion-library-map.md`.

© The GTM Labs. All rights reserved. Public for viewing; no licence to reuse is granted.
