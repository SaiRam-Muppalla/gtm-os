@AGENTS.md

# Claude-specific notes

- **Install:** work inside a clone of this repo (Claude Code reads `skills/`, `agents/` and this file directly) or run `claude --plugin-dir <path-to-clone>`. The plugin marketplace manifest is private and not in this repository.
- **Subagents:** the role definitions in `agents/` set their own model. Strong-reasoning roles (`gtm-strategist`, `sales-strategist`, `qa-red-team`) run on Opus; writing and analysis roles run on Sonnet. You, the main session, are the engagement manager: you plan, brief, gate, integrate and report. Delegate with `[SUBAGENT:<role>]` per `skills/gtm-os/references/protocols/model-routing.md`.
- **Parallelism:** fan out research, analysis and drafting in one message. Never parallelise sends, spends, posts or writes to shared records.
- **Browser work** (LinkedIn, signed-in sites) stays in the main session. Subagents can't drive the user's browser, so they return drafts and data files.
- **Connectors:** use the user's connected tools (CRM, Notion, Sheets, email, calendar) when they exist; otherwise write files in the data room.
- **Optional source library:** the founder's Notion "GTM Knowledge Library" (102 resources) is mapped in `skills/gtm-os/references/notion-library-map.md`. Fetch a page only when you need more depth than the skill gives.
