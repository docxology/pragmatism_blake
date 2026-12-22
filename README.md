# William Blake and American Pragmatism

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18807970.svg)](https://doi.org/10.5281/zenodo.18807970)

**Published paper:** *Before Pragmatism Had a Name: Blake's* America a Prophecy
*Anticipates American Anticipatory Epistemology* (2026-03-12),
[10.5281/zenodo.18984939](https://doi.org/10.5281/zenodo.18984939); all versions:
[10.5281/zenodo.18807970](https://doi.org/10.5281/zenodo.18807970). Read it online at
[danielarifriedman.com/papers/2026_BeforePragmatism](https://danielarifriedman.com/papers/2026_BeforePragmatism/).
This repository holds the source that builds the paper. It was created after
that version was published, so its text may differ from the published record. See [CITATION.cff](CITATION.cff) to cite it.
License: [CC BY 4.0](LICENSE).

A comprehensive interdisciplinary manuscript exploring the structural affinities between William Blake's visionary epistemology and American Pragmatism, with Active Inference as a contemporary convergence point.

## Reproduce the manuscript

Use Python 3.14 and uv for the project. Install Pandoc, pandoc-crossref, and
XeLaTeX with the packages in the [pinned template setup guide](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/docs/guides/startup-and-setup.md).

From the project root, fetch a separate template checkout. The project uses
its logging and manuscript preparation modules through `TEMPLATE_REPO_ROOT`.

```bash
project_checkout="$(pwd -P)"
render_parent="$(mktemp -d)"
export TEMPLATE_REPO_ROOT="$render_parent/template"
git clone https://github.com/docxology/template.git "$TEMPLATE_REPO_ROOT"
git -C "$TEMPLATE_REPO_ROOT" checkout --detach 87704feae0a4490ef7dad9c931d268e8c30273c2
uv sync --python 3.14 --frozen --extra dev
uv run --no-sync pytest --cov=src
uv run --no-sync python scripts/generate_figures.py
uv run --no-sync python scripts/build_manuscript.py
uv run --no-sync python scripts/prepare_render.py
```

Register the prepared project and run the pinned render and validation stages.

```bash
cd "$TEMPLATE_REPO_ROOT"
uv sync --locked
mkdir -p projects/working
ln -s "$project_checkout" projects/working/pragmatism_blake
uv run --no-sync python scripts/pipeline/stage_03_render.py --project working/pragmatism_blake --skip-manuscript-hydration
uv run --no-sync python scripts/pipeline/stage_04_validate.py --project working/pragmatism_blake
```

The renderer writes the combined PDF, HTML, section slides, and validation
reports under the project checkout's `output/`. See the [rendering guide](docs/rendering.md)
for the inputs, outputs and build dependencies.

## Thesis

Blake and the pragmatists—Peirce, James, Dewey, and the neopragmatists—share deep structural commitments: the rejection of spectator epistemology, the primacy of active engagement over passive reception, fallibilism against dogmatic certainty, and the inseparability of perception and action. The manuscript uses Active Inference models as a vocabulary for comparing those positions with Blake's writing.

## Manuscript Structure

| Section | Title | Focus |
|---------|-------|-------|
| `00` | Abstract | Overview and keywords |
| `01` | Introduction | Problem statement and thesis |
| `02a–02e` | Blake's Visionary Epistemology | Anti-Lockean Revolution, Fourfold Vision, Four Zoas, Doors of Perception, Illuminated Method |
| `03` | Pragmatism: Foundations | Peirce, James, Dewey — comprehensive coverage |
| `04a` | Convergence: Active Inquiry | Blake's cleansing ↔ Peirce's fixation of belief |
| `04b` | Truth and Imagination | James's truth ↔ Blake's "proved was once imagined" |
| `04c` | Experience and Perception | Dewey's transactionalism ↔ Blake's Doors |
| `04d` | Social Selves and Collectives | Mead's social self ↔ Blake's Albion |
| `04e` | Neopragmatism and Blake | Rorty, Brandom, Putnam ↔ Blake's system-making |
| `04f` | Synergetics & Operationalism | Fuller, Bridgman, Urner ↔ Blake's method |
| `05` | [Active Inference Bridge](docs/manuscript/05_active_inference_bridge.md) | Probabilistic models as an interpretive framework |
| `06` | Conclusion | Summary, implications, future directions |
| `07` | America Prophecy Text | Full plaintext of *America a Prophecy* |

The renderer uses `docs/manuscript/references.bib` to resolve citations and produce the bibliography.

## Architecture

```mermaid
graph TD
    A[scripts/generate_figures.py] --> B[src/analysis.py]
    A --> C[output/figures/]
    D[scripts/build_manuscript.py] --> E[docs/manuscript/*.md]
    D --> F[output/assembled_manuscript.md]
    B --> G[Correspondence Matrix]
    B --> H[Citation Analysis]
    B --> I[Word Count Analysis]
```

## Key Features

- **17 modular manuscript sections** with comprehensive scholarly content
- **Publication-quality figure generation** (genealogy network, correspondence heatmap, triadic bridge, illuminated mosaic)
- **Automated manuscript assembly** with logging and validation
- **Test suite** for analysis utilities and manuscript integrity
- **Bibliography** spanning pragmatism, Blake studies, and Active Inference

## See Also

- [Project documentation](docs/README.md)
- [Manuscript sources](docs/manuscript/README.md)
- [Bridge illustration and archive custody](docs/figures.md#orc-urizen-dynamics)
- [Agent guidance](AGENTS.md)
