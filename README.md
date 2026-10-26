# William Blake and American Pragmatism

A comprehensive interdisciplinary manuscript exploring the structural affinities between William Blake's visionary epistemology and American Pragmatism, with Active Inference as a contemporary convergence point.

## Quick Start

```bash
# Install dependencies (uses the committed uv.lock)
uv sync --extra dev

# Generate publication figures (written to output/figures/)
uv run python scripts/generate_figures.py

# Build the assembled manuscript (written to output/)
uv run python scripts/build_manuscript.py

# Run tests
uv run pytest tests/ -q
```

`src/` modules import the host template's logging helper
(`infrastructure.core.logging.utils.get_logger`), so `infrastructure/` must be
importable — it is present at the template workspace root, and is not part of a
bare clone of this project.

## Thesis

Blake and the pragmatists—Peirce, James, Dewey, and the neopragmatists—share deep structural commitments: the rejection of spectator epistemology, the primacy of active engagement over passive reception, fallibilism against dogmatic certainty, and the inseparability of perception and action. Active Inference provides the formal framework in which these convergences become mathematically precise.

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
| `05` | Active Inference Bridge | FEP as formal unification |
| `06` | Conclusion | Summary, implications, future directions |
| `07` | America Prophecy Text | Full plaintext of *America a Prophecy* |

The bibliography is not a manuscript section: it is `manuscript/references.bib`
(122 entries, 76 cited), consumed by `--citeproc` at render time.

## Architecture

```mermaid
graph TD
    A[scripts/generate_figures.py] --> B[src/analysis.py]
    A --> C[output/figures/]
    D[scripts/build_manuscript.py] --> E[manuscript/*.md]
    D --> F[output/assembled_manuscript.md]
    B --> G[Correspondence Matrix]
    B --> H[Citation Analysis]
    B --> I[Word Count Analysis]
```

## Key Features

- **17 modular manuscript sections** with comprehensive scholarly content
- **Publication-quality figure generation** (genealogy network, correspondence heatmap, triadic bridge, illuminated mosaic)
- **Automated manuscript assembly** with logging and validation
- **Full test suite** (118 tests) for analysis utilities and manuscript integrity
- **76 cited references** from 122 BibTeX entries spanning pragmatism, Blake studies, and Active Inference

## Testing

```bash
uv run pytest tests/ -q
```

## See Also

- [AGENTS.md](AGENTS.md) — Technical documentation
- [docs/methodology.md](docs/methodology.md) — Scholarly methodology
- [docs/architecture.md](docs/architecture.md) — Full architecture guide
