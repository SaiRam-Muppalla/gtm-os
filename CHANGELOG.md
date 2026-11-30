# Changelog

## 1.2.0 (2026-11-30)
- Model router: `scripts/gtm_model_router.py` discovers harnesses (Claude Code, Codex, Hermes, OpenCode) and their models, merges effort values, prices and limits from the Claude docs, OpenAI docs, models.dev and OpenRouter into `skills/gtm-os/references/model-registry.json`, and routes each agent to a model and effort with fallbacks. Gate results feed back into later routes. Unit tests in `scripts/test_gtm_model_router.py`.
- Self-updating: refreshes on a new install or upgrade and every 3 calendar months from the registry `created_at`; plugin `SessionStart` hook plus `scripts/gtm-model-router.sh` launcher; `/gtm-os:model-route` command.
- Astra and Sol effort sets are now Proven (models.dev).

## 1.1.0 (2026-11-30)
- Model and effort selection: per-agent model and effort for Claude (Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5) and OpenAI (GPT-6.2 Astra, GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna), escalation rules, and an Arena leaderboard cross-check in `model-routing.md` sections 6 to 10; machine-readable copy in `skills/gtm-os/references/model-matrix.json`; `effort:` added to every agent file and checked by the linter.
- Not yet run: `scripts/validate.py` (no Python on the authoring machine).

## 1.0.0 (2026-11-29)
- First release of GTM-OS: 24 skills (router, engagement lifecycle, diagnostic, 10 departments, 4 revenue-execution skills, 3 LinkedIn skills, multi-agent team, QA red team, and the framework and template libraries), 10 subagent roles, 10 protocols, 10 JSON schemas, a data-room template, 12 eval cases and a repo linter.
- The 10 department skills restructure and upgrade the founder's 102-resource Notion GTM Knowledge Library. See `skills/gtm-os/references/notion-library-map.md`.
- LinkedIn tooling: a free native scheduler helper (tested 21 Nov 2026), a read-only people-search extractor, and a carousel PDF renderer.
