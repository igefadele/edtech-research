# Computing Education and Reproducibility

This repository houses the public replication packages, empirical datasets, and simulation code for published and submitted papers in this research theme.

> **Theme Scope:** Lessons-as-Code, Continuous Educational Verification, and Reproducibility Decay.

> **Lead Researcher:** Ige Amos Fadele  
> **ORCID:** [https://orcid.org/0009-0008-1730-2124](https://orcid.org/0009-0008-1730-2124)  

---

## Papers in this Research Suite

| Paper / Topic Slug | Paper Title | Replication Package | DOI / Zenodo |
|---|---|:---:|:---:|
| **`paper1-executable-curricula-as-code`** | *Executable Courseware as Code: An Architectural Framework and Verification Topology for Reproducible Computing Education* | [`./papers/paper1-executable-curricula-as-code`](./papers/paper1-executable-curricula-as-code) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper2-reproducibility-decay-ml`** | *Reproducibility Decay in Machine Learning and Data Science Teaching Materials: A Measurement Protocol and Calibrated Simulation Model* | [`./papers/paper2-reproducibility-decay-ml`](./papers/paper2-reproducibility-decay-ml) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper3-medium-rot-modality-comparison`** | *Does the Medium Rot? An Analytical Maintenance Cost Model and Comparative Framework for Video-Based Versus Executable Laboratory Instruction* | [`./papers/paper3-medium-rot-modality-comparison`](./papers/paper3-medium-rot-modality-comparison) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |

---

## Repository Architecture

This repository operates as a **modular research monorepo**. Each publication-ready paper is housed in a self-contained subfolder under `papers/` named after its specific topic:

```
edtech-research/
├── .github/workflows/
│   └── zenodo-subfolder-publish.yml   # Scoped GitHub Action for automated per-paper Zenodo deposits
├── papers/
│   ├── paper1-executable-curricula-as-code/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper2-reproducibility-decay-ml/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper3-medium-rot-modality-comparison/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
├── .gitignore
├── CITATION.cff                       # Collective research suite citation
└── README.md                          # Executive dashboard and paper index
```
