# Figures Catalog

## Overview

The [figure pipeline](../src/figures.py) draws three analytical figures, builds a mosaic from Blake’s illuminated plates, and copies tracked plates and illustrations to `output/figures/`.

Text sizes vary by chart and annotation. The prepared `output/figures/figure_registry.json` records the caption, text alternative, and source for each figure referenced in the manuscript body.

Manuscript image references such as `figures/…` resolve against `output/` at render time. Paths below under `output/figures/` identify generated figures. Paths under `figures/` or `assets/` identify tracked inputs.

---

## Figure Inventory

### Shores of Revolution

- **File**: [`figures/shores_of_revolution.png`](../figures/shores_of_revolution.png)
- **Type**: AI-generated illustration
- **Textual reference**: [*America a Prophecy*](https://blake.lib.asu.edu/html/america_a_prophecy.html#Am9.9;E54), Am9.9–11, Erdman p. 54.
- **Content**: Washington, Paine, and Warren on the stormy shore.
- **Used in**: [Introduction](manuscript/01_introduction.md)

### Correspondence Heatmap

- **File**: `output/figures/correspondence_heatmap.png`
- **Generator**: `generate_correspondence_heatmap()`
- **Type**: Dendrogram-clustered heatmap
- **Data**: 9×9 Blake↔Pragmatism correspondence matrix from `src/analysis.py`
- **Content**: Hierarchically clustered structural correspondence strengths; darker = stronger convergence
- **Used in**: `01_introduction.md`

### Urizen Descends

- **File**: [`figures/urizen_descends.png`](../figures/urizen_descends.png)
- **Type**: AI-generated illustration
- **Textual reference**: [*America a Prophecy*](https://blake.lib.asu.edu/html/america_a_prophecy.html#Am16.3;E57), Am16.3–11, Erdman p. 57.
- **Content**: Urizen descends and pours out snow over the Atlantic.
- **Used in**: [The Four Zoas](manuscript/02c_four_zoas.md)

### Intellectual Genealogy Pedigree

- **File**: `output/figures/genealogy_pedigree.png`
- **Generator**: `generate_genealogy_pedigree()`
- **Type**: Directed graph (networkx)
- **Content**: Six tiers organize the reading guide. Solid grey arrows mark proposed historical relationships. The kind and strength of evidence vary by pair. Dashed red arrows mark the manuscript’s interpretive comparisons with Blake.
- **Used in**: [The Genealogy of Pragmatism](manuscript/03_pragmatism_foundations.md#the-genealogy-of-pragmatism)

The solid grey arrows group historical proposals. The dashed links show the
manuscript’s interpretive comparisons with Blake. The source records
distinguish mentorship, published reception, and institutional connections.
For the Addams–James connection, the letters document James’s
reception of Addams’s writings.

| Pair | What the evidence establishes | Source |
| --- | --- | --- |
| Kant and James | James reconstructs and criticizes the Kantian account of space perception. | [James, *The Principles of Psychology*, vol. II, chapter XX, pp. 274–275](https://www.gutenberg.org/files/57634/57634-h/57634-h.htm) |
| Darwin and Peirce | Peirce evaluates Darwin’s account and gives variation by chance a place in his own account of evolution. | [Peirce, *Evolutionary Love*, CP 6.297 and 6.302–6.304](https://www.cspeirce.com/menu/library/bycsp/evolove/evolove.htm) |
| Addams and James | James acknowledges learning from Addams’s work in two letters addressed to her. | [September 17, 1902, pp. 2–3](https://digital.janeaddams.ramapo.edu/items/show/1118) and [December 13, 1909, p. 2](https://digital.janeaddams.ramapo.edu/items/show/3295) |
| Dewey and Fuller | Dewey served on the Black Mountain College Advisory Council. Fuller taught at the 1948 summer session and directed the 1949 session. Their documented affiliations establish an institutional connection. | [1943–44 college announcements](https://collection.ashevilleart.org/objects-1/info/6589?page=1&sort=9) and [Black Mountain College Museum on Fuller](https://www.blackmountaincollege.org/buckminster-fuller/) |
| Quine and Rorty | Rorty uses Quine’s critique of necessity, alongside Sellars’s critique of givenness, in his argument about privileged representations. | [Rorty, *Philosophy and the Mirror of Nature*, chapter IV](https://sites.pitt.edu/~rbrandom/Courses/Antirepresentationalism%20%282020%29/Texts/Rorty%20PMN.pdf#page=187) and [Rorty’s 2006 interview](https://www.pdcnet.org/collection/fshow?file_type=pdf&id=ypr_2006_0002_0091_0094&pdfname=ypr_2006_0002_0091_0094.pdf#page=1) |
| Mead and West | West recalls reading Mead in a Harvard pragmatism course. | [West’s 1995 *Radical Philosophy* interview, p. 29](https://www.radicalphilosophyarchive.com/issue-files/rp71_interview_west.pdf#page=3) |
| Rorty and Brandom | Brandom identifies Rorty as his doctoral adviser and credits him with introducing him to a broad understanding of pragmatism. | [Brandom, *Some Strands of Wittgenstein’s Normative Pragmatism*, p. 81](https://sites.pitt.edu/~rbrandom/Texts/Wittgenstein%20Disputatio.pdf#page=1) |

### Triadic Bridge Diagram

- **File**: `output/figures/triadic_bridge.png`
- **Generator**: `generate_triadic_bridge()`
- **Type**: Triangular synthesis diagram
- **Content**: Blake ↔ Pragmatism ↔ Active Inference as three vertices with six convergence dimensions in inner ring
- **Used in**: `05_active_inference_bridge.md`

### America Illuminated Mosaic

- **File**: `output/figures/america_illuminated_mosaic.png`
- **Generator**: `generate_mosaic()`
- **Type**: 5×4 image grid
- **Source**: `assets/america_pages/*.png` (20 illuminated plates)
- **Content**: Composite view of Blake's illuminated *America a Prophecy* plates
- **Used in**: `01_introduction.md`

### Shaking Mental Chains

- **File**: [`figures/shaking_mental_chains.png`](../figures/shaking_mental_chains.png)
- **Type**: AI-generated project illustration
- **Textual reference**: William Blake, [*America a Prophecy*](https://blake.lib.asu.edu/html/america_a_prophecy.html), Am13.1–5, Erdman p. 56.
- **Content**: The golden chains visualize the poem’s image of the governors shaking their mental chains and fleeing to the sea. The golden chains are an artistic addition.
- **Archive**: The same PNG appears in the [v1 and v2 deposit archives](rendering.md#publication-versions) as both a source figure and a render asset.
- **License**: The [repository license](../LICENSE) applies CC BY 4.0 to project-authored figures.
- **Used in**: [Active inquiry](manuscript/04a_convergence_inquiry.md)

The project records identify the illustration as AI-generated. Its generator, prompt, and input materials are undocumented.

### Five Gates Consumed

- **File**: [`figures/five_gates_consumed.png`](../figures/five_gates_consumed.png)
- **Type**: AI-generated illustration
- **Textual reference**: [*America a Prophecy*](https://blake.lib.asu.edu/html/america_a_prophecy.html#Am16.22;E58), Am16.19–23, Erdman p. 58.
- **Content**: The five gates of the kings’ heaven burn.
- **Used in**: [Experience and perception](manuscript/04c_experience_perception.md)

### Angels Descend

- **File**: [`figures/angels_descend.png`](../figures/angels_descend.png)
- **Type**: AI-generated illustration
- **Textual reference**: [*America a Prophecy*](https://blake.lib.asu.edu/html/america_a_prophecy.html#Am12.1;E55), Am12.1–7, Erdman p. 55.
- **Content**: The Thirteen Angels cast off their robes and scepters and descend to stand beside Washington, Paine, and Warren.
- **Used in**: [Social selves](manuscript/04d_social_selves.md)

### Orc-Urizen Dynamics

- **File**: [`figures/orc_urizen_dynamics.png`](../figures/orc_urizen_dynamics.png)
- **Type**: AI-generated illustration
- **Textual references**: In *America a Prophecy*, [Orc’s red flames](https://blake.lib.asu.edu/html/america_a_prophecy.html#Am14.25;E56) appear at Am14.25–27 (Erdman p. 56), and [Urizen’s snow and ice](https://blake.lib.asu.edu/html/america_a_prophecy.html#Am16.9;E57) at Am16.9–10 (Erdman p. 57).
- **Content**: The illustration juxtaposes the two motifs for the chapter’s comparison.
- **Used in**: [Active Inference bridge](manuscript/05_active_inference_bridge.md)

The [March 5, 2026 deposit](https://zenodo.org/records/18807971) and the
[March 12, 2026 deposit](https://zenodo.org/records/18984939) each contain the
tracked PNG as both `figures/orc_urizen_dynamics.png` and
`output/figures/orc_urizen_dynamics.png` within the archived project directory.
All four archive entries are byte-identical to the tracked PNG
(1,013,275 bytes, SHA-256
`90602fb6e2a14b187189b2cdc56e786b679f90a60969536e8835fc3e8888223c`).
The Zenodo records list CC BY 4.0 for the deposits. The generation tool,
prompt, input assets, and any image-specific reuse terms remain unverified.

### America Final Plate

- **File**: `figures/america_final_plate.png`
- **Type**: Digital reproduction of an illuminated plate
- **Source**: [PDF page 41 of the Internet Archive scan](https://archive.org/download/americaprophecy00blakuoft/americaprophecy00blakuoft.pdf#page=41). The matching tracked image is `assets/america_pages/america_page_41.png`.
- **Content**: The closing verse of *America a Prophecy* beneath an illustration of figures among branches. The text corresponds to Erdman’s Am16.1–24, pp. 57–58.
- **Used in**: `06_conclusion.md`

### America Page 07 Cover Source

- **File**: `assets/america_pages/america_page_07.png`
- **Type**: Illuminated manuscript plate
- **Content**: Plate 7 of *America a Prophecy*
- **Cover route**: The pinned renderer reads `paper.cover.image` and `paper.cover.alt` from the [publication settings](manuscript/config.yaml) and places this plate on the PDF title page.

### America Page 09 Frontispiece

- **File**: `figures/america_page_09.png`
- **Type**: Illuminated manuscript plate
- **Content**: Blake’s illuminated frontispiece with a chained figure between stone pillars
- **Used in**: `01_introduction.md`

---

## Generation

Follow the [pinned reproduction instructions](../README.md#reproduce-the-manuscript) to set `TEMPLATE_REPO_ROOT`, run the locked tests, generate figures, and prepare the figure registry. The three analytical plot generators save at 300 dpi. The mosaic builder tiles the source plates into a composite PNG.

---

## Adding New Figures

1. Add the generator function to `src/figures.py`
2. Register it in `generate_all_figures()`
3. Add a test in `tests/test_figures.py`
4. Reference in manuscript with: `![Caption](figures/filename.png){#fig:label}`
5. Add the source path and alternative text to `FIGURE_SOURCES` in [publication preparation](../src/publication.py).
6. Check annotation legibility in the rendered PDF and HTML.
