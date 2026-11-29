# Apple platform and intelligence reference

**Scope:** iPhone, iPhone Duo, iPad, iPadOS 26+, Apple Intelligence, Siri AI, App Intents, and Foundation Models.

This is a platform implementation guide, not a claim that every Apple API or AI feature is available on every device, language, region, or OS release. Always check the deployment target, runtime availability, device eligibility, locale, and Apple's current documentation.

## 1. Platform support is not one layout

Maintain distinct adaptive experiences for:
- **iPhone:** compact, touch-first phone layouts.
- **iPhone Duo:** a foldable iPhone with an outer display and a larger inner display. Treat folded and unfolded states as different available window environments, not as one fixed phone canvas.
- **iPad:** regular-width productivity layouts, multi-column navigation, pointer/keyboard workflows, and Apple Pencil where relevant.
- **Mac/other Apple platforms:** only claim support when the app actually targets and tests them.

Use actual available scene/window dimensions and system traits. Do not identify a layout only by model name or assume every user has the same screen, feature set, or hardware.

## 2. iPhone Duo foldable design

iPhone Duo is a distinct foldable form factor. Its outer display is intended for compact, quick interactions; its inner display provides room for richer content and multitasking. The design must remain coherent across folding and unfolding.

Requirements:
- Provide a complete and usable compact experience on the outer display.
- Expand into a genuinely useful inner-display layout: additional columns, previews, detail panes, inspector content, or parallel tasks where appropriate.
- Preserve navigation, selected items, drafts, scroll position, and task state during fold/unfold and display transitions.
- Recompute layout from the active window size and scene geometry; do not use a brittle device-name check as the primary layout mechanism.
- Avoid abrupt content jumps, duplicated navigation, clipped controls, or losing the user's current task when the active display changes.
- Keep critical actions reachable on both displays.
- Adapt toolbars, popovers, sheets, menus, and keyboard focus to the active display.
- Test portrait and landscape, folded and unfolded states, transition animation, app background/foreground, and interruptions during an in-progress task.
- If multitasking or split-view is supported by the device/OS, test the app in those arrangements as well.

Do not assume the iPhone Duo's inner display makes the app an iPad app. Reuse responsive components where sensible, but retain iPhone navigation conventions and optimize specifically for the foldable phone's two-screen lifecycle.

## 3. iPadOS 26 and later

iPadOS 26 introduces a more capable windowing environment, including resizable and tiled windows, Exposé, menu bar access, Stage Manager integration, external display workflows, expanded background tasks, and deeper file workflows. Apps must behave as windowed applications rather than assuming one immutable full-screen scene.

Required engineering:
- Support resizing, tiling, multiple open windows where appropriate, Exposé, Stage Manager, and external displays.
- Restore window size/position and app task state where the OS and app lifecycle permit.
- Keep each scene's navigation and selected-document state independent when multiple windows are supported.
- Add a useful menu bar with discoverable commands for apps where the workflow benefits from it; do not hide core actions exclusively in menus.
- Use the updated background-task capabilities only for work that genuinely needs them. Show progress, cancellation, and recovery; never assume a task will run indefinitely.
- Integrate with the system Files/document workflows and preserve security-scoped access correctly.
- Respect system materials and the current Apple design language. Do not imitate Liquid Glass with custom blur layers or apply translucent materials behind every control; preserve legibility, hierarchy, and contrast.
- Keep Apple Pencil and Scribble support where the app's tasks need drawing, markup, or text entry.

The companion [iPadOS optimization reference](IPADOS_OPTIMIZATION_REFERENCE.md) contains the full layout, interaction, testing, and acceptance checklist.

## 4. Apple Intelligence integration

Apple Intelligence is a system capability, not a promise that every device can run every model or feature. Integrations must:
- Check device and OS availability at runtime.
- Handle unavailable models, unsupported locales, disabled features, network restrictions, and user cancellation gracefully.
- Make it clear when data remains on-device versus when a request uses a cloud service.
- Minimize supplied context and request only the data needed for the task.
- Avoid sending protected files, account data, or personal context without a clear user action and consent.
- Never treat generated output as authoritative for security-sensitive, financial, or destructive operations without appropriate validation and confirmation.

### Foundation Models framework

Use Apple's Foundation Models framework when a local Apple-provided model is suitable for the task and the device supports it. Appropriate patterns include summarization, extraction, rewriting, structured generation, and bounded tool-calling workflows.

Engineering requirements:
- Check model availability before starting a session; do not assume the API is usable on every Apple device.
- Use guided/typed generation for structured outputs and validate all generated values.
- Keep prompts scoped to the task and avoid passing unrelated app data.
- Treat model output as untrusted input. Validate paths, identifiers, amounts, permissions, and actions independently.
- Bound input/output sizes, handle cancellation, and provide a non-AI fallback.
- Use a server-side model only when the task needs capabilities or context unavailable locally, and disclose that data leaves the device.
- Do not place provider secrets in the app bundle.

### Siri AI and App Intents

Use App Intents to expose well-defined app actions and entities to system experiences such as Siri, Apple Intelligence, Spotlight, Shortcuts, widgets, and controls.

Implementation guidance:
- Model app concepts as meaningful App Entities and enums.
- Define focused App Intents for useful, bounded user tasks; do not expose arbitrary internal methods.
- Adopt relevant system schemas when available so the system can understand common content and actions.
- Make entities discoverable through the appropriate Spotlight indexing path.
- Use transferable types when a workflow legitimately hands app content to another app.
- Provide clear titles, descriptions, parameter names, and predictable result summaries so Siri and other system experiences can interpret the capability.
- Keep authorization and ownership checks inside the app/service. An intent invocation is not proof that the user is allowed to access an object.
- Ask for confirmation before irreversible, externally visible, financial, or destructive actions.
- Do not expose hidden/protected content or sensitive file contents as entities unless the user explicitly enables the feature and the privacy model supports it.
- Test intents through Siri, Shortcuts, Spotlight, widgets, and other supported entry points—not only by calling them inside the app.

Siri AI availability and capabilities can evolve independently of an app release. App Intents should remain useful in Shortcuts and other system surfaces even when a particular Siri AI feature is unavailable.

## 5. System writing, visual intelligence, and text controls

- Prefer standard system text controls so system writing features, dictation, accessibility, and input methods work naturally.
- If using custom text editors, deliberately adopt supported system integrations where available and test them.
- Make app content discoverable for Visual Intelligence or other system search experiences only when the content type and privacy model make that useful.
- Expose relevant actions through App Intents instead of building brittle phrase-matching Siri shortcuts.
- Do not assume every system AI experience can inspect arbitrary app content. Expose only the entities/actions the app intentionally makes available.

## 6. Privacy and security

- Keep on-device inference on-device when possible; do not silently fall back to cloud processing for sensitive content.
- Before cloud inference, explain the data category, purpose, destination, and retention behavior and obtain the required consent.
- Enforce access control on every intent, entity query, and tool invocation.
- Treat model output and caller-provided parameters as untrusted.
- Redact private content from telemetry and crash reports.
- Maintain per-app/account data isolation and honor revocation and deletion requests.
- Keep all credentials server-side.

## 7. Apple platform verification matrix

- [ ] iPhone compact layout and accessibility.
- [ ] iPhone Duo outer display.
- [ ] iPhone Duo inner display.
- [ ] iPhone Duo fold/unfold transition and state continuity.
- [ ] iPad compact and regular window widths.
- [ ] iPadOS 26 resize, tile, Exposé, Stage Manager, and external display.
- [ ] Multiple scenes/windows where supported.
- [ ] Menu bar and keyboard commands where applicable.
- [ ] Apple Pencil, PencilKit, and Scribble where applicable.
- [ ] App Intents tested through Siri/Shortcuts/Spotlight supported paths.
- [ ] Foundation Models unavailable/available, cancellation, and fallback paths.
- [ ] Privacy consent, authorization, and deletion.
- [ ] Dynamic Type, VoiceOver, RTL, and localization.

## Official developer references

- [Apple Intelligence for developers](https://developer.apple.com/apple-intelligence/)
- [App Intents](https://developer.apple.com/documentation/appintents)
- [Apple Intelligence and Siri AI with App Intents](https://developer.apple.com/documentation/appintents/apple-intelligence-and-siri-ai)
- [Foundation Models](https://developer.apple.com/documentation/FoundationModels/)
- [iPadOS 26 features](https://www.apple.com/newsroom/2025/06/ipados-26-introduces-powerful-new-features-that-push-ipad-even-further/)
- [iPhone Duo announcement](https://www.apple.com/newsroom/2026/09/apple-unveils-iphone-duo/)
