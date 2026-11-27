# Architecture

## Overview

**Before Pragmatism Had a Name** is a scholarly manuscript arguing that William Blake's visionary epistemology and American Pragmatism share deep structural convergences, formalized through the Active Inference framework. The project lives within the `template` multi-project research infrastructure and follows the **Standalone Project Paradigm**: all project-specific logic in `src/`, all manuscript content in `docs/manuscript/`, and rendering/validation delegated to the shared `infrastructure/` layer.

---

## Directory Layout

```
pragmatism_blake/
├── docs/manuscript/              # Markdown sections + config
│   ├── config.yaml          # Paper metadata, authors, keywords, LLM settings
│   ├── preamble.md          # LaTeX preamble (title page, packages, geometry)
│   ├── references.bib       # BibTeX bibliography
│   ├── 00_abstract.md
│   ├── 01_introduction.md
│   ├── 02a–02e_*.md         # Blake's Epistemology (5 sub-chapters)
│   ├── 03_pragmatism_foundations.md
│   ├── 04a–04f_*.md         # Six Convergence Dimensions
│   ├── 05_active_inference_bridge.md
│   ├── 06_conclusion.md
│   └── 07_america_prophecy_text.md   # Full plaintext of the poem
├── src/                     # Python source modules
│   ├── analysis.py          # Correspondence matrix, citation counting, word counts
│   ├── figures.py           # All figure generation (heatmap, genealogy, triad, mosaic)
│   └── manuscript.py        # SECTIONS list, assembly, validation helpers
├── scripts/                 # Thin orchestrator scripts
│   ├── build_manuscript.py  # Assembles sections → output/assembled_manuscript.md
│   ├── generate_figures.py  # Generates all figures → figures/
│   └── update_headings.py   # Enforces consistent heading numbering
├── tests/
│   ├── test_analysis.py     # 32 tests: matrix, correspondences, citations, words
│   ├── test_figures.py      # 9 tests: each figure type + generate_all
│   ├── test_headings.py     # 7 tests: heading mapping and update logic
│   ├── test_manuscript.py   # 60 tests: existence, structure, quality, cross-refs
│   └── test_manuscript_module.py  # 12 tests: validate, count, assemble, write
├── assets/                  # Static resources
│   ├── america_blake_plaintext.md   # Source text of America a Prophecy
│   └── america_pages/       # Individual PNG plates from the illuminated book
├── figures/                 # Generated figure outputs (PNG)
├── output/                  # Pipeline outputs (PDF, logs, data)
├── docs/                    # This documentation
├── pyproject.toml           # Package config, dependencies, pytest settings
└── AGENTS.md                # AI agent instructions
```

---

## Manuscript Structure

The manuscript is composed of **17 markdown sections**, assembled in order by `src/manuscript.py`:

```mermaid
graph TD
    subgraph "Manuscript Flow"
        A["00 Abstract"] --> B["01 Introduction"]

        subgraph "§2 Blake's Epistemology"
            B --> C1["02a Anti-Lockean Revolution"]
            C1 --> C2["02b Fourfold Vision"]
            C2 --> C3["02c Four Zoas"]
            C3 --> C4["02d Doors of Perception"]
            C4 --> C5["02e Illuminated Method"]
        end

        B --> D["03 Pragmatism Foundations"]

        subgraph "§4 Six Convergences"
            C5 --> E["04a Active Inquiry"]
            D --> E
            E --> F["04b Truth as Process"]
            F --> G["04c Experience as Transaction"]
            G --> H["04d Social Selves"]
            H --> I["04e Anti-Representationalism"]
            I --> I2["04f Synergetics & Operationalism"]
        end

        I2 --> J["05 Active Inference Bridge"]
        J --> K["06 Conclusion"]
        K --> M["07 America Text"]
    end
```

### Section Groups

| Group | Sections | Purpose |
|-------|----------|---------|
| **Front Matter** | 00, 01 | Abstract, thesis statement, *America* as primary text |
| **Blake Background** | 02a–02e | Five focused sub-chapters on Blake's epistemology, all grounded in *America a Prophecy* |
| **Pragmatism Background** | 03 | Peirce through Brandom, informed by Menand/Misak/Bernstein |
| **Convergences** | 04a–04f | Six structural correspondence dimensions, each with Blake/Pragmatism/Active Inference triad |
| **Formal Bridge** | 05 | Active Inference as mathematical unification |
| **Back Matter** | 06, 07 | Conclusion, full *America* plaintext (bibliography auto-generated from `references.bib`) |

---

## Source Modules

### `src/analysis.py`

- `get_correspondence_matrix()` → 9×9 numpy array of Blake↔Pragmatism correspondence strengths
- `get_diagonal_correspondences()` → 9 tuples of (Blake theme, Pragmatism theme, strength)
- `get_strongest_correspondence(theme)` → best match for a given Blake theme
- `count_pandoc_citations(text)` / `get_unique_citations(text)` → Pandoc `[@key]` citation counting
- `count_words(text)` → markdown-aware word counting

### `src/figures.py`

- `generate_correspondence_heatmap()` → dendrogram-clustered heatmap (Fig. 2)
- `build_genealogy_graph()` / `generate_genealogy_pedigree()` → intellectual genealogy (Fig. 3)
- `generate_triadic_bridge()` → Blake↔Pragmatism↔Active Inference bridge diagram (Fig. 5)
- `generate_mosaic()` → composite of *America* illuminated pages (Fig. 7)

### `src/manuscript.py`

- `SECTIONS` list → canonical ordering of all 17 manuscript files
- `validate_sections()` → checks existence and non-emptiness
- `count_citations()` / `count_figures()` / `count_tables()` → content metrics
- `assemble_manuscript()` → concatenates sections with separators
- `write_output()` → writes assembled markdown to disk

---

## Build and rendering pipeline

The source assembler joins the ordered sections with blank lines. Native
preparation binds the geometry table and actual figures to the prepared
manuscript, and the pinned renderer consumes that staged tree. Stage 03
produces PDF, HTML, and section slide decks. Stage 04 validates their structure,
evidence and provenance. See the [rendering guide](rendering.md) for output paths.

## Testing Architecture

The native suites cover these areas.

| Test file | What it validates |
| --- | --- |
| `test_analysis.py` | Matrix shape/values, correspondences, Pandoc citation counting, word counting |
| `test_figures.py` | Each figure generates without error; `generate_all` orchestration |
| `test_headings.py` | Heading mapping consistency, section-heading alignment |
| `test_manuscript.py` | Section existence, non-emptiness, H1 headers, word count >10k, bibliography entries ≥40, key thinkers mentioned |
| `test_manuscript_module.py` | `validate_sections`, `count_words`, `count_citations`, `count_figures`, `count_tables`, `assemble_manuscript`, `write_output` |

| `test_publication.py` | Source-bound geometry, figure registry, and matrix export |

All tests enforce the **Zero-Mock Policy**: no mocks, fakes, or stubs. Every test exercises real code against real data.

---

## Design Principles

1. **Modularity**: Each manuscript section is a self-contained markdown file with its own `{#sec:label}`
2. **Structural Correspondence**: Blake's epistemology (02a–02e) maps five focused sub-chapters; the six convergence chapters (04a–04f) map the six synthesis dimensions
3. **Source attribution**: The bibliography records the editions and sources used in the text
4. **Computational Support**: Analysis utilities in `src/` provide real data for figures and validation
5. **Thin Orchestration**: Scripts delegate to `src/` modules; no business logic in scripts
6. **Standalone Project**: All project-specific code lives under `projects/pragmatism_blake/`; infrastructure is shared
