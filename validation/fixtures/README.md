# Validation fixtures

These small files illustrate the actionable failures checked by `starter/field.py validate`. They are intentionally invalid examples, kept outside the live contracts and excluded from repository link validation.

- `missing-locale.json`: artifact without an `es` label.
- `broken-artifact-reference.json`: stage points to an artifact ID absent from the artifact registry.
- `broken-link.md`: local Markdown link targets a missing file.

The fixtures document failure shapes; they are not executed as a test suite.
