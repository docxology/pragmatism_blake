"""Canonical ordering of the authored manuscript sections.

Kept in a small leaf module so analysis helpers and the assembler share one
source of truth without importing each other.
"""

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
