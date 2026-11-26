#!/usr/bin/env python3
"""Validate the bounded OAAC public component registry without network access."""

from __future__ import annotations

import json
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "component-registry.json"
REQUIRED = {
    "id", "name", "role", "maturity", "oaac_relation", "url", "evidence",
    "limits", "license", "incorporation",
}


def main() -> int:
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    allowed = set(data["maturity_values"])
    components = data["components"]
    ids = [component["id"] for component in components]
    assert len(ids) == len(set(ids)), "component ids must be unique"
    by_id = set(ids)

    for component in components:
        missing = REQUIRED - component.keys()
        assert not missing, f"{component.get('id')}: missing {sorted(missing)}"
        assert component["maturity"] in allowed, component
        parsed = urlparse(component["url"])
        assert parsed.scheme == "https" and parsed.netloc, component
        assert component["evidence"].strip(), component
        assert component["limits"].strip(), component
        assert component["license"].strip(), component
        assert component["incorporation"].strip(), component

    for relation in data["relations"]:
        assert relation["from"] in by_id, relation
        assert relation["to"] in by_id, relation
        assert relation["status"] in allowed, relation

    ownership = data["ownership_boundary"]
    canonical = ownership["canonical_claim_repository"]
    assert canonical in by_id, "canonical claim repository must be a component"
    claim_owners = [
        component for component in components
        if component["oaac_relation"] == "CANONICAL_CLAIM_REPOSITORY"
    ]
    assert len(claim_owners) == 1, "exactly one canonical claim repository is required"
    assert claim_owners[0]["id"] == canonical
    assert "claim-commons" not in by_id, "retired duplicate claim product must not return"
    assert all(
        "second claim schema" not in component["role"].lower()
        for component in components
        if component["id"].startswith("oaac-")
    )
    print(f"validated {len(components)} components and {len(data['relations'])} relations")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
