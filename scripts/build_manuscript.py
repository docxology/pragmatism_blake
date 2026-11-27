#!/usr/bin/env python3
"""
Thin orchestrator: assemble modular manuscript sections.

All logic lives in src/manuscript.py. This script only handles
CLI entry, logging setup, and status reporting.
"""

import logging
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
)
logger = logging.getLogger("pragmatism_blake.build_manuscript")

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.manuscript import (assemble_manuscript,  # noqa: E402
                            validate_sections, write_output)

from src.publication import resolve_manuscript_text  # noqa: E402

MANUSCRIPT_DIR = PROJECT_ROOT / "docs/manuscript"
OUTPUT_DIR = PROJECT_ROOT / "output"


def main():
    """Orchestrate the manuscript assembly pipeline."""
    logger.info("=" * 60)
    logger.info("PRAGMATISM-BLAKE MANUSCRIPT ASSEMBLY PIPELINE")
    logger.info("=" * 60)

    section_paths = validate_sections(MANUSCRIPT_DIR)
    combined = resolve_manuscript_text(PROJECT_ROOT, assemble_manuscript(section_paths))
    output_path = write_output(combined, OUTPUT_DIR)

    logger.info("=" * 60)
    logger.info("MANUSCRIPT ASSEMBLY COMPLETE: %s", output_path)
    logger.info("=" * 60)


if __name__ == "__main__":
    main()
