# LaTeX Preamble

This file contains LaTeX packages and commands for the manuscript compilation process.

```latex
% Core mathematics
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{amsfonts}
\usepackage{listings}
\newtheorem{theorem}{Theorem}[section]
\newtheorem{remark}{Remark}
\newtheorem{example}{Example}


% Document layout
\usepackage{geometry}
\geometry{margin=1in}
\usepackage{float}
\usepackage{graphicx}

% Tables
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{array}

% Typography and formatting
\usepackage{microtype}
\usepackage{xcolor}
\usepackage{epigraph}

% Cross-references and citations
% linkcolor: internal cross-references (sections, figures, tables)
% citecolor: citation references
% urlcolor: external URLs
\usepackage{hyperref}
\hypersetup{colorlinks=true, linkcolor=red, urlcolor=red, citecolor=red}
\usepackage[capitalise,noabbrev]{cleveref}

% Prevent overfull/underfull hbox warnings on long paragraphs and table cells
\setlength{\emergencystretch}{5em}
\tolerance=1500
\hfuzz=4pt
\setlength{\tabcolsep}{4pt}

% Inject America Page 07 onto the cover page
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
