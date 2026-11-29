# Android platform and intelligence reference

**Scope:** Android phones, Pixel Fold family and other foldables, tablets/large screens, Gemini, Gemini Nano, Android AppFunctions, and adaptive app quality.

This is a reference standard. APIs and previews change quickly. Check Android API level, device support, Play services/AICore availability, library versions, and preview enrollment before implementing or promising a capability.

## 1. Android form factors

Build against the available app window and current posture—not a hard-coded phone/tablet/foldable device list.

Support as applicable:
- Standard phones.
- Foldables such as the Pixel Fold family.
- Tablets and large-screen devices.
- Resizable/freeform windows, split screen, multi-window, multi-instance, and external displays where supported.

Use Window Size Classes and current window metrics. Account for hinge/fold features through Jetpack WindowManager or the currently recommended Android APIs. Avoid assuming the physical screen dimensions equal the app's usable window.

## 2. Pixel Fold and foldable experiences

A foldable is two related but distinct experiences: a compact cover display and an expanded inner display. The app should transition naturally between them.

Requirements:
- Provide a polished single-pane cover-screen experience.
- Use the inner display for useful two-pane or multi-pane layouts when the workflow benefits.
- Support portrait and landscape on both displays.
- Handle book and tabletop postures where available and relevant.
- Treat the hinge and separating fold area as a layout boundary; do not place critical content or controls underneath an occluding hinge.
- Preserve task state, selection, scroll position, and drafts while folding/unfolding.
- Recalculate layout as the app window changes; do not rely on model-name checks.
- Adapt navigation rail/sidebar, bottom navigation, toolbars, dialogs, and bottom sheets to the current width and posture.
- Make drag-and-drop and multi-window workflows available where they improve productivity.
- Test keyboard, mouse, trackpad, touch, and stylus input where applicable.

Do not merely stretch a phone screen. Use the extra display area for lists plus detail, preview panes, inspectors, comparison, or other genuinely useful parallel work.

## 3. Material 3 Expressive

Android apps should use the current Material 3 / Material 3 Expressive design system through supported Jetpack Compose Material 3 components and APIs.

Design principles:
- Use Material theming for color, typography, shapes, and component state.
- Support dynamic color where appropriate, with accessible fallbacks and user preference respect.
- Use expressive shape, typography, and color intentionally to improve hierarchy and personality—not as decoration on every surface.
- Use motion and motion physics to clarify state changes, relationships, and navigation. Respect system animation settings and reduced-motion needs.
- Adopt adaptive Material components and navigation patterns for phone, foldable, and large-screen widths.
- Keep component states complete: default, pressed, focused, selected, disabled, loading, error, and progress as applicable.
- Use semantic Compose components and accessibility descriptions; do not replace accessible controls with custom-drawn imitations.
- Check whether an API is experimental and pin/test dependency versions before using it in production.
- Do not force Material 3 Expressive visual language onto Apple-platform apps. Share semantic design intent, not Android-specific visual components.

## 4. Gemini integration options

Choose the appropriate Gemini path for the job. Do not assume one API works on every Android device.

### Gemini Nano and AICore

For suitable on-device tasks, use Gemini Nano through the supported Android AICore and ML Kit GenAI APIs.

Potential uses include summarization, proofreading, rewriting, image description, speech transcription/translation, text-to-speech, embeddings/semantic search, structured generation, and supported agent workflows.

Requirements:
- Check device/model/API availability and model readiness before using it.
- Design for unsupported devices, model download/readiness, resource constraints, and cancellation.
- Keep sensitive processing local when possible and clearly distinguish local inference from cloud fallback.
- Validate generated structured data and never trust model output as authorization.
- Provide deterministic non-AI alternatives for essential app functions.

### Cloud Gemini models

For cloud models such as Gemini Flash/Pro, use an approved server-side integration such as Firebase AI Logic or the organization's authenticated backend.

Requirements:
- Never embed a Gemini API key or privileged credential in the APK, BuildConfig, resources, native libraries, or remote config.
- Authenticate users and enforce app allowlists, authorization, quotas, and rate limits server-side.
- Apply App Check/Play Integrity or equivalent supported app attestation where appropriate.
- Minimize uploaded context and obtain explicit consent before sending user files or sensitive data.
- Set request/response limits, timeouts, cancellation, and bounded retries.
- Redact prompts, file content, credentials, and personal data from logs.
- Provide a clear offline, unavailable, quota, and server-error experience.

### Android AppFunctions and Gemini assistants

AppFunctions is an Android platform integration for exposing specific app capabilities to authorized agents and assistants, including Gemini. Its availability, API maturity, and Gemini Connected Apps publishing requirements must be checked at implementation time.

When using AppFunctions:
- Expose a small set of meaningful user-facing operations, not arbitrary internal methods.
- Use explicit, typed parameters and return values with clear KDoc descriptions.
- Apply the same authentication, ownership, privacy, and business-rule checks used by normal UI actions.
- Validate all agent-generated arguments; handle missing, malformed, or ambiguous parameters safely.
- Require user confirmation before destructive, financial, externally visible, or irreversible actions.
- Do not expose private files, hidden content, account secrets, or broad database access as callable functions.
- Respect platform permissions such as EXECUTE_APP_FUNCTIONS; do not attempt to bypass system authorization.
- Test registration, discovery, execution, omitted defaults, error handling, agent-selected arguments, and Gemini integration through the official Connected Apps preview/publishing process where required.
- Treat preview APIs and preview distribution as non-production until general availability and compatibility are confirmed.

Remote MCP or backend tool integrations may complement AppFunctions for cross-platform capabilities, but must follow the same authentication and least-privilege requirements.

## 5. AI interaction and safety

- Keep AI actions explicit and understandable. Users must know what the assistant is about to do.
- Separate suggestions from execution. A generated answer must not silently mutate files, settings, transactions, or account state.
- Confirm sensitive or irreversible actions.
- Show provenance or source references when the AI summarizes user documents.
- Do not transmit all app content as ambient context. Pass only the selected, necessary context.
- Keep user data isolated by app and account.
- Support opt-out, cancellation, deletion, and a non-AI path for core features.

## 6. Android verification matrix

- [ ] Compact phone layout.
- [ ] Foldable cover display.
- [ ] Foldable inner display in portrait and landscape.
- [ ] Book/tabletop postures and hinge avoidance.
- [ ] Fold/unfold state continuity.
- [ ] Tablet and large-screen layouts.
- [ ] Split-screen, resizable windows, multi-window, and multi-instance where supported.
- [ ] Keyboard, pointer, trackpad, touch, and stylus as applicable.
- [ ] Material 3 Expressive theme, dynamic color, contrast, and motion.
- [ ] Gemini Nano supported and unsupported device paths.
- [ ] Model unavailable, busy, cancellation, and fallback paths.
- [ ] Cloud Gemini consent, auth, quota, timeout, and offline paths.
- [ ] AppFunctions permission, discovery, validation, and confirmation paths where implemented.
- [ ] TalkBack, font scaling, RTL, and localization.

## Official Android references

- [Gemini Developer API for Android](https://developer.android.com/ai/gemini/developer-api)
- [Gemini Nano and ML Kit GenAI](https://developer.android.com/ai/gemini-nano)
- [Android AppFunctions](https://developer.android.com/ai/appfunctions)
- [Connect apps to the Android intelligence system](https://developer.android.com/ai/intelligence-system)
- [Material 3 in Jetpack Compose](https://developer.android.com/develop/ui/compose/designsystems/material3)
- [Material 3 Expressive design system](https://m3.material.io/)
- [Adaptive app quality guidelines](https://developer.android.com/docs/quality-guidelines/adaptive-app-quality)
- [Learn about foldables](https://developer.android.com/develop/adaptive-apps/guides/foldables/learn-about-foldables)
