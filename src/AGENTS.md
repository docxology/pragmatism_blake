# AGENTS.md — `src/`

Project Python modules: the project-specific logic behind a Markdown manuscript, kept here on
purpose. The repository follows the "Standalone Project Paradigm" its architecture document
names — all project-specific logic in `src/`, all manuscript content in `docs/manuscript/`, and
rendering and validation delegated to a shared `infrastructure/` layer that lives outside
this repository. Scripts under `scripts/` are thin orchestrators that call these modules;
`tests/` calls them too.

## The modules, in the order they make sense

- `__init__.py` — the package docstring and the public re-exports, plus a `__version__` the
  file itself asks to be kept in sync with `pyproject.toml`.
- `manuscript.py` — the `SECTIONS` order, section validation, assembly and output. This is
  the canonical statement of what the manuscript is made of.
- `analysis.py` — theme lists, the correspondence matrix, Pandoc citation counting and word
  counts.
- `figures.py` — four figure generators plus the mosaic pipeline; by far the largest module
  here.
- `publication.py` — source-bound manuscript values, figure metadata, and renderer evidence.
- `headings.py` — `HEADING_MAPPING` and the heading normalizer.

## Setup and tests

The package imports template logging and reads `TEMPLATE_REPO_ROOT` when a
pinned external checkout is supplied. Follow the
[reproduction instructions](../README.md#reproduce-the-manuscript) to install
and test it. `pyproject.toml` declares a 90 percent source coverage floor.
The repository currently carries dependency automation in `.github/`.
