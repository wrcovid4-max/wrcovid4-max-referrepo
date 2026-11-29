# Referrepo

Shared reference kit and cross-platform contracts for FileWall, Cash Memer, and future consuming apps.

## Start here

- [AGENTS.md](AGENTS.md) — mandatory repository-first rules for every consuming-app task.
- [Shared platform roadmap](docs/SHARED_PLATFORM_ROADMAP.md) — architecture and rollout plan.
- [Core architecture](core/ARCHITECTURE.md) and [core contracts](core/contracts.json) — domain, networking, errors, validation, dates, money, and configuration.
- [Security and privacy](security/THREAT_MODEL.md), [privacy policy](security/privacy-policy.json), and [consent rules](security/consent-rules.json).
- [Design tokens](design-system/design-tokens.json) and [platform guidelines](design-system/PLATFORM_GUIDELINES.md).
- [Settings schema](settings/settings-schema.json).
- [Notifications and background work](docs/NOTIFICATIONS_AND_BACKGROUND.md).
- [Feature parity matrix](parity/feature-matrix.json) and [parity rules](parity/PARITY_RULES.md).
- [iPadOS optimization reference](docs/IPADOS_OPTIMIZATION_REFERENCE.md) — mandatory guidance for iPad-targeted consumer features.
- [Versioning and releases](docs/VERSIONING_AND_RELEASES.md), [VERSION](VERSION), and [CHANGELOG](CHANGELOG.md).
- [Contract testing](tests/README.md).

## Languages: add one, the easy way

1. Add an entry to `languages.json`. Copy an existing entry, and fill in:
   - `kotlin` and `swift`: names used in code
   - `android` and `ios`: platform language codes
   - `catalog`: code used in iOS String Catalogs (Chinese is `zh-Hans`)
   - `menu` and `short`: labels in the language menu
   - `res`: resource string name for the language display name
   - `rtl`: `true` for right-to-left languages
2. Run `python3 scripts/generate.py`.
3. Add the language to each consuming app and run the generator with that app's Android/iOS resource paths.
4. Translate app-specific text in each app's resources or String Catalog.

The kit owns the language catalog and selector foundations; each consumer owns its app-specific translations.

## Shared platform boundaries

- Keep Android and Apple UI native. Share contracts, policies, semantics, and domain rules—not a forced common UI runtime.
- Use authenticated server-side services for provider calls. Never ship provider API keys in clients.
- Treat privacy, consent, app-data isolation, accessibility, and platform parity as requirements.
- iPad apps must be designed for adaptive layouts, multitasking, keyboard, pointer, and Pencil/Scribble input where applicable—not merely stretched from iPhone layouts.

## Validation

Run:

```sh
python3 tests/validate_contracts.py
python3 -m py_compile scripts/generate.py tests/validate_contracts.py
```

GitHub Actions also builds the Swift LanguageKit package on macOS. Native app builds and integration tests must run in each consuming app repository. A contract or green kit validator does not prove consumer adoption.

## Status

This repository is a shared reference/contract kit. Feature adoption is tracked in `parity/feature-matrix.json`; do not mark a consumer feature implemented without evidence from that app's code and tests.
