# Shared platform architecture and implementation roadmap

This document extends the existing language kit into a dependable shared foundation for FileWall and Cash Memer. It is the implementation checklist for Android, iPhone, iPad, and any supported watch companion.

## Current repository boundary

The language catalog and platform language selectors are implemented. The Ask AI architecture is currently a plan and contract, not a working backend or production client. The presence of `ai/ask-ai.json` does not mean AI requests are operational.

Keep app-specific screens, storage adapters, and wording native to each app. Share behavior, policy, data contracts, configuration, and reusable domain logic where doing so is safe and maintainable.

Platform-specific requirements are maintained separately: [Apple platform reference](APPLE_PLATFORM_REFERENCE.md), [Android platform reference](ANDROID_PLATFORM_REFERENCE.md), [iPadOS optimization reference](IPADOS_OPTIMIZATION_REFERENCE.md), and [Android Material 3 Expressive reference](../design-system/ANDROID_M3_EXPRESSIVE.md). Do not force the same UI toolkit or AI provider across platforms.

## 1. Shared Ask AI contract

Canonical configuration: `ai/ask-ai.json`.

All clients and the backend must use the same schema version, app identifiers, language tags, limits, consent semantics, and response structure. Changes to this contract must be reviewed for Android and Apple-platform compatibility together.

### Request contract

A request must include:
- schema version and unique request ID;
- registered app ID and platform;
- BCP-47 language tag;
- user's question;
- only the content items the user selected;
- an explicit consent record identifying the approved scope and time.

### Response contract

A response must include:
- schema version and matching request ID;
- a defined status;
- answer text;
- references to source items and locations when available;
- a bounded list of suggested follow-up questions.

References must point to actual supplied context. The model must not fabricate file names, pages, or locations.

## 2. Consent and privacy enforcement

These are mandatory product rules, not optional UI copy:

- Default to no file/context access.
- Obtain explicit consent before transmitting any user file content.
- Hidden, protected, or otherwise sensitive app content requires a separate, clear consent step.
- Tell the user what content will be sent and why; allow cancellation before transmission.
- Send the minimum selected context needed for the question. Never silently attach unrelated files.
- Do not send credentials, access tokens, or secrets.
- Do not log raw file contents. Do not retain request context on the backend by default.
- Keep chat history isolated per app and provide a clear history deletion control.
- Consent must be enforced by the server as well as represented in the client UI. A client-supplied boolean alone is not a sufficient security boundary.

## 3. Backend architecture

Use a server-side proxy (Firebase Cloud Functions is the proposed deployment target) between every app and Gemini.

The backend must:
1. Authenticate the caller.
2. Validate the app ID against an allowlist.
3. Validate schema version, language, payload size, and request limits.
4. Verify the required consent scope.
5. Apply per-user and per-app rate limits.
6. Call the model using a server-managed secret.
7. Return the shared response contract.
8. Avoid logging raw user content and avoid retaining context by default.

No Gemini key or other provider credential may be included in Android resources, BuildConfig, Swift source, Info.plist, app bundles, or this repository. Any key previously exposed must be revoked and replaced before rollout.

## 4. Platform client responsibilities

### Android
- Native Compose presentation using Material 3 / Material 3 Expressive where appropriate.
- Choose on-device Gemini Nano/AICore, cloud Gemini through a protected server integration, or Android AppFunctions according to capability, API maturity, user consent, and device support. See `ANDROID_PLATFORM_REFERENCE.md`.
- Shared request/response models and policy constants generated or consumed from the canonical contract.
- Consent shown before any context transmission.
- Backend-only network client; no direct Gemini calls.
- Per-app history isolation and deletion.

### iOS and iPadOS
- Native SwiftUI presentation with layouts designed for iPhone, iPhone Duo foldable states, and iPad/iPadOS 26 windowing—not simply stretched.
- Use App Intents for system discoverability and actions; use Foundation Models for suitable on-device AI tasks when supported. Siri AI and Apple Intelligence availability must be checked at runtime. See `APPLE_PLATFORM_REFERENCE.md`.
- Same request/response schema, consent steps, limits, error states, and history semantics as Android.
- Backend-only network client; no direct Gemini calls.
- Per-app history isolation and deletion.

### watchOS
- Only add a watch experience if the use case is appropriate for the small display and privacy model.
- Prefer concise responses and handoff to the paired phone for context-heavy workflows.
- Do not bypass consent or send additional context from the watch.

## 5. Settings and feature parity

The following settings and behaviors must have equivalent meaning on Android and Apple platforms:
- Ask AI enabled/disabled state;
- consent and revocation state;
- history availability and clear-history action;
- loading, cancellation, offline, rate-limit, and server-error states;
- language selection and right-to-left behavior;
- privacy explanations and disclaimers.

Native controls may differ visually. Their labels, meaning, defaults, effects, and accessibility must remain consistent. Keep a parity matrix in the consuming app repositories and update it whenever a shared setting changes.

## 6. Language system maintenance

- `languages.json` remains the single source of truth.
- Run `python3 scripts/generate.py` after language catalog changes.
- Do not hand-edit generated Kotlin or Swift language enums.
- App-specific translations remain in each app's Android resources or Apple String Catalog.
- Verify locale tags, display labels, RTL behavior, and fallback behavior on both platforms.

## 7. Automated verification

The repository CI should validate:
- `languages.json` and `ai/ask-ai.json` parse as valid JSON;
- language entries contain the required keys and unique platform identifiers;
- the Python generator passes syntax validation;
- the Swift LanguageKit package builds on the supported Apple toolchain.

Consuming app repositories should additionally run their native Android and Xcode builds and tests. This repository currently does not contain a complete Android Gradle wrapper/root project, so kit CI must not claim a full Android app build. Add that check when a reproducible standalone Android build is provided.

## 8. Rollout order

1. Freeze and review the shared contracts and privacy rules.
2. Implement and deploy the authenticated backend proxy with server-side secrets, validation, consent checks, and rate limits.
3. Integrate FileWall Android; test file selection, consent, references, history isolation, and failure states.
4. Integrate FileWall iOS/iPadOS, including iPadOS 26 windowing and supported iPhone Duo behavior, and verify behavioral parity.
5. Integrate Cash Memer Android and iOS using app-specific adapters and isolated histories.
6. Remove old duplicated clients only after each replacement is tested. Inventory existing behavior first; do not delete working features during migration.
7. Add watch support only after phone/tablet behavior is stable and the use case is validated.

## Definition of done

A shared feature is not complete merely because its contract or UI exists. It is complete only when:
- the kit contract is versioned and documented;
- backend and client enforcement are implemented;
- Android and Apple-platform builds pass;
- consent/privacy behavior is tested;
- every consuming app has adopted the same semantics;
- feature parity is checked and documented;
- no secrets are shipped in client code;
- migration preserves existing app functionality.
