"""
Figure generation module for the Blake-Pragmatism manuscript.

Contains all visualization logic. Scripts call these functions
as thin orchestrators.
"""

import shutil
from pathlib import Path
from typing import Any

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

from infrastructure.core.logging.utils import get_logger

from .analysis import (
    BLAKE_THEMES,
    PRAGMATISM_THEMES,
    get_correspondence_matrix,
)

logger = get_logger(__name__)


# ============================================================================
# Mosaic of Illuminated Pages (5x4 grid from real america_pages)
# ============================================================================

def generate_mosaic(
    output_dir: Path,
    project_root: Path | None = None,
) -> Path | None:
    """Generate a 5x4 mosaic from the real illuminated manuscript pages.

    Loads all PNG files from assets/america_pages/, resizes them to
    a uniform cell size, and tiles them in a 5-column x 4-row grid.

    Args:
        output_dir: Directory to save the mosaic figure.
        project_root: Root of the pragmatism_blake project. If None,
            inferred from output_dir (assumes output_dir is output/figures/).

    Returns:
        Path to the saved mosaic PNG, or None if pages not found.
    """
    from PIL import Image

    if project_root is None:
        project_root = output_dir.parent.parent

    pages_dir = project_root / "assets" / "america_pages"
    if not pages_dir.exists():
        logger.warning(
            "america_pages directory not found: %s", pages_dir
        )
        return None

    page_files = sorted(
        f for f in pages_dir.iterdir()
        if f.suffix.lower() == ".png" and not f.name.startswith(".")
    )
    logger.info(
        "Found %d illuminated pages for mosaic", len(page_files)
    )

    if len(page_files) == 0:
        logger.warning("No PNG files found in %s", pages_dir)
        return None

    cols, rows = 5, 4
    expected = cols * rows
    # Use exactly the first 20 (or however many we have, up to 20)
    page_files = page_files[:expected]

    # Decode and resize each plate; skip any that fail to decode.
    cell_w, cell_h = 600, 800  # reasonable default for manuscript pages
    _lanczos = getattr(Image, "Resampling", Image).LANCZOS
    resized = []
    for pf in page_files:
        try:
            with Image.open(pf) as img:
                img.load()
                resized.append(
                    img.convert("RGB").resize((cell_w, cell_h), _lanczos)
                )
            logger.info("  Loaded: %s", pf.name)
        except Exception as e:
            logger.warning("  Failed to load %s: %s", pf.name, e)

    if not resized:
        logger.warning(
            "No readable images found in %s; skipping mosaic", pages_dir
        )
        return None

    if len(resized) < expected:
        logger.warning(
            "Only %d images loaded, expected %d",
            len(resized), expected,
        )
        # Adjust grid to fit what we have
        cols = max(1, min(cols, len(resized)))
        rows = (len(resized) + cols - 1) // cols

    # Create mosaic canvas
    margin = 4  # pixels between cells
    total_w = cols * cell_w + (cols - 1) * margin
    total_h = rows * cell_h + (rows - 1) * margin
    mosaic = Image.new("RGB", (total_w, total_h), (255, 255, 255))

    for idx, r_img in enumerate(resized):
        row_idx = idx // cols
        col_idx = idx % cols
        x = col_idx * (cell_w + margin)
        y = row_idx * (cell_h + margin)
        mosaic.paste(r_img, (x, y))

    for r_img in resized:
        r_img.close()

    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "america_illuminated_mosaic.png"
    mosaic.save(path, "PNG", optimize=True)
    mosaic.close()
    logger.info(
        "Mosaic saved: %s (%dx%d grid, %d pages)",
        path, cols, rows, len(resized),
    )
    return path


# ============================================================================
# Figure 1: Intellectual Genealogy Pedigree
# ============================================================================

def _build_genealogy_graph() -> tuple[
    nx.DiGraph,
    dict[str, tuple[float, float]],
    dict[str, str],
    list[tuple[str, str]],
    list[tuple[str, str]],
]:
    """Build the genealogy digraph, positions, and era metadata.

    Returns:
        Tuple of (G, pos, era_colors, blake_edges, normal_edges).
    """
    G = nx.DiGraph()

    nodes = {
        # Precursors (Generation 0)
        "Kant": {"era": "precursor", "years": "1724\u20131804", "gen": 0},
        "Blake": {"era": "blake", "years": "1757\u20131827", "gen": 0},
        "Darwin": {"era": "precursor", "years": "1809\u20131882", "gen": 0},
        "Emerson": {"era": "precursor", "years": "1803\u20131882", "gen": 0},
        # Classical First Gen (Generation 1)
        "C. Wright": {
            "era": "classical1", "years": "1830\u20131875", "gen": 1,
        },
        "Peirce": {"era": "classical1", "years": "1839\u20131914", "gen": 1},
        "James": {"era": "classical1", "years": "1842\u20131910", "gen": 1},
        "Holmes": {"era": "classical1", "years": "1841\u20131935", "gen": 1},
        # Classical Second Gen (Generation 2)
        "Dewey": {"era": "classical2", "years": "1859\u20131952", "gen": 2},
        "Mead": {"era": "classical2", "years": "1863\u20131931", "gen": 2},
        "Addams": {"era": "classical2", "years": "1860\u20131935", "gen": 2},
        "Du Bois": {"era": "classical2", "years": "1868\u20131963", "gen": 2},
        # Transitional (Generation 3)
        "Quine": {"era": "transitional", "years": "1908\u20132000", "gen": 3},
        "Fuller": {"era": "synergetics", "years": "1895\u20131983", "gen": 3},
        # Neopragmatists (Generation 4)
        "Rorty": {"era": "neo", "years": "1931\u20132007", "gen": 4},
        "Putnam": {"era": "neo", "years": "1926\u20132016", "gen": 4},
        "Brandom": {"era": "neo", "years": "b. 1950", "gen": 4},
        "West": {"era": "neo", "years": "b. 1953", "gen": 4},
        # Contemporary (Generation 5)
        "Urner": {"era": "synergetics", "years": "b. 1958", "gen": 5},
        "Friston": {"era": "aif", "years": "b. 1959", "gen": 5},
    }
    for name, attrs in nodes.items():
        G.add_node(name, **attrs)

    edges = [
        # Precursor influences
        ("Kant", "Peirce"), ("Kant", "James"),
        ("Darwin", "C. Wright"), ("Darwin", "Peirce"),
        ("Darwin", "James"), ("Darwin", "Dewey"),
        ("Emerson", "James"), ("Emerson", "Dewey"),
        ("Emerson", "Fuller"), ("Emerson", "West"),
        # First gen internal
        ("C. Wright", "Peirce"), ("C. Wright", "James"),
        ("Peirce", "James"),
        # Links within and between the classical generations
        ("Peirce", "Dewey"), ("James", "Dewey"),
        ("James", "Mead"), ("Addams", "James"),
        ("Dewey", "Mead"), ("Dewey", "Addams"),
        # Second->Transitional/Neo
        ("Dewey", "Quine"), ("Dewey", "Rorty"),
        ("Dewey", "Putnam"), ("Dewey", "West"),
        ("Dewey", "Fuller"),
        ("Du Bois", "West"), ("Mead", "West"),
        ("Quine", "Rorty"), ("Quine", "Putnam"),
        # Neo internal
        ("Rorty", "Brandom"), ("Rorty", "West"),
        # Fuller/Synergetics lineage
        ("Fuller", "Urner"),
        # Blake structural convergence (dashed)
        ("Blake", "James"), ("Blake", "Dewey"),
        ("Blake", "Friston"),
    ]
    G.add_edges_from(edges)

    # Pedigree layout: top-down by generation
    # Blake is positioned in a distinct column on the far left
    gen_y = {0: 5.0, 1: 4.0, 2: 3.0, 3: 2.0, 4: 1.0, 5: 0.0}

    # Position Blake separately on the left
    pos = {"Blake": (-5.0, 5.0)}

    # Position other nodes by generation (excluding Blake)
    gen_nodes: dict[int, list[str]] = {}
    for name, attrs in nodes.items():
        if name == "Blake":
            continue
        g = int(attrs.get("gen", 0))  # type: ignore[call-overload]
        gen_nodes.setdefault(g, []).append(name)

    for g, names in gen_nodes.items():
        n = len(names)
        x_start = -(n - 1) / 2.0 * 1.8
        for i, name in enumerate(names):
            pos[name] = (x_start + i * 1.8, gen_y[g])

    era_colors = {
        "precursor": "#8B7355",
        "blake": "#C41E3A",
        "classical1": "#2E86AB",
        "classical2": "#1B4965",
        "transitional": "#7B68AE",
        "synergetics": "#D4880F",
        "neo": "#6B4226",
        "aif": "#228B22",
        "default": "#888888",
    }

    blake_edges = [e for e in G.edges() if e[0] == "Blake"]
    normal_edges = [e for e in G.edges() if e[0] != "Blake"]

    return G, pos, era_colors, blake_edges, normal_edges


def generate_genealogy_pedigree(output_dir: Path) -> Path:
    """Generate a top-down pedigree-style diagram of the intellectual
    genealogy of American Pragmatism with Blake and the Synergetics
    lineage positioned alongside.

    Args:
        output_dir: Directory to save the figure.

    Returns:
        Path to the saved figure.
    """
    logger.info("Generating Figure 1: Intellectual Genealogy Pedigree")

    G, pos, era_colors, blake_edges, normal_edges = (
        _build_genealogy_graph()
    )
    node_colors = [
        era_colors.get(G.nodes[n].get("era", "default"), "#888888")
        for n in G.nodes()
    ]

    fig, ax = plt.subplots(figsize=(16, 12))
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    # Generation labels (right side)
    gen_labels = {
        5.0: "Precursors\n(18th\u201319th c.)",
        4.0: "Classical 1st Gen\n(1870s\u20131910)",
        3.0: "Classical 2nd Gen\n(1900s\u20131940s)",
        2.0: "Transitional\n(1930s\u20131970s)",
        1.0: "Neopragmatism\n(1970s\u20132000s)",
        0.0: "Contemporary\n(1990s\u2013present)",
    }
    x_max = max(p[0] for p in pos.values())
    for y, label in gen_labels.items():
        ax.text(
            x_max + 2.2, y, label, ha="left", va="center",
            fontsize=13, fontstyle="italic", color="#666666",
            fontfamily="serif",
        )

    # Horizontal generation lines
    for y in gen_labels:
        ax.axhline(
            y=y, xmin=0.02, xmax=0.88,
            color="#EEEEEE", linewidth=0.8, zorder=0,
        )

    # Match edge clipping to the size of the drawn nodes.
    node_size = 1100

    # Normal edges (solid, gray)
    nx.draw_networkx_edges(
        G, pos, edgelist=normal_edges, ax=ax, node_size=node_size,
        edge_color="#BBBBBB", arrows=True,
        arrowsize=12, width=1.0, alpha=0.6, min_target_margin=20,
        connectionstyle="arc3,rad=0.05",
    )
    # Blake edges (dashed, red)
    nx.draw_networkx_edges(
        G, pos, edgelist=blake_edges, ax=ax, node_size=node_size,
        edge_color="#C41E3A", arrows=True,
        arrowsize=14, width=2.0, alpha=0.8, min_target_margin=20,
        style="dashed",
        connectionstyle="arc3,rad=0.1",
    )

    # Add convergence labels on Blake edges
    blake_edge_labels = {
        ("Blake", "James"): "C1\u2013C2",
        ("Blake", "Dewey"): "C3\u2013C4",
        ("Blake", "Friston"): "AIF",
    }
    for (u, v), label in blake_edge_labels.items():
        x_mid = (pos[u][0] + pos[v][0]) / 2.0 + 0.3
        y_mid = (pos[u][1] + pos[v][1]) / 2.0
        ax.annotate(
            label, (x_mid, y_mid), ha="center", fontsize=11,
            fontweight="bold", color="#C41E3A",
            fontfamily="serif",
            bbox=dict(
                boxstyle="round,pad=0.15",
                facecolor="#FFFFFF", edgecolor="#C41E3A",
                alpha=0.9,
            ),
        )

    # Nodes
    nx.draw_networkx_nodes(
        G, pos, ax=ax, node_color=node_colors,
        node_size=node_size, edgecolors="white", linewidths=2.5,
    )
    # Labels
    nx.draw_networkx_labels(
        G, pos, {n: n for n in G.nodes()}, ax=ax,
        font_size=13, font_weight="bold",
        font_family="serif", font_color="black",
    )
    # Year annotations
    for node, (x, y) in pos.items():
        years = G.nodes[node].get("years", "")
        ax.annotate(
            years, (x, y - 0.30), ha="center", fontsize=10,
            fontstyle="italic", color="#666666",
        )

    # Legend
    from matplotlib.lines import Line2D
    legend_items = [
        mpatches.Patch(color="#8B7355", label="Precursors"),
        mpatches.Patch(color="#C41E3A", label="William Blake"),
        mpatches.Patch(color="#2E86AB", label="Classical 1st Gen"),
        mpatches.Patch(color="#1B4965", label="Classical 2nd Gen"),
        mpatches.Patch(color="#7B68AE", label="Transitional"),
        mpatches.Patch(color="#D4880F", label="Synergetics Lineage"),
        mpatches.Patch(color="#6B4226", label="Neopragmatists"),
        mpatches.Patch(color="#228B22", label="Active Inference"),
        Line2D(
            [0], [0], color="#BBBBBB", linewidth=1.5,
            label="Proposed historical relationships",
        ),
        Line2D(
            [0], [0], color="#C41E3A", linewidth=2,
            linestyle="dashed", label="Structural convergence",
        ),
    ]
    fig.legend(
        handles=legend_items, loc="lower center", bbox_to_anchor=(0.5, 0.08),
        fontsize=14, framealpha=0.9, facecolor="#FFFFFF", ncol=3,
    )

    ax.set_title(
        "Intellectual Pedigree: American Pragmatism, "
        "William Blake & Synergetics",
        fontsize=24, fontweight="bold", fontfamily="serif", pad=20,
    )

    # Footnote explaining edge semantics
    fig.text(
        0.50, 0.01,
        "Solid grey arrows = proposed historical relationships.\n"
        "Dashed red arrows = structural convergence\n"
        "identified in this study (not historical causation). "
        "Labels (C1\u2013C4, AIF) indicate convergence dimensions.",
        ha="center", va="bottom", fontsize=13, fontstyle="italic",
        color="#666666", fontfamily="serif",
    )

    ax.axis("off")
    fig.tight_layout(rect=(0, 0.21, 1, 1))

    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "genealogy_pedigree.png"
    fig.savefig(
        path, dpi=300, bbox_inches="tight",
        facecolor=fig.get_facecolor(),
    )
    plt.close(fig)
    logger.info("  Figure 1 saved: %s", path)
    return path


# ============================================================================
# Figure 2: Correspondence Heatmap
# ============================================================================

def generate_correspondence_heatmap(output_dir: Path) -> Path:
    """Generate a dendrogram-ordered heatmap of Blake-Pragmatism
    correspondences.

    Uses scipy hierarchical clustering to determine optimal row/column
    ordering, placing structurally similar themes adjacent for visual
    clarity. Dendrograms are displayed on the left and top margins.

    Args:
        output_dir: Directory to save the figure.

    Returns:
        Path to the saved figure.
    """
    logger.info(
        "Generating Figure 2: Heatmap (dendrogram-ordered)"
    )

    from scipy.cluster.hierarchy import dendrogram, linkage
    from scipy.spatial.distance import pdist

    data = get_correspondence_matrix()

    # --- Hierarchical clustering for optimal ordering ---
    # Row clustering (Blake themes)
    row_dist = pdist(data, metric="euclidean")
    row_linkage = linkage(row_dist, method="average")

    # Column clustering (Pragmatism themes)
    col_dist = pdist(data.T, metric="euclidean")
    col_linkage = linkage(col_dist, method="average")

    # --- Build figure with dendrogram panels ---
    fig = plt.figure(figsize=(14, 12))
    fig.patch.set_facecolor("#FFF8F0")

    # GridSpec: [row_dendro | heatmap | colorbar]
    #           [           | col_dendro          ]
    gs = fig.add_gridspec(
        2, 3,
        width_ratios=[0.12, 1, 0.04],
        height_ratios=[1, 0.12],
        hspace=0.02, wspace=0.02,
    )

    # Top dendrogram (column clustering)
    ax_col_dendro = fig.add_subplot(gs[1, 1])
    col_dendro = dendrogram(
        col_linkage, orientation="bottom", no_labels=True,
        color_threshold=0, above_threshold_color="#888888",
        ax=ax_col_dendro,
    )
    ax_col_dendro.set_axis_off()
    col_order = col_dendro["leaves"]

    # Left dendrogram (row clustering)
    ax_row_dendro = fig.add_subplot(gs[0, 0])
    row_dendro = dendrogram(
        row_linkage, orientation="left", no_labels=True,
        color_threshold=0, above_threshold_color="#888888",
        ax=ax_row_dendro,
    )
    ax_row_dendro.set_axis_off()
    row_order = row_dendro["leaves"]

    # Reorder data and labels
    data_ordered = data[np.ix_(row_order, col_order)]
    blake_labels_ordered = [BLAKE_THEMES[i] for i in row_order]
    prag_labels_ordered = [PRAGMATISM_THEMES[i] for i in col_order]

    blake_display = [
        t.replace(" ", "\n", 1) if len(t) > 14 else t
        for t in blake_labels_ordered
    ]
    prag_display = [
        t.replace(" ", "\n", 1) if len(t) > 14 else t
        for t in prag_labels_ordered
    ]

    # Main heatmap
    ax_heat = fig.add_subplot(gs[0, 1])
    ax_heat.set_facecolor("#FFF8F0")
    cmap = getattr(plt.cm, "YlOrRd", None)
    if cmap is None and hasattr(plt, "colormaps"):
        cmap = plt.colormaps.get_cmap("YlOrRd")
    im = ax_heat.imshow(
        data_ordered, cmap=cmap, aspect="auto", vmin=0, vmax=1,
    )

    ax_heat.set_xticks(np.arange(len(prag_display)))
    ax_heat.set_yticks(np.arange(len(blake_display)))
    ax_heat.set_xticklabels(
        prag_display, fontsize=13, fontfamily="serif",
    )
    ax_heat.set_yticklabels(
        blake_display, fontsize=13, fontfamily="serif",
    )
    ax_heat.tick_params(
        axis="x", rotation=45, bottom=False, top=True,
        labelbottom=False, labeltop=True,
    )

    # Annotate cells with values
    for i in range(data_ordered.shape[0]):
        for j in range(data_ordered.shape[1]):
            val = data_ordered[i, j]
            color = "white" if val > 0.65 else "black"
            ax_heat.text(
                j, i, f"{val:.2f}", ha="center", va="center",
                fontsize=12, color=color, fontweight="bold",
            )

    # Colorbar
    ax_cbar = fig.add_subplot(gs[0, 2])
    cbar = fig.colorbar(im, cax=ax_cbar)
    cbar.set_label(
        "Estimated Correspondence Strength",
        fontsize=16, fontfamily="serif",
    )

    ax_heat.set_xlabel(
        "Pragmatist Themes", fontsize=17, fontfamily="serif",
        fontweight="bold", labelpad=10,
    )
    ax_heat.set_ylabel(
        "Blake Themes", fontsize=17, fontfamily="serif",
        fontweight="bold", labelpad=10,
    )

    fig.suptitle(
        "Blake \u00d7 Pragmatism Correspondence Matrix\n"
        "(Quantitative Structural Estimates \u2014 "
        "Dendrogram Ordered)",
        fontsize=19, fontweight="bold", fontfamily="serif", y=1.08,
    )

    # Note below the figure
    fig.text(
        0.50, 0.01,
        "Values are author-assigned interpretive ratings based on "
        "close-reading analysis,\nnot empirical measurements. "
        "Dendrogram ordering clusters thematically similar "
        "dimensions.",
        ha="center", va="bottom", fontsize=12, fontstyle="italic",
        color="#666666", fontfamily="serif",
    )

    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "correspondence_heatmap.png"
    fig.savefig(
        path, dpi=300, bbox_inches="tight",
        facecolor=fig.get_facecolor(),
    )
    plt.close(fig)
    logger.info("  Figure 2 saved: %s", path)
    return path


# ============================================================================
# Figure 3: Triadic Bridge Diagram
# ============================================================================

def generate_triadic_bridge(output_dir: Path) -> Path:
    """Generate a diagram showing Blake <-> Pragmatism <-> Active
    Inference as a triangular synthesis with connecting themes
    arranged in an inner ring of six convergence dimensions.

    Args:
        output_dir: Directory to save the figure.

    Returns:
        Path to the saved figure.
    """
    logger.info("Generating Figure 3: Triadic Bridge Diagram")

    fig, ax = plt.subplots(figsize=(14, 11))
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    blake_pos = (0.5, 0.90)
    pragmatism_pos = (0.10, 0.15)
    aif_pos = (0.90, 0.15)

    # Draw connecting arcs between the three domains
    for start, end, color in [
        (blake_pos, pragmatism_pos, "#2E86AB"),
        (pragmatism_pos, aif_pos, "#228B22"),
        (aif_pos, blake_pos, "#C41E3A"),
    ]:
        ax.annotate(
            "", xy=end, xytext=start,
            arrowprops=dict(
                arrowstyle="<->", color=color,
                lw=3, connectionstyle="arc3,rad=0.08",
            ),
        )

    # Three main domain circles
    circle_radius = 0.10
    for cpos, color, label in [
        (blake_pos, "#C41E3A", "William\nBlake"),
        (pragmatism_pos, "#2E86AB", "American\nPragmatism"),
        (aif_pos, "#228B22", "Active\nInference"),
    ]:
        circle = plt.Circle(
            cpos, circle_radius, color=color, alpha=0.9,
            zorder=5, transform=ax.transAxes,
        )
        ax.add_patch(circle)
        ax.text(
            cpos[0], cpos[1], label, ha="center", va="center",
            fontsize=18, fontweight="bold", color="white",
            fontfamily="serif", transform=ax.transAxes, zorder=6,
        )

    # Inner ring: 6 convergence dimensions arranged radially
    import math
    center = (0.50, 0.42)
    ring_radius = 0.18
    convergences = [
        ("C1: Active\nInquiry", "#1B4965"),
        ("C2: Truth as\nLiving Process", "#2E86AB"),
        ("C3: Experience\nas Transaction", "#7B68AE"),
        ("C4: Social\nSelf", "#C41E3A"),
        ("C5: Anti-\nRepresentationalism", "#D4880F"),
        ("C6: Synergetics\n& Geometry", "#228B22"),
    ]

    # Draw small convergence nodes around the center
    for i, (label, color) in enumerate(convergences):
        angle = math.pi / 2 + 2 * math.pi * i / len(convergences)
        cx = center[0] + ring_radius * math.cos(angle)
        cy = center[1] + ring_radius * math.sin(angle)

        # Small circle
        sc = plt.Circle(
            (cx, cy), 0.045, color=color, alpha=0.85,
            zorder=4, transform=ax.transAxes,
        )
        ax.add_patch(sc)
        ax.text(
            cx, cy, label, ha="center", va="center",
            fontsize=11, fontweight="bold", color="white",
            fontfamily="serif", transform=ax.transAxes, zorder=5,
        )

        # Thin connecting lines to center
        ax.plot(
            [cx, center[0]], [cy, center[1]], color=color,
            linewidth=1.0, alpha=0.4, transform=ax.transAxes,
            zorder=2,
        )

    # Central convergence node
    central_circle = plt.Circle(
        center, 0.065, color="#333333", alpha=0.95,
        zorder=6, transform=ax.transAxes,
    )
    ax.add_patch(central_circle)
    ax.text(
        center[0], center[1],
        "Unified\nEpistemology\n\n"
        "Knowing = Doing\nPerception = Action",
        ha="center", va="center", fontsize=11, fontweight="bold",
        fontfamily="serif", color="white", transform=ax.transAxes,
        zorder=7,
    )

    # Edge correspondence labels (on the three main arcs)
    edge_labels = [
        (
            0.23, 0.58,
            "Doors \u2194 Transaction\nImagination \u2194 Tools\n"
            "Jerusalem \u2194 Community\nZoas \u2194 Pluralism\n"
            "Illuminated Printing \u2194 Art as Experience",
            "#2E86AB",
        ),
        (
            0.50, 0.06,
            "Inquiry \u2194 FE Minimization\n"
            "Fallibilism \u2194 Model Updating\n"
            "Community \u2194 Multi-Agent\n"
            "Experimentalism \u2194 Action\n"
            "Habit \u2194 Policy Selection",
            "#228B22",
        ),
        (
            0.77, 0.58,
            "Markov Blanket \u2194 Doors\n"
            "Generative Model \u2194 Imagination\n"
            "Precision \u2194 Luvah\n"
            "Factorization \u2194 Fall of Albion\n"
            "Expected FE \u2194 Orc's Fire",
            "#C41E3A",
        ),
    ]

    for x, y, text, color in edge_labels:
        ax.text(
            x, y, text, ha="center", va="center", fontsize=13,
            fontfamily="serif", color=color, fontstyle="italic",
            transform=ax.transAxes,
            bbox=dict(
                boxstyle="round,pad=0.4", facecolor="white",
                edgecolor=color, alpha=0.9,
            ),
        )

    ax.set_title(
        "The Triadic Synthesis: "
        "Blake \u00d7 Pragmatism \u00d7 Active Inference",
        fontsize=21, fontweight="bold", fontfamily="serif", pad=20,
    )

    # Formal sub-title
    fig.text(
        0.50, 0.95,
        "Interpretive Correspondence: \u03c6(Blake) ~= "
        "\u03c8(Pragmatism) ~= F(Active Inference)",
        ha="center", va="top", fontsize=13, fontstyle="italic",
        color="#666666", fontfamily="serif",
    )

    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "triadic_bridge.png"
    fig.savefig(
        path, dpi=300, bbox_inches="tight",
        facecolor=fig.get_facecolor(),
    )
    plt.close(fig)
    logger.info("  Figure 3 saved: %s", path)
    return path


# ============================================================================
# Pipeline
# ============================================================================

def generate_all_figures(
    output_dir: Path,
    project_root: Path | None = None,
) -> list[Path]:
    """Run the full figure generation pipeline.

    Args:
        output_dir: Directory to save all figures.
        project_root: Root of the pragmatism_blake project (for mosaic).

    Returns:
        List of paths to generated figures.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    logger.info("Output directory: %s", output_dir)

    figures = [
        generate_genealogy_pedigree(output_dir),
        generate_correspondence_heatmap(output_dir),
        generate_triadic_bridge(output_dir),
    ]

    # Generate mosaic from real illuminated manuscript pages
    mosaic_path = generate_mosaic(
        output_dir, project_root=project_root,
    )
    if mosaic_path is not None:
        figures.append(mosaic_path)

    # Copy all illuminated pages from figures/ to output/figures/
    if project_root is not None:
        source_dir = project_root / "figures"
        if not source_dir.exists():
            logger.info(
                "No source figures directory found at %s",
                source_dir,
            )
        else:
            for fig_file in sorted(source_dir.glob("*.png")):
                dest = output_dir / fig_file.name
                try:
                    should_copy = (
                        not dest.exists()
                        or fig_file.stat().st_mtime > dest.stat().st_mtime
                    )
                except OSError:
                    should_copy = True
                if should_copy:
                    shutil.copy2(fig_file, dest)
                    logger.info(
                        "  Copied source figure: %s", fig_file.name,
                    )
                else:
                    logger.info(
                        "  Source figure up-to-date: %s",
                        fig_file.name,
                    )
                figures.append(dest)

    return figures
