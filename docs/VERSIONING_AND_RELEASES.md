# Versioning and release management

## Version format

The shared kit follows Semantic Versioning: `MAJOR.MINOR.PATCH`.

- **MAJOR:** incompatible contract or behavior change requiring consuming-app migration.
- **MINOR:** backward-compatible capability or contract addition.
- **PATCH:** backward-compatible fixes, documentation corrections, and validation improvements.

The repository's current baseline is recorded in [VERSION](../VERSION). Version the shared contract set as a whole unless a future independently versioned package is introduced.

## Compatibility rules

- Every machine-readable contract declares a `schemaVersion`.
- Additive optional fields are normally backward-compatible.
- Do not repurpose an existing field, change its meaning, or make an optional field required in a minor/patch release.
- Unknown optional fields must be safely ignored; unknown enum values must use a documented fallback.
- Breaking changes require a migration note, updated examples, updated validators, and a MAJOR version increment.
- Keep platform-specific implementation details out of shared wire contracts unless they are explicitly namespaced.

## Release checklist

1. Review changes against all consuming apps and supported platforms.
2. Run `python3 tests/validate_contracts.py` and generator syntax checks.
3. Run the Swift package build where the Apple toolchain is available.
4. Run native app builds and tests in each consumer; record unavailable toolchains honestly.
5. Review privacy, consent, security, localization, RTL, and accessibility impact.
6. Update `CHANGELOG.md` and `VERSION`.
7. Create an annotated Git tag named `vX.Y.Z` matching VERSION.
8. Communicate migration steps and minimum compatible consumer versions.
9. Verify that consumers have adopted the release before removing deprecated behavior.

## Deprecation policy

- Mark deprecated fields/features in documentation and changelog.
- Provide a replacement and migration example.
- Keep deprecated behavior for at least one documented migration window where practical.
- Do not remove a feature while any supported consumer still depends on it without an explicit migration decision.
- Never claim a consuming app is upgraded until its repository and tests confirm it.

## Rollback

Keep prior tags immutable. If a release causes regressions, publish a patch or revert with a new version; do not move or rewrite an already published tag. Document data migrations and whether rollback is safe.
