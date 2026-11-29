# Shared kit verification

This directory contains checks for repository-owned contracts. These checks do not replace Android instrumented/unit tests, XCTest, UI tests, backend tests, or real-device validation.

## Run locally

```sh
python3 tests/validate_contracts.py
python3 -m py_compile scripts/generate.py tests/validate_contracts.py
```

## Required consuming-app verification

For each app and platform, run its actual build and test suite. Include:
- contract serialization/deserialization and unknown-field fallback;
- networking timeout, cancellation, offline, rate-limit, and error mapping;
- privacy/consent denial and revocation paths;
- settings defaults, persistence, and app isolation;
- localization, RTL, large text, and accessibility;
- notification permission denial and background-task interruption;
- iPad adaptive layout/input/lifecycle tests for iPadOS targets.

Record verified app versions, platform versions, test date, and evidence in the consuming app's parity record. Do not change a status to implemented based only on a schema or documentation file.
