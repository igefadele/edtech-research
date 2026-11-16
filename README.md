# Executable Curricula & Computational Reproducibility Suite

This repository serves as the public replication suite, numerical simulation archive, and empirical artifact hub for academic papers in **EDTECH**.

> **Suite Focus:** Replication packages, maintenance cost models, and empirical decay simulators for executable computing courseware and machine learning pedagogy.  
> **Author & Lead Researcher:** Ige Fadele (Independent)  
> **ORCID:** [https://orcid.org/0009-0005-7288-5188](https://orcid.org/0009-0005-7288-5188)  

---

## Papers in this Research Suite

| # | Paper Title | Status | Replication Package | DOI / Zenodo |
|---|---|:---:|:---:|:---:|
| **PAPER1** | *Executable Courseware as Code: An Architectural Framework and Verification Topology for Reproducible Computing Education — Package Overview* | Artifacts & Simulation Ready | [`./papers/paper1`](./papers/paper1) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **PAPER2** | *Reproducibility Decay in Machine Learning Teaching Materials: Measurement Protocol & Simulation Benchmark Package — Package Contents* | Artifacts & Simulation Ready | [`./papers/paper2`](./papers/paper2) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **PAPER3** | *Does the Medium Rot? An Analytical Maintenance Cost Model and Comparative Framework for Video-Based Versus Executable Laboratory Instruction — Package Overview* | Artifacts & Simulation Ready | [`./papers/paper3`](./papers/paper3) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |

---

## Repository Architecture

This repository operates as a **modular research monorepo** where each paper is housed in a self-contained subfolder under `papers/`:

```
PUBLICATIONS/EDTECH/
├── .github/workflows/
│   └── zenodo-subfolder-publish.yml   # Scoped GitHub Action for automated per-paper Zenodo deposits
├── papers/
│   ├── paper1/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── (simulation scripts *.py)  # Deterministic algorithms and numerical routines
│   │   ├── (empirical data *.csv)     # Raw benchmarks and summary statistics
│   │   └── (figures *.png)            # Publication-grade vector-crisp diagrams
│   ├── paper2/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── (simulation scripts *.py)  # Deterministic algorithms and numerical routines
│   │   ├── (empirical data *.csv)     # Raw benchmarks and summary statistics
│   │   └── (figures *.png)            # Publication-grade vector-crisp diagrams
│   ├── paper3/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── (simulation scripts *.py)  # Deterministic algorithms and numerical routines
│   │   ├── (empirical data *.csv)     # Raw benchmarks and summary statistics
│   │   └── (figures *.png)            # Publication-grade vector-crisp diagrams
├── .gitignore
├── CITATION.cff                       # Collective research suite citation
└── README.md                          # Executive dashboard and paper index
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
   cd papers/paper1
   ```
3. **Execute Numerical Models & Reproduce Plots:**
   Inspect the paper-specific `README.md` for exact python dependencies, then execute the replication scripts directly.

---

## Citation

To cite this overall research suite, use the metadata below. For paper-specific citations, please reference the `CITATION.cff` inside each paper subfolder.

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
