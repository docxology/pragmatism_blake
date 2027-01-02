"""Tests for headings.py module."""
import subprocess
import sys
from pathlib import Path

import pytest

from src.headings import HEADING_MAPPING, update_headings


@pytest.mark.parametrize("existing_file", [False, True])
def test_headings_cli_rejects_invalid_target(tmp_path, existing_file):
    script = Path(__file__).resolve().parents[1] / "scripts" / "update_headings.py"
    path = tmp_path / "input"
    if existing_file:
        path.write_bytes(b"keep me")

    result = subprocess.run(
        [sys.executable, str(script), "--dir", str(path)],
        capture_output=True,
        text=True,
        timeout=15,
    )

    assert result.returncode == 2
    assert "--dir must point to a directory" in result.stderr
    assert str(path) in result.stderr
    if existing_file:
        assert path.read_bytes() == b"keep me"
    else:
        assert not path.exists()


class TestUpdateHeadings:
    """Tests for update_headings() function."""

    def test_updates_h1_heading(self, tmp_path):
        """Should replace old H1 heading with new heading."""
        md_file = tmp_path / "01_introduction.md"
        md_file.write_text("# 1. Introduction: Some content\n\nBody text.")

        update_headings(tmp_path)

        content = md_file.read_text()
        assert content.startswith("# Introduction: Some content")
        assert "# 1. Introduction:" not in content

    def test_updates_h2_heading(self, tmp_path):
        """Should replace old H2 heading with new heading."""
        md_file = tmp_path / "02b_fourfold_vision.md"
        md_file.write_text("## 2.2 Fourfold Vision\n\nContent here.")

        update_headings(tmp_path)

        content = md_file.read_text()
        assert content.startswith("## Fourfold Vision")
        assert "## 2.2 Fourfold Vision" not in content

    def test_skips_missing_files(self, tmp_path):
        """Should skip files that don't exist without raising."""
        # Only create one of the many mapped files
        md_file = tmp_path / "06_conclusion.md"
        md_file.write_text("# 6. Conclusion: Final thoughts.\n")

        # Should not raise even though other mapped files are absent
        update_headings(tmp_path)

        content = md_file.read_text()
        assert content.startswith("# Conclusion:")

    def test_no_change_when_heading_not_found(self, tmp_path):
        """Should not modify file if old heading is absent."""
        md_file = tmp_path / "07_references.md"
        original = "# References\n\nSome refs."
        md_file.write_text(original)

        update_headings(tmp_path)

        # File not changed — old heading was already the new style
        assert md_file.read_text() == original

    def test_invalid_directory(self, tmp_path):
        """Should log error and return (not raise) for nonexistent directory."""
        nonexistent = tmp_path / "does_not_exist"
        # Should not raise
        update_headings(nonexistent)

    def test_multiple_files_updated(self, tmp_path):
        """Should update all matching files in one call."""
        files = {
            "01_introduction.md": "# 1. Introduction: X\n",
            "03_pragmatism_foundations.md": "# 3. American Pragmatism from Peirce to Brandom: Y\n",
            "06_conclusion.md": "# 6. Conclusion: Z\n",
        }
        for name, content in files.items():
            (tmp_path / name).write_text(content)

        update_headings(tmp_path)

        assert (tmp_path / "01_introduction.md").read_text().startswith("# Introduction:")
        assert (tmp_path / "03_pragmatism_foundations.md").read_text().startswith(
            "# American Pragmatism from Peirce to Brandom:"
        )
        assert (tmp_path / "06_conclusion.md").read_text().startswith("# Conclusion:")

    def test_heading_mapping_has_entries(self):
        """HEADING_MAPPING should be non-empty with valid structure."""
        assert len(HEADING_MAPPING) > 0
        for filename, (old_start, new_start) in HEADING_MAPPING.items():
            assert filename.endswith(".md")
            assert old_start.startswith("#")
            assert new_start.startswith("#")


    def test_already_normalized_generic_heading_is_byte_identical(self, tmp_path):
        """An already-normalized same-title heading must not be truncated."""
        md_file = tmp_path / "02b_fourfold_vision.md"
        original = "## Fourfold Vision\n\nBody stays exactly as authored.\n"
        md_file.write_text(original)

        update_headings(tmp_path)

        assert md_file.read_text() == original

    def test_exact_numbered_heading_still_normalizes(self, tmp_path):
        md_file = tmp_path / "02b_fourfold_vision.md"
        md_file.write_text("## 2.2 Fourfold Vision\n\nBody.\n")

        update_headings(tmp_path)

        assert md_file.read_text().startswith("## Fourfold Vision\n\nBody.")
