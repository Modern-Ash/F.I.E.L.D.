# Session lifecycle demo

[Español](README.es.md)

From a F.I.E.L.D. checkout, run:

```sh
./scripts/session-demo.sh
```

The script creates a temporary synthetic workspace, initializes the English Codex instruction-file adapter, records one bounded task and handoff, resumes the workspace, then removes only its own temporary directory. It makes no model/API calls and uses no customer data.
