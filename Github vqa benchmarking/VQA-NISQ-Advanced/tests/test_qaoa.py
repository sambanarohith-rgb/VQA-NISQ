import pytest

from src.qaoa import build_maxcut_operator, exact_maxcut


def test_triangle_maxcut_exact_value_is_two():
    edges = [(0, 1), (1, 2), (0, 2)]
    assert exact_maxcut(3, edges) == 2


def test_maxcut_operator_ground_energy_matches_negative_cut():
    edges = [(0, 1), (1, 2), (0, 2)]
    operator = build_maxcut_operator(3, edges)
    assert operator.num_qubits == 3
    assert min(__import__("numpy").linalg.eigvalsh(operator.to_matrix())) == pytest.approx(-2.0)


def test_invalid_graph_is_rejected():
    with pytest.raises(ValueError):
        build_maxcut_operator(2, [])
