# Variational Quantum Algorithm Benchmarks (NISQ)

Small educational implementations of VQE and QAOA using the legacy Qiskit 0.45 API.

## Scope and limitations

- `src/vqe.py` runs VQE for a two-qubit toy Hamiltonian, (H = ZZ + XX), using a `TwoLocal` ansatz.
- `src/qaoa.py` runs QAOA for a single (ZZ) cost term. This is a minimal API demonstration, **not a general Max-Cut implementation**.
- `experiments/run_noise_benchmark.py` demonstrates a simple Aer depolarizing-noise circuit. It does not yet compare noisy and ideal VQE/QAOA performance.
- No quantitative benchmark results are included. The scripts print energies; they do not currently save structured experiment data or confidence intervals.

The repository does not currently contain implementations for Fake IBM backend benchmarking, convergence analysis, or ansatz/noise comparison as described in earlier drafts. Those claims have therefore been removed until the corresponding experiments exist.

## Environment

This project intentionally pins the Qiskit 0.45 generation of APIs. Use Python 3.10 or 3.11 in a clean environment:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Do not mix these dependencies with Qiskit 1.x/2.x in the same environment.

## Run

From this directory (`Github vqa benchmarking/VQA-NISQ-Advanced/`):

```bash
python -m experiments.run_optimizer_benchmark
python -m experiments.run_ansatz_benchmark
python -m experiments.run_noise_benchmark
python -m experiments.run_qaoa_maxcut
```

## Project layout

- `src/vqe.py`: toy two-qubit VQE implementation.
- `src/qaoa.py`: one-term QAOA demonstration.
- `experiments/`: small executable experiment drivers.

## Next research steps

To turn this into a defensible benchmark, define explicit problem instances and baselines, save per-run data (seed, optimizer, repetitions, noise model, objective value, evaluations, and runtime), repeat over independent seeds, and report uncertainty. Implement an actual graph-based Max-Cut cost Hamiltonian before calling the QAOA experiment a Max-Cut benchmark.
