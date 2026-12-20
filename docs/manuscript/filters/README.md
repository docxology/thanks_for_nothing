# Native Pandoc filter

[formalisms.lua](formalisms.lua) is passed to Pandoc by the
[native publication renderer](../../../src/thanks_for_nothing/reporting.py)
for both PDF and HTML. It gives labelled display equations and figures their
rendered numbering and resolves their internal references. The LaTeX path
also controls figure size and compact-table placement.

Use the [production guide](../../manuscript-production.md) for the native
identifier and layout contracts. The [retained reader recipe](../README.md#render-the-reproduction-edition)
uses its own projection of the sealed source and the pinned Template renderer.
