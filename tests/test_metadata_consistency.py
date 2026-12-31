# Copyright (c) 2026 Daniel Ari Friedman
"""Release metadata consistency for thanks_for_nothing."""

from __future__ import annotations

import json
import tomllib
from pathlib import Path

import yaml

_ROOT = Path(__file__).resolve().parent.parent


def test_release_versions_and_archived_zenodo_note() -> None:
    config = yaml.safe_load((_ROOT / "docs/manuscript/config.yaml").read_text(encoding="utf-8"))
    native = yaml.safe_load((_ROOT / "docs/manuscript/metadata.yaml").read_text(encoding="utf-8"))
    project = tomllib.loads((_ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    citation = yaml.safe_load((_ROOT / "CITATION.cff").read_text(encoding="utf-8"))
    codemeta = json.loads((_ROOT / "codemeta.json").read_text(encoding="utf-8"))
    changelog = (_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    zenodo = json.loads((_ROOT / ".zenodo.json").read_text(encoding="utf-8"))

    assert project["version"] == config["paper"]["version"] == str(citation["version"]) == "0.11.1"
    assert codemeta["version"] == project["version"]
    assert f"v{project['version']}" in native["cover-kicker"]
    assert "## 0.11.1" in changelog or "[0.11.1]" in changelog
    assert config["publication"]["github_repository"] == "docxology/thanks_for_nothing"
    assert config["metadata"]["license"]
    assert (_ROOT / "docs/manuscript/MANUSCRIPT_STATUS.md").is_file()

    # The native version and date identify the original combined publication.
    assert native["version"] == zenodo["version"] == "0.11.0"
    assert native["date"] == zenodo["publication_date"]
    assert any(ref.get("doi") == native["doi"] for ref in citation["references"])
    assert "Version 0.11.0 is the intentionally archived" in zenodo["notes"]


def test_software_and_paper_licenses() -> None:
    native = yaml.safe_load((_ROOT / "docs/manuscript/metadata.yaml").read_text(encoding="utf-8"))
    project = tomllib.loads((_ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    citation = yaml.safe_load((_ROOT / "CITATION.cff").read_text(encoding="utf-8"))
    codemeta = json.loads((_ROOT / "codemeta.json").read_text(encoding="utf-8"))
    zenodo = json.loads((_ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    assert project["license"] == citation["license"] == native["code-license"] == "MIT"
    assert codemeta["license"] == f"https://spdx.org/licenses/{project['license']}"
    assert native["paper-license"] == "CC BY 4.0"
    assert zenodo["license"] == "cc-by-4.0"
