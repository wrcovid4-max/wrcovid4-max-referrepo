# Shared design system: platform guidelines

The tokens in [design-tokens.json](design-tokens.json) define shared intent and baseline measurements. They do not replace platform accessibility requirements or native design conventions.

## Native implementation

- Apple platform specifics, including iPhone Duo and iPadOS 26, are in [APPLE_PLATFORM_REFERENCE.md](../docs/APPLE_PLATFORM_REFERENCE.md) and [IPADOS_OPTIMIZATION_REFERENCE.md](../docs/IPADOS_OPTIMIZATION_REFERENCE.md).
- Android Material 3 Expressive and foldable-specific guidance is in [ANDROID_M3_EXPRESSIVE.md](ANDROID_M3_EXPRESSIVE.md) and [ANDROID_PLATFORM_REFERENCE.md](../docs/ANDROID_PLATFORM_REFERENCE.md).

- Android should use Material 3 / Material 3 Expressive semantics and supported Compose components where appropriate; see the Android-specific reference.
- iOS and iPadOS should use SwiftUI/UIKit native controls and system behaviors.
- Share semantic roles, spacing, typography intent, state meaning, and accessibility requirements—not a forced pixel-identical rendering.
- Use system font styles and scaling. A brand typeface may be used for selected display/brand roles only if legibility, localization, and Dynamic Type remain sound.
- Respect safe areas, system bars, keyboard insets, navigation conventions, and platform-specific interaction patterns.

## Layout and spacing

- Use the 4-point base spacing scale. Prefer the defined 12/24/32-point rhythm rather than inventing arbitrary values.
- Use 16-point mobile horizontal margins and 24–32-point tablet margins, adjusting for safe areas and window size.
- Cards use content-driven height, clear hierarchy, restrained borders, and no permanent shadow by default.
- Avoid oversized empty containers and nested cards without a clear information hierarchy.
- Adapt to available window size; do not infer layout solely from device model.

## Components and states

Every interactive component must define default, pressed/hovered/focused, disabled, loading, success, and error behavior as applicable. Disabled controls must explain why they are unavailable through accessible supporting text or an info affordance; do not rely on color alone.

## Accessibility and localization

- Meet or exceed native minimum touch-target guidance; 44 points is the shared baseline.
- Provide accessible names, values, hints, and logical focus order.
- Support screen readers, keyboard navigation, high contrast, system text scaling, and reduced motion.
- Test long translations, right-to-left layouts, mixed-direction text, and enlarged text.
- Never truncate critical actions or security/privacy explanations without an accessible way to read the full content.

## Review checklist

- [ ] Native controls and navigation conventions are preserved.
- [ ] Layout responds to compact, regular, and resizable windows.
- [ ] Spacing follows the token scale.
- [ ] All states are designed and understandable.
- [ ] Touch, keyboard, pointer, and screen-reader access are covered where applicable.
- [ ] RTL, long strings, and text scaling are tested.
