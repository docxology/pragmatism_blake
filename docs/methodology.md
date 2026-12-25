# Methodology

## Scholarly Approach: Structural Correspondence

This manuscript employs a methodology of **structural correspondence**—identifying shared topological features across distinct intellectual systems—rather than causal influence or historical genealogy.

### Why Not Historical Genealogy?

Blake (1757–1827) predates pragmatism (1870s–) by half a century. There is no documented direct influence of Blake on Peirce, James, or Dewey. The affinities we identify are therefore not historical dependencies but **independent convergences**—cases where different thinkers, working on different problems in different centuries, arrived at structurally similar solutions to the same epistemological challenge: how to overcome the Cartesian-Lockean spectator theory of knowledge.

### The Method

1. **Primary Source Verification**: All Blake quotations are sourced from David V. Erdman's *The Complete Poetry and Prose of William Blake* (rev. ed. 1988), cited with plate and Erdman page numbers (e.g., "Plate 9; Erdman 53"). The Erdman edition is the scholarly standard, designated an "Approved Edition" by the MLA's Center for Scholarly Editions.

2. **Pragmatism Corpus**: The pragmatism material is grounded in a bibliography spanning:
   - **Primary sources**: Peirce's *Essential Peirce* (1992/98), James's *Pragmatism* (1907), Dewey's *Experience and Nature* (1925) and *Art as Experience* (1934), Mead's *Mind, Self and Society* (1934), Rorty's *Philosophy and the Mirror of Nature* (1979)
   - **Secondary scholarship**: Menand's *The Metaphysical Club* (2001), Bernstein's *The Pragmatic Turn* (2010), Misak's *The American Pragmatists* (2013)
   - **Encyclopedia entries**: Stanford Encyclopedia of Philosophy, Internet Encyclopedia of Philosophy

3. **Blake Scholarship Corpus**: The Blake material draws on the canonical secondary literature:
   - Frye, *Fearful Symmetry* (1947) — the founding text of modern Blake scholarship
   - Damon, *A Blake Dictionary* (1965) — the standard reference for Blake's mythology
   - Bloom, *Blake's Apocalypse* (1963) — the prophetic tradition
   - Erdman, *Blake: Prophet Against Empire* (1954; 3rd rev. 1977) — political history
   - Thompson, *Witness Against the Beast* (1993) — radical dissenting roots
   - Makdisi, *William Blake and the Impossible History of the 1790s* (2003) — political economy
   - Mitchell, *Blake's Composite Art* (1978) — text-image relations
   - Viscomi, *Blake and the Idea of the Book* (1993) — printing technique
   - Freedman, *William Blake and the Myth of America* (2018) — American reception
   - Lussier, *Romantic Dynamics* (2000) — complexity theory and Romanticism

4. **Active Inference Formalization**: The Active Inference framework (Friston 2006, 2010; Parr, Pezzulo, and Friston 2022) provides the mathematical language for expressing correspondences with precision. Key formalisms include the variational free energy $F$, the Markov blanket $B = \{s,a\}$, the generative model $p(o,\theta)$, and multi-agent belief alignment $D_{KL}(q_i \| q_j) \to 0$.

5. **Correspondence Identification**: Convergences are identified through **structural matching**: similar *relations* between elements (e.g., both systems reject passive reception in favor of active construction for reasons rooted in the organism-environment transaction) rather than vocabulary overlap.

6. **Triangulation**: Each correspondence is validated across all three vertices of the triad (Blake ↔ Pragmatism ↔ Active Inference) to guard against cherry-picking bilateral similarities. The correspondence matrix in `src/analysis.py` quantifies these structural estimates.

---

## *America a Prophecy* as Central Primary Text

Throughout the manuscript, we take Blake's *America a Prophecy* (1793) as the central primary source. This is methodologically deliberate:

- **Concentrated scope**: *America* is a short, self-contained poem (18 plates, ~1,100 lines in Erdman) that dramatizes every convergence theme in a single narrative arc
- **Historical concreteness**: It names real historical figures (Washington, Paine, Franklin, Warren, Allen, Gates, Lee) and real historical events, grounding Blake's mythology in verifiable history
- **Full text included**: The complete plaintext is included as Section 07, enabling readers to verify every quotation against the source
- **Plate-level citation**: All references specify both the illuminated plate number and the Erdman edition page number

The poem's structure—**Preludium** (Plates 1–4: Orc's unchaining) and **Prophecy** (Plates 5–18: the revolutionary narrative)—maps directly onto the manuscript's argumentative arc: from the emergence of visionary energy against restrictive law, through the collision of opposing epistemologies, to the liberation of perception that is the shared goal of Blake, pragmatism, and Active Inference.

---

## Computational Methodology

### Correspondence Matrix

The author assigns ratings for Blake and pragmatist theme pairs on a 0–1 scale
in `src/analysis.py`. Close reading motivates those ratings. The heatmap
clusters the entered values. Tests verify matrix shape, value ranges,
and the encoded primary correspondences.

### Figure Generation

The figure pipeline combines programmatic charts, tracked plates, and supplied illustrations.

| Figure | Type | Source |
|--------|------|--------|
| Fig. 1 | Image mosaic | Composite of *America* illuminated plates (`#fig:america_mosaic`) |
| Fig. 2 | Heatmap | Correspondence matrix with hierarchical clustering (`#fig:correspondence_heatmap`) |
| Fig. 3 | AI-generated illustration | Shores of Revolution (`#fig:shores_revolution`) |
| Fig. 4 | Illuminated plate | *America a Prophecy* frontispiece (`#fig:america_frontispiece`) |
| Fig. 5 | AI-generated illustration | Urizen Descends (`#fig:urizen_descends`) |
| Fig. 6 | Network graph | Intellectual genealogy pedigree (`#fig:genealogy_pedigree`) |
| Fig. 7 | AI-generated illustration | Shaking Mental Chains (`#fig:shaking_chains`) |
| Fig. 8 | AI-generated illustration | The Five Gates Consumed (`#fig:five_gates`) |
| Fig. 9 | AI-generated illustration | The Angels Descend (`#fig:angels_descend`) |
| Fig. 10 | AI-generated illustration | Orc and Urizen (`#fig:orc_urizen`) |
| Fig. 11 | Triadic diagram | Blake ↔ Pragmatism ↔ Active Inference bridge (`#fig:triadic_bridge`) |
| Fig. 12 | Illuminated plate | Closing plate of *America a Prophecy* (`#fig:plate_24`) |

Figure numbers follow the assembled manuscript order in `src/sections.py`.

### Rendering

The [rendering guide](rendering.md) describes how the prepared manuscript,
figures, and bibliography produce PDF, HTML, and slides.

## Quality Standards

- **Quote attribution**: Cite the edition and available source locators for quotations.
- **No overreach**: Correspondences identified as structural similarities, not identities
- **Bidirectional criticism**: Each tradition's potential objections to the mapping are acknowledged
- **Computational validation**: Correspondence matrix, citation analysis, and word counts generated by tested real code
- **Zero-mock policy**: Native tests exercise real code and data.
## Reproducibility

Follow the [repository runbook](../README.md#reproduce-the-manuscript) for the
pinned build and test commands.
