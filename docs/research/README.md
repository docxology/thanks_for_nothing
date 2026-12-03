# Research dossiers

These dated notes record what was inspected during the October 2026 scholarship
pass. Use the [scholarship synthesis](../scholarship.md) and [source
catalog](../../data/scholarship/sources.json) for the project's current citation
and access scope.

| Question | Dossier |
| --- | --- |
| Which primary methods passages support limited claims about constructs and model evaluation? | [Targeted claim support](claim-support-20261020.md) |
| What does the inspected evidence cover for relational gratitude and first-person reports? | [Relational gratitude and first-person measurement](relational-and-first-person-20261020.md) |
| What follows from recognizing dependence or receiving a benefit in the selected traditions? | [Comparative traditions](traditions-comparison-20261020.md) |
| Which editions and passages inform the discussion of emptiness and appreciation? | [Scripture and wisdom traditions](wisdom-traditions-20261020.md) |

The dossiers preserve access limits, suggested uses and interpretive boundaries.
For example, the relational dossier records abstract access for Algoe, Haidt
and Gable, and the traditions comparison distinguishes a passage, an
interpretation and a modeled analogy. Follow the [evidence
ceilings](../evidence-ceilings.md) when relating these sources to the paper.

## Verify results and read offline

Follow the [offline verification recipe](../reproducibility.md#offline-verification-from-a-public-checkout)
for the focused documentation, inference and retained-record checks. From a
checkout with its frozen development environment provisioned, the focused
published-record authentication and practice replay test is:

```sh
uv run --offline --no-sync pytest tests/test_published_practice_replay.py
```

The test checks compressed and expanded SHA-256 digests for the three v0.11.1
records. The stock Linux reference replay regenerates the full v0.11.1 practice
record. The separate historical arithmetic control reconstructed the expanded
v0.11.0 practice record. The original producer's operating system, architecture
and math library, and full native v0.11.0 replay, remain open. [Replay
scope](../reproducibility.md#published-practice-replay) · [Issue #14](https://github.com/docxology/thanks_for_nothing/issues/14)

Read the [v0.11.1 release](https://github.com/docxology/thanks_for_nothing/releases/tag/v0.11.1)
or use the [offline manuscript recipe](../manuscript/README.md) to stage and
render the retained composition. For archive checks and separately authenticated
external inputs, follow the [release guide](../publication-handoff.md) and
[external inputs guide](../external-inputs.md).
