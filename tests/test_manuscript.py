"""Tests for manuscript structural integrity."""

import re
from pathlib import Path

import pytest

from src.manuscript import SECTIONS as EXPECTED_SECTIONS

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent
MANUSCRIPT_DIR = PROJECT_ROOT / "docs/manuscript"


# ============================================================================
# Section Existence Tests
# ============================================================================

class TestSectionExistence:
    """Verify all expected manuscript sections exist."""

    @pytest.mark.parametrize("section", EXPECTED_SECTIONS)
    def test_section_exists(self, section):
        """Each expected section file must exist."""
        path = MANUSCRIPT_DIR / section
        assert path.exists(), f"Missing manuscript section: {section}"

    @pytest.mark.parametrize("section", EXPECTED_SECTIONS)
    def test_section_nonempty(self, section):
        """Each section must be non-empty."""
        path = MANUSCRIPT_DIR / section
        assert path.stat().st_size > 0, f"Empty manuscript section: {section}"


# ============================================================================
# Section Structure Tests
# ============================================================================

class TestSectionStructure:
    """Verify manuscript sections have proper markdown structure."""

    # Sub-sections that start with ## instead of # (nested under parent chapters)  # noqa: E501
    SUB_SECTIONS = {
        "02b_fourfold_vision.md", "02c_four_zoas.md",
        "02d_doors_of_perception.md", "02e_illuminated_method.md",
        "04b_truth_imagination.md", "04c_experience_perception.md",
        "04d_social_selves.md", "04e_neopragmatism_blake.md",
        "04f_synergetics_operationalism.md",
    }

    @pytest.mark.parametrize("section", EXPECTED_SECTIONS)
    def test_has_heading(self, section):
        """Each section must start with a markdown heading (H1 or H2 for sub-sections)."""  # noqa: E501
        path = MANUSCRIPT_DIR / section
        text = path.read_text(encoding="utf-8")
        if section in self.SUB_SECTIONS:
            assert text.strip().startswith("## "), (
                f"{section} does not start with an H2 header (sub-section)"
            )
        else:
            assert text.strip().startswith("# "), (
                f"{section} does not start with an H1 header"
            )

    def test_abstract_has_keywords(self):
        """Abstract should contain a Keywords line."""
        text = (MANUSCRIPT_DIR / "00_abstract.md").read_text(encoding="utf-8")
        assert "Keywords" in text or "keywords" in text.lower()

    def test_introduction_has_thesis(self):
        """Introduction should contain a thesis statement section."""
        text = (MANUSCRIPT_DIR / "01_introduction.md").read_text(encoding="utf-8")  # noqa: E501
        assert "Thesis" in text or "thesis" in text.lower()

    def test_references_bib_has_entries(self):
        """references.bib should contain sufficient bibliography entries."""
        text = (MANUSCRIPT_DIR / "references.bib").read_text(encoding="utf-8")
        bib_entries = re.findall(r'^@\w+\{', text, re.MULTILINE)
        assert len(bib_entries) >= 40, (
            f"Expected ≥40 bibliography entries, found {len(bib_entries)}"
        )


# ============================================================================
# Documentation Contract Tests
# ============================================================================

FIGURE_REFERENCE = re.compile(
    r"!\[.*?\]\(figures/[\w.-]+\)\{#(fig:[\w-]+)"
)


def _manuscript_figure_labels() -> list[str]:
    labels = []
    for section in EXPECTED_SECTIONS:
        text = (MANUSCRIPT_DIR / section).read_text(encoding="utf-8")
        labels.extend(FIGURE_REFERENCE.findall(text))
    return labels


def test_methodology_figure_order_matches_manuscript():
    """Methodology figure numbers and labels follow assembled manuscript order."""
    labels = _manuscript_figure_labels()
    methodology = (PROJECT_ROOT / "docs/methodology.md").read_text(encoding="utf-8")
    rows = re.findall(r"\| Fig\. (\d+) \|[^\n]*?#(fig:[\w-]+)", methodology)
    documented = [(int(number), label) for number, label in rows]

    assert len(documented) == len(labels)
    assert [number for number, _ in documented] == list(range(1, len(labels) + 1))
    assert [label for _, label in documented] == labels


def test_architecture_documents_generated_figure_labels():
    """Architecture docs reference the real helper names and stable labels."""
    architecture = (PROJECT_ROOT / "docs/architecture.md").read_text(encoding="utf-8")
    for label in (
        "fig:america_mosaic",
        "fig:correspondence_heatmap",
        "fig:genealogy_pedigree",
        "fig:triadic_bridge",
    ):
        assert f"#{label}" in architecture
    assert "_build_genealogy_graph()" in architecture
    assert "`build_genealogy_graph()`" not in architecture


# ============================================================================
# Content Quality Tests
# ============================================================================

class TestContentQuality:
    """Verify manuscript content meets quality thresholds."""

    def test_total_word_count(self):
        """Total manuscript should exceed 10,000 words."""
        total_words = 0
        for section in EXPECTED_SECTIONS:
            text = (MANUSCRIPT_DIR / section).read_text(encoding="utf-8")
            # Simple word count
            clean = re.sub(r'[#*>`|_\-]', ' ', text)
            total_words += len(clean.split())
        assert total_words > 10000, (
            f"Total word count {total_words} < 10,000 minimum"
        )

    def test_blake_primary_sources_in_bibliography(self):
        """Blake primary sources should appear in the bibliography."""
        refs_text = (MANUSCRIPT_DIR /
                     "references.bib").read_text(encoding="utf-8")
        for source in ["America a Prophecy", "Marriage of Heaven and Hell", "Jerusalem"]:  # noqa: E501
            assert source in refs_text, (
                f"Missing Blake primary source in bibliography: {source}"
            )

    def test_active_inference_in_bibliography(self):
        """Active Inference sources should appear in the bibliography."""
        refs_text = (MANUSCRIPT_DIR /
                     "references.bib").read_text(encoding="utf-8")
        for source in ["Friston", "Active Inference", "Free Energy"]:
            assert source in refs_text, (
                f"Missing Active Inference source in bibliography: {source}"
            )


# ============================================================================
# Cross-Reference Tests
# ============================================================================

class TestCrossReferences:
    """Verify cross-references between sections work."""

    def test_key_thinkers_mentioned(self):
        """Key philosophical figures must appear across the manuscript."""
        all_text = ""
        for section in EXPECTED_SECTIONS:
            all_text += (MANUSCRIPT_DIR / section).read_text(encoding="utf-8")

        for thinker in ["Peirce", "James", "Dewey", "Blake", "Rorty",
                        "Mead", "Friston"]:
            assert thinker in all_text, (
                f"Key thinker '{thinker}' not mentioned in manuscript"
            )

    def test_config_yaml_exists(self):
        """Manuscript config.yaml must exist."""
        assert (MANUSCRIPT_DIR / "config.yaml").exists()

    def test_preamble_exists(self):
        """Manuscript preamble.md must exist."""
        assert (MANUSCRIPT_DIR / "preamble.md").exists()


# ============================================================================
# Documentation Contract Tests
# ============================================================================

class TestDocumentationContracts:
    """Verify the maintained docs match the files they describe."""

    def test_bibliography_count_matches_references(self):
        """The documented bibliography count should match references.bib."""
        bib_text = (MANUSCRIPT_DIR / "references.bib").read_text(
            encoding="utf-8"
        )
        entry_count = len(re.findall(r'^@', bib_text, flags=re.MULTILINE))
        guide = (PROJECT_ROOT / "docs/bibliography.md").read_text(
            encoding="utf-8"
        )
        assert f"**{entry_count} BibTeX entries**" in guide

    def test_architecture_lists_current_modules_and_suites(self):
        """Architecture should name every source module, script, and test."""
        architecture = (PROJECT_ROOT / "docs/architecture.md").read_text(
            encoding="utf-8"
        )
        expected = [
            *(p.name for p in (PROJECT_ROOT / "src").glob("*.py")
              if p.name != "__init__.py"),
            *(p.name for p in (PROJECT_ROOT / "scripts").glob("*.py")),
            *(p.name for p in (PROJECT_ROOT / "tests").glob("test_*.py")),
        ]
        for name in expected:
            assert name in architecture, f"{name} missing from architecture.md"
