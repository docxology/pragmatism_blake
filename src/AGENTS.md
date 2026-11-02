# AGENTS.md — `src/`

Five Python modules: the project-specific logic behind a Markdown manuscript, kept here on
purpose. The repository follows the "Standalone Project Paradigm" its architecture document
names — all project-specific logic in `src/`, all manuscript content in `manuscript/`, and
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
- `headings.py` — `HEADING_MAPPING` and the heading normalizer.

## Before running anything: these modules need a package that is not in this repository

Every module imports the host template's logging helper,
`infrastructure.core.logging.utils.get_logger`, and there is no `infrastructure/` directory
in the tracked tree. The root `README.md` says so and gives the reason: the project is meant
to live inside a shared template workspace where `infrastructure/` sits at the workspace
root. `tests/conftest.py` compensates by adding that root to `sys.path` — three directories
above the project — so the suite runs only inside that workspace. A bare clone of this
repository cannot import `src/`.

## What is declared, and what is actually enforced

`pyproject.toml` sets `pythonpath = ["src"]` and a coverage floor of 90, and the suite
imports these modules directly. There is no `.github/workflows/` — `.github/` holds
`dependabot.yml` only — so the floor is declared and not enforced by CI, and nothing runs
the tests on a push.

## Documentation that has drifted from the code

Three mechanisms are described in `docs/` that the code does not contain, all checked
2026-11-02. Assembly is said to insert `\newpage` separators (`docs/architecture.md`,
`docs/rendering.md`) while `manuscript.py` joins sections with blank lines and its own
comment explains why. Figures are said to enforce a 16pt minimum font size through
`matplotlib.findobj()` (`docs/figures.md`, `docs/methodology.md`) while `figures.py`
contains no `findobj` and uses smaller sizes. `docs/architecture.md` names
`build_genealogy_graph()` where the function is `_build_genealogy_graph`, and its directory
listing omits `__init__.py` and `headings.py`. The modules are the description of record;
the documents are the intent.

## What this guide does not know

Whether the modules import or the tests pass here: the host `infrastructure/` package is
absent and nothing was executed. Whether the documented `\newpage`, font-floor and
figure-name claims were ever true at an earlier revision — history beyond the current tree
was not examined. What the rest of the workspace contains, including `run.sh`,
`scripts/execute_pipeline.py` and the pipeline the documents describe.

6 tracked files in this folder as of 2026-11-02 (5 before this guide was added).
