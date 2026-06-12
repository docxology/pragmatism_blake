# Citation Standards

## Blake Primary Texts

All Blake quotations must cite the **Erdman edition** with both plate number and page number:

```markdown
"If the doors of perception were cleansed..." 
(*Marriage*, Plate 14; Erdman 39).[@blake_mhh][@erdman1988]
```

**Format**: `(Plate N; Erdman P)` followed by `[@blake_xxx][@erdman1988]`

### Specific Works

| Work | BibTeX Key | Example |
|------|-----------|---------|
| *America a Prophecy* | `blake_america` | `(Plate 9; Erdman 53)[@blake_america][@erdman1988]` |
| *Marriage of Heaven and Hell* | `blake_mhh` | `(*Marriage*, Plate 14; Erdman 39)[@blake_mhh][@erdman1988]` |
| *Songs of Innocence and of Experience* | `blake_songs` | `(*Songs*; Erdman 7)[@blake_songs][@erdman1988]` |
| *Visions of the Daughters of Albion* | `blake_visions` | `(Plate 3; Erdman 48)[@blake_visions][@erdman1988]` |
| *Jerusalem* | — | `(*Jerusalem*, Plate 10; Erdman 153)[@erdman1988]` |
| Letters | — | `(letter to Butts, 22 Nov 1802; Erdman 722)[@erdman1988]` |
| Annotations | — | `(annotations to Reynolds; Erdman 648)[@erdman1988]` |

### Why Dual Citations?

The `[@blake_america]` key identifies the *work*; the `[@erdman1988]` key identifies the *edition*. Both are needed because:

1. Line/plate numbering varies between editions
2. Readers need to know which textual authority is being cited
3. The Erdman edition is the only MLA-approved critical edition

---

## Pragmatist Sources

Pragmatist citations follow standard author-date convention via BibTeX:

```markdown
Peirce's "Method of Science" for fixing belief[@peirce1877]
```

No special formatting required beyond the `[@key]` pandoc-citeproc notation.

---

## Active Inference Sources

```markdown
the Free Energy Principle (Friston, 2006; 2010)[@friston2006][@friston2010]
Parr, Pezzulo, and Friston's *Active Inference* (2022)[@parr2022]
```

---

## Secondary Scholarship

For extended engagement with a scholar's argument, name the author and work in text before the citation:

```markdown
David V. Erdman's *Blake: Prophet Against Empire* (1954; 3rd rev. ed. 1977) 
established that Blake was...[@erdman1954]
```

For brief references, use inline citation only:

```markdown
...as Thompson demonstrated.[@thompson1993]
```

---

## Cross-References

### Figures

```markdown
See @fig:correspondence_heatmap.
![Caption](figures/correspondence_heatmap.png){#fig:correspondence_heatmap}
```

### Tables

```markdown
See @tbl:fourfold_vision.
: Caption text. {#tbl:fourfold_vision}
```

### Sections

```markdown
See [Section 2](#sec:blake).
# Heading {#sec:blake}
```

---

## Common Errors to Avoid

1. **Missing Erdman page number**: Every Blake quotation needs `(Erdman N)`
2. **Wrong plate number**: Verify against `assets/america_blake_plaintext.md` and Erdman edition
3. **Orphaned citation key**: Every `[@key]` must have a matching entry in `references.bib`
4. **Duplicate text**: Check that quotes are not accidentally repeated across sections
5. **Misattributed source**: Verify that the citation key matches the *actual source* of the claim, not just a related work
