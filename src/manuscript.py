"""
Manuscript assembly module for the Blake-Pragmatism project.

Contains all logic for validating, analyzing, and assembling
the modular manuscript sections. Scripts call these functions
as thin orchestrators.
"""

import re
from pathlib import Path

from infrastructure.core.logging.utils import get_logger

from .analysis import count_words, get_unique_citations

logger = get_logger(__name__)

# Matches Markdown table separator rows: |---|---|, | :--- | ---: |, etc.
_TABLE_SEPARATOR_RE = re.compile(r'^\|[\s\-:|]+\|')

#: Ordered list of manuscript section filenames assembled into the combined manuscript.
SECTIONS = [
    "00_abstract.md",
    "01_introduction.md",
    "02a_anti_lockean_revolution.md",
    "02b_fourfold_vision.md",
    "02c_four_zoas.md",
    "02d_doors_of_perception.md",
    "02e_illuminated_method.md",
    "03_pragmatism_foundations.md",
    "04a_convergence_inquiry.md",
    "04b_truth_imagination.md",
    "04c_experience_perception.md",
    "04d_social_selves.md",
    "04e_neopragmatism_blake.md",
    "04f_synergetics_operationalism.md",
    "05_active_inference_bridge.md",
    "06_conclusion.md",
    "07_america_prophecy_text.md",
]


def validate_sections(manuscript_dir: Path) -> list[Path]:
    """
    Validate that all expected manuscript sections exist and contain content.

    Args:
        manuscript_dir: Path to the manuscript directory.

    Returns:
        List of validated section file paths.

    Raises:
        FileNotFoundError: If any section is missing.
        ValueError: If any section is empty.
    """
    logger.info("Validating %d manuscript sections...", len(SECTIONS))
    paths = []

    for section in SECTIONS:
        path = manuscript_dir / section
        if not path.exists():
            raise FileNotFoundError(f"Missing manuscript section: {path}")
        if path.stat().st_size == 0:
            raise ValueError(f"Empty manuscript section: {path}")
        paths.append(path)
        logger.info("  %s (%d bytes)", section, path.stat().st_size)

    logger.info("All %d sections validated.", len(SECTIONS))
    return paths


def count_citations(text: str) -> int:
    """Count unique Pandoc ``[@key]`` citations in the text."""
    return len(get_unique_citations(text))


def count_figures(text: str) -> int:
    """Count markdown image references ``![...](...)`` in the text."""
    return len(re.findall(r'!\[.*?\]\(.*?\)', text))


def count_tables(text: str) -> int:
    """Count markdown tables in the text.

    Separator rows (``|---|---|``) are not counted as content rows, so a
    minimal table (header + separator + 1 data row) returns 1.
    """
    tables = 0
    in_table = False
    count = 0  # non-separator pipe rows in current table
    for line in text.split('\n'):
        stripped = line.strip()
        if stripped.startswith('|'):
            in_table = True
            if not _TABLE_SEPARATOR_RE.match(stripped):
                count += 1  # header or data row
        else:
            if in_table and count >= 2:
                tables += 1
            in_table = False
            count = 0
    if in_table and count >= 2:
        tables += 1
    return tables


def assemble_manuscript(section_paths: list[Path]) -> str:
    """
    Assemble all sections into a single manuscript string.

    Args:
        section_paths: Ordered list of section file paths.

    Returns:
        The combined manuscript text.
    """
    logger.info("Assembling manuscript from %d sections...",
                len(section_paths))

    parts = []
    total_words = 0
    total_citations: set[str] = set()
    total_figures = 0

    for path in section_paths:
        try:
            content = path.read_text(encoding="utf-8")
        except (FileNotFoundError, PermissionError, UnicodeDecodeError) as e:
            raise ValueError(
                f"Failed to read manuscript section {path.name}: {e}"
            ) from e
        words = count_words(content)
        citations = get_unique_citations(content)
        figs = count_figures(content)
        total_words += words
        total_citations.update(citations)
        total_figures += figs

        logger.info("  %s  %d words, %d citations, %d figures",
                    path.name, words, len(citations), figs)
        parts.append(content)

    # Use double newlines between sections (not --- which creates
    # unwanted horizontal rules / LaTeX page breaks)
    manuscript = "\n\n".join(parts)

    logger.info("MANUSCRIPT STATISTICS")
    logger.info("  Total sections:   %d", len(section_paths))
    logger.info("  Total words:      %d", total_words)
    logger.info("  Unique citations: %d", len(total_citations))
    logger.info("  Total figures:    %d", total_figures)
    logger.info("  Tables:           %d", count_tables(manuscript))

    return manuscript


def write_output(manuscript: str, output_dir: Path) -> Path:
    """
    Write assembled manuscript to output directory.

    Args:
        manuscript: The assembled manuscript text.
        output_dir: Directory to write to.

    Returns:
        Path to the written file.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "assembled_manuscript.md"
    output_path.write_text(manuscript, encoding="utf-8")
    logger.info("Assembled manuscript written to: %s (%d bytes)",
                output_path, output_path.stat().st_size)
    return output_path
