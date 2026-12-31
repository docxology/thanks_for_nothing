# Copyright (c) 2026 Daniel Ari Friedman
import re
from pathlib import Path

import pytest

from thanks_for_nothing.documentation import documentation_audit


@pytest.mark.parametrize("defect", ["none", "file", "anchor", "unindexed", "escape", "index"])
def test_real_markdown_links_and_discoverability(tmp_path, defect):
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "README.md").write_text("# Docs\n\n[Guide](guide.md#purpose)\n")
    (docs / "guide.md").write_text("# Purpose\n\n[Back](README.md)\n")
    if defect == "file":
        (docs / "README.md").write_text("[Guide](absent.md)")
    elif defect == "anchor":
        (docs / "README.md").write_text("[Guide](guide.md#absent)")
    elif defect == "unindexed":
        (docs / "orphan.md").write_text("# Undiscoverable guide")
    elif defect == "escape":
        (docs / "guide.md").write_text("[Outside](../../outside.md)")
    elif defect == "index":
        (docs / "README.md").rename(docs / "former-index.md")
    report = documentation_audit(tmp_path)
    assert report.all_pass == (defect == "none")
    assert bool(report.issues) == (defect != "none")
    assert all(row.sha256 for row in report.inputs)


def test_examples_are_not_confused_with_live_documentation_targets(tmp_path):
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "README.md").write_text(
        "# Docs\n\n```markdown\n[Example](not-a-real-file.md)\n```\n\n"
        "[External](https://example.org/does-not-exist)\n"
    )
    assert documentation_audit(tmp_path).all_pass


def test_composed_manuscript_fragments_resolve_across_components(tmp_path):
    docs = tmp_path / "docs/manuscript"
    docs.mkdir(parents=True)
    (docs.parent / "README.md").write_text("# Docs")
    (docs / "manuscript.md").write_text("[Technical target](#eq:target)")
    (docs / "supplement.md").write_text(r"$$q=1\label{eq:target}$$")
    assert documentation_audit(tmp_path).all_pass


def test_attributed_manuscript_heading_resolves_in_github_source_view(tmp_path):
    manuscript = tmp_path / "docs/manuscript"
    manuscript.mkdir(parents=True)
    (manuscript / "manuscript.md").write_text(
        "## Positive recall changes optimism without a general predictive benefit {#sec-main-recall}\n"
        "[Composed reader](#sec-main-recall)\n"
    )
    (manuscript / "supplement.md").write_text("# Supplement\n")
    index = manuscript.parent / "README.md"
    fragment = "positive-recall-changes-optimism-without-a-general-predictive-benefit-sec-main-recall"
    index.write_text(f"[Source heading](manuscript/manuscript.md#{fragment})\n")
    assert documentation_audit(tmp_path).all_pass

    index.write_text(f"[Wrong source page](manuscript/supplement.md#{fragment})\n")
    report = documentation_audit(tmp_path)
    assert [issue.reason for issue in report.issues] == ["Markdown fragment does not exist"]


def test_partial_run_records_omitted_rendered_products_but_checks_other_outputs(tmp_path):
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "README.md").write_text(
        "[PDF](../output/manuscript.pdf)\n[HTML](../output/manuscript.html)\n"
        "[Model card](../output/frontmatter/gnn-model-card.json)\n"
        "[Data](../output/data.json)\n"
    )
    products = tmp_path / "products"
    products.mkdir()
    (products / "data.json").write_text("{}")
    partial = documentation_audit(tmp_path, output=products, include_rendered=False)
    assert partial.all_pass
    assert partial.excluded_products == (
        "frontmatter/gnn-model-card.json",
        "manuscript.html",
        "manuscript.pdf",
    )
    full = documentation_audit(tmp_path, output=products)
    assert not full.all_pass
    assert full.excluded_products == ()
    assert {row.target for row in full.issues} == {
        "../output/manuscript.pdf",
        "../output/manuscript.html",
        "../output/frontmatter/gnn-model-card.json",
    }
    (products / "data.json").rename(products / "absent.json")
    broken_partial = documentation_audit(tmp_path, output=products, include_rendered=False)
    assert not broken_partial.all_pass
    assert broken_partial.issues[0].target == "../output/data.json"


def test_emptiness_research_note_links_to_public_snapshot() -> None:
    root = Path(__file__).resolve().parent.parent
    note = (root / "docs/emptiness-integration-research.md").read_text(encoding="utf-8")
    assert "thanks_for_nothing-private" not in note
    pattern = r"^\[(tfn-[^\]]+)\]:\s+(\S+)\s*$"
    definitions = dict(re.findall(pattern, note, flags=re.MULTILINE))
    commit = "ce00ab04a6d3e41c2374903728d76893331655bb"
    targets = {
        "tfn-nothingness": "src/thanks_for_nothing/nothingness.py#L72-L105",
        "tfn-loader": "src/thanks_for_nothing/specifications.py#L41-L68",
        "tfn-contract": "docs/model-contract.md",
    }
    assert set(definitions) == set(targets)
    for name, target in targets.items():
        prefix = f"https://github.com/docxology/thanks_for_nothing/blob/{commit}/"
        assert definitions[name] == prefix + target
        path, _, anchor = target.partition("#")
        local = root / path
        assert local.is_file()
        if anchor:
            start, end = (int(part) for part in anchor.removeprefix("L").split("-L"))
            line_count = len(local.read_text(encoding="utf-8").splitlines())
            assert 1 <= start <= end <= line_count
