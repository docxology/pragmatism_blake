"""Pytest configuration for pragmatism_blake tests.

Adds the template checkout named by TEMPLATE_REPO_ROOT to sys.path so that
infrastructure/ is importable, and forces a headless matplotlib backend.
"""

import os
import sys
from pathlib import Path

import pytest

# Force headless backend for matplotlib in tests.
# This runs before any test imports, so figures.py won't need matplotlib.use().
os.environ.setdefault("MPLBACKEND", "Agg")

# Add the pinned template checkout to sys.path before tests import src/.
_template_root = os.environ.get("TEMPLATE_REPO_ROOT")
if not _template_root:
    raise pytest.UsageError(
        "TEMPLATE_REPO_ROOT is not set. Point it at the pinned docxology/template "
        "checkout; see README.md#reproduce-the-manuscript."
    )

TEMPLATE_ROOT = Path(_template_root).expanduser().resolve()
if not (TEMPLATE_ROOT / "infrastructure").is_dir():
    raise pytest.UsageError(
        f"TEMPLATE_REPO_ROOT={_template_root!r} does not contain an infrastructure "
        "package. Point it at the pinned docxology/template checkout; see "
        "README.md#reproduce-the-manuscript."
    )

TEMPLATE_ROOT_STR = str(TEMPLATE_ROOT)
if TEMPLATE_ROOT_STR not in sys.path:
    sys.path.insert(0, TEMPLATE_ROOT_STR)
