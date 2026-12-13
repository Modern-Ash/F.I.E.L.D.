# Install the F.I.E.L.D. command

<!-- language-link -->
[Español](../es/instalacion.md)

## Install the CLI on your computer

F.I.E.L.D. is installed as a command-line product, separately from the workspace it initializes. The supported installation uses [uv](https://docs.astral.sh/uv/) to create an isolated tool environment:

```sh
uv tool install field-engagement-cli
field --help
```

Then initialize a new workspace or the current directory:

```sh
field init <workspace-path>
# or, from the workspace directory:
field init .
```

The initializer asks for the documentation language and agent runtime. It writes the stage guidance, artifact and ceremony templates, records, manifest, and the selected runtime's instruction entrypoint and native skill/agent files into the destination. It does not install skills for other runtimes. The generated skill uses the installed `field` command for local session operations.

```mermaid
flowchart TD
    A["Install F.I.E.L.D. CLI on the computer"] --> B["Run field init for a workspace"]
    B --> C["Choose language and agent runtime"]
    C --> D["Generate F.I.E.L.D. records and selected runtime files"]
    D --> E["Open that agent in the workspace"]
```

| Installed on the computer | Generated in the workspace |
|---|---|
| The `field` CLI and its local session commands | `FIELD.md`, `.field/` records, contracts, templates, and manifest |
| Versioned F.I.E.L.D. initializer and asset bundle | One runtime-specific instruction entrypoint |
| No model/provider credentials | Native F.I.E.L.D. skill and evaluator agent only where that runtime supports them |

The runtime choice is a setup decision recorded in `.field/manifest.json`. It controls which adapter files `init` generates. The agent reads the workspace files; it does not install another runtime or change the model configured inside that runtime. Upgrading the computer-level CLI does not silently overwrite files in existing workspaces.

The CLI requires Python 3.10 or newer. It does not request model credentials or call model APIs. Configure the model and provider in the selected runtime.

### Install from PyPI (recommended)

The package `field-engagement-cli` installs the `field` command. To pin a specific published release, add its version, for example `uv tool install "field-engagement-cli==0.2.1"`.

For unreleased changes from the public repository's default branch, use:

```sh
uv tool install "git+https://github.com/Modern-Ash/F.I.E.L.D..git"
```

### Source checkout for contributors

The repository script `./scripts/install.sh` registers a symlink to the checkout and is intended for local development. The command follows that checkout as it changes. For an independent product installation, use `uv tool install` above.

## Runtime integration modes

The registry in [agents.json](../../starter/agents.json) records the entrypoint and integration mode written by the initializer. These modes describe generated files; they are not a compatibility certification.

| Runtime | Generated entrypoint | Native files | Native capability | Official references (verified 2026-12-09; Copilot, Gemini CLI, and Cursor rechecked 2026-12-10) |
| --- | --- | --- | --- | --- |
| Codex | `AGENTS.md` | `.agents/skills/field/SKILL.md` | Documented | [Skills](https://learn.chatgpt.com/docs/build-skills), [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) |
| Claude Code | `CLAUDE.md` (imports `@.field/coordinator.md`) | `.claude/skills/field/SKILL.md`, `.claude/agents/field-evaluator.md` | Documented | [Skills](https://code.claude.com/docs/en/skills), [Subagents](https://code.claude.com/docs/en/sub-agents), [Memory](https://code.claude.com/docs/en/memory) |
| OpenCode | `AGENTS.md` | `.opencode/skills/field/SKILL.md`, `.opencode/agents/field-evaluator.md` (`mode: subagent`) | Documented | [Skills](https://opencode.ai/docs/skills), [Agents](https://opencode.ai/docs/agents), [Rules](https://opencode.ai/docs/rules) |
| Cursor | `.cursor/rules/field.mdc` | None | Not assessed: on 2026-12-10 the official cursor.com docs pages redirected to another host, so no current Cursor documentation could be verified | — |
| GitHub Copilot | `.github/copilot-instructions.md` | `.github/skills/field/SKILL.md`, `.github/agents/field-evaluator.agent.md` | Documented | [Agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills), [Custom agents](https://code.visualstudio.com/docs/copilot/customization/custom-agents) |
| Gemini CLI | `GEMINI.md` (imports `@.field/coordinator.md`) | `.gemini/skills/field/SKILL.md`, `.gemini/agents/field-evaluator.md` | Documented | [Skills](https://geminicli.com/docs/cli/skills/), [Subagents](https://geminicli.com/docs/core/subagents/), [GEMINI.md](https://geminicli.com/docs/cli/gemini-md/) |
| Generic / manual | `FIELD-AGENT-INSTRUCTIONS.md` | None | Not applicable | — |

`Documented` means the generated paths follow the vendor's current official documentation; it is not a smoke result or a compatibility certification. Every skill uses the `name` and `description` frontmatter fields. On 2026-12-10 the Copilot and Gemini CLI skill-creation pages were read: both use `name` and `description`, and Copilot requires a lowercase, hyphenated `name`. Gemini CLI documents project subagents in `.gemini/agents/*.md` with required `name` and `description`, so its evaluator agent sets `name: field-evaluator`. The Gemini CLI site states that Antigravity CLI replaced Gemini CLI on 2026-06-18; Antigravity CLI is not a registered runtime. The evaluator agent is generated only where the runtime documents project-level custom agents.

Runtimes with native skills also get one skill for each stage procedure and `field-gate` next to the `field` skill. Each one only points to its procedure in `.field/commands/`, which every workspace has, so Cursor and the generic fallback reach it through the coordinator. Round 3 of the [smoke-test record](runtime-smoke-record.md) covers `field-frame` and `field-gate` as released in v0.2.0; the maintainer accepted its results and limits on 2026-12-12. Their later changes, and `field-investigate`, `field-engineer`, `field-launch`, and `field-deliver`, have not been smoke-tested.

Claude Code, Codex, OpenCode, and GitHub Copilot are marked `smoke_reviewed`: the maintainer reviewed the recorded smoke results for the specific versions listed in the [smoke-test record](runtime-smoke-record.md). That is not a general compatibility certification. Gemini CLI, Cursor (out of scope for issue #11), and the generic fallback remain `manual_smoke_required`. Use the manual procedure in the [starter guide](../../starter/README.md) and complete the [smoke-test record](runtime-smoke-record.md) before making a compatibility claim. `field init` installs native files only for the selected runtime; `field doctor` lists them, and removing a workspace's native files is the project owner's decision.

## Update and uninstall

Update a PyPI installation to the latest release with:

```sh
uv tool upgrade field-engagement-cli
```

If you installed from a GitHub tag, install the new tag explicitly. For example, replace `X.Y.Z` with the version you want:

```sh
uv tool install "git+https://github.com/Modern-Ash/F.I.E.L.D..git@vX.Y.Z"
```

Remove it with:

```sh
uv tool uninstall field-engagement-cli
```

Both operations affect the computer-level CLI installation. They do not remove generated workspaces. Each workspace records its generating F.I.E.L.D. version in `.field/manifest.json`; use `field upgrade` to renew its engine files.

### Deploy into an existing project

`field init` can run without questions, for example in a script:

```sh
field init . --runtime claude-code --lang en --name "My engagement"
```

If the project already has the runtime's shared instruction file (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, or `.github/copilot-instructions.md`), F.I.E.L.D. appends a block between `<!-- FIELD:START -->` and `<!-- FIELD:END -->` and leaves the rest unchanged. Any other existing target file is still a conflict, and nothing is written.

### Upgrade a workspace

Upgrading the CLI does not change workspaces. Inside each one, run:

```sh
field upgrade --dry-run
field upgrade
```

| Renewed | Never touched |
|---|---|
| Coordinator, evaluator, guided procedures, templates, contracts, native skill and agent files, `README.md` files under `.field/`, and the marked block in the instruction file | Artifacts, `FIELD.md`, mission, decisions, evidence, handoffs, confirmations, and session state |

If an engine file was edited, or its origin is unknown because v0.1.0 created it, the previous version is copied to `.field/backups/` before it is replaced. Reapply your customizations from there. The command stops without changes if a new engine file would replace a file F.I.E.L.D. did not create, or if the workspace was created by a newer release than the CLI.

## Versions

`field --version` prints the installed version. `starter/version.json` is the single version source: the package metadata, `field --version`, and each workspace's `.field/manifest.json` read it, and `field validate` rejects a version that is not a PEP 440 release. A release tag is `v` plus that version, such as `v0.1.0`. Development builds between releases carry a `.devN` suffix, such as `0.2.0.dev0`.

## Continuous integration and releases

Every pull request and every push to `main` runs [`validate.yml`](../../.github/workflows/validate.yml) on Ubuntu and macOS with Python 3.10 and 3.14, the oldest and newest versions allowed by `requires-python`. It runs `field validate`, the unit tests, builds the source and wheel distributions, and runs [`scripts/package-smoke.sh`](../../scripts/package-smoke.sh), which installs each distribution in a clean virtual environment and checks `field --help`, `field --version`, `field init`, and `field doctor`. Any failure fails the check. Windows is not tested.

To release, set the version in `starter/version.json`, merge it to `main`, then push a matching tag:

```sh
git tag vX.Y.Z
git push origin vX.Y.Z
```

[`release.yml`](../../.github/workflows/release.yml) reruns the checks, rejects a tag that does not match `starter/version.json`, builds and smoke-tests the distributions, and creates a GitHub release with the sdist, the wheel, a `SHA256SUMS` file, and generated release notes. It needs no PyPI token. GitHub Releases are always created after validation. PyPI publication is an optional, protected step: the workflow publishes to TestPyPI, installs and smoke-tests that version, then waits for approval in the `pypi` GitHub Environment before publishing the same tested distributions to PyPI. Without the required repository variables, the PyPI jobs are skipped.

### PyPI publishing configuration

The package name is `field-engagement-cli`; the installed command remains `field`. This repository published version 0.2.1 to PyPI. The following setup is for maintainers configuring the workflow in another repository or reviewing this repository’s release settings.

1. On **both** PyPI and TestPyPI, add a GitHub Actions Trusted Publisher for project `field-engagement-cli`, owner `Modern-Ash`, repository `F.I.E.L.D.`, workflow filename `release.yml`, and environment `testpypi` or `pypi`. PyPI can create a new project when its pending publisher is first used.
2. In GitHub repository settings, create the `testpypi` and `pypi` environments. Require a maintainer's approval for the `pypi` environment and restrict deployment branches/tags to the release policy.
3. Under **Settings → Secrets and variables → Actions → Variables**, add `TEST_PYPI_PUBLISH_ENABLED=true` and `PYPI_PUBLISH_ENABLED=true`. These are repository variables, not secrets. Both must be true for production publication.
4. Prepare a new release version in `starter/version.json`, update both changelogs and installation examples, merge it, and push its matching `v<version>` tag. Releases created before the publishing workflow are not published retroactively.
5. Review the TestPyPI publish and installation smoke-test jobs. The `pypi` job then waits for the protected-environment approval; approve it only when the TestPyPI result and release are ready.

The workflow uses short-lived OIDC credentials through [PyPI Trusted Publishing](https://docs.pypi.org/trusted-publishers/); it does not store a long-lived PyPI API token. TestPyPI and production PyPI require separate publisher registrations. See the [PyPA GitHub Actions publishing guide](https://packaging.python.org/en/latest/guides/publishing-package-distribution-releases-using-github-actions-ci-cd-workflows/).
