import numpy as np
import pytest
from src.vqe import build_ansatz, build_hamiltonian, run_vqe

def test_hamiltonian_is_two_qubit():
    assert build_hamiltonian().num_qubits == 2

def test_ansatz_parameter_count_increases():
    assert build_ansatz(2).num_parameters > build_ansatz(1).num_parameters

def test_vqe_returns_finite_energy():
    assert np.isfinite(run_vqe(maxiter=30))

def test_vqe_is_reproducible():
    assert run_vqe(maxiter=20, seed=7) == pytest.approx(run_vqe(maxiter=20, seed=7), abs=1e-9)

def test_unknown_optimizer_fails():
    with pytest.raises(ValueError, match="Unknown optimizer"):
        run_vqe("not-an-optimizer")
