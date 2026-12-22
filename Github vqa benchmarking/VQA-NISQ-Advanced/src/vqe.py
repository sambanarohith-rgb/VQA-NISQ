"""VQE benchmark using the Qiskit 1.x V2 primitive interface."""

from __future__ import annotations

import numpy as np
from qiskit.circuit.library import TwoLocal
from qiskit.primitives import StatevectorEstimator
from qiskit.quantum_info import SparsePauliOp
from qiskit_algorithms import VQE
from qiskit_algorithms.optimizers import COBYLA, L_BFGS_B, SPSA


OPTIMIZERS = {
    "COBYLA": COBYLA,
    "SPSA": SPSA,
    "L-BFGS-B": L_BFGS_B,
    # Retain the common spelling used by older experiment scripts.
    "LBFGS": L_BFGS_B,
}


def build_hamiltonian() -> SparsePauliOp:
    """Return a small, non-trivial two-qubit benchmark Hamiltonian."""
    return SparsePauliOp.from_list([("ZZ", 1.0), ("XX", 1.0)])


def build_ansatz(reps: int = 2) -> TwoLocal:
    """Build a parameterized two-qubit hardware-efficient ansatz."""
    if reps < 1:
        raise ValueError("reps must be at least 1")
    return TwoLocal(
        num_qubits=2,
        rotation_blocks=["ry", "rz"],
        entanglement_blocks="cz",
        reps=reps,
    )


def run_vqe(
    optimizer: str = "COBYLA",
    reps: int = 2,
    maxiter: int = 100,
    seed: int = 42,
) -> float:
    """Run a noiseless statevector VQE and return its lowest energy estimate.

    This is a reproducible algorithm-level baseline, not a hardware result.
    """
    optimizer_key = optimizer.upper()
    if optimizer_key not in OPTIMIZERS:
        choices = ", ".join(("COBYLA", "SPSA", "L-BFGS-B"))
        raise ValueError(f"Unknown optimizer {optimizer!r}. Choose one of: {choices}")
    if maxiter < 1:
        raise ValueError("maxiter must be at least 1")

    ansatz = build_ansatz(reps=reps)
    rng = np.random.default_rng(seed)
    initial_point = rng.uniform(-np.pi, np.pi, size=ansatz.num_parameters)
    optimizer_instance = OPTIMIZERS[optimizer_key](maxiter=maxiter)

    algorithm = VQE(
        estimator=StatevectorEstimator(),
        ansatz=ansatz,
        optimizer=optimizer_instance,
        initial_point=initial_point,
    )
    result = algorithm.compute_minimum_eigenvalue(build_hamiltonian())
    return float(np.real(result.eigenvalue))
