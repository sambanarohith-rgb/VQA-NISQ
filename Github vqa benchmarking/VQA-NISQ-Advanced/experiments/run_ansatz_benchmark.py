"""Repeated VQE ansatz-depth comparison; writes one row per trial."""

import csv
from pathlib import Path

from src.vqe import run_vqe


def run_benchmark():
    rows = []
    for reps in [1, 2, 3, 4]:
        for seed in range(10):
            result = run_vqe(
                optimizer="COBYLA", reps=reps, seed=seed, maxiter=200
            )
            rows.append({key: value for key, value in result.items()
                         if key != "convergence_history"})

    output = Path("results/ansatz_benchmark.csv")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} trial rows to {output}")
    return rows


if __name__ == "__main__":
    run_benchmark()
