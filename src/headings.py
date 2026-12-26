"""
Headings update module for ensuring consistent numbering.

Contains logic for updating manuscript markdown files to enforce a consistent
numbering scheme. Scripts call these functions as thin orchestrators.
"""

from pathlib import Path

from infrastructure.core.logging.utils import get_logger

logger = get_logger(__name__)

#: Default heading renaming map for the manuscript's structural normalisation.
#: Format: filename -> (old_start, new_start). H1 files use ``#``; sub-sections use ``##``.
HEADING_MAPPING = {
    "01_introduction.md": (
        "# 1. Introduction:",
        "# Introduction:",
    ),
    "02a_anti_lockean_revolution.md": (
        "# 2. Blake's Visionary Epistemology:",
        "# Blake's Visionary Epistemology:",
    ),
    "02b_fourfold_vision.md": (
        "## 2.2 Fourfold Vision",
        "## Fourfold Vision",
    ),
    "02c_four_zoas.md": (
        "## 2.3 The Four Zoas:",
        "## The Four Zoas:",
    ),
    "02d_doors_of_perception.md": (
        "## 2.4 The Doors of Perception",
        "## The Doors of Perception",
    ),
    "02e_illuminated_method.md": (
        "## 2.5 Illuminated Printing",
        "## Illuminated Printing",
    ),
    "03_pragmatism_foundations.md": (
        "# 3. American Pragmatism from Peirce to Brandom:",
        "# American Pragmatism from Peirce to Brandom:",
    ),
    "04a_convergence_inquiry.md": (
        "# 4. The Six Convergences:",
        "# The Six Convergences:",
    ),
    "04b_truth_imagination.md": (
        "## 4.2 Convergence 2: Truth as Living Process —",
        "## Convergence 2: Truth as Living Process —",
    ),
    "04c_experience_perception.md": (
        "## 4.3 Convergence 3: Experience as Transaction —",
        "## Convergence 3: Experience as Transaction —",
    ),
    "04d_social_selves.md": (
        "## 4.4 Convergence 4: The Social Constitution of the Self —",
        "## Convergence 4: The Social Constitution of the Self —",
    ),
    "04e_neopragmatism_blake.md": (
        "## 4.5 Convergence 5: Anti-Representationalism —",
        "## Convergence 5: Anti-Representationalism —",
    ),
    "04f_synergetics_operationalism.md": (
        "## 4.6 Convergence 6: Synergetics and Pragmatic Geometry —",
        "## Convergence 6: Synergetics and Pragmatic Geometry —",
    ),
    "05_active_inference_bridge.md": (
        "# 5. The Active Inference Bridge:",
        "# The Active Inference Bridge:",
    ),
    "06_conclusion.md": (
        "# 6. Conclusion:",
        "# Conclusion:",
    ),
}


def update_headings(target_dir: str | Path) -> None:
    """Iterate through target directory and replace headings based on HEADING_MAPPING."""
    target_path = Path(target_dir)
    if not target_path.is_dir():
        logger.error("Target directory does not exist: %s", target_path)
        return

    updated_count = 0
    for filename, (old_start, new_start) in HEADING_MAPPING.items():
        filepath = target_path / filename
        if filepath.exists():
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()

            lines = content.split('\n')
            modified = False
            for i, line in enumerate(lines):
                # Only rewrite the complete authored heading prefix. A generic
                # prefix/title match would also catch already-normalized headings
                # (for example "## Fourfold Vision") and strip characters that are
                # not part of old_start.
                if line.startswith(old_start):
                    lines[i] = new_start + line[len(old_start):]
                    modified = True
                    break

            if modified:
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write('\n'.join(lines))
                logger.info("Updated heading in %s", filename)
                updated_count += 1
        else:
            logger.warning("File not found, skipping: %s", filename)

    logger.info("Finished updating %d files.", updated_count)
