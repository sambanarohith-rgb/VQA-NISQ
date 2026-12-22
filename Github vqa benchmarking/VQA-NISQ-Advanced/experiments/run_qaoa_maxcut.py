"""Run the two-node QAOA example."""
from src.qaoa import run_qaoa

if __name__ == "__main__":
    print(f"QAOA objective: {run_qaoa():.8f}")
