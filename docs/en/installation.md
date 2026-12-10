# Install the F.I.E.L.D. command

<!-- language-link -->
[Español](../es/instalacion.md)

## Install from a checkout

Clone the repository, then register the `field` command:

```sh
git clone https://github.com/Modern-Ash/field.git
cd field
./scripts/install.sh
field init
```

The repository may require GitHub access. The installer uses Python 3 and POSIX shell, makes a symlink in `~/.local/bin`, and does not overwrite an existing command. Set `FIELD_BIN_DIR` to choose another directory. If `field` is not found, add that directory to `PATH`.

The setup wizard asks for the project directory, language, and runtime before creating files. It preserves user files and reports conflicts. It does not request model credentials or call model APIs.

## Runtime integration modes

The registry in [agents.json](../../starter/agents.json) records the entrypoint and integration mode written by the initializer. These modes describe generated files; they are not a compatibility certification.

| Runtime | Generated entrypoint | Mode | Native capability assessment |
| --- | --- | --- | --- |
| Codex | `AGENTS.md` | Instruction-file integration | Not assessed |
| Claude Code | `CLAUDE.md` | Instruction-file integration | Not assessed |
| OpenCode | `AGENTS.md` | Instruction-file integration | Not assessed |
| Cursor | `.cursor/rules/field.mdc` | Cursor project rule | Not assessed |
| GitHub Copilot | `.github/copilot-instructions.md` | Repository instructions | Not assessed |
| Gemini CLI | `GEMINI.md` | Instruction-file integration | Not assessed |
| Generic / manual | `FIELD-AGENT-INSTRUCTIONS.md` | Manual fallback | Not applicable |

All listed integrations remain marked `manual_smoke_required`; none is certified for compatibility, and native runtime capabilities have not yet been assessed. Use the manual procedure in the [starter guide](../../starter/README.md) and complete the [smoke-test record](runtime-smoke-record.md) before making a claim.

## Update and uninstall

Update the checkout with `git pull --ff-only`; the `field` symlink continues to use that checkout. Run `./scripts/install.sh` again to confirm the launcher. Remove the command with `./scripts/uninstall.sh`; this removes only the symlink and leaves both the checkout and generated workspaces intact.

The manifest records the F.I.E.L.D. version, selected runtime, locale, integration mode, entrypoint, and generated file list. Use `field doctor PATH` to report the version, selected entrypoint, native capability assessment, and missing managed files.
