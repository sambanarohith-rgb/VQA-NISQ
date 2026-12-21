# VQA-NISQ

Research code for benchmarking variational quantum algorithms (VQE and QAOA) under simulated NISQ conditions.

> **Status:** exploratory research code. Results should be treated as preliminary until experiments are repeated across independent seeds, checked against classical or exact baselines, and reported with uncertainty.

## Scope

- VQE and QAOA algorithm experiments
- Optimizer and ansatz comparisons
- Simulated noise studies
- Analysis of convergence, circuit depth, and noise sensitivity

The implementation lives in [Github vqa benchmarking/VQA-NISQ-Advanced](Github%20vqa%20benchmarking/VQA-NISQ-Advanced/).

## Quick start

Run these commands from the repository root:

```bash
cd "Github vqa benchmarking/VQA-NISQ-Advanced"
python -m pip install -r requirements.txt
python -m experiments.run_optimizer_benchmark
python -m experiments.run_ansatz_benchmark
python -m experiments.run_noise_benchmark
python -m experiments.run_qaoa_maxcut
pytest -q
```

Use Python 3.10 or newer. Dependencies target the modern Qiskit 1.4+/2.x and
qiskit-algorithms 0.4 API family. For publication-grade reproducibility, record
the exact resolved package versions and Python version for every run.

## Research standards

Do not compare optimizers or ansätze from a single run. Use multiple independent seeds, identical evaluation budgets where possible, explicit stopping criteria, and report distributions (not only the best run). Include an exact diagonalization or known classical baseline where applicable. Separate ideal-statevector results from noisy-shot results.

See [the reproducibility protocol](Github%20vqa%20benchmarking/VQA-NISQ-Advanced/docs/REPRODUCIBILITY.md).

## Limitations

This repository is a research prototype, not a validated hardware benchmark suite. Simulated noise models are assumptions, not substitutes for calibrated device data. The current scripts do not claim IBM hardware execution.
