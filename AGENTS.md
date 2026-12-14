# Repository-first instructions

Need a map of this repository? See the [README](README.md#repository-map) and the [documentation index](docs/README.md).

## Mandatory first step for every consuming-app task

Before making any change to FileWall, Cash Memer, or another app that consumes this kit:

1. Read this file and the root README.
2. Inspect the relevant shared implementation, configuration, contracts, generators, and documentation in this repository: https://github.com/wrcovid4-max/wrcovid4-max-referrepo
3. Determine whether the requested behavior belongs in the kit, the app, or both.
4. Make shared changes here first when appropriate, then update each consuming app to use the shared implementation.
5. Check all known consumers for compatibility and feature parity. Do not assume Android and iOS are identical; treat iPadOS as a distinct optimization target.
6. Preserve existing behavior and public APIs unless the task explicitly authorizes a breaking change.
7. Never claim that an app has adopted a kit change until that app repository has actually been updated and verified.

## Source-of-truth rules

- `languages.json` is the canonical language catalog. Regenerate platform language code with `scripts/generate.py`; do not hand-edit generated files.
- `ai/ask-ai.json` is the canonical Ask AI contract. It is contract-only until a secure server proxy and consuming-app integrations are implemented.
- `core/contracts.json` and `core/ARCHITECTURE.md` define cross-platform domain, networking, error, validation, and configuration boundaries.
- `security/privacy-policy.json`, `security/consent-rules.json`, and `security/THREAT_MODEL.md` define privacy/security requirements.
- `design-system/design-tokens.json` and `design-system/PLATFORM_GUIDELINES.md` define shared design intent; native controls remain native.
- `settings/settings-schema.json` defines shared setting semantics.
- `docs/NOTIFICATIONS_AND_BACKGROUND.md` defines notification and background-work semantics.
- `parity/feature-matrix.json` tracks verified consumer adoption. Follow `parity/PARITY_RULES.md`.
- `docs/APPLE_PLATFORM_REFERENCE.md` governs iPhone, iPhone Duo foldable behavior, Apple Intelligence, Siri AI, App Intents, Foundation Models, and iPadOS 26 platform integration.
- `docs/ANDROID_PLATFORM_REFERENCE.md` governs Gemini/Gemini Nano, Android AppFunctions, Material 3 Expressive adoption boundaries, Pixel Fold/foldables, and adaptive Android.
- `design-system/ANDROID_M3_EXPRESSIVE.md` is the Android-only Material 3 Expressive design reference.
- `docs/IPADOS_OPTIMIZATION_REFERENCE.md` is the required iPadOS 26+ layout, windowing, multitasking, keyboard, pointer, Pencil, Scribble, and accessibility reference.
- `docs/VERSIONING_AND_RELEASES.md`, `VERSION`, and `CHANGELOG.md` govern compatibility and releases.

## Security rules

- Do not put API keys, credentials, private tokens, or secrets in this repository or any client app.
- Ask AI must use an authenticated server-side proxy and enforce consent, allowlists, and rate limits on the server.
- Do not log raw file contents or sensitive context.
- Keep app data, settings, and histories isolated per app/account.

## Verification

Run `python3 tests/validate_contracts.py`, `python3 -m py_compile scripts/generate.py tests/validate_contracts.py`, and the checks in `.github/workflows/kit-validation.yml`. Build native consuming apps and run platform tests in their own repositories. If a toolchain or project wrapper is unavailable, report that limitation rather than claiming a successful build.
