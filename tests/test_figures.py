"""Tests for figures.py module."""
import io

import matplotlib
matplotlib.use("Agg")  # Must be set before importing figures
import pytest

from PIL import Image

from src import figures


def _truncated_png_bytes() -> bytes:
    """Return PNG bytes with a valid header but a truncated pixel body."""
    buffer = io.BytesIO()
    Image.new("RGB", (64, 64), "red").save(buffer, format="PNG")
    return buffer.getvalue()[:60]


def test_build_genealogy_graph():
    G, pos, era_colors, blake_edges, normal_edges = figures._build_genealogy_graph()  # noqa: E501
    assert len(G.nodes) > 0
    assert "Blake" in G.nodes
    assert len(blake_edges) > 0


def test_generate_genealogy_pedigree(tmp_path):
    path = figures.generate_genealogy_pedigree(tmp_path)
    assert path.exists()
    assert path.stat().st_size > 0
    with Image.open(path) as img:
        assert img.width > 0 and img.height > 0


def test_generate_correspondence_heatmap(tmp_path):
    path = figures.generate_correspondence_heatmap(tmp_path)
    assert path.exists()
    assert path.stat().st_size > 0
    with Image.open(path) as img:
        assert img.width > 0 and img.height > 0


def test_generate_triadic_bridge(tmp_path):
    path = figures.generate_triadic_bridge(tmp_path)
    assert path.exists()
    assert path.stat().st_size > 0
    with Image.open(path) as img:
        assert img.width > 0 and img.height > 0


def test_generate_mosaic_missing_dir(tmp_path):
    # Pass a tmp_path as output, the function will try tmp_path.parent.parent / "assets"  # noqa: E501
    path = figures.generate_mosaic(tmp_path, project_root=tmp_path)
    assert path is None


def test_generate_mosaic_with_files(tmp_path):
    assets_dir = tmp_path / "assets" / "america_pages"
    assets_dir.mkdir(parents=True)
    # Create valid blank png files
    from PIL import Image
    for i in range(21):  # create 21 blank images
        img = Image.new('RGB', (10, 10), color='red')
        img.save(assets_dir / f"page_{i}.png")

    path = figures.generate_mosaic(tmp_path, project_root=tmp_path)
    assert path is not None
    assert path.exists()


def test_generate_mosaic_returns_none_when_plates_unreadable(tmp_path):
    """A directory of corrupt plates should degrade gracefully."""
    assets_dir = tmp_path / "assets" / "america_pages"
    assets_dir.mkdir(parents=True)
    (assets_dir / "broken.png").write_bytes(b"not a png")

    assert figures.generate_mosaic(tmp_path, project_root=tmp_path) is None


def test_generate_mosaic_skips_unreadable_plates(tmp_path):
    """A mix of valid and corrupt plates should still produce a mosaic."""
    assets_dir = tmp_path / "assets" / "america_pages"
    assets_dir.mkdir(parents=True)
    Image.new("RGB", (10, 10), "red").save(assets_dir / "valid.png")
    (assets_dir / "broken.png").write_bytes(b"not a png")

    path = figures.generate_mosaic(tmp_path, project_root=tmp_path)
    assert path is not None
    assert path.exists()


def test_generate_mosaic_creates_missing_output_dir(tmp_path):
    """A nested output directory should be created before saving."""
    assets_dir = tmp_path / "assets" / "america_pages"
    assets_dir.mkdir(parents=True)
    Image.new("RGB", (10, 10), "red").save(assets_dir / "page.png")
    output_dir = tmp_path / "new" / "nested" / "figures"

    path = figures.generate_mosaic(output_dir, project_root=tmp_path)
    assert path is not None
    assert path == output_dir / "america_illuminated_mosaic.png"
    assert path.exists()


def test_generate_mosaic_skips_truncated_plates(tmp_path):
    """A plate that opens but fails to decode should be skipped, not abort."""
    assets_dir = tmp_path / "assets" / "america_pages"
    assets_dir.mkdir(parents=True)
    Image.new("RGB", (64, 64), "red").save(assets_dir / "valid.png")
    (assets_dir / "truncated.png").write_bytes(_truncated_png_bytes())

    path = figures.generate_mosaic(tmp_path, project_root=tmp_path)

    assert path is not None
    assert path.exists()
    with Image.open(path) as mosaic:
        assert mosaic.width == 600 and mosaic.height == 800


def test_generate_mosaic_only_truncated_plates_returns_none(tmp_path):
    """A directory of truncated plates should degrade gracefully."""
    assets_dir = tmp_path / "assets" / "america_pages"
    assets_dir.mkdir(parents=True)
    (assets_dir / "truncated.png").write_bytes(_truncated_png_bytes())

    assert figures.generate_mosaic(tmp_path, project_root=tmp_path) is None


@pytest.mark.parametrize(
    "generator,filename",
    [
        (figures.generate_genealogy_pedigree, "genealogy_pedigree.png"),
        (figures.generate_correspondence_heatmap, "correspondence_heatmap.png"),
        (figures.generate_triadic_bridge, "triadic_bridge.png"),
    ],
)
def test_generators_create_missing_output_dir(tmp_path, generator, filename):
    """Each public generator creates a missing nested output directory."""
    output_dir = tmp_path / "new" / "nested" / "figures"

    path = generator(output_dir)

    assert path == output_dir / filename
    assert path.exists()
    with Image.open(path) as img:
        assert img.width > 0 and img.height > 0


def test_generate_mosaic_does_not_create_dir_without_pages(tmp_path):
    """No source pages should return None without creating output_dir."""
    output_dir = tmp_path / "new" / "nested" / "figures"

    assert figures.generate_mosaic(output_dir, project_root=tmp_path) is None
    assert not output_dir.exists()


def test_generate_all_figures(tmp_path):
    assets_dir = tmp_path / "assets" / "america_pages"
    assets_dir.mkdir(parents=True)
    paths = figures.generate_all_figures(tmp_path, project_root=tmp_path)
    # at least the 3 static ones, mosaic could be skipped if empty, but we didn't add images so mosaic won't generate a path, wait, it will return None and Not append.  # noqa: E501
    assert len(paths) >= 3
    for p in paths:
        assert p.exists()


def test_generate_mosaic_default_project_root(tmp_path):
    """generate_mosaic without project_root infers root from output_dir."""
    # output_dir = tmp_path/output/figures → project_root inferred as tmp_path
    output_dir = tmp_path / "output" / "figures"
    output_dir.mkdir(parents=True)
    # assets/america_pages doesn't exist under tmp_path → returns None, no crash
    result = figures.generate_mosaic(output_dir)
    assert result is None


def test_generate_all_figures_with_source_figures(tmp_path):
    """Source figures in project_root/figures/ should be copied to output_dir."""
    import matplotlib.pyplot as plt

    output_dir = tmp_path / "figures"
    output_dir.mkdir()

    # Create a fake PNG in project_root/figures/
    src_figures_dir = tmp_path / "figures"
    src_fig = src_figures_dir / "test_figure.png"
    fig, ax = plt.subplots(figsize=(1, 1))
    ax.plot([0], [0])
    fig.savefig(src_fig)
    plt.close(fig)

    result = figures.generate_all_figures(output_dir, project_root=tmp_path)
    assert any("test_figure" in str(p) for p in result)
