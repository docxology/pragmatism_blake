"""
Analysis utilities for the Blake–Pragmatism manuscript.

Provides functions for constructing correspondence matrices,
counting citations, and analyzing manuscript section structure.
"""

import re
from pathlib import Path
from typing import Iterator, Optional, Sequence

import numpy as np

from infrastructure.core.logging.utils import get_logger

from .sections import SECTIONS

logger = get_logger(__name__)


# ============================================================================
# Correspondence Matrix
# ============================================================================

#: The canonical Blake themes used in the correspondence matrix.
BLAKE_THEMES = [
    "Doors of Perception",
    "Fourfold Vision",
    "Newton's Sleep",
    "Imagination as Existence",
    "Eternity in an Hour",
    "World in a Grain of Sand",
    "Cleansing",
    "Building Jerusalem",
    "Four Zoas",
]

#: The canonical Pragmatism themes used in the correspondence matrix.
PRAGMATISM_THEMES = [
    "Organism-Environment Transaction",
    "Fallibilism & Pluralism",
    "Tenacity / Dogmatism",
    "Ideas as Tools",
    "Temporal Horizon of Inquiry",
    "Radical Empiricism",
    "Method of Science",
    "Community of Inquirers",
    "Six Themes (Bernstein)",
]

#: The canonical Active Inference Framework themes for the triadic bridge.
AIF_THEMES = [
    "Markov Blanket",
    "Hierarchical Generative Model",
    "Prior Dominance",
    "Generative Model as Self",
    "Deep Temporal Modeling",
    "Scale Invariance",
    "Free Energy Minimization",
    "Shared Generative Models / TTOM",
    "Factorized Variational Inference",
]

# Curated correspondence strengths (Blake × Pragmatism)
# Rows = Blake themes, Cols = Pragmatism themes
_BLAKE_PRAGMATISM_MATRIX = np.array([
    [0.95, 0.40, 0.30, 0.50, 0.20, 0.60, 0.70, 0.40, 0.50],  # Doors
    [0.50, 0.90, 0.20, 0.60, 0.30, 0.70, 0.50, 0.40, 0.80],  # Fourfold
    [0.30, 0.20, 0.95, 0.20, 0.10, 0.15, 0.25, 0.15, 0.30],  # Newton
    [0.50, 0.60, 0.20, 0.95, 0.40, 0.50, 0.60, 0.40, 0.70],  # Imagination
    [0.20, 0.30, 0.10, 0.40, 0.90, 0.50, 0.30, 0.20, 0.30],  # Eternity
    [0.60, 0.70, 0.15, 0.50, 0.50, 0.95, 0.40, 0.30, 0.50],  # World
    [0.70, 0.50, 0.25, 0.60, 0.30, 0.40, 0.95, 0.50, 0.60],  # Cleansing
    [0.40, 0.40, 0.15, 0.40, 0.20, 0.30, 0.50, 0.95, 0.60],  # Jerusalem
    [0.50, 0.80, 0.30, 0.70, 0.30, 0.50, 0.60, 0.60, 0.90],  # Zoas
])


def get_correspondence_matrix() -> np.ndarray:
    """
    Return the 9×9 Blake–Pragmatism correspondence matrix.

    Returns:
        numpy array of shape (9, 9) with values in [0, 1].
    """
    return _BLAKE_PRAGMATISM_MATRIX.copy()


def get_diagonal_correspondences() -> list[tuple[str, str, float]]:
    """
    Return the primary (diagonal) correspondences as (blake, pragmatism, strength) tuples.  # noqa: E501

    Returns:
        List of 9 tuples with the strongest one-to-one mappings.
    """
    result = []
    for i in range(len(BLAKE_THEMES)):
        result.append((
            BLAKE_THEMES[i],
            PRAGMATISM_THEMES[i],
            float(_BLAKE_PRAGMATISM_MATRIX[i, i]),
        ))
    return result


def get_strongest_correspondence(blake_theme: str) -> tuple[str, float]:
    """
    Given a Blake theme, return the strongest corresponding Pragmatism theme.

    Args:
        blake_theme: Name of the Blake theme.

    Returns:
        Tuple of (pragmatism_theme, strength).

    Raises:
        ValueError: If blake_theme is not in BLAKE_THEMES.
    """
    if blake_theme not in BLAKE_THEMES:
        raise ValueError(
            f"Unknown Blake theme: '{blake_theme}'. "
            f"Must be one of: {BLAKE_THEMES}"
        )
    idx = BLAKE_THEMES.index(blake_theme)
    row = _BLAKE_PRAGMATISM_MATRIX[idx]
    best_col = int(np.argmax(row))
    return PRAGMATISM_THEMES[best_col], float(row[best_col])


# ============================================================================
# Citation Analysis — Pandoc [@key] Format
# ============================================================================

# Pandoc citation groups: bracketed runs containing at least one @ citation.
_PANDOC_CITE_GROUP_RE = re.compile(r'\[([^\[\]]*@[^\[\]]*)\]')

# A citation key inside a group. Pandoc suppresses author names with a
# leading hyphen, as in [-@key].
_PANDOC_CITE_KEY_RE = re.compile(r'(?<![\w@])-?@([\w][\w:.#$%&+?<>~/-]*)')


def _iter_pandoc_citation_keys(text: str) -> Iterator[str]:
    """Yield every Pandoc citation key in text in encounter order.

    Handles single citations (``[@key]``), grouped citations
    (``[@a; @b]``), locators (``[@key, p. 42]``), and author-suppressed
    citations (``[-@key]``).
    """
    for group in _PANDOC_CITE_GROUP_RE.finditer(text):
        yield from _PANDOC_CITE_KEY_RE.findall(group.group(1))


def count_pandoc_citations(text: str) -> dict[str, int]:
    """
    Count occurrences of each Pandoc citation key ``[@key]`` in the text.

    Args:
        text: Markdown text to analyze.

    Returns:
        Dictionary mapping citation keys to their occurrence counts.
    """
    counts: dict[str, int] = {}
    for ref in _iter_pandoc_citation_keys(text):
        counts[ref] = counts.get(ref, 0) + 1
    return counts


def get_unique_citations(text: str) -> set[str]:
    """
    Return the set of unique Pandoc citation keys ``[@key]`` in the text.

    Args:
        text: Markdown text to analyze.

    Returns:
        Set of unique citation key strings.
    """
    return set(_iter_pandoc_citation_keys(text))


# Markdown files that live alongside the sections but are never authored chapters.
_NON_SECTION_MARKDOWN = frozenset({"README.md", "AGENTS.md", "preamble.md"})


def _iter_section_files(
    manuscript_dir: Path,
    sections: Optional[Sequence[str]] = None,
) -> Iterator[Path]:
    """Yield the Markdown files that belong to the manuscript.

    When ``sections`` is given, only those files are considered. Otherwise the
    canonical section list is used when any of those files exist in the
    directory; for ad-hoc directories (such as tests) numbered Markdown files
    stand in for sections while prose documents are still skipped.
    """
    if sections is not None:
        names = list(sections)
    else:
        canonical = [
            name for name in SECTIONS if (manuscript_dir / name).is_file()
        ]
        if canonical:
            names = canonical
        else:
            names = sorted(
                path.name for path in manuscript_dir.glob("*.md")
                if path.name not in _NON_SECTION_MARKDOWN
                and not path.name.startswith(".")
                and path.name[0].isdigit()
            )
    for name in names:
        path = manuscript_dir / name
        if path.is_file():
            yield path


def get_all_citation_keys(
    manuscript_dir: Path,
    sections: Optional[Sequence[str]] = None,
) -> set[str]:
    """
    Collect every unique ``[@key]`` citation across the manuscript sections.

    Args:
        manuscript_dir: Path to the manuscript directory.
        sections: Optional explicit list of section filenames. Defaults to the
            canonical manuscript sections that exist in ``manuscript_dir``.

    Returns:
        Set of all unique citation keys used in the manuscript.
    """
    all_keys: set[str] = set()
    for md_file in _iter_section_files(manuscript_dir, sections):
        text = md_file.read_text(encoding="utf-8")
        all_keys.update(get_unique_citations(text))
    logger.info("Found %d unique citation keys across manuscript", len(all_keys))  # noqa: E501
    return all_keys


def validate_citations_against_bib(
    manuscript_dir: Path,
    bib_path: Optional[Path] = None,
    sections: Optional[Sequence[str]] = None,
) -> tuple[set[str], set[str]]:
    """
    Cross-check manuscript ``[@key]`` citations against ``references.bib``.

    Args:
        manuscript_dir: Path to the manuscript directory.
        bib_path: Path to the BibTeX file. Defaults to
            ``manuscript_dir / "references.bib"``.
        sections: Optional explicit list of section filenames. Defaults to the
            canonical manuscript sections that exist in ``manuscript_dir``.

    Returns:
        Tuple of (missing_from_bib, unused_in_manuscript).
    """
    if bib_path is None:
        bib_path = manuscript_dir / "references.bib"

    # Parse bib keys from @type{key, lines
    bib_keys: set[str] = set()
    if bib_path.exists():
        bib_text = bib_path.read_text(encoding="utf-8")
        bib_keys = set(re.findall(r'@\w+\{\s*([\w\-]+)\s*,', bib_text))
        logger.info("Found %d keys in %s", len(bib_keys), bib_path.name)
    else:
        logger.warning("BibTeX file not found: %s", bib_path)

    ms_keys = get_all_citation_keys(manuscript_dir, sections)

    missing = ms_keys - bib_keys
    unused = bib_keys - ms_keys

    if missing:
        logger.warning(
            "Citations in manuscript but NOT in bib: %s", sorted(missing))
    if unused:
        logger.info("Keys in bib but not cited in manuscript: %s",
                    sorted(unused))

    return missing, unused


def count_citations_by_section(
    manuscript_dir: Path,
    sections: Optional[Sequence[str]] = None,
) -> dict[str, int]:
    """
    Count unique Pandoc citations ``[@key]`` in each manuscript section.

    Args:
        manuscript_dir: Path to the manuscript directory.
        sections: Optional explicit list of section filenames. Defaults to the
            canonical manuscript sections that exist in ``manuscript_dir``.

    Returns:
        Dictionary mapping section filenames to unique citation counts.
    """
    results = {}
    for md_file in _iter_section_files(manuscript_dir, sections):
        text = md_file.read_text(encoding="utf-8")
        unique = get_unique_citations(text)
        results[md_file.name] = len(unique)
        logger.info("  %s: %d unique citations", md_file.name, len(unique))
    return results


# ============================================================================
# Word Count Analysis
# ============================================================================

def count_words(text: str) -> int:
    """
    Count words in text, stripping markdown syntax.

    Args:
        text: Markdown text.

    Returns:
        Word count.
    """
    clean = re.sub(r'\[.*?\]\(.*?\)', '', text)
    clean = re.sub(r'\$.*?\$', '', clean)
    clean = re.sub(r'```.*?```', '', clean, flags=re.DOTALL)
    clean = re.sub(r'[#*>`|_\-]', ' ', clean)
    return len(clean.split())


def word_counts_by_section(
    manuscript_dir: Path,
    sections: Optional[Sequence[str]] = None,
) -> dict[str, int]:
    """
    Calculate word counts for each manuscript section.

    Args:
        manuscript_dir: Path to the manuscript directory.
        sections: Optional explicit list of section filenames. Defaults to the
            canonical manuscript sections that exist in ``manuscript_dir``.

    Returns:
        Dictionary mapping section filenames to word counts.
    """
    results = {}
    for md_file in _iter_section_files(manuscript_dir, sections):
        text = md_file.read_text(encoding="utf-8")
        wc = count_words(text)
        results[md_file.name] = wc
        logger.info("  %s: %d words", md_file.name, wc)
    return results


def total_word_count(
    manuscript_dir: Path,
    sections: Optional[Sequence[str]] = None,
) -> int:
    """
    Calculate total word count across all manuscript sections.

    Args:
        manuscript_dir: Path to the manuscript directory.
        sections: Optional explicit list of section filenames. Defaults to the
            canonical manuscript sections that exist in ``manuscript_dir``.

    Returns:
        Total word count.
    """
    counts = word_counts_by_section(manuscript_dir, sections)
    total = sum(counts.values())
    logger.info("Total manuscript word count: %d", total)
    return total
