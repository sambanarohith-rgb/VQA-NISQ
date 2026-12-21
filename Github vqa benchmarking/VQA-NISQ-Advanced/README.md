# Variational Quantum Algorithm Benchmarking for NISQ Devices

Research prototype for VQE and QAOA experiments using Qiskit statevector
primitives and Aer noise simulation.

## Implemented experiments

- **VQE:** COBYLA, SPSA, and L-BFGS-B with seeded initial points, evaluation
  counts, ansatz metadata, and an exact ground-energy reference.
- **Optimizer comparison:** 10 seeded trials per optimizer using a shared
  initial point within each seed. Raw rows are written to
  `results/optimizer_benchmark.csv`.
- **Ansatz comparison:** 10 seeded trials for each of 1–4 TwoLocal repetitions.
  Raw rows are written to `results/ansatz_benchmark.csv`.
- **Noise demonstration:** ideal versus depolarizing-noise Bell-state counts,
  with separate one- and two-qubit channels.
- **QAOA MaxCut:** graph-derived cost operator and exact enumeration baseline
  for small graphs.

## Setup

Use Python 3.10 or newer in a clean virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Run commands from this directory:

```bash
python -m experiments.run_optimizer_benchmark
python -m experiments.run_ansatz_benchmark
python -m experiments.run_noise_benchmark
python -m experiments.run_qaoa_maxcut
pytest -q
```

## Interpretation cautions

- The optimizer scripts use the same seeded initial point for all optimizers
  within a seed, but equal `maxiter` does **not** imply equal objective
  evaluation budgets. Compare and report `objective_evaluations`.
- Statevector VQE is an ideal, noiseless reference experiment. It is not a
  shot-based hardware benchmark.
- The Bell circuit is a small noise-model sanity check, not a calibrated
  device model.
- Exact MaxCut enumeration is exponential and intended only for small graphs.
- Results are preliminary. Report distributions across trials, not only the
  best run, and record exact environment versions with every result.

See [REPRODUCIBILITY.md](docs/REPRODUCIBILITY.md) for the experimental protocol.
