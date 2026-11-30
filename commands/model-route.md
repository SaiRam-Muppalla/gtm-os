---
description: Pick the model and effort level for a GTM-OS agent in this harness, using the live model registry
argument-hint: "<agent> [--vendor anthropic|openai|auto]"
---

Run the router for the agent named in the arguments, show the result, and apply it.

1. Run `sh "${CLAUDE_PLUGIN_ROOT}/scripts/gtm-model-router.sh" route --agent $ARGUMENTS --format text`. If no agent was given, run `status` the same way and list the agents in `skills/gtm-os/references/model-matrix.json`.
2. Report: model, effort, why, fallbacks, and any line in `reasons` that says availability was assumed or a tier was inferred.
3. Use the model and effort when you spawn that agent. If a gate then fails, record it with `feedback --agent <name> --result fail` so the next route adjusts.
4. If `status` says the registry is due, run `refresh` first. Never use `--allow-max` unless the user asks for a one-off decision-grade task.
