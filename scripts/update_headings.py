#!/usr/bin/env python3
"""
Update Headings Utility

This script updates the manuscript markdown files to enforce a consistent
numbering scheme. It reflects the current heading hierarchy where:
  - 02a contains the parent H1 "Blake's Visionary Epistemology"
  - 02b-02e are H2 sub-sections under that parent
  - 04a contains the parent H1 "The Six Convergences"
  - 04b-04f are H2 sub-sections under that parent

It is designed as a thin orchestrator that directly modifies the file
headers in place based on a predefined mapping dictionary.

Usage:
    python scripts/update_headings.py [--dir TARGET_DIR]
"""

import argparse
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
logger = logging.getLogger("pragmatism_blake.update_headings")

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.headings import update_headings  # noqa: E402


def main():
    """Orchestrate the headings update."""
    parser = argparse.ArgumentParser(
        description="Update markdown manuscript headings format."
    )
    parser.add_argument(
        "--dir", type=Path,
        default=PROJECT_ROOT / "docs/manuscript",
        help="Target directory containing manuscript markdown files"
    )
    args = parser.parse_args()
    if not args.dir.is_dir():
        parser.error(f"--dir must point to a directory: {args.dir}")

    logger.info("=" * 60)
    logger.info("PRAGMATISM-BLAKE HEADINGS UPDATE PIPELINE")
    logger.info("=" * 60)

    update_headings(args.dir)


if __name__ == "__main__":
    main()
