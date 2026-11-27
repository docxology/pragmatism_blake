# scripts/ — thin orchestrators over `src/`

| Script | What it does |
| --- | --- |
| `build_manuscript.py` | Assembles the manuscript from its modular sections |
| `generate_figures.py` | Generates the publication figures |
| `prepare_render.py` | Writes the prepared manuscript and publication registries from the generated figures and native data |
| `update_headings.py` | Enforces heading consistency across the sections |

## Rules

- **Thin orchestrators only.** Argument parsing, the path bootstrap and delegation to
  `src/analysis.py`, `src/figures.py`, `src/headings.py` and `src/manuscript.py`. Business, analysis
  and figure logic belongs in `src/`, where the tests can reach it.
- **A script must stay behaviour-identical to the `src/` entrypoint it calls.** New capability goes
  into `src/` first and is then delegated here; it does not begin in a script.
- **`update_headings.py` rewrites section headings.** Run it as a deliberate act and read
  `git diff` afterwards; a heading change is a manuscript change, not housekeeping.
- **The assembled manuscript is an output.** Regenerate it; never hand-edit the built file to fix
  something that belongs in a section under `docs/manuscript/`.
- **`output/` is disposable.** Change a generator, not a file under `output/`.
- Run scripts through the project environment (`uv run python scripts/…`), never a bare `python`.
