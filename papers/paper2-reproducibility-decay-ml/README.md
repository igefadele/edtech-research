# Reproducibility Decay in Machine Learning and Data Science Teaching Materials: A Measurement Protocol and Calibrated Simulation Model

**Author:** Ige Amos Fadele  
**ORCID:** [https://orcid.org/0009-0005-7288-5188](https://orcid.org/0009-0005-7288-5188)  

This directory contains the simulation benchmark data logs, reproduction scripts, and replication assets for **Paper 2: Reproducibility Decay in Machine Learning and Data Science Teaching Materials: A Measurement Protocol and Calibrated Simulation Model**.

## Package Contents

| File | Description |
| :--- | :--- |
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
| [`scripts/simulate_reproducibility_decay.py`](./scripts/simulate_reproducibility_decay.py) | Calibrated empirical data simulation script generating the 42 machine learning laboratories, 546 scheduled continuous integration build runs, and 19 upstream breaking events |
| [`data/reproducibility_decay_pilot_runs.csv`](./data/reproducibility_decay_pilot_runs.csv) | Raw row-level event log of 546 CI build runs across 13 weekly scheduled build cycles |
| [`scripts/generate_notebook.py`](./scripts/generate_notebook.py) | Python generator compiling the standalone replication notebook |
| [`scripts/reproducibility_decay_simulation.ipynb`](./scripts/reproducibility_decay_simulation.ipynb) | Interactive replication notebook executable in Google Colab and JupyterLab |
| [`figures/figure_reproducibility_attribution_pipeline.png`](./figures/figure_reproducibility_attribution_pipeline.png) | High-resolution 300 DPI vector diagram illustrating the continuous integration sensor and root-cause attribution pipeline |
| [`figures/figure_empirical_decay_distributions.png`](./figures/figure_empirical_decay_distributions.png) | High-resolution 300 DPI 4-panel empirical plot (decay rates, detection latency, survival curves, Pareto breakdown) |

## Replication Execution

```bash
# Execute simulation and reproduce CSV logs and figures
python3 scripts/simulate_reproducibility_decay.py

# Generate interactive Jupyter notebook
python3 scripts/generate_notebook.py

```

---

[← Back to Research Suite Overview](../../README.md)
