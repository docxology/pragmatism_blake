# Correspondence Matrix

## Overview

The **Blake ↔ Pragmatism correspondence matrix** is the manuscript's central analytical tool. It quantifies structural correspondence strengths between 9 Blake themes and 9 Pragmatism themes on a 0–1 scale, and maps each pair to a corresponding Active Inference formalism.

These values are **structural estimates** derived from systematic close-reading analysis—not empirical measurements.

---

## The Three Theme Sets

### Blake Themes (9)

| # | Theme | Derived From |
|---|-------|-------------|
| 1 | Doors of Perception | *Marriage of Heaven and Hell*, Plate 14 |
| 2 | Fourfold Vision | Letter to Butts, 22 Nov 1802 |
| 3 | Newton's Sleep | *Marriage*, Fourfold Vision letter |
| 4 | Imagination as Existence | *Milton*, Plate 32 |
| 5 | Eternity in an Hour | *Auguries of Innocence* |
| 6 | World in a Grain of Sand | *Auguries of Innocence* |
| 7 | Cleansing | *Marriage*, Plate 14 |
| 8 | Building Jerusalem | *Jerusalem*, Plate 10 |
| 9 | Four Zoas | *The Four Zoas*, *Milton*, *Jerusalem* |

### Pragmatism Themes (9)

| # | Theme | Primary Source |
|---|-------|---------------|
| 1 | Organism-Environment Transaction | Dewey, *Experience and Nature* |
| 2 | Fallibilism & Pluralism | James, Peirce |
| 3 | Tenacity / Dogmatism | Peirce, "Fixation of Belief" |
| 4 | Ideas as Tools | James, *Pragmatism* |
| 5 | Temporal Horizon of Inquiry | Peirce, Dewey |
| 6 | Radical Empiricism | James, *Essays in Radical Empiricism* |
| 7 | Method of Science | Peirce, "Fixation of Belief" |
| 8 | Community of Inquirers | Peirce, Royce, Dewey |
| 9 | Six Themes (Bernstein) | Bernstein, *The Pragmatic Turn* |

### Active Inference Themes (9)

| # | Theme | Formalism |
|---|-------|-----------|
| 1 | Markov Blanket | $B = \{s, a\}$ separating $\mu$ from $\eta$ |
| 2 | Hierarchical Generative Model | $p(o, \theta)$ with multiple layers |
| 3 | Prior Dominance | High precision on priors → top-down control |
| 4 | Generative Model as Self | $\text{Self} \equiv p(o, \theta)$ |
| 5 | Deep Temporal Modeling | Hierarchical temporal abstraction |
| 6 | Scale Invariance | Same math at cell, organism, society levels |
| 7 | Free Energy Minimization | $F = D_{KL}(q \| p) - \ln p(o)$ |
| 8 | Shared Generative Models / TTOM | $D_{KL}(q_i \| q_j) \to 0$ |
| 9 | Factorized Variational Inference | $q(\theta) \approx \prod_k q(\theta_k)$ |

---

## The Matrix

The 9×9 correspondence matrix (rows = Blake, columns = Pragmatism):

|  | Org-Env | Fallibil | Tenacity | Tools | Temporal | Rad Emp | Method | Community | Bernstein |
|--|---------|----------|----------|-------|----------|---------|--------|-----------|-----------|
| **Doors** | 0.95 | 0.40 | 0.30 | 0.50 | 0.20 | 0.60 | 0.70 | 0.40 | 0.50 |
| **Fourfold** | 0.50 | 0.90 | 0.20 | 0.60 | 0.30 | 0.70 | 0.50 | 0.40 | 0.80 |
| **Newton** | 0.30 | 0.20 | 0.95 | 0.20 | 0.10 | 0.15 | 0.25 | 0.15 | 0.30 |
| **Imagination** | 0.50 | 0.60 | 0.20 | 0.95 | 0.40 | 0.50 | 0.60 | 0.40 | 0.70 |
| **Eternity** | 0.20 | 0.30 | 0.10 | 0.40 | 0.90 | 0.50 | 0.30 | 0.20 | 0.30 |
| **Grain** | 0.60 | 0.70 | 0.15 | 0.50 | 0.50 | 0.95 | 0.40 | 0.30 | 0.50 |
| **Cleansing** | 0.70 | 0.50 | 0.25 | 0.60 | 0.30 | 0.40 | 0.95 | 0.50 | 0.60 |
| **Jerusalem** | 0.40 | 0.40 | 0.15 | 0.40 | 0.20 | 0.30 | 0.50 | 0.95 | 0.60 |
| **Zoas** | 0.50 | 0.80 | 0.30 | 0.70 | 0.30 | 0.50 | 0.60 | 0.60 | 0.90 |

The diagonal shows the **primary correspondences** (all ≥ 0.90), representing the strongest one-to-one mappings.

---

## Strongest Diagonal Correspondences

| Blake | Pragmatism | Strength | Active Inference |
|-------|-----------|----------|-----------------|
| Doors of Perception | Organism-Environment Transaction | 0.95 | Markov Blanket |
| Newton's Sleep | Tenacity / Dogmatism | 0.95 | Prior Dominance |
| Imagination as Existence | Ideas as Tools | 0.95 | Generative Model as Self |
| World in a Grain of Sand | Radical Empiricism | 0.95 | Scale Invariance |
| Cleansing | Method of Science | 0.95 | Free Energy Minimization |
| Building Jerusalem | Community of Inquirers | 0.95 | Shared Generative Models |
| Fourfold Vision | Fallibilism & Pluralism | 0.90 | Hierarchical Generative Model |
| Eternity in an Hour | Temporal Horizon of Inquiry | 0.90 | Deep Temporal Modeling |
| Four Zoas | Six Themes (Bernstein) | 0.90 | Factorized Variational Inference |

---

## API

```python
from src.analysis import (
    get_correspondence_matrix,      # → np.ndarray (9, 9)
    get_diagonal_correspondences,   # → list[(blake, pragmatism, strength)]
    get_strongest_correspondence,   # → (pragmatism_theme, strength)
    BLAKE_THEMES,                   # list[str], length 9
    PRAGMATISM_THEMES,              # list[str], length 9
    AIF_THEMES,                     # list[str], length 9
)
```
