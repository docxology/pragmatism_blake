"""Pytest configuration for pragmatism_blake tests.

Adds the template root to sys.path so that infrastructure/ is importable,
and forces a headless matplotlib backend.
"""

import os
import sys
from pathlib import Path

# Force headless backend for matplotlib in tests.
# This runs before any test imports, so figures.py won't need matplotlib.use().
os.environ.setdefault("MPLBACKEND", "Agg")

# Add the template root to sys.path so infrastructure/ is importable as a package.
# The project lives at template/projects/pragmatism_blake, so root is 3 levels up.
TEMPLATE_ROOT = str(Path(__file__).resolve().parent.parent.parent.parent)
if TEMPLATE_ROOT not in sys.path:
    sys.path.insert(0, TEMPLATE_ROOT)
