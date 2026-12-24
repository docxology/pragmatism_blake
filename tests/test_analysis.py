"""Tests for the src/analysis module."""

from src.analysis import (AIF_THEMES, BLAKE_THEMES, PRAGMATISM_THEMES,
                          count_citations_by_section,
                          count_pandoc_citations, count_words,
                          get_all_citation_keys, get_correspondence_matrix,
                          get_diagonal_correspondences,
                          get_strongest_correspondence, get_unique_citations,
                          total_word_count, validate_citations_against_bib,
                          word_counts_by_section)
import sys
from pathlib import Path

import numpy as np
import pytest

# Ensure src/ is importable as a package
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


# ============================================================================
# Correspondence Matrix Tests
# ============================================================================


class TestCorrespondenceMatrix:
    """Tests for the correspondence matrix functionality."""

    def test_matrix_shape(self):
        """Matrix should be 9×9."""
        mat = get_correspondence_matrix()
        assert mat.shape == (9, 9)

    def test_matrix_values_in_range(self):
        """All values should be in [0, 1]."""
        mat = get_correspondence_matrix()
        assert np.all(mat >= 0.0)
        assert np.all(mat <= 1.0)

    def test_diagonal_values_are_strong(self):
        """Diagonal correspondences should all be >= 0.85 (strong)."""
        mat = get_correspondence_matrix()
        for i in range(9):
            assert mat[i, i] >= 0.85, (
                f"Diagonal [{i}][{i}] = {mat[i, i]} < 0.85 "
                f"({BLAKE_THEMES[i]} ↔ {PRAGMATISM_THEMES[i]})"
            )

    def test_matrix_is_copy(self):
        """get_correspondence_matrix should return a copy, not a reference."""
        mat1 = get_correspondence_matrix()
        mat2 = get_correspondence_matrix()
        mat1[0, 0] = 999.0
        assert mat2[0, 0] != 999.0

    def test_theme_lists_length(self):
        """All three theme lists should have 9 entries."""
        assert len(BLAKE_THEMES) == 9
        assert len(PRAGMATISM_THEMES) == 9
        assert len(AIF_THEMES) == 9


class TestDiagonalCorrespondences:
    """Tests for the diagonal correspondence extraction."""

    def test_returns_nine_tuples(self):
        """Should return 9 (blake, pragmatism, strength) tuples."""
        diag = get_diagonal_correspondences()
        assert len(diag) == 9

    def test_tuple_structure(self):
        """Each tuple should be (str, str, float)."""
        for blake, prag, strength in get_diagonal_correspondences():
            assert isinstance(blake, str)
            assert isinstance(prag, str)
            assert isinstance(strength, float)

    def test_first_correspondence(self):
        """First diagonal maps Doors of Perception ↔ Organism-Env Transaction."""  # noqa: E501
        diag = get_diagonal_correspondences()
        blake, prag, strength = diag[0]
        assert "Doors" in blake
        assert "Organism" in prag
        assert strength == 0.95


class TestStrongestCorrespondence:
    """Tests for finding the strongest pragmatist match to a Blake theme."""

    def test_doors_of_perception(self):
        """Doors of Perception should map strongest to Organism-Env Transaction."""  # noqa: E501
        theme, strength = get_strongest_correspondence("Doors of Perception")
        assert "Organism" in theme
        assert strength == 0.95

    def test_building_jerusalem(self):
        """Building Jerusalem should map strongest to Community of Inquirers."""  # noqa: E501
        theme, strength = get_strongest_correspondence("Building Jerusalem")
        assert "Community" in theme
        assert strength == 0.95

    def test_invalid_theme_raises(self):
        """Unknown Blake theme should raise ValueError."""
        with pytest.raises(ValueError, match="Unknown Blake theme"):
            get_strongest_correspondence("Nonexistent Theme")


# ============================================================================
# Pandoc Citation Analysis Tests
# ============================================================================

class TestPandocCitationAnalysis:
    """Tests for Pandoc [@key] citation counting."""

    def test_count_pandoc_citations_basic(self):
        """Should count Pandoc citation keys."""
        text = "Some text[@peirce1877] and more[@james1907] and again[@peirce1877]."  # noqa: E501
        counts = count_pandoc_citations(text)
        assert counts["peirce1877"] == 2
        assert counts["james1907"] == 1

    def test_count_pandoc_citations_with_page(self):
        """Should handle citations with page numbers."""
        text = "Quote here[@mead1934, p. 134]"
        counts = count_pandoc_citations(text)
        assert counts["mead1934"] == 1

    def test_count_pandoc_citations_empty(self):
        """Empty text should return empty dict."""
        assert count_pandoc_citations("") == {}

    def test_get_unique_citations(self):
        """Should return set of unique citation keys."""
        text = "Ref[@peirce1877] and[@james1907] and[@peirce1877] and[@blake_america]."  # noqa: E501
        unique = get_unique_citations(text)
        assert unique == {"peirce1877", "james1907", "blake_america"}

    def test_get_unique_citations_no_citations(self):
        """Text without citations should return empty set."""
        assert get_unique_citations("No citations here.") == set()

    def test_grouped_and_suppressed_citations(self):
        """Grouped and author-suppressed citations should all be counted."""
        text = "Text [-@peirce1877] and [@peirce1877; @james1907, p. 42]."
        assert count_pandoc_citations(text) == {
            "peirce1877": 2,
            "james1907": 1,
        }
        assert get_unique_citations(text) == {"peirce1877", "james1907"}

    def test_grouped_citations_with_locators(self):
        """Every key in a grouped citation with locators should be extracted."""
        text = "[@peirce1877, p. 42; @james1907, pp. 3-4]"
        assert count_pandoc_citations(text) == {"peirce1877": 1, "james1907": 1}

    def test_missing_key_second_in_group_is_reported(self, tmp_path):
        """A missing key that appears second in a group should be reported."""
        (tmp_path / "01_intro.md").write_text("[@peirce1877; @missing2000]")
        bib_path = tmp_path / "references.bib"
        bib_path.write_text(
            "@article{peirce1877,\n  title={Fixation},\n}\n"
        )
        missing, unused = validate_citations_against_bib(tmp_path, bib_path)
        assert missing == {"missing2000"}
        assert unused == set()

    def test_get_all_citation_keys(self, tmp_path):
        """Should collect all unique keys across all .md files."""
        (tmp_path / "01.md").write_text("Hello[@peirce1877]")
        (tmp_path / "02.md").write_text("World[@james1907] and[@peirce1877]")
        (tmp_path / "config.yaml").write_text("ignore")

        keys = get_all_citation_keys(tmp_path)
        assert keys == {"peirce1877", "james1907"}

    def test_validate_citations_against_bib(self, tmp_path):
        """Should identify missing and unused bib entries."""
        (tmp_path / "01.md").write_text("Hello[@peirce1877][@unknown_key]")
        bib_path = tmp_path / "references.bib"
        bib_path.write_text(
            "@article{peirce1877,\n  title={Fixation},\n}\n"
            "@book{unused1999,\n  title={Unused},\n}\n"
        )

        missing, unused = validate_citations_against_bib(tmp_path, bib_path)
        assert "unknown_key" in missing
        assert "unused1999" in unused
        assert "peirce1877" not in missing

    def test_get_all_citation_keys_skips_preamble(self, tmp_path):
        """preamble.md should be excluded from citation collection."""
        (tmp_path / "01_intro.md").write_text("[@peirce1877]")
        (tmp_path / "preamble.md").write_text("[@should_be_ignored]")
        keys = get_all_citation_keys(tmp_path)
        assert "peirce1877" in keys
        assert "should_be_ignored" not in keys

    def test_validate_citations_default_bib_path(self, tmp_path):
        """Should find references.bib automatically when bib_path not specified."""
        (tmp_path / "01.md").write_text("[@peirce1877]")
        (tmp_path / "references.bib").write_text(
            "@article{peirce1877, title={Fixation},}\n"
        )
        missing, unused = validate_citations_against_bib(tmp_path)
        assert "peirce1877" not in missing
        assert len(unused) == 0

    def test_validate_citations_missing_bib_file(self, tmp_path):
        """Should handle nonexistent bib file gracefully."""
        (tmp_path / "01.md").write_text("[@peirce1877]")
        missing, unused = validate_citations_against_bib(
            tmp_path, bib_path=tmp_path / "nonexistent.bib"
        )
        assert "peirce1877" in missing

    def test_validate_citations_all_matched(self, tmp_path):
        """No missing or unused when ms and bib keys match exactly."""
        (tmp_path / "01.md").write_text("[@peirce1877]")
        bib = tmp_path / "references.bib"
        bib.write_text("@article{peirce1877, title={Fixation},}\n")
        missing, unused = validate_citations_against_bib(tmp_path, bib)
        assert len(missing) == 0
        assert len(unused) == 0


# ============================================================================
# Word Count Tests
# ============================================================================

class TestWordCount:
    """Tests for word count functionality."""

    def test_simple_text(self):
        """Should count words in plain text."""
        assert count_words("Hello world foo bar") == 4

    def test_strips_markdown(self):
        """Should strip markdown syntax before counting."""
        text = "# Header\n\nSome **bold** text with [a link](http://example.com)."  # noqa: E501
        wc = count_words(text)
        assert wc > 0

    def test_empty_text(self):
        """Empty text should have 0 words."""
        assert count_words("") == 0


# ============================================================================
# Section-Level Analysis Tests
# ============================================================================

class TestSectionLevelAnalysis:
    """Tests for section-level analysis iterating through directories."""

    def test_count_citations_by_section(self, tmp_path):
        """Should count Pandoc citations per section."""
        (tmp_path / "01_test.md").write_text("Hello[@peirce1877]")
        (tmp_path /
         "02_test.md").write_text("World[@james1907] and[@dewey1934]")
        (tmp_path / "config.yaml").write_text("ignore me")

        counts = count_citations_by_section(tmp_path)
        assert len(counts) == 2
        assert counts["01_test.md"] == 1
        assert counts["02_test.md"] == 2

    def test_word_counts_by_section(self, tmp_path):
        (tmp_path / "01_test.md").write_text("Hello world")
        (tmp_path / "02_test.md").write_text("One two three")
        (tmp_path / "config.yaml").write_text("ignore me")

        counts = word_counts_by_section(tmp_path)
        assert len(counts) == 2
        assert counts["01_test.md"] >= 2
        assert counts["02_test.md"] >= 3

    def test_total_word_count(self, tmp_path):
        (tmp_path / "01_test.md").write_text("Hello world")
        (tmp_path / "02_test.md").write_text("One two three")
        (tmp_path / "config.yaml").write_text("ignore me")

        total = total_word_count(tmp_path)
        assert total >= 5

    def test_count_citations_by_section_skips_preamble(self, tmp_path):
        """preamble.md should be excluded from per-section citation counts."""
        (tmp_path / "01.md").write_text("[@peirce1877]")
        (tmp_path / "preamble.md").write_text("[@should_skip]")
        counts = count_citations_by_section(tmp_path)
        assert "preamble.md" not in counts

    def test_word_counts_by_section_skips_preamble(self, tmp_path):
        """preamble.md should be excluded from per-section word counts."""
        (tmp_path / "01.md").write_text("Hello world foo")
        (tmp_path / "preamble.md").write_text("should not appear")
        counts = word_counts_by_section(tmp_path)
        assert "preamble.md" not in counts

    def test_section_scans_ignore_non_section_markdown(self, tmp_path):
        """README, AGENTS, and draft notes should not count as sections."""
        (tmp_path / "01_introduction.md").write_text(
            "Alpha [@peirce1877] beta"
        )
        (tmp_path / "README.md").write_text(
            "Readme [@not_a_citation] words words"
        )
        (tmp_path / "AGENTS.md").write_text("Agent [@also_ignored]")
        (tmp_path / "draft_notes.md").write_text("Draft [@draft_key]")

        assert get_all_citation_keys(tmp_path) == {"peirce1877"}
        assert count_citations_by_section(tmp_path) == {
            "01_introduction.md": 1
        }
        counts = word_counts_by_section(tmp_path)
        assert set(counts) == {"01_introduction.md"}
        assert total_word_count(tmp_path) == counts["01_introduction.md"]

    def test_total_word_count_matches_declared_sections(self):
        """Total word count should equal the sum over the declared sections."""
        from src.manuscript import SECTIONS

        manuscript_dir = Path(__file__).resolve().parent.parent / "docs/manuscript"  # noqa: E501
        counts = word_counts_by_section(manuscript_dir)
        assert set(counts) == set(SECTIONS)
        assert total_word_count(manuscript_dir) == sum(
            counts[name] for name in SECTIONS
        )
