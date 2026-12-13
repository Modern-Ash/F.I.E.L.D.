# Changelog

[Español](CHANGELOG.es.md)

Changes that users of F.I.E.L.D. will notice. To update, see the [installation guide](docs/en/installation.md#update-and-uninstall).

## Unreleased

### Added

- `field skip` records that a named person agreed not to write an artifact. `field check` and `field gate` no longer count it as missing.
- Guided procedures for the other stages: `field-investigate`, `field-engineer`, `field-launch`, and `field-deliver`. They have not been smoke-tested with a runtime yet.
- Light route (proposed): one artifact per stage for low-risk work that one person does and decides.

### Changed

- `field-gate` compares the key rules of each artifact with the full source before asking for a decision, and offers the independent evaluator. It also asks one concrete question, and says what to record when the person gives no reason.
- `field check` says who must review a `go` when an artifact changed after it. Recording `go` again for a gate the work already passed renews the decision without moving the session back.
- Procedures offer proposed values with each question, stop asking after two rounds, ask for one confirmation per stage, and define each rule in one artifact.
- Templates: the "Artifact-specific prompts" section is now "Content", and says to replace each prompt.
- Run `field upgrade` to get the new procedures and templates in an existing workspace.

## 0.2.2 — 2026-12-13

### Changed

- Documentation: make PyPI the default installation path and correct post-publication installation, upgrade, and release guidance.

## 0.2.1 — 2026-12-13

### Added

- Distribution: add opt-in TestPyPI verification and PyPI publishing through GitHub Trusted Publishing.

### Changed

- Documentation: explain PyPI setup and installation in English and Spanish.

## 0.2.0 — 2026-12-12

### Added

- Guided stage F: `field-frame` frames the mission, and `field-gate` reviews any gate with the person who decides.
- `field artifact` creates an artifact from its template, and `field check` lists what is missing in a stage.
- `field gate` records a `go`, `revise`, or `stop` decision with its owner, reason, and open gaps.
- `field confirm` records who confirmed an artifact or received a handoff. F.I.E.L.D. then reports if the content changes.
- `field upgrade` brings new engine files to an existing workspace without touching its records.
- `field init` accepts `--runtime`, `--lang`, and `--name`, so it can run without questions.

### Changed

- `field init` works in a project that already has `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, or `.github/copilot-instructions.md`: it adds a marked block and keeps the rest.
- `field handoff` warns when the work passes a gate without a recorded `go`.

### Update from 0.1.0

Workspaces created with 0.1.0 still work. Install the new CLI, then run `field upgrade --dry-run` and `field upgrade` in each workspace to get the new skills. `uv tool upgrade` does not change the version, because the install is pinned to a tag.

## 0.1.0 — 2026-12-12

First release.

- `field` CLI: `init`, `status`, `resume`, `handoff`, `evaluate`, `doctor`, and `validate`.
- Workspaces in English or Spanish, with the five stages, artifact templates, contracts, and session records.
- Integration files for Codex, Claude Code, OpenCode, Cursor, GitHub Copilot, and Gemini CLI, plus a generic option.
- MIT license, and GitHub releases with checksums.

[All releases](https://github.com/Modern-Ash/F.I.E.L.D./releases)
