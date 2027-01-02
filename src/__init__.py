"""
Pragmatism-Blake manuscript analysis utilities.

Provides:
- Correspondence matrix construction and querying
- Pandoc citation analysis and BibTeX validation
- Section word-count analysis
- Manuscript assembly and validation
- Publication-quality figure generation
"""

import os
import sys

# A standalone checkout can point at its separate template checkout.
_template_checkout = os.environ.get("TEMPLATE_REPO_ROOT")
if _template_checkout and _template_checkout not in sys.path:
    sys.path.append(_template_checkout)

__version__ = "2027.01.01"  # Keep in sync with [project].version in pyproject.toml

# Public API re-exports
from .analysis import (AIF_THEMES, BLAKE_THEMES, PRAGMATISM_THEMES,
                       count_citations_by_section, count_pandoc_citations,
                       count_words, get_all_citation_keys,
                       get_correspondence_matrix, get_diagonal_correspondences,
                       get_strongest_correspondence, get_unique_citations,
                       total_word_count, validate_citations_against_bib,
                       word_counts_by_section)
from .figures import (generate_all_figures, generate_correspondence_heatmap,
                      generate_genealogy_pedigree, generate_mosaic,
                      generate_triadic_bridge)
from .headings import update_headings
from .manuscript import (SECTIONS, assemble_manuscript, count_citations,
                         count_figures, count_tables, validate_sections,
                         write_output)

__all__ = [
    # Analysis
    "BLAKE_THEMES", "PRAGMATISM_THEMES", "AIF_THEMES",
    "get_correspondence_matrix", "get_diagonal_correspondences",
    "get_strongest_correspondence",
    "count_pandoc_citations", "get_unique_citations",
    "get_all_citation_keys", "validate_citations_against_bib",
    "count_citations_by_section",
    "count_words", "word_counts_by_section", "total_word_count",
    # Manuscript
    "SECTIONS", "validate_sections", "assemble_manuscript", "write_output",
    "count_citations", "count_figures", "count_tables",
    # Figures
    "generate_genealogy_pedigree", "generate_correspondence_heatmap",
    "generate_triadic_bridge", "generate_mosaic", "generate_all_figures",
    # Headings
    "update_headings",
]
