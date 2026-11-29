# Shared core architecture

## Purpose

This directory defines platform-neutral contracts and engineering boundaries for FileWall, Cash Memer, and future consumers. It is a reference architecture, not a mandate to force Kotlin and Swift into one runtime or to replace native platform APIs.

## Layer boundaries

1. **Presentation:** native Android UI (Compose or existing native views) and native Apple UI (SwiftUI/UIKit). Owns rendering, accessibility integration, focus, and platform interaction.
2. **Application:** use cases and orchestration. Coordinates domain operations and repositories; contains no view-framework dependencies.
3. **Domain:** stable entities, value objects, validation rules, and business invariants. Avoid Android/UIKit/SwiftUI types in shared contracts.
4. **Data:** repository implementations, serialization, persistence adapters, and remote data sources. Platform-specific implementations are expected.
5. **Platform services:** permissions, secure storage, notifications, background scheduling, file pickers, biometrics, and lifecycle integration. Always use the platform's supported APIs.

## Dependency rules

- Dependencies point inward: presentation -> application -> domain; data and platform adapters implement interfaces consumed inward.
- Domain code must not depend on UI frameworks, Android Context, UIKit, SwiftUI, or concrete network clients.
- Secrets and provider credentials never enter client code, assets, logs, or this repository.
- Network access is behind a typed repository/client boundary with explicit timeouts, cancellation, bounded retries, and typed errors.
- File access must be least-privilege and user-initiated where practical. Do not silently enumerate or transmit unrelated files.
- Keep persistence scoped to the owning app/account. FileWall data must never leak into Cash Memer or another consumer.
- Preserve native platform conventions rather than creating a lowest-common-denominator UI.

## Cross-platform contract rules

- JSON contracts use UTF-8, explicit schema versions, stable field names, and documented nullability.
- Dates are ISO 8601 with an explicit timezone/offset; use UTC for persisted instants. Never serialize a locale-formatted date as a machine value.
- Money is represented as an integer minor-unit amount plus ISO 4217 currency code, not binary floating point.
- Identifiers are opaque strings unless a contract explicitly defines another type.
- Unknown optional fields must be ignored safely. Unknown enum values must map to a safe fallback and must not crash the app.
- Breaking changes require a new schema major version or a documented migration path.
- Validate untrusted input at the boundary; domain invariants must also be enforced before persistence or transmission.

## Networking baseline

- HTTPS only; use platform trust evaluation and do not disable certificate validation in production.
- Define connect and overall request timeouts.
- Support cancellation when the user leaves or cancels an operation.
- Retry only safe/idempotent operations, with bounded exponential backoff and jitter. Never blindly retry uploads or mutations.
- Bound response size and decode into typed models.
- Redact authorization headers, tokens, file contents, and personal data from logs.
- Treat offline, timeout, unauthorized, forbidden, rate-limited, validation, server, decoding, and cancellation outcomes distinctly.

## Error model

Every application-facing failure should carry:
- a stable machine-readable code;
- a safe user-facing message key (not raw server text);
- retryability;
- optional correlation/request ID;
- optional field-level validation details.

Do not expose stack traces, internal paths, secrets, or provider diagnostics in user-facing messages.

## Validation

Validation should be deterministic, localized at the presentation boundary, and repeated at trust boundaries. Separate syntax validation (format) from semantic validation (business rule). Never rely on client validation as a security control.

## Configuration

- Separate development, staging, and production configuration.
- No secrets in checked-in config. Use CI secrets and server-side secret stores.
- Feature flags must have safe defaults and an owner/expiry note.
- App-specific configuration belongs to the app; cross-app policy belongs in this kit.

See [core-contracts.json](contracts.json) for machine-readable baseline rules. iPad-specific UX requirements are in [the iPadOS reference](../docs/IPADOS_OPTIMIZATION_REFERENCE.md).
