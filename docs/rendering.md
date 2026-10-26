# Rendering Guide

## Overview

The manuscript is rendered from Markdown to PDF via a **Pandoc + LaTeX** pipeline, orchestrated by the template infrastructure's Stage 5 (PDF Rendering).

---

## Prerequisites

| Tool | Version | Purpose |
|------|---------|---------|
| **Python** | 3.10+ | Pipeline orchestration, figure generation (`requires-python = ">=3.10"`) |
| **Pandoc** | 3.0+ | Markdown → LaTeX conversion, bibliography processing |
| **LaTeX** | texlive-full | PDF typesetting (requires `amsmath`, `booktabs`, `hyperref`, etc.) |
| **pandoc-crossref** | 0.3+ | Figure, table, and section cross-references |

### macOS Installation

```bash
brew install pandoc
brew install --cask mactex     # or: brew install basictex
brew install pandoc-crossref
```

---

## Pipeline

```
manuscript/*.md → src/manuscript.py (assemble) → Pandoc → LaTeX → PDF
```

### Step-by-Step

1. **Assembly**: `src/manuscript.py` reads the `SECTIONS` list and concatenates all 17 markdown files in order, inserting `\newpage` between sections
2. **Preamble injection**: `manuscript/preamble.md` provides LaTeX packages and commands via `--include-in-header`
3. **Bibliography**: `references.bib` processed by Pandoc's `--citeproc` filter
4. **Cross-references**: `pandoc-crossref` resolves `{#fig:...}`, `{#tbl:...}`, `{#sec:...}` identifiers
5. **PDF output**: Written to `projects/pragmatism_blake/output/pdf/`

### Running

```bash
# Step 1: assemble markdown into output/assembled_manuscript.md
uv run python scripts/build_manuscript.py

# Figures referenced by the manuscript resolve against output/figures/
uv run python scripts/generate_figures.py
```

Pandoc/LaTeX rendering proper (Stage 5) is driven by the host template
workspace (`run.sh` → `scripts/execute_pipeline.py`), which is not shipped in
this repository.

---

## Preamble: `manuscript/preamble.md`

The preamble provides LaTeX customization within a fenced code block:

```latex
% Core mathematics
\usepackage{amsmath, amssymb, amsfonts}

% Document layout
\geometry{margin=1in}
\usepackage{float, graphicx}

% Tables
\usepackage{booktabs, longtable, array}

% Typography
\usepackage{microtype, xcolor, epigraph}

% Cross-references
\hypersetup{colorlinks=true, linkcolor=red, urlcolor=red, citecolor=red}
\usepackage[capitalise,noabbrev]{cleveref}

% Prevent overfull/underfull hbox warnings
\setlength{\emergencystretch}{5em}
\tolerance=1500
\hfuzz=4pt
\setlength{\tabcolsep}{4pt}

% Cover page: inject america_page_07.png after title
\let\oldmaketitle\maketitle
\renewcommand{\maketitle}{%
  \oldmaketitle
  \vspace{0.5cm}
  \begin{figure}[H]
  \centering
  \includegraphics[height=0.45\textheight, keepaspectratio]{../../assets/america_pages/america_page_07.png}
  \end{figure}
  \thispagestyle{empty}
  \newpage
}
```

---

## Config: `manuscript/config.yaml`

Key rendering-related settings:

```yaml
paper:
  title: "Before Pragmatism Had a Name..."
  version: "1.0"

authors:
  - name: "Daniel Ari Friedman"
    orcid: "0000-0001-6232-9096"
    affiliation: "Active Inference Institute"

publication:
  doi: "10.5281/zenodo.18807971"
  journal: "Active Inference Journal"

llm:
  reviews:
    enabled: true
    types: [executive_summary, quality_review, methodology_review]
  translations:
    enabled: false
```

---

## Output Structure

After a successful pipeline run:

```
output/
├── pdf/
│   └── pragmatism_blake_combined.pdf  # Final rendered PDF
├── assembled_manuscript.md       # Concatenated markdown
├── figures/                      # Generated figures + copies of source plates
├── data/                         # Analysis outputs
├── logs/
│   └── pipeline.log              # Full pipeline log
└── llm/                          # LLM review outputs (if enabled)
```

---

## Troubleshooting

### Missing figures in PDF

- Ensure `figures/` contains all PNG files referenced in manuscript sections
- Run `python scripts/generate_figures.py` before rendering
- Check that figure paths use relative paths from the manuscript directory

### Bibliography not rendering

- Verify `references.bib` is valid BibTeX: `bibtex` should parse without errors
- Check that every `[@key]` in the manuscript has a matching entry in `references.bib`

### Cover page image missing

- The preamble references `../../assets/america_pages/america_page_07.png`
- Path is relative to the manuscript directory during Pandoc processing
- Verify the file exists: `ls assets/america_pages/america_page_07.png`

### Cross-references showing as "??"

- Install `pandoc-crossref`: `brew install pandoc-crossref`
- Ensure figure/table identifiers use the `{#fig:label}` / `{#tbl:label}` syntax
