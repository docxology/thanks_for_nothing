# Command and artifact interfaces

The installed `thanks-for-nothing` command is declared in
[pyproject.toml](../../pyproject.toml) and implemented in
[`thanks_for_nothing.cli`](../../src/thanks_for_nothing/cli.py). Use the
[public-checkout verification guide](../reproducibility.md#offline-verification-from-a-public-checkout)
for the bounded reader and test path. Full research generation requires the
inputs described in the [reproducibility guide](../reproducibility.md).

## Command-line entry points

| Command | Inputs and effect |
| --- | --- |
| `thanks-for-nothing run` | Runs the declared research and publication pipeline into the selected output directory. Rendering and companion notebook execution default to enabled. `--no-render` and `--no-notebook` control those stages independently. `--replicates` overrides agents per stratum for a development run and accepts integers of at least two. |
| `thanks-for-nothing validate` | Checks an existing output directory. `--require-render` is enabled by default and also controls whether notebook products are required by this command. It writes `reports/validation.json` before enforcing the returned gates. |

For either command, `--root` defaults to the current working directory.
`--output` defaults to `output/` under that root. Both paths are resolved
before dispatch. `--specification-dir` selects an explicit GNN declaration
directory. The generator admits and preserves the declarations under the
chosen output directory before execution. See the
[model declaration contract](../model-contract.md) for the loader and
numerical interfaces, and use separate output directories for experiments.

## Python and artifact boundaries

| Interface | Contract |
| --- | --- |
| [`run_pipeline(root, output, ...)`](../../src/thanks_for_nothing/pipeline.py) | Generates records and publication products, checks that the source receipt stayed fixed, writes the artifact inventory and validation report, and returns a `ValidationReport` after enforcing its gates. |
| [`validate_project(root, output, ...)`](../../src/thanks_for_nothing/validation.py) | Returns a `ValidationReport` about on-disk artifacts. Library callers can set `require_render` and `require_notebook` independently. Leaving `require_notebook` unset makes it follow `require_render`. |
| [`require_valid(report)`](../../src/thanks_for_nothing/validation.py) | Raises `ContractError` when the report contains failed gates. |
| [`inventory(output)`](../../src/thanks_for_nothing/artifacts.py) | Builds the byte inventory and excludes the two self-referential report files, `artifact_manifest.json` and `validation.json`. |

See [artifact inspection](../reproducibility.md#inspect-the-actual-outputs) for
the produced records and [editorial qualification](../reproducibility.md#requalify-an-editorial-revision)
for source receipt and publication-product custody.
