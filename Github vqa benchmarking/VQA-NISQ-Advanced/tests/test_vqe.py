import numpy as np
import pytest

from src.vqe import (
    build_ansatz,
    build_hamiltonian,
    exact_ground_energy,
    run_vqe,
)


def test_hamiltonian_is_hermitian_and_has_expected_ground_energy():
    operator = build_hamiltonian()
    assert operator.num_qubits == 2
    assert np.allclose(operator.to_matrix(), operator.to_matrix().conj().T)
    assert exact_ground_energy(operator) == pytest.approx(-2.0)


def test_ansatz_parameter_count_increases_with_reps():
    assert build_ansatz(reps=2).num_parameters > build_ansatz(reps=1).num_parameters


def test_vqe_returns_finite_energy_and_metadata():
    result = run_vqe(seed=3, maxiter=300)
    assert np.isfinite(result["energy"])
    assert result["objective_evaluations"] > 0
    assert result["num_parameters"] > 0
    assert result["absolute_error"] >= 0


def test_unknown_optimizer_is_rejected():
    with pytest.raises(ValueError, match="Unsupported optimizer"):
        run_vqe(optimizer="NOT_AN_OPTIMIZER")


def test_invalid_initial_point_is_rejected():
    with pytest.raises(ValueError, match="initial_point"):
        run_vqe(initial_point=np.zeros(1))
