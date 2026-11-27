# Rendering guide

The [reproduction commands](../README.md#reproduce-the-manuscript) use a project
environment for native preparation and revision
`87704feae0a4490ef7dad9c931d268e8c30273c2` of `docxology/template` for rendering.
The source package imports template logging through the external checkout,
and preparation calls the template's manuscript injection helper.

## Inputs and build outputs

| Input | Result |
| --- | --- |
| Ordered sections under `docs/manuscript/` | Assembled Markdown and prepared source in `output/manuscript/` |
| Author-assigned ratings in `src/analysis.py` | Correspondence heatmap and `output/data/correspondence_scores.json` |
| Illuminated plates and illustrations under `assets/` and `figures/` | Generated assets and figure registry in `output/figures/` |
| Urner's transcribed geometry table and the manuscript bibliography | Resolved volume table and claim ledger in `output/data/` |
| Prepared sections, `preamble.md`, `config.yaml`, figures and bibliography | Combined PDF, combined and section HTML, and section slide decks |
| Render outputs and their inventory | Validation reports and rendered provenance under `output/reports/` |

The local assembler joins sections with blank lines. Stage 03 consumes the
prepared section tree and handles page breaks, Pandoc cross-references,
bibliography processing, and XeLaTeX. The combined build can take several
minutes because XeLaTeX processes the full-resolution plates on multiple passes.

The native analysis outputs identify the matrix values as author estimates and
the geometry values as a transcription of a cited table. Figure records give a
source location and alternative text for each manuscript image.

## Troubleshooting

- If the source package fails to import, verify the template checkout revision
  and confirm `TEMPLATE_REPO_ROOT` is exported in the preparing shell.
- If the renderer flags a missing asset, regenerate the figures and manuscript
  preparation before restarting Stage 03.
- If a reference is unresolved, check the label in the authored section or
  the citation key in `docs/manuscript/references.bib` and rebuild the prepared tree.
