# tests/ — the five suites behind the manuscript, under the zero-mock rule

| Suite | Subject |
| --- | --- |
| `test_analysis.py` | The correspondence matrix, the correspondences themselves, citations, word counts |
| `test_figures.py` | Each figure type, and the generate-all path |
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
- **The suite requires the host workspace, and cannot run in a bare checkout.** Every test module
  imports `src/`, and `src/` imports `infrastructure.core.logging.utils.get_logger`, which lives
  outside this repository (see the membership section of `../AGENTS.md`). Here, all five modules fail
  at collection with `ModuleNotFoundError: No module named 'infrastructure'` and **zero tests
  execute**. That is by design: do not "fix" it by editing tests or by vendoring the layer, and never
  report a suite result you did not obtain — say which checks crossed the boundary and which did not.
