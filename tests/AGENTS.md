# tests/ — the suites behind the manuscript, under the zero-mock rule

| Suite | Subject |
| --- | --- |
| `test_analysis.py` | The correspondence matrix, the correspondences themselves, citations, word counts |
| `test_figures.py` | Each figure type, and the generate-all path |
| `test_publication.py` | The actual volume table, figure metadata and author-score export |
| `test_headings.py` | The heading mapping and the update logic |
| `test_manuscript.py` | Section existence, structure, quality and cross-references |
| `test_manuscript_module.py` | `validate`, `count`, `assemble` and `write` |

## Rules

- **Zero mocks.** Root rule 5: all analysis functions use real data and computations. A test that
  fabricates the matrix or the citation corpus is testing its own fixture.
- **The manuscript's own files are the input**, so a test failure here names a real missing section, a
  broken cross-reference or a citation that the bibliography does not carry — which is the point.
- **A test counts, it does not hardcode.** Where a suite checks a total (entries, citations, sections),
  it derives the expected value from the same source the pipeline reads rather than pinning a number
  that goes stale on the next edit.
- **`test_headings.py` covers the mapping, not the files on disk**, so that a heading change is
  reviewed as a logic change.
- **These suites are what make `scripts/` safe to keep thin.** If a behaviour has no test here, it is
  not yet a capability — put it in `src/` and cover it.
- **Supply the template checkout.** Export `TEMPLATE_REPO_ROOT` using the
  [reproduction guide](../README.md#reproduce-the-manuscript). The tests exercise
  real project and figure data. Use the template stages to verify rendered outputs.
