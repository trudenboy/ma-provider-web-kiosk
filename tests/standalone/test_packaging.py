"""Tests verifying package dependencies stay aligned with provider manifest requirements."""

from __future__ import annotations

import json
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_manifest_requirements_match_pyproject_dependencies() -> None:
    """Ensure manifest requirements match runtime dependencies declared in pyproject.toml."""
    manifest = json.loads((ROOT / "provider" / "manifest.json").read_text(encoding="utf-8"))
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert manifest["requirements"] == pyproject["project"]["dependencies"]
