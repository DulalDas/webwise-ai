# Translations

The playbook and prompts in their readers' own languages. **English is the source of truth**; translations follow it.

## Status

Structure only, for now. No translations exist yet. Track what exists in [STATUS.md](STATUS.md).

## How to contribute one

1. One language per pull request. Directory: `translations/<language-code>/` (for example `translations/hi/`).
2. Translate in this order: `AGENTS.md`, then `playbook/`, then `prompts/`, then this repo's `README.md`. Keep file names identical to the English originals.
3. Keep meaning over wording, but keep every rule: safety rules, handoff rules and honest-limits sections must survive translation unchanged in meaning.
4. **Every translation needs a review by a native speaker who is not the translator** before it merges. Say who reviewed it in the pull request.
5. Machine translation alone is not accepted. It can start a draft, but a person must own the result.
6. When the English source changes, open an issue tagged with the language so the translation can catch up.
