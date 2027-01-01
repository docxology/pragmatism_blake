# Versioning and releases

The development source uses calendar versions (`YYYY.MM.DD`, optionally
followed by a numeric same-day revision). The current plan is `2027.01.01`.
Keep `pyproject.toml`, `src/__init__.py`, `docs/manuscript/config.yaml`,
`codemeta.json`, `CITATION.cff` and the first numbered changelog entry
aligned. Python normalizes the same version to `2027.1.1` in `uv.lock`.

The [1.0.0 source release](../releases/v1.0.0.md) and the [two archived
papers](../rendering.md) retain their original identifiers. The preferred
citation identifies the March 12 paper. The development version has no
release date or DOI.

Before release, regenerate derived documentation, run the test suite,
add release notes under `docs/releases/` and date the planned entry when
it ships. Tag only with maintainer authorization. Never move or delete
tags or minted DOIs.
