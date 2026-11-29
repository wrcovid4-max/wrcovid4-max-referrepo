# iPadOS optimization reference

**Applies to:** FileWall, Cash Memer, and future iPadOS consumers  
**Purpose:** A required product and engineering reference for building a genuinely iPad-optimized experience—not an iPhone screen enlarged to fill a tablet.

This document defines expectations for iPadOS 26 and later. It does not claim that any consuming app has implemented them. Track actual adoption in `parity/feature-matrix.json` and verify it in the app repository.

For iPhone and iPhone Duo, Apple Intelligence, Siri AI, App Intents, and Foundation Models, see the [Apple platform reference](APPLE_PLATFORM_REFERENCE.md).

## iPadOS 26-specific requirements

Treat iPadOS 26 as a major windowing and productivity platform, not just a visual refresh. Verify the following behaviors on the supported OS release:

- **Windowing:** resizing, moving, tiling, minimizing, closing, and restoring windows; preserve useful size/position and task state where supported.
- **Exposé and multiple windows:** ensure the app's scenes have independent navigation/document state when multiple windows are supported.
- **Stage Manager and external displays:** validate window groups, focus, keyboard routing, content reflow, and display transitions.
- **Menu bar:** provide discoverable app commands and search where a menu bar improves the app's workflow; keep essential actions accessible through touch too.
- **Background Tasks:** use supported APIs for legitimate long-running work, with progress, cancellation, interruption handling, and clear completion/failure states. Do not assume continuous execution.
- **Files and Preview workflows:** integrate system file/document interactions and Apple Pencil markup/export workflows without retaining unnecessary file access.
- **Apple Intelligence:** use system capabilities such as intelligent Shortcuts actions only where available and appropriate. For app-provided AI features and App Intents, follow [Apple platform reference](APPLE_PLATFORM_REFERENCE.md); never assume Apple Intelligence is available on every iPad.
- **Liquid Glass and system materials:** adopt native system materials and controls where appropriate. Do not recreate the effect with blanket blur/transparency or sacrifice contrast and content legibility.

Apple's iPadOS 26 release introduced a new windowing system, menu bar, expanded background-task capabilities, and enhanced Apple Intelligence and file workflows. The implementation must be tested against the actual target OS and supported device matrix.

## 1. Design for the window, not the device name

- Adapt to the current available window size and horizontal/vertical size classes. Do not use a hard-coded list of iPad models as the layout decision.
- Support portrait, landscape, split-screen widths, Slide Over where supported by the app's deployment target, Stage Manager/resizable windows, and external-display scenarios where applicable.
- Use compact layouts when the app's window becomes narrow, even on an iPad.
- Use regular-width space to reveal additional navigation, inspector, detail, preview, or contextual information.
- Keep content readable at full-screen widths; do not stretch narrow phone columns across the entire display.
- Reflow gracefully when the user resizes a window. Preserve the current task, selection, and navigation state.

## 2. Navigation and information architecture

- Prefer a sidebar or split-view navigation pattern for apps with multiple top-level destinations.
- Use a two- or three-column arrangement when it improves a real workflow: navigation/list, selected content, and optional inspector/details.
- Keep selection state stable while users move between list and detail columns.
- Provide clear navigation titles, toolbar actions, and contextual actions.
- Use sheets and popovers for focused secondary tasks; avoid stacking modal screens for routine navigation.
- Do not duplicate the same navigation controls in both a sidebar and a persistent bottom tab bar without a clear reason.
- Provide a useful compact-width navigation presentation when columns cannot fit.

## 3. Layout and content density

- Use the extra space for useful parallel information, previews, metadata, filters, inspectors, and multi-item workflows.
- Establish readable maximum content widths for forms and text-heavy areas.
- Use adaptive grids and columns that respond to the available width.
- Keep primary actions in predictable toolbars or contextual locations.
- Avoid excessive whitespace, giant controls, stretched cards, and phone-like single-column layouts when a multi-column layout would improve the task.
- Ensure empty, loading, error, and first-run states are intentionally designed for large windows.

## 4. Multitasking, windows, and lifecycle

- Support state restoration for navigation, selected item, drafts, and in-progress work where privacy policy permits.
- Handle scene activation, deactivation, backgrounding, and termination without losing user work.
- Make concurrent windows safe: do not assume a single global selected document or mutable global UI state.
- Define document/file coordination and conflict behavior when the same item can be open in multiple windows.
- Avoid starting expensive work merely because a scene was created; tie work to visibility and user intent.
- For Stage Manager and external displays, validate resizing, focus, keyboard routing, and content reflow.
- Clearly define which workflows support multiple windows and which must remain single-instance.

## 5. Keyboard and shortcut support

- Make all primary workflows usable with a hardware keyboard.
- Provide logical Tab/Shift-Tab focus order and visible focus indication.
- Support standard platform editing shortcuts in text fields and document editors.
- Add discoverable app-specific shortcuts for frequent actions (for example search, new item, refresh, save, and navigation) only where those actions exist.
- Use platform command menus and shortcut discoverability rather than inventing conflicting shortcuts.
- Ensure Escape dismisses appropriate transient UI or cancels the current operation without silently discarding saved work.
- Do not make keyboard shortcuts the only way to access a feature.

## 6. Pointer, trackpad, and contextual interaction

- Support pointer hover feedback for interactive controls where appropriate.
- Use context menus for item-specific actions; keep the same actions reachable through touch and keyboard.
- Support secondary click/right-click where it matches the interaction model.
- Make drag handles and draggable targets visually discoverable.
- Avoid hover-only information or actions; touch users must retain equivalent access.
- Respect system pointer settings and avoid custom pointer effects without a functional reason.

## 7. Apple Pencil and handwriting

Where drawing, annotation, or handwriting is part of the product:
- Use PencilKit for native drawing and annotation workflows where appropriate.
- Distinguish Apple Pencil input from finger navigation when the task benefits from it, while retaining accessible alternatives.
- Support undo/redo, clear/save, and recovery of in-progress work.
- Preserve drawing fidelity and coordinate transforms when the canvas resizes or rotates.
- Test palm rejection, tool switching, pressure/tilt where supported, and latency on supported hardware.
- Store drawing data in a versioned, portable format; do not persist only a flattened preview if later editing is expected.

For text entry:
- Ensure standard text controls work with Apple Pencil Scribble where supported by the OS and control type.
- Do not create custom text-entry surfaces that block system handwriting recognition without a clear technical reason.
- Test Scribble in every important text-entry field, including search, rename, notes, and forms.
- Provide normal keyboard and accessibility input alternatives.

## 8. Files and drag and drop

- Use system document pickers and file-provider APIs; request access only when needed.
- Respect security-scoped resource lifetimes and coordinate file access.
- Support drag-and-drop for meaningful file/item workflows where appropriate.
- Clearly indicate accepted drop targets and provide feedback for rejected items.
- Avoid retaining broad file access beyond the user's intended task.
- Make import/export progress, cancellation, and failure recoverable.

## 9. Accessibility and localization

- Support Dynamic Type, VoiceOver, Full Keyboard Access, Switch Control, and system accessibility settings.
- Ensure multi-column navigation has sensible reading and focus order.
- Keep touch targets at least the shared 44-point baseline, and follow any stricter platform guidance.
- Test landscape, split view, large text, high contrast, and RTL languages.
- Ensure popovers, menus, and sheets remain anchored and usable after window resizing.
- Do not encode meaning through color or spatial position alone.

## 10. Performance and reliability

- Avoid eagerly loading every row, thumbnail, or document in a large library.
- Use lazy rendering, pagination, caching, and cancellation appropriately.
- Keep scrolling smooth during file operations, indexing, previews, and synchronization.
- Move expensive work off the main actor/thread; update UI state safely.
- Handle memory pressure and release large previews or temporary buffers when no longer needed.
- Do not assume continuous background execution. Use supported background task APIs and design for interruption.

## 11. App-specific adaptation examples

### FileWall
- Use a sidebar for major locations/categories when width allows, a file list in the middle, and preview/details in a third column when useful.
- Keep file selection, protection state, and metadata visible without forcing users through repeated navigation.
- Support keyboard selection, rename, search, and context actions.
- Make file import/export and drag-and-drop predictable and permission-scoped.

### Cash Memer
- Use the larger display for a clear dashboard, transaction or activity list, and contextual detail/summary panel where the workflow benefits.
- Keep entry forms readable and focused rather than stretching every field full-width.
- Support hardware keyboard entry and shortcuts for frequent, safe actions.
- Keep charts and summaries adaptive and accessible, with text alternatives.

These are design directions, not claims about current feature availability in either app.

## 12. Required iPad verification matrix

Test at minimum:
- [ ] Portrait full-screen.
- [ ] Landscape full-screen.
- [ ] Narrow and medium split-view widths.
- [ ] Resized Stage Manager window.
- [ ] External display behavior if supported.
- [ ] Hardware keyboard navigation and shortcuts.
- [ ] Trackpad/pointer hover and secondary click.
- [ ] Apple Pencil drawing/annotation if applicable.
- [ ] Scribble in every important text field.
- [ ] VoiceOver and Dynamic Type.
- [ ] RTL and long localized strings.
- [ ] Background/foreground transitions and state restoration.
- [ ] Large-library scrolling and memory pressure.

## Definition of iPad-optimized

An app is not considered iPad-optimized merely because it launches on iPad or its phone layout expands. It must adapt its navigation, information density, input methods, window behavior, accessibility, and workflows to the available iPad environment, and the relevant verification matrix must pass.
