# Citation standards

Use Pandoc citations in the authored Markdown under [`manuscript/`](manuscript/README.md).
Every cited key must exist in [`references.bib`](manuscript/references.bib).
Put a page, chapter, or other locator after the key in its citation group.
Use semicolons to separate references within a group.

```markdown
William James introduces the formulation in Lecture II [@james1907, p. 76].
For the subsequent discussion, see [@dewey1929, ch. 8; @dewey1938, pp. 104–105].
```

For quotations, check the wording and locator against the edition identified by
the key. A paraphrase should still give readers a way to find the relevant
passage. Use separate keys when citing different works or editions by the
same author.

## Blake primary texts

Cite the work and the Erdman edition together when both keys are available.
Put plate and line identifiers in the text or attribution and the edition's
page number either in the attribution or with the edition key in the citation.
When the bibliography contains only the edition key, identify the work in the text.

```markdown
— William Blake, *The Marriage of Heaven and Hell* (plate 14)
  [@blake_mhh; @erdman1988, p. 39].

— William Blake, *America a Prophecy*, Am14.34–35
  [@blake_america; @erdman1988, p. 56].

— William Blake, *Jerusalem*, J10.20–21 (Erdman 153)
  [@blake_jerusalem; @erdman1988].
```

Use [the *America a Prophecy* transcription](manuscript/07_america_prophecy_text.md)
as a separate witness. This supplement names its Blackmask source. When
quoting Erdman, verify the spelling and punctuation in the Erdman edition. A work key
identifies the text. The edition key identifies the pagination and the witness
used for the quotation.

## Pragmatist sources and secondary scholarship

Name the author and work in the prose when discussing an argument at length.
Use locators for the particular passage or argument under discussion. Where a
work has a customary reference system, include it alongside the edition used
where relevant.

```markdown
Peirce discusses the method of science in “The Fixation of Belief”
[@peirce1877, § V, CP 5.384].
```

When comparing Blake's work with a pragmatist or Active Inference text, cite
each source for its own claim and identify the comparison as the manuscript's
interpretation. Use the [model chapter](manuscript/05_active_inference_bridge.md)
for the manuscript's modeling definitions.

## Manuscript cross-references

Use the authored label when referring to a section, figure, or table.

```markdown
See [Section 2](#sec:blake).
See @fig:correspondence_heatmap.
See @tbl:fourfold_vision.
```

The [rendering guide](rendering.md) describes how to build the manuscript.
Check the combined PDF and the relevant section HTML for resolved citations
and links. Chapter links should point to the destination page and fragment
in the finished HTML.
