# Executable Curricula & Computational Reproducibility Suite

This repository houses the public replication packages, empirical datasets, and simulation code for papers in the **EDTECH** research series.

> **Project Scope:** Educational Technology, Reproducible Research & Interactive Computing  
> **Lead Researcher:** Ige Amos Fadele (Independent)  
> **ORCID:** [https://orcid.org/0009-0008-1730-2124](https://orcid.org/0009-0008-1730-2124)  

---

## Papers in this Research Suite

| Paper / Topic Slug | Paper Title | Replication Package | DOI / Zenodo |
|---|---|:---:|:---:|
| **`paper1-executable-curricula-as-code`** | *Executable Courseware as Code: An Architectural Framework and Verification Topology for Reproducible Computing Education* | [`./papers/paper1-executable-curricula-as-code`](./papers/paper1-executable-curricula-as-code) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper2-reproducibility-decay-ml`** | *Reproducibility Decay in Machine Learning Teaching Materials: Measurement Protocol & Simulation Benchmark* | [`./papers/paper2-reproducibility-decay-ml`](./papers/paper2-reproducibility-decay-ml) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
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

---

## Zenodo DOI & Archival Releases

Each paper subfolder is archived on Zenodo with a **permanent Zenodo Concept DOI** representing the work across its lifecycle, alongside versioned snapshot DOIs (`<slug>-v<version>`) corresponding to specific peer-reviewed revisions. Reviewers and readers can access the frozen archival snapshots and cite specific versions directly via the Zenodo badges in the table above or the `CITATION.cff` file inside each paper directory.

---

## Replication & Usage Instructions

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/igefadele/edtech-research.git
   cd edtech-research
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
  author={Fadele, Ige Amos},
  year={2026},
  howpublished={\url{https://github.com/igefadele/edtech-research}}
}
```

---
*Maintained under Open Science principles for rigorous academic verification and algorithmic reproducibility.*
