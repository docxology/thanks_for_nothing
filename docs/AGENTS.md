# Working on Thanks for Nothing documentation

- Start with the repository instructions and the documentation map. Cite the
  generated research summary for executed settings, counts, and producer choices.
  [Repository instructions](../AGENTS.md) · [Documentation map](README.md) · [Research summary](../output/reports/research_summary.md)
- Distinguish source reconstruction, corrected experiments, and the
  appreciation–inquiry model. State finite-model results within their declared
  assumptions and use the evidence ceilings when discussing human outcomes.
  [Model contract](model-contract.md) · [Evidence ceilings](evidence-ceilings.md)
- Use the frozen Python 3.14 development environment. In the prepared checkout,
  run `uv run --offline --no-sync pytest tests/test_documentation.py` for focused
  documentation tests. Check the changed checkout with the native documentation
  audit and link each maintained top-level guide from the documentation map.
  [Offline verification](reproducibility.md#offline-verification-from-a-public-checkout) · [Documentation audit](../src/thanks_for_nothing/documentation.py)
- The native source receipt includes Markdown under `docs/`. Record the source
  for current checks and keep release receipts with the tagged inputs they bind.
  [Source custody](../src/thanks_for_nothing/custody.py) · [Editorial qualification](reproducibility.md#requalify-an-editorial-revision)
