# Figures Catalog

## Overview

All figures are generated programmatically by `src/figures.py` and validated by `tests/test_figures.py`. The pipeline function `generate_all_figures()` orchestrates generation; individual figures can also be generated standalone.

Text sizes vary by chart and annotation. The prepared figure registry supplies text alternatives for the manuscript figures.

**Where files live**: `scripts/generate_figures.py` writes every generated figure to `output/figures/` and copies the hand-authored plates from the committed `figures/` directory into the same output directory, so manuscript image references (`figures/…`) resolve against `output/` at render time. The paths below named `output/figures/…` are produced by generation; the rest are committed source plates in `figures/`.

---

## Figure Inventory

### Fig. 1: Shores of Revolution

- **File**: `figures/shores_of_revolution.png`
- **Type**: AI-generated illustration
- **Source**: *America a Prophecy*, Plate 5, lines 4–9
- **Content**: Washington, Paine, and Warren as "terrible men" confronting the storm of Urizenic law
- **Used in**: `01_introduction.md`

### Fig. 2: Correspondence Heatmap

- **File**: `output/figures/correspondence_heatmap.png`
- **Generator**: `generate_correspondence_heatmap()`
- **Type**: Dendrogram-clustered heatmap
- **Data**: 9×9 Blake↔Pragmatism correspondence matrix from `src/analysis.py`
- **Content**: Hierarchically clustered structural correspondence strengths; darker = stronger convergence
- **Used in**: `01_introduction.md`

### Fig. 2b: Urizen Descends

- **File**: `figures/urizen_descends.png`
- **Type**: AI-generated illustration
- **Source**: *America a Prophecy*, Plates 15–16
- **Content**: Urizen descending "leprous" to pour "storèd snows" on the Atlantic
- **Used in**: `02c_four_zoas.md`

### Fig. 3: Intellectual Genealogy Pedigree

- **File**: `output/figures/genealogy_pedigree.png`
- **Generator**: `generate_genealogy_pedigree()`
- **Type**: Directed graph (networkx)
- **Content**: Top-down pedigree of intellectual lineages: Blake era → Classical Pragmatism → Neopragmatism → Active Inference, with Synergetics lineage alongside
- **Used in**: `03_pragmatism_foundations.md`

### Fig. 5: Triadic Bridge Diagram

- **File**: `output/figures/triadic_bridge.png`
- **Generator**: `generate_triadic_bridge()`
- **Type**: Triangular synthesis diagram
- **Content**: Blake ↔ Pragmatism ↔ Active Inference as three vertices with six convergence dimensions in inner ring
- **Used in**: `05_active_inference_bridge.md`

### Fig. 7: America Illuminated Mosaic

- **File**: `figures/america_illuminated_mosaic.png`
- **Generator**: `generate_mosaic()`
- **Type**: 5×4 image grid
- **Source**: `assets/america_pages/*.png` (20 illuminated plates)
- **Content**: Composite view of Blake's illuminated *America a Prophecy* plates
- **Used in**: `01_introduction.md`

### Frontispiece

- **File**: `figures/america_frontispiece.png`
- **Type**: AI-generated illustration
- **Source**: *America a Prophecy*, Plate 1
- **Content**: Frontispiece depicting Orc chained between pillars
- **Used in**: `01_introduction.md`

### Shaking Mental Chains

- **File**: `figures/shaking_mental_chains.png`
- **Type**: AI-generated illustration
- **Source**: *America a Prophecy*, revolutionary imagery
- **Content**: Liberation from mental bondage — Orc shattering his chains
- **Used in**: `04a_convergence_inquiry.md`

### Five Gates Consumed

- **File**: `figures/five_gates_consumed.png`
- **Type**: AI-generated illustration
- **Source**: *America a Prophecy*, Plates 17–18
- **Content**: The five gates of law-built Heaven consumed by Orcian fire
- **Used in**: `04c_experience_perception.md`

### Angels Descend

- **File**: `figures/angels_descend.png`
- **Type**: AI-generated illustration
- **Source**: *America a Prophecy*, Plates 9–10
- **Content**: The thirteen colonial angels descending, rending their robes
- **Used in**: `04d_social_selves.md`

### Orc-Urizen Dynamics

- **File**: `figures/orc_urizen_dynamics.png`
- **Type**: AI-generated illustration
- **Source**: *America a Prophecy*, cosmic duality
- **Content**: Visual dialectic of revolutionary energy (Orc) vs. rational law (Urizen)
- **Used in**: `05_active_inference_bridge.md`

### America Final Plate

- **File**: `figures/america_final_plate.png`
- **Type**: AI-generated illustration
- **Source**: *America a Prophecy*, Plate 18
- **Content**: Final plate showing the consummation of revolutionary energy
- **Used in**: `06_conclusion.md`

### America Page 07

- **File**: `assets/america_pages/america_page_07.png`
- **Type**: Illuminated manuscript plate
- **Content**: Plate 7 of *America a Prophecy*
- **Used in**: Cover page via `preamble.md` LaTeX injection

### America Page 09

- **File**: `figures/america_page_09.png`
- **Type**: Illuminated manuscript plate
- **Content**: Plate 9 — chained figures and revolutionary text
- **Used in**: `01_introduction.md`

---

## Generation

```bash
# Generate all figures
python scripts/generate_figures.py

# Test figure generation
python -m pytest tests/test_figures.py -v
```

The `generate_all_figures()` pipeline returns a list of paths to all generated files. Each generator sets `dpi=300` and `bbox_inches="tight"` for publication quality.

---

## Adding New Figures

1. Add the generator function to `src/figures.py`
2. Register it in `generate_all_figures()`
3. Add a test in `tests/test_figures.py`
4. Reference in manuscript with: `![Caption](figures/filename.png){#fig:label}`
5. Check annotation legibility in the rendered PDF and HTML and provide alternative text.
