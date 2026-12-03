# Working on the Thanks for Nothing manuscript

- Follow the documentation instructions. Edit the main text, supplement,
  captions, bibliography, and publication metadata in their owning source files.
  [Documentation instructions](../AGENTS.md) · [Main text](manuscript.md) · [Supplement](supplement.md) · [Captions](captions.yaml) · [Bibliography](references.bib) · [Metadata](metadata.yaml)
- Bind changing numerical claims to their producer tokens and preserve stable
  section, equation, figure, and citation targets. Follow the editorial rebuild
  procedure when authored inputs change, and retain the previous products and
  numerical receipt. [Manuscript values](../manuscript-values.md) · [Editorial rebuild](../manuscript-production.md#qualification-and-delivery)
- For the retained reader, use the pinned Template recipe with Python 3.14.
  Template's render stage invokes `scripts/z_generate_manuscript_variables.py`
  to verify the sealed composition and figures before preparing the isolated
  reader inputs. [Pinned reader recipe](README.md#render-the-reproduction-edition) · [Staging hook](../../scripts/z_generate_manuscript_variables.py)
- Inspect the actual PDF and HTML for figures, citations, equation links, and
  layout. Record the source and rendered bytes for the revision you checked.
  [Editorial qualification](../reproducibility.md#requalify-an-editorial-revision)
