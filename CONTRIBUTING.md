# Contributing to F.I.E.L.D.

[Español](CONTRIBUTING.es.md)

This repository is the F.I.E.L.D. engine: the CLI, the agent procedures, the templates, and the contracts. To use F.I.E.L.D. in a project, start with [your first engagement](docs/en/guides/first-engagement.md) instead.

## Set up

You need Git, Python 3.10 or newer, and access to the repository. The CLI uses only the Python standard library, so there is nothing else to install.

```sh
git clone https://github.com/Modern-Ash/F.I.E.L.D..git field
cd field
python3 starter/field.py --version
```

Run the CLI from the checkout with `python3 starter/field.py COMMAND`. To have it as `field`, use `./scripts/install.sh`, which links to your checkout. It stops if another `field` command already exists in `~/.local/bin`, such as one installed with uv.

Try your changes in a temporary workspace, not in this repository:

```sh
python3 starter/field.py init /tmp/field-try --runtime claude-code --lang en --name "Try"
```

## Where things are

| Path | Content |
|---|---|
| `starter/` | The CLI, its tests, the runtime registry (`agents.json`), and the version |
| `agent/` | Coordinator, evaluator, and guided procedures that are copied into each workspace |
| `templates/`, `contracts/` | Artifact templates, and the stage, artifact, and evaluation contracts |
| `docs/`, `examples/` | Documentation and synthetic examples |
| `scripts/`, `.github/workflows/` | Contributor scripts, CI, and the release workflow |

Native skills only point to the procedure in `agent/commands/`. Change the procedure, not each skill.

## Rules

- **Two languages.** Update the English and Spanish versions in the same change, or mark the translation as pending. English is canonical. Add each new pair of documents to `PAIRED_DOCS` in `starter/field_validate.py`.
- **Stable identifiers.** Do not rename artifact IDs, gates, CLI options, or files that a runtime requires.
- **No new dependencies** where the standard library is enough.
- **Nothing invented.** Do not add evidence, approvals, owners, or test results that do not exist.
- **Synthetic data only.** Do not include customer or employee data, or credentials, in code, examples, tests, or issues.
- **People decide.** No change may make the CLI or an agent approve work or decide a gate on its own.
- **User files are safe.** The CLI must not overwrite or delete engagement records or files it did not create.
- **Runtimes.** Before you add or change one, check the vendor's current official documentation. Do not mark it `smoke_reviewed` until a person reviews a recorded [smoke test](docs/en/runtime-smoke-record.md).

Stage and artifact contracts are proposals until they are explicitly reviewed.

## Check your change

```sh
python3 starter/field.py validate
python3 -m unittest discover -s starter -p 'test_*.py'
```

Add a test when you change CLI behavior. If you change packaging, also build and test the package; this step downloads build tools:

```sh
python3 -m venv /tmp/field-build
/tmp/field-build/bin/pip install build
/tmp/field-build/bin/python -m build --outdir /tmp/field-dist
scripts/package-smoke.sh /tmp/field-dist
```

## Open a pull request

1. Create a branch from `main` and open the pull request **against `main`**. If it depends on another open pull request, say so and change its base to `main` before merging it.
2. Explain the problem, the change, and what you did and did not test.
3. If users will notice the change, add a line under "Unreleased" in both [changelogs](CHANGELOG.md).
4. Wait for CI to pass on Ubuntu and macOS.

A maintainer decides what is merged. Report bugs and propose changes in [issues](https://github.com/Modern-Ash/F.I.E.L.D./issues). For a vulnerability, follow the [security policy](SECURITY.md).

## Publish a release

For maintainers:

1. In one pull request, set the version in `starter/version.json`, update the version in the install commands, and rename "Unreleased" in both changelogs to the version and date.
2. After it is merged and CI passes on `main`, push the matching tag. See [continuous integration and releases](docs/en/installation.md#continuous-integration-and-releases).
3. Check that the published release installs and that its checksums match.

F.I.E.L.D. is published under the [MIT License](LICENSE).
