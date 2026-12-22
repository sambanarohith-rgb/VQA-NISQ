"""Compare VQE ansatz repetition depths."""
from src.vqe import run_vqe

if __name__ == "__main__":
    for reps in (1, 2, 3, 4):
        print(f"reps={reps}: {run_vqe('COBYLA', reps=reps):.8f}")
