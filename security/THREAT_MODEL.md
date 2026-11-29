# Shared application threat model

Applies to FileWall, Cash Memer, and future applications that consume this kit. Each app must add its own product-specific assets and attack surfaces.

## Assets to protect

- User files, photos, documents, and metadata.
- Hidden/protected content and user-selected context.
- Authentication tokens, API credentials, encryption keys, and session material.
- AI prompts, responses, and chat history.
- Sync data, backups, and notification payloads.
- User preferences, consent records, and identifiers.

## Trust boundaries

1. App UI to local storage.
2. App process to operating system services.
3. App to remote backend.
4. Backend to AI/provider services.
5. App to notification and background execution services.
6. Shared kit to consuming app-specific adapters.

## Threats and required mitigations

| Threat | Minimum mitigation |
|---|---|
| Credential or API key extraction | Server-side secrets; no provider keys in app bundles |
| Unauthorized file access | Least privilege, scoped access, explicit user selection |
| Accidental sensitive-data upload | Default-deny context access, consent before transmission |
| Insecure local storage | Platform secure storage and documented encryption strategy |
| Network interception | HTTPS, certificate validation, secure session handling |
| Excessive backend access | Authentication, authorization, app allowlist and rate limits |
| Sensitive logs or crash reports | Redaction; never log file contents, credentials or tokens |
| Notification data exposure | Avoid sensitive content in lock-screen payloads |
| Replay or duplicate operations | Request IDs, expiry and idempotency where applicable |
| Dependency compromise | Pin/review dependencies, monitor advisories, update promptly |
| Data left after deletion | Document lifecycle and verify app-managed copies are removed |
| Platform parity gaps | Shared contract tests and a maintained feature matrix |

## Required review questions

- What data is collected, where is it stored, and for how long?
- Can the feature work with less data or fewer permissions?
- What happens if permission is denied or revoked?
- Can data appear in logs, notifications, backups, or crash reports?
- What server-side checks prevent a modified client from bypassing policy?
- Are Android and Apple implementations enforcing equivalent outcomes?

## Release gate

A feature handling sensitive data must document its data flow, permissions, storage, network exposure, deletion behavior, and tests before release. This threat model is a baseline, not a substitute for a product-specific security review or legal assessment.
