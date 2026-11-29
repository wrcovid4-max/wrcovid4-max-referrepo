# filewall-kit

Shared code for FileWall and Cash Memer.

## Languages: add one, the easy way

1. Add an entry to `languages.json`. Copy an existing entry, and fill in:
   - `kotlin` and `swift`: the names used in the code
   - `android` and `ios`: the language codes for each platform
   - `catalog`: the code used in iOS String Catalogs (Chinese is `zh-Hans`)
   - `menu` and `short`: the labels in the 🌐 menu
   - `res`: the string name for the language's display name (for example `language_name_fr`)
   - `rtl`: `true` for right-to-left languages
2. Run `python3 scripts/generate.py`. This rewrites the Android and iOS language code.
3. Add the new language to each app. Run the script with the app's paths:

       python3 scripts/generate.py \
           --android-res <app>/app/src/main/res \
           --ios-catalog <app>/FileWall/Resources/Localizable.xcstrings \
           --ios-plist <app>/FileWall/Resources/Info.plist

   This updates the Android language list and the iOS language list. It also reports any app text still missing.
4. Translate the app's own text into the new language, in each app's `values-…` folder (Android) or String Catalog (iOS). The kit's own labels also need the `language_name_…` string in `src/main/res/values-…/strings.xml`.

Each app still needs its own translations. The kit only handles the language list, the menu and the settings that depend on it.

## Layout

- `languages.json`: the one list of languages
- `scripts/generate.py`: builds the code from the list, and sets up each app
- `src/main/java/com/wrcovid/kit/language/`: Android language code and the selector
- `ios/LanguageKit/`: iOS language list (`LanguageKit`) and globe menu (`LanguageKitUI`)

## Shared app architecture

This repository is the source of truth for shared behavior and contracts used by FileWall, Cash Memer, and future consuming apps.

- Read [AGENTS.md](AGENTS.md) before every task in a consuming app, regardless of task size.
- [Shared platform roadmap](docs/SHARED_PLATFORM_ROADMAP.md) defines Ask AI, consent/privacy, backend, settings parity, verification, and rollout requirements.
- [ai/ask-ai.json](ai/ask-ai.json) is the canonical Ask AI policy and request/response contract. It is currently a contract, not a deployed backend or working client.
- [Kit validation workflow](.github/workflows/kit-validation.yml) validates shared JSON/Python contracts and builds the Swift package.

Do not ship provider API keys in client apps. Ask AI must use an authenticated server-side proxy and enforce consent and privacy rules on the server.

## Shared foundations

- **Security and privacy:** `security/privacy-policy.json`, `security/consent-rules.json`, and `security/THREAT_MODEL.md`.
- **Feature parity:** `parity/feature-matrix.json` and `parity/PARITY_RULES.md`.
- **Settings:** `settings/settings-schema.json`.
- **Notifications and background work:** `docs/NOTIFICATIONS_AND_BACKGROUND.md`.

These are shared contracts and requirements. A contract does not prove that a consuming app has implemented the behavior; use the parity matrix and platform tests to verify adoption.
