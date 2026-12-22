# Variational Quantum Algorithm Benchmarking for NISQ Devices

A compact research codebase for exploring VQE, QAOA, optimizer choices, ansatz depth, and illustrative gate-noise simulation with Qiskit.

## Overview

- **VQE:** two-qubit Hamiltonian benchmark with COBYLA, SPSA, and L-BFGS-B.
- **QAOA:** minimal two-node Max-Cut example using a statevector sampler.
- **Ansatz experiment:** compares energies across ansatz repetition depths.
- **Noise experiment:** samples a Bell-state circuit with gate-specific depolarizing noise.
- **Tests:** structural, numerical, reproducibility, and input-validation checks.

VQE and QAOA use ideal statevector primitives. The noise experiment is a separate circuit-sampling demonstration; it is not noisy VQE or a calibrated hardware model. All outputs are simulator results, not hardware measurements.

## Setup & Run

Python 3.10-3.12 is the intended environment.

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows: .venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

python -m experiments.run_optimizer_benchmark
python -m experiments.run_ansatz_benchmark
python -m experiments.run_qaoa_maxcut
python -m experiments.run_noise_benchmark
pytest -q
```

Run commands from this directory. Use `python -m` so package imports resolve consistently.

## Benchmark Summary

Scripts calculate results at runtime; this README does not claim unverified numerical outcomes. Meaningful optimizer comparisons require fixed Hamiltonian, ansatz, initialization, stopping criteria, and primitive settings. Seeds are fixed where supported.

For research-grade reporting, record package versions, seeds, objective evaluations, convergence traces, circuit depth, two-qubit gate count, and noise assumptions. The included depolarizing model is illustrative, not calibrated to a real device.
