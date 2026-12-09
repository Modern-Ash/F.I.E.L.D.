# FIELD starter

From a FIELD checkout, run:

    python3 starter/field_init.py

The wizard asks for language (English default, Spanish available), agent runtime, engagement name, and destination. It creates one native instruction file, FIELD.md, and a small .field/ record set. It refuses to overwrite existing files.

Supported initial instruction targets: Codex and OpenCode (AGENTS.md); Claude Code (CLAUDE.md); Cursor (.cursor/rules/field.mdc); GitHub Copilot (.github/copilot-instructions.md); Gemini CLI (GEMINI.md); generic/manual (FIELD-AGENT-INSTRUCTIONS.md).

Choose the agent runtime here. Configure its model and provider in that runtime. FIELD never asks for or stores API keys.

See [Spanish guide](README.es.md) and [agent registry](agents.json).
