# Repository validation

<!-- language-link -->
[Español](../es/validacion.md)

Run the same deterministic checks locally that CI runs for each push and pull request:

```sh
python3 starter/field.py validate
```

The command uses only the Python standard library. It does not call a model or API and does not read customer data.

It checks that:

- stage and artifact registries are valid JSON with stable IDs and consistent references;
- every artifact has English and Spanish labels and a matching section in each localized template catalog;
- paired human-facing documents exist and link to each other;
- local Markdown links resolve;
- runtime IDs, instruction targets, and official references are valid;
- starter guides do not list runtimes absent from the registry.

Errors identify the file and, where relevant, the missing ID or locale, followed by a suggested correction. Example invalid inputs are in [validation fixtures](../../validation/fixtures/README.md); they are documentation samples and are not applied to the project contracts.

CI runs this command on pushes and pull requests with Python 3.11.
