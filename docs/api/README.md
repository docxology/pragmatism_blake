# Pragmatism–Blake interfaces

The project exposes Python helpers from the checkout and hands generated files
to the pinned Template renderer. The [root setup](../../README.md#reproduce-the-manuscript)
covers the Python environment and external Template checkout. The analysis,
figures, headings, and manuscript modules use Template logging, so importing
[`src`](../../src/__init__.py) requires that shared layer. A nonempty
`TEMPLATE_REPO_ROOT` adds the supplied checkout to Python's search path.

## Python exports

The export list in [`src/__init__.py`](../../src/__init__.py) is the source
for the package-level names. The modules below own behavior and signatures.

| Surface | Contract |
| --- | --- |
| [Correspondence](../../src/analysis.py) | `BLAKE_THEMES`, `PRAGMATISM_THEMES`, and `AIF_THEMES` provide the ordered theme labels. `get_correspondence_matrix()` returns a copy of the author-assigned Blake–Pragmatism ratings. `get_diagonal_correspondences()` returns theme pairs with their diagonal scores. `get_strongest_correspondence(blake_theme)` returns the highest-ranked Pragmatism theme and score for the named Blake theme and raises `ValueError` for an unknown name. |
| [Citations](../../src/analysis.py) | `count_pandoc_citations` counts occurrences per key in text (grouped and author-suppressed forms included). `get_unique_citations` returns a set from text and `get_all_citation_keys` collects keys across a manuscript directory. `count_citations_by_section` reports distinct-key counts by section filename. The directory scans use the canonical sections in `src/sections.py`, ignoring non-section Markdown such as `README.md`, `AGENTS.md`, and `preamble.md`. `validate_citations_against_bib` returns the sets of missing and unused keys, in that order. The default bibliography is `references.bib` in the supplied manuscript directory. A missing bibliography supplies an empty key set. |
| [Word counts](../../src/analysis.py) | `count_words` counts words in Markdown text. `word_counts_by_section` returns counts by filename for the canonical manuscript sections, ignoring non-section Markdown. `total_word_count` sums those counts. |
| [Manuscript assembly](../../src/manuscript.py) | `SECTIONS` governs order. `validate_sections(manuscript_dir)` returns ordered paths, raising `FileNotFoundError` for a missing file and `ValueError` for a zero-byte file. `assemble_manuscript(section_paths)` returns Markdown and `write_output(manuscript, output_dir)` writes and returns the path to `assembled_manuscript.md`. `count_citations` counts distinct citation keys, while `count_figures` and `count_tables` count Markdown image references and table blocks. |
| [Figures](../../src/figures.py) | `generate_genealogy_pedigree`, `generate_correspondence_heatmap`, and `generate_triadic_bridge` take an output directory and return the new PNG path. `generate_mosaic` can return `None` when the required plate inputs are unavailable. `generate_all_figures` returns generated paths and, with a project root, includes the destinations of source PNGs staged from its `figures/` directory. See the [figure guide](../figures.md) for asset custody. |
| [Headings](../../src/headings.py) | `update_headings(target_dir)` updates the first matching heading in each mapped source file in place. |

## Commands and files

| Entry point | Input and output |
| --- | --- |
| [`scripts/build_manuscript.py`](../../scripts/build_manuscript.py) | Validates the ordered sections, substitutes the transcribed volume table, and writes `output/assembled_manuscript.md`. |
| [`scripts/generate_figures.py`](../../scripts/generate_figures.py) | Runs native figure generation and stages source PNGs under `output/figures/`. |
| [`scripts/prepare_render.py`](../../scripts/prepare_render.py) | Calls [`src.publication.prepare_publication`](../../src/publication.py) after figures are staged, then prepares `output/manuscript/` through Template's manuscript injection helper. |
| [`scripts/update_headings.py`](../../scripts/update_headings.py) | Accepts `--dir`, defaulting to `docs/manuscript/`, and rewrites matching headings in the selected directory. |

`prepare_publication(project_root)` verifies that referenced images and
their source files exist and checks that the authored references cover the
expected figure set. It writes `output/figures/figure_registry.json` and
three files under `output/data/`: `manuscript_variables.json`,
`pragmatism_claim_ledger.json`, and `correspondence_scores.json`. Its
return value is the variable map that prepares the resolved manuscript.
The claim ledger identifies transcribed values and bibliographic years.
The correspondence data labels its ratings as author estimates. The
[rendering guide](../rendering.md) owns the downstream PDF, HTML, slides,
validation, and provenance paths.
