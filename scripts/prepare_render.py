#!/usr/bin/env python3
"""Prepare the manuscript and renderer registries after native figure generation."""

from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.publication import prepare_publication
from infrastructure.rendering.manuscript_injection import write_resolved_manuscript_tree


def main() -> None:
    variables = prepare_publication(PROJECT_ROOT)
    print(write_resolved_manuscript_tree(PROJECT_ROOT, variables))


if __name__ == "__main__":
    main()
