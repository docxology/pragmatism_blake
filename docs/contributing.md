# Contributing Guide

## Project Standards

This project follows the **template infrastructure** conventions. All contributions must pass the full test suite (118 tests, zero failures, zero mocks).

---

## Adding or Editing Manuscript Content

### Editing an Existing Section

1. Edit the markdown file directly in `docs/manuscript/`
2. Follow the [Citation Standards](citation_standards.md) — especially the Erdman dual-citation convention for Blake quotes
3. Run tests: `python -m pytest tests/ -v`
4. All tests must pass before committing

### Adding a New Section

1. Create the markdown file in `docs/manuscript/` with a descriptive name following the numbering convention
2. Add a `# Heading {#sec:label}` as the first line
3. Add the filename to the `SECTIONS` list in `src/manuscript.py` (in correct order)
4. Add the filename to the `EXPECTED_SECTIONS` list in `tests/test_manuscript.py` (mirrors `SECTIONS` from `src/manuscript.py`)
5. Add a heading mapping to `HEADING_MAPPING` in `src/headings.py`
6. Update the mermaid diagram in `docs/architecture.md`
7. Run: `python -m pytest tests/ -v`

### Splitting a Section

When a section grows too large, split it into sub-files (e.g., `02_blake.md` → `02a`, `02b`, ...):

1. Create the new sub-files
2. Update `SECTIONS` in `src/manuscript.py`
3. Update `EXPECTED_SECTIONS` in `tests/test_manuscript.py`
4. Update `HEADING_MAPPING` in `src/headings.py`
5. Delete the original file
6. Update `docs/architecture.md` diagram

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
6. Document in `docs/figures.md`

---

## Code Standards

### Thin Orchestration

Scripts in `scripts/` are **thin orchestrators**: they call functions from `src/` modules and handle only CLI parsing, logging setup, and error reporting. No business logic in scripts.

### Source Modules

All business logic lives in `src/`:

- `analysis.py` — correspondence matrix, citation counting, word counting
- `figures.py` — all figure generation
- `manuscript.py` — section list, assembly, validation

### Testing

- **Zero-Mock Policy**: No mocks, fakes, or stubs. Every test exercises real code.
- **Coverage**: Project tests require ≥90% line coverage
- All 118 tests must pass: `python -m pytest tests/ -v`

---

## Pipeline

From the host template workspace (this repository is the extracted project
directory, so `run.sh` is not present in it), run:

```bash
bash ../../run.sh --pipeline --project pragmatism_blake
```

Or individual stages from the interactive menu (`bash ../../run.sh`):

- **1**: Tests
- **3**: Render PDF
- **4**: Validate
- **7**: Core pipeline (no LLM)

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
