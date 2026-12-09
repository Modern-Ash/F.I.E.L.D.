# Localization policy

<!-- language-link -->
[Español](../es/localization.md)


English is the canonical source language; Spanish is the first complete translation. Human-facing documentation, starter prompts, generated guidance, examples, and contribution/privacy guidance must have both versions.

Keep machine identifiers, schema keys, enum values, CLI flags, and runtime-required filenames stable. Translate explanations and user-facing labels, not identifiers.

Workflow: update English first, update Spanish in the same change, keep cross-language links, preserve gates and authority distinctions, and mark translations pending when not reviewed. Add a CI parity check before claiming localization is complete.

The starter defaults to English and lets each engagement choose English or Spanish independently of the selected agent runtime.
