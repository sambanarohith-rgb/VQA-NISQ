
# Variational Quantum Algorithm Benchmarking for NISQ Devices (Advanced Research)

This repository benchmarks **Variational Quantum Algorithms (VQE and QAOA)** on
simulated NISQ hardware.

## Research Features

- VQE and QAOA implementations
- Optimizer benchmarking (COBYLA, SPSA, L-BFGS-B)
- Ansatz comparison
- Convergence tracking
- Noise model simulations
- Hardware backend simulation (Fake IBM backends)

## Project Structure

src/
    vqe.py
    qaoa.py

experiments/
    run_optimizer_benchmark.py
    run_ansatz_benchmark.py
    run_noise_benchmark.py
    run_qaoa_maxcut.py

analysis/
    convergence_plot.py
    ansatz_analysis.py

notebooks/
    research_analysis.ipynb

results/
plots/
docs/

## Example

Run optimizer comparison:

python experiments/run_optimizer_benchmark.py
