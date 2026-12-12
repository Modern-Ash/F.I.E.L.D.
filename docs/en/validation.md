# Repository validation

<!-- language-link -->
[Español](../es/validacion.md)

Run the same deterministic checks locally that CI runs for each push and pull request:

```sh
python3 starter/field.py validate
```

Run it from a source checkout. With the installed CLI, pass the checkout path: `field validate PATH`. It does not check engagement workspaces; use `field doctor` and `field check` for those.

The command uses only the Python standard library. It does not call a model or API and does not read customer data.

It checks that:

- stage and artifact registries are valid JSON with stable IDs and consistent references;
- every artifact has English and Spanish labels and a matching section in each localized template catalog;
- paired human-facing documents exist and link to each other;
- local Markdown links resolve;
- runtime IDs, instruction targets, and official references are valid;
- starter guides do not list runtimes absent from the registry;
- the license, package metadata, and version are consistent.

Errors identify the file and, where relevant, the missing ID or locale, followed by a suggested correction. Example invalid inputs are in [validation fixtures](../../validation/fixtures/README.md); they are documentation samples and are not applied to the project contracts.

CI runs this command on every pull request and every push to `main`, on Ubuntu and macOS with Python 3.10 and 3.14. See [continuous integration and releases](installation.md#continuous-integration-and-releases).
