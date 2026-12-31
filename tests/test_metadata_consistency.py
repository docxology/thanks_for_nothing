# Copyright (c) 2026 Daniel Ari Friedman
"""Release metadata consistency for thanks_for_nothing."""

from __future__ import annotations

import json
import re
from pathlib import Path

import yaml

_ROOT = Path(__file__).resolve().parent.parent


def test_release_versions_and_archived_zenodo_note() -> None:
    config = yaml.safe_load((_ROOT / "docs/manuscript/config.yaml").read_text(encoding="utf-8"))
    pyproject = (_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    package_version = re.search(r'version\s*=\s*"([^"]+)"', pyproject).group(1)
    citation = yaml.safe_load((_ROOT / "CITATION.cff").read_text(encoding="utf-8"))
    changelog = (_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    zenodo = json.loads((_ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    assert package_version == config["paper"]["version"] == str(citation["version"]) == "0.11.1"
    assert "## 0.11.1" in changelog or "[0.11.1]" in changelog
    # Zenodo intentionally describes the archived original combined snapshot.
    assert zenodo["version"] == "0.11.0"
    assert "Version 0.11.0 is the intentionally archived" in zenodo["notes"]
    assert config["publication"]["github_repository"] == "docxology/thanks_for_nothing"
    assert config["metadata"]["license"]
    assert (_ROOT / "docs/manuscript/MANUSCRIPT_STATUS.md").is_file()
