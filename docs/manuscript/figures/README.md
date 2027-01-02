# Manuscript figures

Each figure referenced by a chapter has a PNG here so the Markdown can be
read before the build. The [reproduction steps](../../../README.md#reproduce-the-manuscript)
generate the publication copies in `output/figures/`. The renderer takes
its figure registry and assets from that build.

When a figure changes, regenerate the images, then copy the registered PNGs
from `output/figures/` into this directory without editing them. Check the
plots against the underlying data. The [publication test](../../../tests/test_publication.py)
opens each preview and verifies that the illustrations match their tracked
originals byte for byte.
