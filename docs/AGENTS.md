# docs/ — the project's own account of how it is built and cited

| Document | What it holds |
| --- | --- |
| `architecture.md` | The **Standalone Project Paradigm** this repository follows: project-specific logic in `src/`, manuscript content in `manuscript/`, rendering and validation delegated to a shared `infrastructure/` layer that lives outside this repository |
| `methodology.md` | The method the analysis implements |
| `bibliography.md`, `citation_standards.md` | The bibliography and the citation rules, and the two files that own them |
| `correspondence_matrix.md` | The correspondence between Blake's terms and the pragmatist ones |
| `america_guide.md` | The guide to the American-pragmatism side of the synthesis |
| `figures.md`, `rendering.md` | What the figures are, and how the manuscript is rendered |
| `contributing.md` | How to work in this repository |

## Rules

- **`architecture.md` is the contract, not a description.** If a change puts project logic outside
  `src/`, or manuscript content outside `manuscript/`, the architecture document is what says so —
  update it in the same change or do not make the change.
- **`citation_standards.md` and `bibliography.md` own the citation rules.** A new source goes through
  them, and a claim that cites a source the bibliography does not carry is a defect, not a style
  question.
- **`methodology.md` must describe the method the code actually runs.** When the two disagree, the code
  is the behaviour; say so in the commit that reconciles them.
- **These documents describe; they do not instruct.** Run and build commands belong in `README.md` and
  `AGENTS.md`.
