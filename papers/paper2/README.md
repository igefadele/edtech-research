# Reproducibility Decay in Machine Learning Teaching Materials: Measurement Protocol & Simulation Benchmark Package

This directory contains the complete submission manuscript, simulation benchmark data logs, reproduction scripts, and replication assets for **Paper 2: Reproducibility Decay in Machine Learning and Data Science Teaching Materials: A Measurement Protocol and Calibrated Simulation Model**.

## Package Contents

| File | Description |
| :--- | :--- |
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
| [`simulate_reproducibility_decay.py`](./simulate_reproducibility_decay.py) | Calibrated empirical data simulation script generating the 42 machine learning laboratories, 546 scheduled continuous integration build runs, and 19 upstream breaking events |
| [`reproducibility_decay_pilot_runs.csv`](./reproducibility_decay_pilot_runs.csv) | Raw row-level event log of 546 CI build runs across 13 weekly scheduled build cycles |
| [`decay_metrics_summary.csv`](./decay_metrics_summary.csv) | Summary metrics table matching Table 1 in the manuscript down to the decimal point |
| [`generate_notebook.py`](./generate_notebook.py) | Python generator compiling the standalone replication notebook |
| [`reproducibility_decay_simulation.ipynb`](./reproducibility_decay_simulation.ipynb) | Interactive replication notebook executable in Google Colab and JupyterLab |
| [`figure_reproducibility_attribution_pipeline.png`](./figure_reproducibility_attribution_pipeline.png) | High-resolution 300 DPI vector diagram illustrating the continuous integration sensor and root-cause attribution pipeline |
| [`figure_empirical_decay_distributions.png`](./figure_empirical_decay_distributions.png) | High-resolution 300 DPI 4-panel empirical plot (decay rates, detection latency, survival curves, Pareto breakdown) |

## Replication Execution

```bash
# Execute simulation and reproduce CSV logs and figures
/Users/MrFIA/opt/anaconda3/bin/python3 simulate_reproducibility_decay.py

# Generate interactive Jupyter notebook
/Users/MrFIA/opt/anaconda3/bin/python3 generate_notebook.py

# Recompile submission Word document
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
  --citeproc \
```

---

[← Back to Research Suite Overview](../../README.md)
