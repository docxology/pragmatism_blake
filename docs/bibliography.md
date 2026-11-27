# Bibliography and Reference Corpus

## Overview

The manuscript draws on a corpus of **122 BibTeX entries** in `docs/manuscript/references.bib`, spanning Blake primary sources, Blake secondary scholarship, pragmatist primary and secondary sources, Active Inference literature, and supplementary philosophical references.

---

## Blake Primary Sources

| Key | Work | Date |
|-----|------|------|
| `blake_america` | *America a Prophecy* | 1793 |
| `blake_mhh` | *The Marriage of Heaven and Hell* | c. 1790–93 |
| `blake_visions` | *Visions of the Daughters of Albion* | 1793 |
| `blake_songs` | *Songs of Innocence and of Experience* | 1794 |
| `blake_urizen` | *The First Book of Urizen* | 1794 |
| `erdman1988` | *The Complete Poetry & Prose of William Blake* (rev. ed.) | 1988 |

**Citation standard**: All Blake quotations cite **Erdman edition plate and page numbers**, e.g. `(Plate 9; Erdman 53)`. The Erdman edition is the MLA-approved scholarly standard.

---

## Blake Secondary Scholarship (Key Works)

| Key | Author | Title | Year | Contribution |
|-----|--------|-------|------|-------------|
| `frye1947` | Northrop Frye | *Fearful Symmetry* | 1947 | Founding text of modern Blake studies; Fourfold Vision interpretation |
| `damon1965` | S. Foster Damon | *A Blake Dictionary* | 1965 | Standard reference encyclopedia of Blake's mythology |
| `bloom1963` | Harold Bloom | *Blake's Apocalypse* | 1963 | Blake in the Western prophetic tradition; Los as active maker |
| `erdman1954` | David V. Erdman | *Blake: Prophet Against Empire* | 1954 (3rd rev. 1977) | Definitive political-historical reading; Johnson circle |
| `thompson1993` | E.P. Thompson | *Witness Against the Beast* | 1993 | Radical dissenting roots; Muggletonian connection |
| `makdisi2003` | Saree Makdisi | *William Blake and the Impossible History of the 1790s* | 2003 | Political economy of perception; commodity form critique |
| `mitchell1978` | W.J.T. Mitchell | *Blake's Composite Art* | 1978 | Text-image "energetic rivalry"; illuminated book theory |
| `mitchell1994` | W.J.T. Mitchell | *Picture Theory* | 1994 | "Imagetext" concept; verbal/visual representation theory |
| `viscomi1993` | Joseph Viscomi | *Blake and the Idea of the Book* | 1993 | Definitive technical account of illuminated printing |
| `freedman2018` | Linda Freedman | *William Blake and the Myth of America* | 2018 | Blake's American reception: abolitionists → counterculture |
| `lussier2000` | Mark Lussier | *Romantic Dynamics* | 2000 | Complexity theory reading of Romantic epistemology |
| `ackroyd1995` | Peter Ackroyd | *Blake: A Biography* | 1995 | Major modern biography |
| `huxley1954` | Aldous Huxley | *The Doors of Perception* | 1954 | Blake's "doors" metaphor applied to mescaline experience |
| `eaves2003` | Eaves, Essick, Viscomi | *William Blake Archive* | 1996– | MLA-prizewinning digital scholarly edition |

---

## Pragmatist Primary Sources

| Key | Author | Title | Year |
|-----|--------|-------|------|
| `peirce1877` | Charles S. Peirce | "The Fixation of Belief" | 1877 |
| `peirce1878` | Charles S. Peirce | "How to Make Our Ideas Clear" | 1878 |
| `james1907` | William James | *Pragmatism* | 1907 |
| `dewey1925` | John Dewey | *Experience and Nature* (rev. 1929) | 1925 |
| `dewey1934` | John Dewey | *Art as Experience* | 1934 |
| `mead1934` | George Herbert Mead | *Mind, Self and Society* | 1934 |
| `rorty1979` | Richard Rorty | *Philosophy and the Mirror of Nature* | 1979 |
| `rorty1991` | Richard Rorty | *Objectivity, Relativism, and Truth* | 1991 |
| `brandom1994` | Robert Brandom | *Making It Explicit* | 1994 |
| `putnam1995` | Hilary Putnam | *Pragmatism: An Open Question* | 1995 |

## Pragmatist Secondary Sources

| Key | Author | Title | Year |
|-----|--------|-------|------|
| `menand2001` | Louis Menand | *The Metaphysical Club* | 2001 |
| `bernstein2010` | Richard Bernstein | *The Pragmatic Turn* | 2010 |
| `misak2013` | Cheryl Misak | *The American Pragmatists* | 2013 |

---

## Active Inference & Free Energy Principle

| Key | Author | Title | Year |
|-----|--------|-------|------|
| `friston2006` | Karl Friston | "A free energy principle for the brain" | 2006 |
| `friston2010` | Karl Friston | "The free-energy principle: a unified brain theory?" | 2010 |
| `parr2022` | Parr, Pezzulo, Friston | *Active Inference: The Free Energy Principle in Mind, Brain, and Behavior* | 2022 |

---

## Synergetics & Operationalism

| Key | Author | Title | Year |
|-----|--------|-------|------|
| `fuller1975` | R. Buckminster Fuller | *Synergetics* | 1975 |
| `fuller1979` | R. Buckminster Fuller | *Synergetics 2* | 1979 |
| `bridgman1927` | P.W. Bridgman | *The Logic of Modern Physics* | 1927 |

---

## Adding New References

1. Add the BibTeX entry to `docs/manuscript/references.bib`
2. Use the citation key in manuscript markdown: `[@keyname]`
3. Run tests to verify: `python -m pytest tests/ -v`
4. The `test_blake_primary_sources_in_bibliography` and `test_active_inference_in_bibliography` tests verify that canonical sources are present
