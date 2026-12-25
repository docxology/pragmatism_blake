"""Publish figures and evidence with references to their project inputs."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

from .analysis import BLAKE_THEMES, PRAGMATISM_THEMES, get_correspondence_matrix
from .manuscript import validate_sections


VOLUME_SOURCE = Path("assets/synergetics_volumes.csv")
BIBLIOGRAPHY = Path("docs/manuscript/references.bib")
FIGURE = re.compile(r"^!\[(?P<caption>.+)\]\(figures/(?P<filename>[\w.-]+)\)\{#(?P<label>fig:[\w-]+)")
BIB_ENTRY = re.compile(r"^@\w+\{([^,]+),\s*(.*?)(?=^@\w+\{|\Z)", re.M | re.S)
BIB_YEAR = re.compile(r"\byear\s*=\s*\{(\d{4})\}", re.I)
NUMBER = re.compile(r"(?<![\w.])-?\d+(?:\.\d+)?(?![\w.])")

FIGURE_SOURCES = {
    "america_illuminated_mosaic.png": (
        "assets/america_pages", "A grid of illuminated pages from Blake's America a Prophecy."
    ),
    "correspondence_heatmap.png": (
        "src/analysis.py", "A clustered heatmap of the author's ratings for Blake and pragmatist theme pairs."
    ),
    "genealogy_pedigree.png": (
        "src/figures.py", "Directed graph showing proposed intellectual lineages and cross-tradition connections."
    ),
    "triadic_bridge.png": (
        "src/figures.py", "Triangular diagram connecting Blake, American pragmatism, and Active Inference."
    ),
    "shores_of_revolution.png": (
        "figures/shores_of_revolution.png", "Illustration of revolutionary figures on a stormy shore."
    ),
    "america_page_09.png": (
        "figures/america_page_09.png", "Blake's illuminated frontispiece with a chained figure."
    ),
    "urizen_descends.png": (
        "figures/urizen_descends.png", "Urizen descends and pours snow over the Atlantic."
    ),
    "shaking_mental_chains.png": (
        "figures/shaking_mental_chains.png", "Illustration of the governors breaking golden chains."
    ),
    "angels_descend.png": (
        "figures/angels_descend.png", "Illustration of angels descending to join the revolutionary figures."
    ),
    "five_gates_consumed.png": (
        "figures/five_gates_consumed.png", "Illustration of gates collapsing amid flames."
    ),
    "orc_urizen_dynamics.png": (
        "figures/orc_urizen_dynamics.png", "Blake's figures Orc and Urizen face one another across fire and ice."
    ),
    "america_final_plate.png": (
        "figures/america_final_plate.png", "The closing illuminated page of Blake's America a Prophecy."
    ),
}


def _volume_rows(project_root: Path) -> list[dict[str, str]]:
    with (project_root / VOLUME_SOURCE).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def _volume_table(rows: list[dict[str, str]]) -> str:
    header = ["| # | Shape | IVM Volume | XYZ Volume | Notes |", "|---|---|---|---|---|"]
    return "\n".join(header + ["| " + " | ".join(row.values()) + " |" for row in rows])


def resolve_manuscript_text(project_root: Path, manuscript: str) -> str:
    """Resolve results used by the project's standalone Markdown export."""
    return manuscript.replace("{{SYNERGETICS_VOLUMES}}", _volume_table(_volume_rows(project_root)))


def _write_json(path: Path, payload: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def prepare_publication(project_root: Path) -> dict[str, str]:
    """Write native outputs required by the pinned renderer and return variables."""
    output = project_root / "output"
    figures = output / "figures"
    matches = []
    unregistered: set[str] = set()
    for section_path in validate_sections(project_root / "docs/manuscript"):
        for line in section_path.read_text(encoding="utf-8").splitlines():
            match = FIGURE.match(line)
            if not match:
                continue
            if match["filename"] not in FIGURE_SOURCES:
                unregistered.add(match["filename"])
            matches.append(match)

    if unregistered:
        raise ValueError(
            "Manuscript figures are not registered in src/publication.py "
            f"FIGURE_SOURCES: {', '.join(sorted(unregistered))}. Add each "
            "filename with its source path and alt text."
        )

    records = []
    for match in matches:
        label, filename = match["label"], match["filename"]
        source, alt_text = FIGURE_SOURCES[filename]
        for path in (figures / filename, project_root / source):
            if not path.exists():
                raise FileNotFoundError(path)
        records.append({
            "label": label, "filename": filename, "caption": match["caption"],
            "metadata": {"alt_text": alt_text, "source": source},
        })
    if {row["filename"] for row in records} != FIGURE_SOURCES.keys():
        raise ValueError("Figure source metadata and manuscript image references differ")
    _write_json(figures / "figure_registry.json", {"schema_version": "1.0", "figures": records})

    geometry = _volume_rows(project_root)
    facts = []
    for row in geometry:
        for field, content in row.items():
            for index, value in enumerate(NUMBER.findall(content)):
                facts.append({
                    "id": f"volume:{row['index']}:{field}:{index}", "value": value, "kind": "number",
                    "source": "@urner_volume_table", "source_path": VOLUME_SOURCE.as_posix(),
                    "classification": "transcribed_reference",
                })
    for key, fields in BIB_ENTRY.findall((project_root / BIBLIOGRAPHY).read_text(encoding="utf-8")):
        if year := BIB_YEAR.search(fields):
            facts.append({
                "id": f"year:{key}", "value": year[1], "kind": "number",
                "source": f"@{key}", "source_path": BIBLIOGRAPHY.as_posix(),
                "classification": "bibliographic_year",
            })
    _write_json(output / "data" / "pragmatism_claim_ledger.json", {"claims": facts})
    _write_json(output / "data" / "correspondence_scores.json", {
        "classification": "author_estimate", "source": "src/analysis.py",
        "blake_themes": BLAKE_THEMES, "pragmatism_themes": PRAGMATISM_THEMES,
        "scores": get_correspondence_matrix().tolist(),
    })
    variables = {"SYNERGETICS_VOLUMES": _volume_table(geometry)}
    _write_json(output / "data" / "manuscript_variables.json", variables)
    return variables
