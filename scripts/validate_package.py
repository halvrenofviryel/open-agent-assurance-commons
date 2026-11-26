#!/usr/bin/env python3
"""Validate the bounded OAAC public architecture package offline."""

from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = {
    "ARCHITECTURE.md",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "GOVERNANCE.md",
    "IP_BOUNDARY.md",
    "LICENSE",
    "NOTICE",
    "README.md",
    "ROADMAP.md",
    "SECURITY.md",
    "STATUS.md",
    "assets/app.js",
    "assets/styles.css",
    "component-registry.json",
    "index.html",
    "scripts/validate_registry.py",
    "scripts/validate_package.py",
    ".github/workflows/validate.yml",
}
PRIVATE_PATH = re.compile(r"(?<!https:)(?<!http:)(?:/home/|/mnt/|/Users/|file://)")
STALE_MARKERS = {
    "being " + "consolidated",
    "not yet part of public " + "`main`",
    "local consolidation " + "candidate",
    "source-capsule consolidation " + "must land",
    "source-capsule consolidation " + "is not part",
}
MARKDOWN_LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
HTML_LINK = re.compile(r"(?:href|src)=[\"']([^\"']+)[\"']")


def public_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*")
        if path.is_file() and ".git" not in path.parts
    )


def local_target(value: str) -> Path | None:
    target = unquote(value.strip().split()[0]).split("#", 1)[0]
    if not target or "${" in target or target.startswith(("https://", "http://", "mailto:", "data:")):
        return None
    return ROOT / target


def main() -> int:
    paths = public_files()
    relative = {path.relative_to(ROOT).as_posix() for path in paths}
    missing = sorted(REQUIRED_FILES - relative)
    assert not missing, f"missing required files: {missing}"
    assert not any(path.is_symlink() for path in ROOT.rglob("*")), "symlinks are not allowed"

    registry = json.loads((ROOT / "component-registry.json").read_text(encoding="utf-8"))
    assert registry["status_date"] == "2026-11-26"
    assert registry["ownership_boundary"]["canonical_claim_repository"] == "claim-preservation-profile"
    oaac_components = [
        component for component in registry["components"]
        if component["id"].startswith("oaac-") or component["id"] == "scenario-profile-commons"
    ]
    assert oaac_components, "OAAC-owned components missing"
    assert all(component["maturity"] == "PLANNED" for component in oaac_components), (
        "OAAC-owned capabilities must remain PLANNED in the architecture-only package"
    )

    for path in paths:
        if path.suffix.lower() not in {".md", ".json", ".html", ".js", ".css", ".py", ".yml", ".yaml"}:
            continue
        text = path.read_text(encoding="utf-8")
        if path.relative_to(ROOT).as_posix() != "scripts/validate_package.py":
            assert not PRIVATE_PATH.search(text), f"absolute local path in {path.relative_to(ROOT)}"
        for marker in STALE_MARKERS:
            assert marker.lower() not in text.lower(), f"stale marker {marker!r} in {path.relative_to(ROOT)}"
        raw_targets: list[str] = []
        if path.suffix.lower() == ".md":
            raw_targets.extend(MARKDOWN_LINK.findall(text))
        if path.suffix.lower() == ".html":
            raw_targets.extend(HTML_LINK.findall(text))
        for raw_target in raw_targets:
            target = local_target(raw_target)
            if target is not None:
                assert target.exists(), f"missing local link {raw_target!r} in {path.relative_to(ROOT)}"

    print(f"validated public package: {len(paths)} files; {len(oaac_components)} OAAC-owned components remain PLANNED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
