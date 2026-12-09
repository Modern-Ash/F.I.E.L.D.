# F.I.E.L.D. starter

From a F.I.E.L.D. checkout, run:

    python3 starter/field.py init

The wizard asks for language (English default, Spanish available), agent runtime, engagement name, and destination. It creates one native instruction file, FIELD.md, .field/ records, a proposed session state, a manifest, and all localized artifact and ceremony templates under .field/templates/. It checks all output paths before writing and rolls back files created by a failed write.

Supported initial instruction targets: Codex and OpenCode (AGENTS.md); Claude Code (CLAUDE.md); Cursor (.cursor/rules/field.mdc); GitHub Copilot (.github/copilot-instructions.md); Gemini CLI (GEMINI.md); generic/manual (FIELD-AGENT-INSTRUCTIONS.md). Runtime compatibility still needs a manual smoke check before it is claimed.

Local session commands:

    python3 starter/field.py status PATH
    python3 starter/field.py resume PATH
    python3 starter/field.py handoff PATH --task "Map the current workflow" --stage I --status handed_off --next-action "Review the map with the workflow owner"

Handoffs append to .field/session-handoff.md and update .field/session.json. The workspace also includes every contract artifact template and a ceremony record in the selected language. Repeat --artifact, --check, --completed, --changed-file, --evidence, --decision, and --blocker for additional entries. These commands operate on local files only; they do not call model APIs or approve work.

Choose the agent runtime here. Configure its model and provider in that runtime. F.I.E.L.D. never asks for or stores API keys.

Template catalogs: [English](../templates/en/index.md) · [Español](../templates/es/index.md).

See [Spanish guide](README.es.md) and [agent registry](agents.json).
