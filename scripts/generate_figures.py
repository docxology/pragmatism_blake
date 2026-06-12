#!/usr/bin/env python3
"""
Thin orchestrator: generate publication-quality figures.

All logic lives in src/figures.py. This script only handles
CLI entry, logging setup, and status reporting.

Also copies source figures (Blake illuminated pages) from
the project's figures/ directory to output/figures/ so the
PDF rendering pipeline can resolve all figure references.
"""

import logging
import os
import sys
from pathlib import Path

# Force headless matplotlib backend before any figure imports
os.environ.setdefault("MPLBACKEND", "Agg")

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
)
logger = logging.getLogger("pragmatism_blake.generate_figures")

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.figures import generate_all_figures  # noqa: E402


def main():
    """Orchestrate the figure generation pipeline."""
    logger.info("=" * 60)
    logger.info("PRAGMATISM-BLAKE FIGURE GENERATION PIPELINE")
    logger.info("=" * 60)

    output_dir = PROJECT_ROOT / "output" / "figures"
    output_dir.mkdir(parents=True, exist_ok=True)

    # Step 1: Generate analytical figures & copy source figures
    all_figures = generate_all_figures(output_dir, project_root=PROJECT_ROOT)

    logger.info("=" * 60)
    logger.info("ALL FIGURES READY (%d figures)", len(all_figures))
    for fig_path in all_figures:
        logger.info("   -> %s", fig_path)
    logger.info("=" * 60)


if __name__ == "__main__":
    main()
