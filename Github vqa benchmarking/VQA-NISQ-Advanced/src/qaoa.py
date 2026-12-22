"""Small QAOA Max-Cut example using Qiskit's V2 sampler."""
from qiskit.primitives import StatevectorSampler
from qiskit.quantum_info import SparsePauliOp
from qiskit_algorithms import QAOA
from qiskit_algorithms.optimizers import COBYLA

def run_qaoa(reps=2, maxiter=100, seed=42):
    if reps < 1 or maxiter < 1:
        raise ValueError("reps and maxiter must be positive")
    cost = SparsePauliOp.from_list([("ZZ", -0.5)])
    algorithm = QAOA(sampler=StatevectorSampler(seed=seed), optimizer=COBYLA(maxiter=maxiter), reps=reps)
    result = algorithm.compute_minimum_eigenvalue(cost)
    return float(result.eigenvalue.real)
