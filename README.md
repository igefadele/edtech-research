# Executable Curricula & Computational Reproducibility Suite

This repository houses the public replication packages, empirical datasets, and simulation code for submission-ready papers in the **EDTECH** research series.

> **Project Scope:** Educational Technology, Reproducible Research & Interactive Computing  
> **Lead Researcher:** Ige Fadele (Independent)  
> **ORCID:** [https://orcid.org/0009-0005-7288-5188](https://orcid.org/0009-0005-7288-5188)  

---

## Submission-Ready Papers in this Research Suite

| Paper / Topic Slug | Paper Title | Status | Replication Package | DOI / Zenodo |
|---|---|:---:|:---:|:---:|
| **`paper1-executable-curricula-as-code`** | *Paper 1: Executable Courseware as Code: An Architectural Framework and Verification Topology for Reproducible Computing Education — Package Overview* | Submission-Ready | [`./papers/paper1-executable-curricula-as-code`](./papers/paper1-executable-curricula-as-code) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper2-reproducibility-decay-ml`** | *Reproducibility Decay in Machine Learning Teaching Materials: Measurement Protocol & Simulation Benchmark Package — Package Contents* | Submission-Ready | [`./papers/paper2-reproducibility-decay-ml`](./papers/paper2-reproducibility-decay-ml) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper3-medium-rot-modality-comparison`** | *Paper 3: Does the Medium Rot? An Analytical Maintenance Cost Model and Comparative Framework for Video-Based Versus Executable Laboratory Instruction — Package Overview* | Submission-Ready | [`./papers/paper3-medium-rot-modality-comparison`](./papers/paper3-medium-rot-modality-comparison) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |

---

## Repository Architecture

This repository operates as a **modular research monorepo**. Each publication-ready paper is housed in a self-contained subfolder under `papers/` named after its specific topic:

```
PUBLICATIONS/EDTECH/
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

---

## Zenodo DOI Architecture

Each paper subfolder is released with a **permanent Zenodo Concept DOI** representing the work across its lifecycle, alongside versioned snapshot DOIs (`<slug>-v<version>`) corresponding to specific peer-reviewed revisions.

To publish a specific paper package to Zenodo:
```bash
git tag paper1-executable-curricula-as-code-v1.0.0
git push origin paper1-executable-curricula-as-code-v1.0.0
```

---

## Replication & Usage Instructions

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/igefadele/edtech.git
   cd edtech
   ```
2. **Navigate to the Target Paper Package:**
   ```bash
   cd papers/paper1-executable-curricula-as-code
   ```
3. **Execute Numerical Models & Reproduce Plots:**
   Inspect the paper-specific `README.md` for exact dependencies, then execute the replication scripts directly.

---

## Citation

```bibtex
@misc{fadele2026_edtech_suite,
  title={Executable Curricula & Computational Reproducibility Suite},
  author={Ige Fadele},
  year={2026},
  howpublished={\url{https://github.com/igefadele/edtech}}
}
```

---
*Maintained under Open Science principles for rigorous academic verification and algorithmic reproducibility.*
