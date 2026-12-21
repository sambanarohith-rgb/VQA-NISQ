"""Repeated VQE optimizer comparison; writes one row per independent trial."""

import csv
from pathlib import Path

import numpy as np

from src.vqe import build_ansatz, run_vqe


OPTIMIZERS = ["COBYLA", "SPSA", "LBFGS"]
SEEDS = range(10)
MAXITER = 200


def run_benchmark():
    rows = []
    for seed in SEEDS:
        # Shared initial point makes the optimizer comparison less confounded.
        initial_point = np.random.default_rng(seed).uniform(
            -np.pi, np.pi, build_ansatz(reps=2).num_parameters
        )
        for optimizer in OPTIMIZERS:
            result = run_vqe(
                optimizer=optimizer,
                reps=2,
                seed=seed,
                maxiter=MAXITER,
                initial_point=initial_point,
            )
            rows.append({key: value for key, value in result.items()
                         if key != "convergence_history"})

    output = Path("results/optimizer_benchmark.csv")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} trial rows to {output}")
    return rows


if __name__ == "__main__":
    run_benchmark()
