
from qiskit.algorithms import VQE
from qiskit.algorithms.optimizers import COBYLA, SPSA, L_BFGS_B
from qiskit.primitives import Estimator
from qiskit.circuit.library import TwoLocal
from qiskit.quantum_info import SparsePauliOp

def build_hamiltonian():
    return SparsePauliOp.from_list([("ZZ",1),("XX",1)])

def build_ansatz(reps=2):
    return TwoLocal(2, ['ry','rz'], 'cz', reps=reps)

def run_vqe(optimizer="COBYLA", reps=2):
    hamiltonian = build_hamiltonian()
    ansatz = build_ansatz(reps)

    if optimizer == "COBYLA":
        opt = COBYLA(maxiter=100)
    elif optimizer == "SPSA":
        opt = SPSA(maxiter=100)
    else:
        opt = L_BFGS_B(maxiter=100)

    vqe = VQE(Estimator(), ansatz, opt)
    result = vqe.compute_minimum_eigenvalue(hamiltonian)

    return result.eigenvalue.real
