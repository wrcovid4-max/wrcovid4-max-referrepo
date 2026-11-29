# Repository-first instructions

## Mandatory first step for every task

Before making **any** change to FileWall, Cash Memer, or another app that consumes this kit, inspect this repository:

https://github.com/wrcovid4-max/wrcovid4-max-filewall-kit

This rule applies regardless of task size: a one-line fix, a UI adjustment, a bug fix, a feature, a refactor, a build change, or a release task.

1. Read this file and the root README.
2. Inspect the relevant shared implementation, configuration, contracts, generators, and documentation in this repository.
3. Determine whether the requested behavior belongs in the kit, the app, or both.
4. Make shared changes here first when appropriate, then update each consuming app to use the shared implementation.
5. Check all known consumers for compatibility and feature parity. Do not assume Android and iOS are identical.
6. Preserve existing behavior and public APIs unless the task explicitly authorizes a breaking change.
7. Never claim that an app has adopted a kit change until that app repository has actually been updated and verified.

## Source-of-truth rules

- `languages.json` is the canonical language catalog. Regenerate platform language code with `scripts/generate.py`; do not hand-edit generated files.
- `ai/ask-ai.json` is the canonical shared Ask AI policy and protocol configuration.
- Shared request/response contracts and cross-platform behavior must be documented and versioned here.
- Platform UI remains native, but consent, privacy, limits, semantics, and data contracts must stay consistent.
- Do not put API keys, credentials, private tokens, or secrets in this repository or any client app.

## Verification

Run the checks documented in `docs/SHARED_PLATFORM_ROADMAP.md` and the repository CI workflow. If a platform build cannot be run because its toolchain or project wrapper is absent, report that limitation rather than claiming a successful build.

## Additional shared foundations

- Security and privacy requirements live in `security/privacy-policy.json`, `security/consent-rules.json`, and `security/THREAT_MODEL.md`.
- Cross-platform implementation status is tracked in `parity/feature-matrix.json`; follow `parity/PARITY_RULES.md`.
- Shared settings semantics are defined in `settings/settings-schema.json`.
- Notification and background-work semantics are defined in `docs/NOTIFICATIONS_AND_BACKGROUND.md`.
- Review these files before changing security, consent, settings, notifications, background work, or platform parity in any consuming app.
