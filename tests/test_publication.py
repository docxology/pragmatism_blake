"""Tests for the bridge between native project artifacts and the renderer."""

import csv
import json
from pathlib import Path
import shutil

import pytest
from PIL import Image

from src.analysis import get_correspondence_matrix
from src.figures import generate_all_figures
from src.publication import BIBLIOGRAPHY, VOLUME_SOURCE, prepare_publication


PROJECT = Path(__file__).resolve().parents[1]


@pytest.mark.timeout(120)
def test_prepare_publication_uses_real_source_artifacts(tmp_path):
    for name in ("docs/manuscript", "assets", "figures", "src"):
        shutil.copytree(PROJECT / name, tmp_path / name)
    figures = tmp_path / "output" / "figures"
    generate_all_figures(figures, project_root=tmp_path)

    variables = prepare_publication(tmp_path)
    data = tmp_path / "output" / "data"
    with (tmp_path / VOLUME_SOURCE).open(newline="", encoding="utf-8") as handle:
        geometry = list(csv.DictReader(handle))
    for row in geometry:
        assert " | ".join(row.values()) in variables["SYNERGETICS_VOLUMES"]

    registry = json.loads((figures / "figure_registry.json").read_text(encoding="utf-8"))
    references = {
        row["filename"] for row in registry["figures"]
    }
    assert references < {path.name for path in figures.glob("*.png")}
    for row in registry["figures"]:
        assert row["metadata"]["alt_text"]
        assert (tmp_path / row["metadata"]["source"]).exists()
        preview = tmp_path / "docs/manuscript/figures" / row["filename"]
        with Image.open(preview) as image:
            assert image.format == "PNG"
            image.verify()
        illustration = tmp_path / "figures" / row["filename"]
        if illustration.is_file():
            assert preview.read_bytes() == illustration.read_bytes()

    ledger = json.loads((data / "pragmatism_claim_ledger.json").read_text(encoding="utf-8"))
    assert {row["source_path"] for row in ledger["claims"]} == {
        VOLUME_SOURCE.as_posix(), BIBLIOGRAPHY.as_posix()
    }
    authored = json.loads((data / "correspondence_scores.json").read_text(encoding="utf-8"))
    assert authored["classification"] == "author_estimate"
    assert authored["scores"] == get_correspondence_matrix().tolist()


def test_prepare_publication_reports_unregistered_figure(tmp_path):
    for name in ("docs/manuscript", "assets", "figures", "src"):
        shutil.copytree(PROJECT / name, tmp_path / name)
    introduction = tmp_path / "docs/manuscript/01_introduction.md"
    introduction.write_text(
        introduction.read_text(encoding="utf-8")
        + "\n![Extra](figures/extra.png){#fig:extra}\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError) as excinfo:
        prepare_publication(tmp_path)

    message = str(excinfo.value)
    assert "extra.png" in message
    assert "FIGURE_SOURCES" in message
