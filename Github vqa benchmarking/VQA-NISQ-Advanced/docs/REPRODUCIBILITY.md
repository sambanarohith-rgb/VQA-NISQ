# Reproducibility and experimental protocol

This document defines the minimum standard for interpreting and extending the experiments in this repository. It does not claim that existing scripts already satisfy every item.

## 1. Freeze the experimental question

For each study, state:
- the hypothesis and primary outcome (for example, final energy error or evaluations to convergence);
- the problem instance and Hamiltonian, including coefficient and qubit ordering conventions;
- the ansatz family, entanglement pattern, depth/reps, and parameter count;
- optimizer, hyperparameters, initialization method, stopping rule, and evaluation budget;
- simulator/backend, precision, shots, transpilation settings, and noise model.

Change one experimental factor at a time when making causal comparisons.

## 2. Repeated trials and randomness

A single optimizer run is not evidence of optimizer superiority. Use a declared list of independent seeds (at least 10 for exploratory comparisons; increase this when variance is high). Apply the same seed list and comparable initialization policy to each method.

Record the seed for each trial. Seed every stochastic source supported by the selected Qiskit primitive, simulator, optimizer, and transpiler. Do not claim determinism merely because a seed was set: verify that the relevant backend/API actually consumes it. Report failed runs and convergence failures rather than silently dropping them.

## 3. Fair comparison

For optimizer comparisons:
- use the same ansatz, Hamiltonian, initialization policy, and maximum objective-evaluation budget;
- report objective evaluations as well as wall-clock time;
- distinguish optimizer iterations from function evaluations;
- state stopping tolerances and whether gradients are analytic, finite-difference, or unavailable.

For ansatz comparisons:
- report qubit count, depth, two-qubit gate count, parameter count, and connectivity;
- avoid attributing gains to expressibility alone when circuit size also changes;
- include an equal-budget comparison where practical.

For noise comparisons:
- specify the channel, error probability, affected gates, and whether errors are gate-local or correlated;
- state shots, measurement model, and simulator method;
- compare ideal and noisy conditions using the same circuit and observable;
- do not describe a generic depolarizing model as hardware-calibrated noise.

## 4. Baselines and validation

Where feasible, compare small instances against exact diagonalization (for example, the minimum eigenvalue of the same Hamiltonian) and report absolute error:
`abs(E_estimated - E_exact)`.

For optimization, include a transparent baseline such as multiple random initializations or a documented classical solver. Validate Hamiltonian construction independently; a syntactically valid Pauli operator can still encode the wrong problem.

Tests should cover:
- Hamiltonian dimensions and expected coefficients;
- ansatz qubit count and parameterization;
- finite returned energies;
- agreement with exact solutions on small, tractable instances within a stated tolerance.

A smoke test that only checks a result is non-null is not scientific validation.

## 5. Results and uncertainty

Report, at minimum:
- number of attempted, successful, and failed trials;
- mean, standard deviation, median, and interquartile range for stochastic outcomes;
- best result only as a supplementary statistic;
- convergence rate and evaluation count;
- exact-baseline error where available.

Plot individual trial points or distributions, not only a smoothed best-so-far curve. State how missing or failed trials were handled.

## 6. Environment and provenance

For every published result, archive:
- Git commit SHA and dirty/clean working-tree state;
- Python version, OS, CPU/GPU details when relevant;
- exact versions of Qiskit, Qiskit Aer, NumPy, SciPy, and other relevant packages;
- complete experiment configuration and seed list;
- simulator/backend configuration and noise-model parameters;
- raw per-trial outputs and analysis script version.

The current `requirements.txt` is intentionally not treated as a lockfile. Before claiming reproducibility, create and test a version-pinned environment for the supported Python version and Qiskit API. Avoid silently upgrading Qiskit between runs.

## 7. Suggested result schema

Store one row per independent trial. Suggested CSV columns:

```text
experiment_id,git_commit,python_version,qiskit_version,qiskit_aer_version,problem_id,algorithm,ansatz,reps,optimizer,optimizer_config,seed,backend,noise_model,shots,max_evals,success,termination_reason,objective_evaluations,iterations,final_energy,exact_energy,absolute_error,wall_time_seconds,notes
```

Use a separate configuration file for structured optimizer/noise settings rather than relying on free-form notes alone. Preserve raw outputs; derived summary tables should be reproducible from them.

## 8. Claims discipline

Use wording proportional to the evidence:
- One run: “observed in this run.”
- Repeated simulator trials: “observed under this simulator and configuration.”
- Calibrated backend experiments: identify device, calibration date, and execution window.
- Do not generalize simulated results to real NISQ hardware without hardware evidence.

## Pre-publication checklist

- [ ] Research question and primary metric declared
- [ ] Hamiltonian/problem instance independently validated
- [ ] Exact or classical baseline included where feasible
- [ ] Multiple independent seeds used and recorded
- [ ] Evaluation budgets and stopping criteria matched
- [ ] Failed trials retained and explained
- [ ] Raw per-trial results archived
- [ ] Software versions and commit SHA recorded
- [ ] Noise model and shot count fully specified
- [ ] Figures and summary statistics regenerated from raw data
