# Cross-platform feature parity rules

## Status definitions

- `implemented`: present and verified in the consuming app on that platform.
- `partial`: some required behavior is missing or differs.
- `planned`: not implemented yet.
- `not-applicable`: intentionally unsupported, with a documented reason.
- `needs-verification`: implementation may exist but has not been tested.

## Requirements

1. Update `feature-matrix.json` whenever a shared feature is added, removed, or changed.
2. Do not infer implementation from a shared model, schema, or design document.
3. Compare user-visible behavior, defaults, permissions, error states, accessibility, and data lifecycle.
4. Native UI may differ, but feature semantics must remain equivalent.
5. Any intentional platform exception needs a reason and an owner.
6. Run platform builds and relevant tests before marking a feature implemented.
7. Never remove an existing app feature during a parity migration without explicit approval.
8. Review every consuming app when a shared contract changes.
