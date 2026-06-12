"""Tests for manuscript.py module."""
from src.manuscript import (SECTIONS, assemble_manuscript, count_citations,
                            count_figures, count_tables, validate_sections,
                            write_output)
from src.analysis import count_words
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


def test_validate_sections(tmp_path):
    """Should validate all sections exist and are non-empty."""
    for sec in SECTIONS:
        f = tmp_path / sec
        f.write_text("dummy")

    paths = validate_sections(tmp_path)
    assert len(paths) == len(SECTIONS)

    # Test missing file
    (tmp_path / SECTIONS[0]).unlink()
    with pytest.raises(FileNotFoundError):
        validate_sections(tmp_path)


def test_validate_sections_empty_file(tmp_path):
    """Should raise ValueError for empty sections."""
    for sec in SECTIONS:
        f = tmp_path / sec
        f.write_text("d")
    (tmp_path / SECTIONS[0]).write_text("")
    with pytest.raises(ValueError, match="Empty manuscript section"):
        validate_sections(tmp_path)


def test_count_words():
    """Should count words in text, stripping markdown syntax."""
    text = "Hello world [link](url) $math$ `code` # Header"
    assert count_words(text) >= 3


def test_count_citations():
    """Should count unique Pandoc [@key] citations."""
    text = "Here[@peirce1877] and[@james1907] and[@peirce1877]."
    assert count_citations(text) == 2  # 2 unique keys


def test_count_citations_empty():
    """No citations should return 0."""
    assert count_citations("No citations here.") == 0


def test_count_figures():
    """Should count markdown image references."""
    text = "![Fig 1](fig1.png)\nText\n![Fig 2](fig2.png)"
    assert count_figures(text) == 2


def test_count_figures_none():
    """Text without images should return 0."""
    assert count_figures("No images here.") == 0


def test_count_tables():
    """Should count markdown tables."""
    text = '''
| Col1 | Col2 |
|---|---|
| A | B |
'''
    assert count_tables(text) == 1


def test_assemble_manuscript(tmp_path):
    """Should assemble sections with double-newline separator (not ---)."""
    p1 = tmp_path / "1.md"
    p2 = tmp_path / "2.md"
    p1.write_text("Hello[@peirce1877]")
    p2.write_text("World[@james1907]")

    text = assemble_manuscript([p1, p2])
    assert "Hello" in text
    assert "World" in text
    # Should NOT contain --- separator (causes LaTeX page breaks)
    assert "\n\n---\n\n" not in text


def test_write_output(tmp_path):
    """Should write manuscript to output directory."""
    out_dir = tmp_path / "out"
    path = write_output("Content", out_dir)
    assert path.exists()
    assert path.read_text() == "Content"


def test_count_tables_trailing_table():
    """Table at very end of document (no trailing newline) should be counted."""
    text = "| A | B |\n|---|---|\n| 1 | 2 |"  # no trailing newline
    assert count_tables(text) == 1


def test_assemble_manuscript_missing_file(tmp_path):
    """Should raise ValueError when a section file doesn't exist."""
    missing = tmp_path / "nonexistent.md"
    with pytest.raises(ValueError, match="Failed to read"):
        assemble_manuscript([missing])
