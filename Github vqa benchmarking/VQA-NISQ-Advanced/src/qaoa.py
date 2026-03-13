
from qiskit.algorithms import QAOA
from qiskit.algorithms.optimizers import COBYLA
from qiskit.primitives import Sampler
from qiskit.quantum_info import SparsePauliOp

def run_qaoa():
    cost_operator = SparsePauliOp.from_list([("ZZ",1)])
    optimizer = COBYLA(maxiter=100)
    qaoa = QAOA(sampler=Sampler(), optimizer=optimizer, reps=2)
    result = qaoa.compute_minimum_eigenvalue(cost_operator)
    return result.eigenvalue.real
