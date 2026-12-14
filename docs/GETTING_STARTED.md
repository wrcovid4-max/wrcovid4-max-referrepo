# Getting started: use the kit in an app

How FileWall and Cash Memer use this repository, and how to wire up a new app. Read [AGENTS.md](../AGENTS.md) first.

## How apps consume the kit

Each app adds this repository as a **git submodule** at `libs/filewall-kit`:

```sh
git submodule add https://github.com/wrcovid4-max/wrcovid4-max-referrepo.git libs/filewall-kit
git submodule update --init --recursive
```

After cloning an app, always run `git submodule update --init --recursive`. If the folder is empty, Gradle fails with "No matching variant of project :filewall-kit was found".

(Existing apps point to the repository's former name, `wrcovid4-max-filewall-kit`. GitHub redirects it, so they keep working.)

## Android

1. In the app's `settings.gradle.kts`, include the kit as a module:
   ```kotlin
   include(":filewall-kit")
   project(":filewall-kit").projectDir = file("libs/filewall-kit")
   ```
2. In the app module's `build.gradle.kts`, add `implementation(project(":filewall-kit"))`.
3. The library package is `com.wrcovid.kit`. Language pieces live in `com.wrcovid.kit.language` (`AppLanguage`, `LanguageSwitcher`).
4. Requirements, from the kit's `build.gradle.kts`: `minSdk 26`, `compileSdk 35`, Java 17, Jetpack Compose.

## iOS

1. In Xcode: **File > Add Package Dependencies > Add Local**, then choose `libs/filewall-kit/ios/LanguageKit`.
2. Import `LanguageKit` for the language list and `LanguageKitUI` for the 🌐 `LanguageGlobeMenu`. The usage example is in [ios/LanguageKit/README.md](../ios/LanguageKit/README.md).
3. The app keeps its own text and settings storage. The package holds only the language list and the menu.

## Add or change a language

1. Edit [languages.json](../languages.json) as described in the [README](../README.md#languages-add-one-the-easy-way).
2. Run `python3 scripts/generate.py` from the kit root.
3. Set up each app's language files:
   ```sh
   python3 libs/filewall-kit/scripts/generate.py \
     --android-res <app>/src/main/res \
     --ios-catalog <app>/<App>/Resources/Localizable.xcstrings \
     --ios-plist <app>/<App>/Resources/Info.plist
   ```
4. Translate app-specific text in each app. Commit the app change and the updated submodule pointer together.

## Update the kit in an app

```sh
cd libs/filewall-kit
git pull origin main
cd ../..
git add libs/filewall-kit && git commit -m "Update kit"
```

Then build and test the app on both platforms. Update the app's entry in [parity/feature-matrix.json](../parity/feature-matrix.json) only with evidence from that app's own code and tests.

## Before you commit changes to the kit

```sh
python3 tests/validate_contracts.py
python3 -m py_compile scripts/generate.py tests/validate_contracts.py
```

Add a line to [CHANGELOG.md](../CHANGELOG.md) under **Unreleased**. Releases follow [VERSIONING_AND_RELEASES.md](VERSIONING_AND_RELEASES.md).

## Rules to remember

- No API keys, tokens, or secrets here or in any app. Ask AI goes through a server-side proxy.
- Generated files (`AppLanguage.kt`, `AppLanguage.swift`) are never edited by hand.
- A schema or document is not proof that an app has adopted a feature.
