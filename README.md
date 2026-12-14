# Referrepo

The shared reference kit for **FileWall**, **Cash Memer**, and future apps: one place for the rules, contracts, language list, and reusable code that every app follows.

> **Naming note:** this repository was formerly called `filewall-kit`. The apps still pull it in as a git submodule at `libs/filewall-kit/`, so do not move or rename the root `src/`, `build.gradle.kts`, `ios/`, `scripts/`, or `languages.json`. They are referenced by path from the app repositories.

## Start here (3 steps)

1. Read [AGENTS.md](AGENTS.md). Its rules are mandatory before any change to an app that uses this kit.
2. Find what you need in the [repository map](#repository-map) or the [task guide](#i-want-to) below.
3. Check your work with the [validation commands](#validation) before you commit.

New to the kit? [docs/GETTING_STARTED.md](docs/GETTING_STARTED.md) explains how to use it in an Android or iOS app, step by step. The full documentation index is [docs/README.md](docs/README.md).

## Repository map

| Folder or file | What is inside | Who changes it |
|---|---|---|
| [`AGENTS.md`](AGENTS.md) | Mandatory repository-first rules for every app task | Kit owner |
| [`languages.json`](languages.json) | **The** language list (source of truth) | Anyone adding a language |
| [`scripts/`](scripts/) | `generate.py`: builds the Kotlin and Swift language code from `languages.json` | Kit owner |
| [`src/`](src/) + [`build.gradle.kts`](build.gradle.kts) | Android library `com.wrcovid.kit`: language switcher, generated `AppLanguage`, language-name strings | Kit owner (generated parts: never by hand) |
| [`ios/LanguageKit/`](ios/LanguageKit/) | Swift package: language list and the 🌐 globe menu | Kit owner (generated parts: never by hand) |
| [`core/`](core/) | Cross-platform architecture and [`contracts.json`](core/contracts.json): domain, networking, errors, validation, dates, money, configuration | Kit owner |
| [`security/`](security/) | Threat model, privacy policy, consent rules | Kit owner |
| [`settings/`](settings/) | Shared settings schema | Kit owner |
| [`design-system/`](design-system/) | Design tokens, platform guidelines, Android Material 3 Expressive reference | Kit owner |
| [`ai/`](ai/) | Ask AI contract ([`ask-ai.json`](ai/ask-ai.json)). Contract only: no backend yet | Kit owner |
| [`parity/`](parity/) | Feature parity matrix and rules: which app has which feature, with evidence | Each app owner updates its own status |
| [`docs/`](docs/) | Platform references, sync, notifications, roadmap, releases, app-specific references | Kit owner |
| [`examples/`](examples/) | Reusable source snapshots (Cash Memer seasonal decorations) | Reference only |
| [`tests/`](tests/) | Contract validator and testing guidance | Kit owner |
| [`.github/workflows/`](.github/workflows/) | CI: contract validation and the Swift package build | Kit owner |
| [`VERSION`](VERSION), [`CHANGELOG.md`](CHANGELOG.md) | Current kit version and history | Every release |

## I want to...

| Task | Go to |
|---|---|
| Use the kit in an Android or iOS app | [docs/GETTING_STARTED.md](docs/GETTING_STARTED.md) |
| Add a language | [Languages](#languages-add-one-the-easy-way) |
| Understand the overall plan | [docs/SHARED_PLATFORM_ROADMAP.md](docs/SHARED_PLATFORM_ROADMAP.md) |
| Know the shared data, error, and networking rules | [core/ARCHITECTURE.md](core/ARCHITECTURE.md), [core/contracts.json](core/contracts.json) |
| Check privacy and security requirements | [security/THREAT_MODEL.md](security/THREAT_MODEL.md), [privacy policy](security/privacy-policy.json), [consent rules](security/consent-rules.json) |
| Build UI that matches the design system | [design tokens](design-system/design-tokens.json), [platform guidelines](design-system/PLATFORM_GUIDELINES.md), [Android M3 Expressive](design-system/ANDROID_M3_EXPRESSIVE.md) |
| Add or read a shared setting | [settings/settings-schema.json](settings/settings-schema.json) |
| Work on notifications or background tasks | [docs/NOTIFICATIONS_AND_BACKGROUND.md](docs/NOTIFICATIONS_AND_BACKGROUND.md) |
| Sync Cash Memer data or FileWall files | [docs/CROSS_PLATFORM_SYNC_REFERENCE.md](docs/CROSS_PLATFORM_SYNC_REFERENCE.md) |
| Target iPhone, iPad, Apple Intelligence, Siri | [Apple platform reference](docs/APPLE_PLATFORM_REFERENCE.md), [iPadOS optimization](docs/IPADOS_OPTIMIZATION_REFERENCE.md) |
| Target Android, Gemini, foldables | [Android platform reference](docs/ANDROID_PLATFORM_REFERENCE.md) |
| Plan Ask AI | [docs/ASK_AI_PLAN.md](docs/ASK_AI_PLAN.md), [ai/ask-ai.json](ai/ask-ai.json) |
| Reuse Cash Memer holiday decorations | [Holiday decorations](docs/CASH_MEMER_HOLIDAY_DECORATIONS.md), [Christmas and New Year](docs/CASH_MEMER_SEASONAL_DECORATIONS.md), [examples/](examples/README.md) |
| Record which app has which feature | [parity/feature-matrix.json](parity/feature-matrix.json), [parity/PARITY_RULES.md](parity/PARITY_RULES.md) |
| Release a new version | [docs/VERSIONING_AND_RELEASES.md](docs/VERSIONING_AND_RELEASES.md) |

## Languages: add one, the easy way

1. Add an entry to `languages.json`. Copy an existing entry, and fill in:
   - `kotlin` and `swift`: names used in code
   - `android` and `ios`: platform language codes
   - `catalog`: code used in iOS String Catalogs (Chinese is `zh-Hans`)
   - `menu` and `short`: labels in the language menu
   - `res`: resource string name for the language display name
   - `rtl`: `true` for right-to-left languages
2. Add the language display name to `src/main/res/values*/strings.xml` for the new language.
3. Run `python3 scripts/generate.py`. It rewrites the generated Kotlin and Swift `AppLanguage` files. Never edit those by hand.
4. In each app, run the generator with that app's resource paths (see `scripts/generate.py --help` and [GETTING_STARTED](docs/GETTING_STARTED.md)).
5. Translate app-specific text in each app's resources or String Catalog.

The kit owns the language catalog and selector foundations. Each app owns its own translations.

## Shared platform boundaries

- Keep Android and Apple UI native. Share contracts, policies, semantics, and domain rules, not a forced common UI runtime.
- Use authenticated server-side services for provider calls. Never ship provider API keys in clients.
- Treat privacy, consent, app-data isolation, accessibility, and platform parity as requirements.
- Apple apps must follow native Apple platform patterns. iPhone Duo, iPadOS 26+, Apple Intelligence, Siri AI, App Intents, and Foundation Models have dedicated references and must be runtime/device gated.
- Android apps must follow Material 3 Expressive where appropriate, support adaptive Pixel Fold/foldable layouts, and use Gemini Nano, cloud Gemini, or AppFunctions only when the device/API/privacy requirements are satisfied.
- iPad and foldable apps must be designed for their actual windows, postures, multitasking, and input methods, not merely stretched from phone layouts.

## Validation

```sh
python3 tests/validate_contracts.py
python3 -m py_compile scripts/generate.py tests/validate_contracts.py
```

GitHub Actions also builds the Swift LanguageKit package on macOS. Native app builds and integration tests must run in each consuming app repository. A contract or green kit validator does not prove consumer adoption. More in [tests/README.md](tests/README.md).

## Status

This repository is a shared reference/contract kit. Feature adoption is tracked in [`parity/feature-matrix.json`](parity/feature-matrix.json). Do not mark a consumer feature implemented without evidence from that app's code and tests.
