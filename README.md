# VQA-NISQ

Research code for benchmarking variational quantum algorithms (VQE and QAOA) under simulated NISQ conditions.

> **Status:** exploratory research code. Results should be treated as preliminary until experiments are repeated across independent seeds, checked against classical or exact baselines, and reported with uncertainty.

## Scope

- VQE and QAOA algorithm experiments
- Optimizer and ansatz comparisons
- Simulated noise studies
- Analysis of convergence, circuit depth, and noise sensitivity

The implementation currently lives in [Github vqa benchmarking/VQA-NISQ-Advanced](Github%20vqa%20benchmarking/VQA-NISQ-Advanced/).

## Quick start

From the project directory:

```bash
python -m pip install -r requirements.txt
python experiments/run_optimizer_benchmark.py
python experiments/run_ansatz_benchmark.py
python experiments/run_noise_benchmark.py
python experiments/run_qaoa_maxcut.py
pytest -q
```

Qiskit APIs evolve quickly. The current dependency file is not yet a locked environment; record the installed Python and package versions with every result. See the [reproducibility protocol](Github%20vqa%20benchmarking/VQA-NISQ-Advanced/docs/REPRODUCIBILITY.md).

## Research standards

Do not compare optimizers or ansätze from a single run. Use multiple independent seeds, identical evaluation budgets, explicit stopping criteria, and report distributions (not only the best run). Include an exact diagonalization or known classical baseline where applicable. Separate ideal-statevector results from noisy-shot results.

## Repository map

- `src/`: algorithm implementations
- `experiments/`: runnable experiments
- `analysis/`: plotting and analysis
- `tests/`: lightweight correctness checks
- `docs/REPRODUCIBILITY.md`: experimental protocol and reporting checklist

## Limitations

This repository is a research prototype, not a validated hardware benchmark suite. Simulated noise models are assumptions, not substitutes for calibrated device data.