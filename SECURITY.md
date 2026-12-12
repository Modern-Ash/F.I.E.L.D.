# Security policy

[Español](SECURITY.es.md)

## Report a vulnerability

**Reporting contact: Unresolved.** The project has not named a private security contact yet. Until it does, tell the maintainer who gave you access to the repository, in a private message.

Do not put the details in an issue or a pull request: everyone with access to the repository can read them. Do not send credentials or real customer data.

Include the version (`field --version`), the operating system, the steps to reproduce the problem with synthetic data, and its impact.

There is no committed response time. Fixes are published in a new release; there is no commitment to fix earlier versions.

## What F.I.E.L.D. does and does not protect

- **Local only.** The CLI reads and writes local files. It does not call model APIs, use the network, or ask for credentials. Installing it does use the network.
- **Your agent is separate.** The agent you choose reads the workspace and may send its content to its model provider. Its permissions and data handling depend on that product and your configuration.
- **The workspace is not encrypted.** Everything in `.field/` is plain text, including replaced files in `.field/backups/`. Do not store credentials there, and check who can read the repository where you commit it.
- **Workspace files are instructions.** The agent follows `.field/` and the runtime instruction file. Review changes to them, and review a workspace you receive from someone else before you open it with an agent.
- **Confirmations and gates are records, not signatures.** The CLI does not verify who a person is, and anyone who can edit the workspace can edit its records. Use Git with signed commits and reviews if you need proof of authorship.
- **Checksums detect corrupted downloads.** `SHA256SUMS` is published with each release but it is not signed.
