"""Compare optimizers on a fixed VQE instance."""
from src.vqe import run_vqe

if __name__ == "__main__":
    for name in ("COBYLA", "SPSA", "L-BFGS-B"):
        print(f"{name}: {run_vqe(name):.8f}")
