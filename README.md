# William Blake and American Pragmatism

A comprehensive interdisciplinary manuscript exploring the structural affinities between William Blake's visionary epistemology and American Pragmatism, with Active Inference as a contemporary convergence point.

## Quick Start

```bash
# Generate publication figures
python3 scripts/generate_figures.py

# Build the assembled manuscript
python3 scripts/build_manuscript.py

# Run tests
pytest tests/ -v
```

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
| `07` | References | Full bibliography with 77 cited references |
| `08` | America Prophecy Text | Full plaintext of *America a Prophecy* |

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

- **18 modular manuscript sections** with comprehensive scholarly content
- **Publication-quality figure generation** (genealogy network, correspondence heatmap, triadic bridge, illuminated mosaic)
- **Automated manuscript assembly** with logging and validation
- **Full test suite** (113 tests, 92% coverage) for analysis utilities and manuscript integrity
- **77 cited references** from 111 BibTeX entries spanning pragmatism, Blake studies, and Active Inference

## Testing

```bash
pytest tests/ -v
```

## See Also

- [AGENTS.md](AGENTS.md) — Technical documentation
- [docs/methodology.md](docs/methodology.md) — Scholarly methodology
- [docs/architecture.md](docs/architecture.md) — Full architecture guide
