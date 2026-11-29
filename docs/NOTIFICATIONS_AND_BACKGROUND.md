# Notifications and background execution

The kit defines shared semantics. Each app must use the operating system's native APIs and respect platform scheduling, permission, battery, and privacy rules.

## Notifications

- Keep notification categories and preference meanings consistent across platforms.
- Treat the in-app preference and OS notification authorization as separate states.
- Ask for OS authorization in context, after explaining the benefit.
- Support denial without breaking core app functionality.
- Do not put file names, private content, AI prompts, tokens, or other sensitive information in notification text or lock-screen payloads by default.
- Deep links must validate authorization again when opened.
- Respect quiet hours and user-level category preferences where the app supports them.
- Provide a clear way to disable optional notification categories.

## Background work

- Define the user-visible outcome, not a fixed execution schedule.
- Background work must be opportunistic and tolerate delays, suspension, termination, and network loss.
- Use native scheduling APIs: WorkManager on Android and permitted background task APIs on Apple platforms.
- Do not promise exact execution times where the OS does not guarantee them.
- Make operations idempotent where retries can occur.
- Use bounded retries with backoff and avoid battery-intensive polling.
- Defer large transfers to suitable network and power conditions where possible.
- Provide foreground progress for user-initiated long-running work when required by platform policy.
- Cancel work when the user disables the feature, signs out, or revokes relevant permission.
- Avoid sensitive content in background task identifiers, logs, and notification payloads.

## Parity checklist

For every background or notification feature, compare:
- preference defaults and category names;
- permission education and denial paths;
- retry and offline behavior;
- cancellation and sign-out behavior;
- privacy of notification previews;
- accessibility and deep-link authorization;
- platform-specific limitations and documented exceptions.

## Platform differences

Android and Apple platforms do not provide identical background execution guarantees. The shared contract must describe acceptable outcomes and constraints; it must not force an unsupported schedule or bypass operating-system controls.
