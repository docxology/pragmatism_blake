# Contributing Guide

## Project Standards

This project follows the **template infrastructure** conventions. All contributions must pass the full test suite with zero failures and zero mocks.

---

## Adding or Editing Manuscript Content

### Editing an Existing Section

1. Edit the markdown file directly in `docs/manuscript/`
2. Follow the [Citation Standards](citation_standards.md) — especially the Erdman dual-citation convention for Blake quotes
3. Run the [locked project tests](#testing).
4. All tests must pass before committing

### Adding a New Section

1. Create the markdown file in `docs/manuscript/` with a descriptive name following the numbering convention
2. Add a `# Heading {#sec:label}` as the first line
3. Add the filename to the `SECTIONS` list in `src/sections.py` (in correct order)
4. Add a heading mapping to `HEADING_MAPPING` in `src/headings.py`
5. Update the mermaid diagram in `docs/architecture.md`
6. Run the [locked project tests](#testing).

The test suite imports `SECTIONS` directly, so there is no separate expected-sections list to maintain.

### Splitting a Section

When a section grows too large, split it into sub-files (e.g., `02_blake.md` → `02a`, `02b`, ...):

1. Create the new sub-files
2. Update `SECTIONS` in `src/sections.py`
3. Update `HEADING_MAPPING` in `src/headings.py`
4. Delete the original file
5. Update `docs/architecture.md` diagram

---

## Adding References

1. Add the BibTeX entry to `docs/manuscript/references.bib`
2. Follow the existing formatting conventions (see similar entries)
3. Use the citation key in manuscript text: `[@keyname]`
4. If adding a Blake primary source, also update `docs/bibliography.md`

---

## Adding Figures

1. Add the generator function to `src/figures.py`
2. Follow the existing pattern: function signature, docstring, 16pt font floor
3. Register in `generate_all_figures()` at the bottom of the file
4. Add a test in `tests/test_figures.py`
5. Reference in manuscript: `![Caption](figures/filename.png){#fig:label}`
6. Add the source path and alternative text to `FIGURE_SOURCES` in [`src/publication.py`](../src/publication.py)
7. Document in `docs/figures.md`

---

## Code Standards

### Thin Orchestration

Scripts in `scripts/` are **thin orchestrators**: they call functions from `src/` modules and handle only CLI parsing, logging setup, and error reporting. No business logic in scripts.

### Source Modules

All business logic lives in `src/`:

- `analysis.py` — correspondence matrix, citation analysis, word counting
- `figures.py` — all figure generation
- `headings.py` — heading consistency updates
- `manuscript.py` — manuscript assembly and validation
- `publication.py` — publication preparation and provenance outputs
- `sections.py` — canonical ordering of manuscript sections

### Testing

- **Zero-Mock Policy**: No mocks, fakes, or stubs. Every test exercises real code.
- **Coverage**: Project tests require at least 90% combined line and branch coverage.
- Follow the [reproduction guide](../README.md#reproduce-the-manuscript) to
  prepare the locked environment and run the complete test suite.

---

## Pipeline

Follow the [pinned Template workflow](../README.md#reproduce-the-manuscript)
from a standalone checkout. Prepare the project, register it as
`working/pragmatism_blake`, then run Template Stage 03 and Stage 04 from the
pinned Template checkout.

---

## Documentation

When making significant changes, update the relevant docs in `docs/`:

| Doc | Update when... |
|-----|---------------|
| `architecture.md` | Adding/removing sections, scripts, or modules |
| `methodology.md` | Changing scholarly approach or quality standards |
| `bibliography.md` | Adding major new reference sources |
| `america_guide.md` | Adding new *America* passages to the manuscript |
| `figures.md` | Adding or modifying figures |
| `citation_standards.md` | Changing citation conventions |
| `rendering.md` | Changing build pipeline or LaTeX config |
| `correspondence_matrix.md` | Modifying the correspondence matrix |
