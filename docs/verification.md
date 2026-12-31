# Verification — thanks_for_nothing

Run these checks from a clean checkout:

```bash
python -m pytest -q
```

| Surface | Verified by |
| --- | --- |
| Tests | `python -m pytest -q` |
| Manuscript sources | files listed in `docs/manuscript/config.yaml` exist, are non-empty, and contain no unresolved placeholders |
| Documentation | `docs/` pages and local links resolve |
| Software and reproduction reader | `0.11.1` in `pyproject.toml`, `CITATION.cff`, `codemeta.json` and [reader configuration](manuscript/config.yaml) |
| Original publication | `0.11.0` in the [native manuscript metadata](manuscript/metadata.yaml) and [combined archive record](../.zenodo.json) |
| Licensing | [MIT](../LICENSE) for the original software listed in CodeMeta and [CC BY 4.0](../LICENSE-PAPER.md) for the paper and original figures |

The [generated research summary](../output/reports/research_summary.md) reads
the native manuscript version. Its Version row identifies the original
publication. The cover labels the software used for this reproduction.
[Manuscript status](manuscript/MANUSCRIPT_STATUS.md) records both editions.
Run `python -m pytest -q tests/test_metadata_consistency.py` to check these
distinctions in the prepared development environment.

## Expected results

Tests pass and the repository satisfies the required checks of
`docs/repository-standard.md`. Record exact command output when changing
results, figures, or manuscript claims.
