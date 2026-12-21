"""VQE helpers for small, exactly-checkable research benchmarks."""

from __future__ import annotations

import numpy as np
from qiskit.circuit.library import TwoLocal
from qiskit.primitives import StatevectorEstimator
from qiskit.quantum_info import SparsePauliOp
from qiskit_algorithms import VQE
from qiskit_algorithms.optimizers import COBYLA, L_BFGS_B, SPSA
from qiskit_algorithms.utils import algorithm_globals


OPTIMIZERS = {
    "COBYLA": COBYLA,
    "SPSA": SPSA,
    "LBFGS": L_BFGS_B,
    "L_BFGS_B": L_BFGS_B,
}


def build_hamiltonian() -> SparsePauliOp:
    """Return the two-qubit toy Hamiltonian used by the original prototype."""
    return SparsePauliOp.from_list([("ZZ", 1.0), ("XX", 1.0)])


def build_ansatz(reps: int = 2):
    """Build a two-qubit hardware-efficient ansatz."""
    if not isinstance(reps, int) or reps < 1:
        raise ValueError("reps must be a positive integer")
    return TwoLocal(2, ["ry", "rz"], "cz", reps=reps)


def exact_ground_energy(hamiltonian: SparsePauliOp | None = None) -> float:
    """Return the exact ground-state energy by dense diagonalization."""
    operator = hamiltonian or build_hamiltonian()
    return float(np.linalg.eigvalsh(operator.to_matrix()).min().real)


def run_vqe(
    optimizer: str = "COBYLA",
    reps: int = 2,
    seed: int = 0,
    maxiter: int = 200,
    initial_point: np.ndarray | None = None,
) -> dict:
    """Run one VQE trial and return energy plus reproducibility metadata.

    The same seed and ansatz can be used across optimizers to share an initial
    point. maxiter is an optimizer iteration limit, not a guaranteed equal
    objective-evaluation budget; cost_function_evals is reported separately.
    """
    optimizer_key = optimizer.upper()
    if optimizer_key not in OPTIMIZERS:
        valid = ", ".join(sorted(OPTIMIZERS))
        raise ValueError(f"Unsupported optimizer {optimizer!r}. Choose one of: {valid}")
    if not isinstance(maxiter, int) or maxiter < 1:
        raise ValueError("maxiter must be a positive integer")

    algorithm_globals.random_seed = seed
    hamiltonian = build_hamiltonian()
    ansatz = build_ansatz(reps)
    if initial_point is None:
        initial_point = np.random.default_rng(seed).uniform(
            -np.pi, np.pi, ansatz.num_parameters
        )
    else:
        initial_point = np.asarray(initial_point, dtype=float)
        if initial_point.shape != (ansatz.num_parameters,):
            raise ValueError(
                f"initial_point must have shape ({ansatz.num_parameters},)"
            )

    history = []

    def record_evaluation(eval_count, parameters, mean, metadata):
        history.append({"evaluation": int(eval_count), "energy": float(np.real(mean))})

    optimizer_instance = OPTIMIZERS[optimizer_key](maxiter=maxiter)
    solver = VQE(
        estimator=StatevectorEstimator(),
        ansatz=ansatz,
        optimizer=optimizer_instance,
        initial_point=initial_point,
        callback=record_evaluation,
    )
    result = solver.compute_minimum_eigenvalue(hamiltonian)
    energy = float(np.real(result.eigenvalue))

    return {
        "optimizer": optimizer_key,
        "reps": reps,
        "seed": seed,
        "maxiter": maxiter,
        "energy": energy,
        "exact_energy": exact_ground_energy(hamiltonian),
        "absolute_error": abs(energy - exact_ground_energy(hamiltonian)),
        "num_parameters": int(ansatz.num_parameters),
        "ansatz_depth": int(ansatz.decompose().depth()),
        "two_qubit_gates": int(
            sum(count for gate, count in ansatz.decompose().count_ops().items()
                if gate in {"cz", "cx", "swap"})
        ),
        "objective_evaluations": int(getattr(result, "cost_function_evals", len(history))),
        "convergence_history": history,
    }
