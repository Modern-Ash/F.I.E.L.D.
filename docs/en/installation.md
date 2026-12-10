# Install the F.I.E.L.D. command

<!-- language-link -->
[Español](../es/instalacion.md)

## Install from a checkout

Clone the repository, then register the `field` command:

```sh
git clone https://github.com/Modern-Ash/F.I.E.L.D..git field
cd field
./scripts/install.sh
field init
```

The repository may require GitHub access. The installer uses Python 3 and POSIX shell, makes a symlink in `~/.local/bin`, and does not overwrite an existing command. Set `FIELD_BIN_DIR` to choose another directory. If `field` is not found, add that directory to `PATH`.

The setup wizard asks for the project directory, language, and runtime before creating files. It preserves user files and reports conflicts. It does not request model credentials or call model APIs.

## Runtime integration modes

The registry in [agents.json](../../starter/agents.json) records the entrypoint and integration mode written by the initializer. These modes describe generated files; they are not a compatibility certification.

| Runtime | Generated entrypoint | Native files | Native capability | Official references (verified 2026-12-09) |
| --- | --- | --- | --- | --- |
| Codex | `AGENTS.md` | `.agents/skills/field/SKILL.md` | Documented | [Skills](https://learn.chatgpt.com/docs/build-skills), [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) |
| Claude Code | `CLAUDE.md` (imports `@.field/coordinator.md`) | `.claude/skills/field/SKILL.md`, `.claude/agents/field-evaluator.md` | Documented | [Skills](https://code.claude.com/docs/en/skills), [Subagents](https://code.claude.com/docs/en/sub-agents), [Memory](https://code.claude.com/docs/en/memory) |
| OpenCode | `AGENTS.md` | `.opencode/skills/field/SKILL.md`, `.opencode/agents/field-evaluator.md` (`mode: subagent`) | Documented | [Skills](https://opencode.ai/docs/skills), [Agents](https://opencode.ai/docs/agents), [Rules](https://opencode.ai/docs/rules) |
| Cursor | `.cursor/rules/field.mdc` | None | Not assessed (official docs could not be read) | — |
| GitHub Copilot | `.github/copilot-instructions.md` | `.github/skills/field/SKILL.md`, `.github/agents/field-evaluator.agent.md` | Documented | [Agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills), [Custom agents](https://code.visualstudio.com/docs/copilot/customization/custom-agents) |
| Gemini CLI | `GEMINI.md` (imports `@.field/coordinator.md`) | `.gemini/skills/field/SKILL.md` | Documented | [Skills](https://geminicli.com/docs/cli/skills/), [GEMINI.md](https://geminicli.com/docs/cli/gemini-md/) |
| Generic / manual | `FIELD-AGENT-INSTRUCTIONS.md` | None | Not applicable | — |

`Documented` means the generated paths follow the vendor's current official documentation; it is not a smoke result or a compatibility certification. Every skill uses the `name` and `description` frontmatter fields. For Copilot and Gemini CLI the skill directory was verified, but the skill frontmatter page was not read; the fields follow the common Agent Skills format. The evaluator agent is generated only where the runtime documents project-level custom agents.

All integrations remain marked `manual_smoke_required`. Use the manual procedure in the [starter guide](../../starter/README.md) and complete the [smoke-test record](runtime-smoke-record.md) before making a compatibility claim. `field init` installs native files only for the selected runtime; `field doctor` lists them, and removing a workspace's native files is the project owner's decision.

## Update and uninstall

Update the checkout with `git pull --ff-only`; the `field` symlink continues to use that checkout. Run `./scripts/install.sh` again to confirm the launcher. Remove the command with `./scripts/uninstall.sh`; this removes only the symlink and leaves both the checkout and generated workspaces intact.

The manifest records the F.I.E.L.D. version, selected runtime, locale, integration mode, entrypoint, and generated file list. Use `field doctor PATH` to report the version, selected entrypoint, native capability assessment, and missing managed files.
