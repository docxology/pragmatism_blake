# Rendering guide

The [reproduction commands](../README.md#reproduce-the-manuscript) use a project
environment for native preparation and revision
`87704feae0a4490ef7dad9c931d268e8c30273c2` of `docxology/template` for rendering.
The source package imports template logging through the external checkout,
and preparation calls the template's manuscript injection helper.

## Inputs and build outputs

| Input | Result |
| --- | --- |
| Ordered sections under `docs/manuscript/` | Standalone assembly at `output/assembled_manuscript.md` and prepared sections in `output/manuscript/` |
| Author-assigned ratings in `src/analysis.py` | Correspondence heatmap and `output/data/correspondence_scores.json` |
| Illuminated plates and illustrations under `assets/` and `figures/` | Generated assets and figure registry in `output/figures/` |
| Urner's transcribed geometry table in `assets/synergetics_volumes.csv` and the manuscript bibliography | Resolved volume table in the prepared sections and `output/data/pragmatism_claim_ledger.json` |
| Prepared sections, `preamble.md`, `config.yaml`, figures and bibliography | `output/pdf/pragmatism_blake_combined.pdf`, the combined reader at `output/web/index.html`, section HTML in `output/web/`, and slide decks in `output/slides/` |
| Render outputs and their inventory | Validation reports and rendered provenance under `output/reports/` |

The local assembler joins sections with blank lines. Stage 03 consumes the
prepared section tree and handles page breaks, Pandoc cross-references,
bibliography processing, and XeLaTeX. The combined build can take several
minutes because XeLaTeX processes the full-resolution plates on multiple passes.

Follow the [citation standards](citation_standards.md) when adding locators
and cross-references. Review both the combined PDF and the section HTML
after the render completes.

The native analysis outputs identify the matrix values as author estimates and
the geometry values as a transcription of a cited table. Figure records give a
source location and alternative text for each manuscript image.

The pinned renderer builds the PDF title page from the [publication settings](manuscript/config.yaml). Keep `paper.subtitle` in plain text. `paper.cover.image` names the tracked illuminated title plate, and `paper.cover.alt` describes the image.

## Publication versions

| Zenodo record | Deposit date | DOI |
| --- | --- | --- |
| First archived version (v1) | March 5, 2026 | [10.5281/zenodo.18807971](https://doi.org/10.5281/zenodo.18807971) |
| March 12 archived version (v2) | March 12, 2026 | [10.5281/zenodo.18984939](https://doi.org/10.5281/zenodo.18984939) |
| Concept record for all versions | | [10.5281/zenodo.18807970](https://doi.org/10.5281/zenodo.18807970) |

Cite the version-specific record for the deposit you used. [CITATION.cff](../CITATION.cff)
points to v2. Use the concept DOI when referring to the publication across versions.

Both deposited PDFs print the v1 DOI on their title pages, including the PDF
in the March 12 deposit. The unreleased source edition keeps these identifiers
under `paper_archive` in the [configuration](manuscript/config.yaml). It has no
assigned DOI. The date on a local build comes from XeLaTeX when `paper.date`
is empty. Use the deposit date in the table when citing an archived version.

## Troubleshooting

- If the source package fails to import, verify the template checkout revision
  and confirm `TEMPLATE_REPO_ROOT` is exported in the preparing shell.
- If the renderer flags a missing asset, regenerate the figures and manuscript
  preparation before restarting Stage 03.
- If a reference is unresolved, check the label in the authored section or
  the citation key in `docs/manuscript/references.bib` and rebuild the prepared tree.
