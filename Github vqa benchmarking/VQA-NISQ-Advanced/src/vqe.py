"""VQE benchmark using Qiskit 1.x V2 primitives."""
import numpy as np
from qiskit.circuit.library import TwoLocal
from qiskit.primitives import StatevectorEstimator
from qiskit.quantum_info import SparsePauliOp
from qiskit_algorithms import VQE
from qiskit_algorithms.optimizers import COBYLA, L_BFGS_B, SPSA

OPTIMIZERS = {"COBYLA": COBYLA, "SPSA": SPSA, "L-BFGS-B": L_BFGS_B, "LBFGS": L_BFGS_B}

def build_hamiltonian():
    return SparsePauliOp.from_list([("ZZ", 1.0), ("XX", 1.0)])

def build_ansatz(reps=2):
    if reps < 1:
        raise ValueError("reps must be at least 1")
    return TwoLocal(2, ["ry", "rz"], "cz", reps=reps)

def run_vqe(optimizer="COBYLA", reps=2, maxiter=100, seed=42):
    key = optimizer.upper()
    if key not in OPTIMIZERS:
        raise ValueError(f"Unknown optimizer {optimizer!r}; choose COBYLA, SPSA, or L-BFGS-B")
    if maxiter < 1:
        raise ValueError("maxiter must be at least 1")
    ansatz = build_ansatz(reps)
    initial = np.random.default_rng(seed).uniform(-np.pi, np.pi, ansatz.num_parameters)
    algorithm = VQE(StatevectorEstimator(), ansatz, OPTIMIZERS[key](maxiter=maxiter), initial_point=initial)
    result = algorithm.compute_minimum_eigenvalue(build_hamiltonian())
    return float(np.real(result.eigenvalue))
