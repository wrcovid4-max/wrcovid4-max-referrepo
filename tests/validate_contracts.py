#!/usr/bin/env python3
"""Validate repository-owned JSON contracts without external dependencies."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_json(relative_path):
    path = ROOT / relative_path
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


def main():
    languages = load_json("languages.json")
    ask_ai = load_json("ai/ask-ai.json")
    privacy = load_json("security/privacy-policy.json")
    consent = load_json("security/consent-rules.json")
    settings = load_json("settings/settings-schema.json")
    parity = load_json("parity/feature-matrix.json")
    core = load_json("core/contracts.json")
    tokens = load_json("design-system/design-tokens.json")

    entries = languages["languages"]
    assert entries, "languages.json must contain at least one language"
    required = {"kotlin", "swift", "android", "ios", "catalog", "menu", "short", "res", "rtl"}
    for index, language in enumerate(entries):
        missing = required - language.keys()
        assert not missing, f"Language entry {index} missing: {sorted(missing)}"
    for key in ("kotlin", "swift", "android", "ios", "catalog", "res"):
        values = [entry[key] for entry in entries]
        assert len(values) == len(set(values)), f"Duplicate {key} identifiers"

    assert ask_ai["schemaVersion"] == 1
    assert ask_ai["provider"]["transport"] == "server-proxy-only"
    assert ask_ai["provider"]["clientMayCallProviderDirectly"] is False
    assert ask_ai["provider"]["apiKeyMayBeShippedInClient"] is False
    assert ask_ai["privacy"]["defaultContextAccess"] == "deny"
    assert ask_ai["privacy"]["explicitConsentRequiredBeforeSendingAnyUserFileContent"] is True
    assert privacy["defaultDataAccess"] == "deny"
    assert consent["schemaVersion"] == 1
    assert settings["schemaVersion"] == 1
    assert core["schemaVersion"] == 1
    assert core["networking"]["httpsRequired"] is True
    assert core["networking"]["disableCertificateValidationAllowedInProduction"] is False
    assert core["money"]["floatingPointAmountAllowed"] is False
    assert tokens["schemaVersion"] == 1
    assert tokens["spacing"]["baseUnit"] == 4

    assert parity["schemaVersion"] == 1
    allowed = set(parity["statusValues"])
    seen_ids = set()
    for feature in parity["features"]:
        assert feature["id"] not in seen_ids, f"Duplicate parity feature: {feature['id']}"
        seen_ids.add(feature["id"])
        assert set(feature["status"]) == set(parity["platforms"]), feature["id"]
        assert all(status in allowed for status in feature["status"].values()), feature["id"]

    print(
        f"Validated {len(entries)} languages, {len(parity['features'])} parity features, "
        "and shared AI/privacy/settings/core/design contracts."
    )


if __name__ == "__main__":
    main()
