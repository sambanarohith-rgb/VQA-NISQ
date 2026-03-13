
from src.vqe import run_vqe

if __name__ == "__main__":
    for reps in [1,2,3,4]:
        energy = run_vqe("COBYLA", reps=reps)
        print("reps", reps, "energy", energy)
