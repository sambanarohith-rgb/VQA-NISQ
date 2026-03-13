
from src.vqe import run_vqe

optimizers = ["COBYLA","SPSA","LBFGS"]

if __name__ == "__main__":
    for opt in optimizers:
        energy = run_vqe(opt)
        print(opt, energy)
