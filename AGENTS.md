# Pragmatism & Blake — Agent Documentation

**This is an active project** in the `projects/` directory.

**This repository is a member of the host template workspace, not a standalone
project — the difference is load-bearing, and it is stated here so nobody has
to rediscover it from a collection error.**

## Where this repository is not standalone

`src/analysis.py`, `src/figures.py`, `src/headings.py` and `src/manuscript.py`
all import the host template's logging helper:

```python
from infrastructure.core.logging.utils import get_logger
```

`infrastructure/` belongs to the host template workspace and is **not part of
this repository**; `README.md` records the same requirement, and
`docs/architecture.md` describes it as the Standalone Project Paradigm. The
consequence is concrete and worth stating plainly:

- **Every test module imports `src/`, so in a checkout that contains this
  repository alone the suite cannot even be collected** — all five modules fail
  with `ModuleNotFoundError: No module named 'infrastructure'`, and zero tests
  execute.
- That is the design, not a defect to repair by editing tests. Running the
  suite requires the co-operating layer on the import path (the host workspace
  root, or `PYTHONPATH` pointing at it).
- **Vendoring `infrastructure/` into this repository is not the answer**: the
  layer is shared by the whole workspace and copying it here would fork it and
  then let the copy drift.

So the rules that follow in this file describe a repository whose gate runs in
its host workspace. A change made in a bare checkout can be verified by reading
the diff and by running whatever of the pipeline does not cross the boundary —
say which, rather than reporting a suite result that did not happen.

## Overview

An interdisciplinary manuscript project synthesizing William Blake's visionary epistemology with American Pragmatism (Peirce, James, Dewey, Rorty, Brandom, Putnam), using Active Inference as a formal convergence point.

## Directory Structure

```
pragmatism_blake/
├── manuscript/             # 17 modular manuscript sections
│   ├── 00_abstract.md
│   ├── 01_introduction.md
│   ├── 02a_anti_lockean_revolution.md
│   ├── 02b_fourfold_vision.md
│   ├── 02c_four_zoas.md
│   ├── 02d_doors_of_perception.md
│   ├── 02e_illuminated_method.md
│   ├── 03_pragmatism_foundations.md
│   ├── 04a_convergence_inquiry.md
│   ├── 04b_truth_imagination.md
│   ├── 04c_experience_perception.md
│   ├── 04d_social_selves.md
│   ├── 04e_neopragmatism_blake.md
│   ├── 04f_synergetics_operationalism.md
│   ├── 05_active_inference_bridge.md
│   ├── 06_conclusion.md
│   ├── 07_america_prophecy_text.md
│   ├── config.yaml
│   ├── preamble.md
│   └── references.bib
├── scripts/
│   ├── build_manuscript.py   # Manuscript assembly
│   ├── generate_figures.py   # Publication figure generation
│   └── update_headings.py    # Heading consistency enforcement
├── src/
│   ├── __init__.py
│   ├── analysis.py           # Correspondence matrix, citation counting
│   ├── figures.py            # All figure generation (heatmap, genealogy, triad, mosaic)
│   ├── headings.py           # Heading update logic
│   └── manuscript.py         # SECTIONS list, assembly, validation
├── tests/
│   ├── test_analysis.py      # 30 tests: matrix, correspondences, citations, words
│   ├── test_figures.py       # 9 tests: each figure type + generate_all
│   ├── test_headings.py      # 7 tests: heading mapping and update logic
│   ├── test_manuscript.py    # 60 tests: existence, structure, quality, cross-refs
│   └── test_manuscript_module.py  # 12 tests: validate, count, assemble, write
├── docs/                     # Project documentation
├── assets/                   # Static resources (illuminated plates)
├── figures/                  # Committed illustration plates (PNG)
├── output/                   # Pipeline outputs (PDF, assembled markdown, figures/, logs)
├── pyproject.toml
├── README.md
└── AGENTS.md
```

## Protocol for AI Agents

1. **Manuscript sections are modular** — each file is self-contained with proper headers and cross-references
2. **References use Pandoc citation format** (`[@key]`) with BibTeX entries in `references.bib` (122 entries, 76 cited)
3. **Blake quotations are verified** — sourced from Erdman's *Complete Poetry and Prose* with plate/page numbers
4. **Pragmatism citations** follow the 76-citation corpus spanning Peirce, James, Dewey, Rorty, Brandom, and Putnam
5. **No mocks** — all analysis functions use real data and computations (Zero-Mock Policy)

## Key Intellectual Themes

| Theme | Blake | Pragmatism | Active Inference |
|-------|-------|------------|-----------------|
| Anti-Spectator | "Cleanse the Doors" | Dewey's transactionalism | Perception-Action loop |
| Fallibilism | Fourfold Vision | Peirce's contrite fallibilism | Model updating |
| Imagination | "Human Existence itself" | James's Will to Believe | Generative model |
| Community | Building Jerusalem | Community of Inquirers | Shared generative models |
| System-Making | "I must Create a System" | Rorty's vocabularies | Free energy minimization |
