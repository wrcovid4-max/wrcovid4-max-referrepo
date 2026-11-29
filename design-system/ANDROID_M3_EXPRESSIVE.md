# Android Material 3 Expressive reference

This document supplements the platform-neutral tokens in [design-tokens.json](design-tokens.json). It is specifically for Android and must not be applied as the visual design system for iOS/iPadOS.

## Implementation baseline

- Prefer Jetpack Compose and the supported Material 3 library for new native Android UI.
- Use MaterialTheme color scheme, typography, shapes, and component APIs consistently.
- Keep app branding in a coherent theme rather than overriding every component individually.
- Use dynamic color when supported and appropriate; preserve accessible contrast and provide a stable fallback.
- Adopt Material 3 Expressive components and motion where they improve clarity, hierarchy, and usability.
- Check experimental API status, dependency version, and migration notes before adopting new components.

## Expressive design rules

- Expressive color should establish hierarchy and state, not reduce text or icon contrast.
- Shape variation should group related actions and distinguish priority; avoid random shape changes.
- Typography can create hierarchy, but body text and dense data must remain readable.
- Motion should explain cause and effect, continuity, and state. Avoid decorative movement that delays tasks.
- Use adaptive navigation and components that respond to available width.
- Keep interactive targets comfortably touchable and provide semantics for TalkBack and switch access.
- Respect font scaling, high contrast, color correction, reduced motion, and RTL.

## Cross-platform boundary

Referrepo shares semantic roles, state meanings, accessibility requirements, and design intent. Android's Material components, expressive motion, and visual treatment remain Android-specific. Apple apps should use native Apple controls and platform materials.

## Review checklist

- [ ] Material 3 theme is centralized.
- [ ] Color, typography, and shape systems are coherent.
- [ ] Dynamic color and fallback behavior are tested.
- [ ] Expressive components are used purposefully.
- [ ] Motion is meaningful and respects system settings.
- [ ] Adaptive layouts cover phones, foldables, and tablets.
- [ ] Accessibility, RTL, and large text are verified.
- [ ] No Material-specific visual component has leaked into Apple UI requirements.

See [Android platform and intelligence reference](../docs/ANDROID_PLATFORM_REFERENCE.md).
