"""Graph-based QAOA MaxCut benchmark with an exact classical reference."""

from __future__ import annotations

from itertools import product

from qiskit.primitives import StatevectorSampler
from qiskit.quantum_info import SparsePauliOp
from qiskit_algorithms import QAOA
from qiskit_algorithms.optimizers import COBYLA


def build_maxcut_operator(num_nodes: int, edges) -> SparsePauliOp:
    """Build -C for MaxCut, so minimizing the operator maximizes cut value.

    For each edge (i, j), C_ij = (I - Z_i Z_j) / 2.
    Qiskit Pauli labels are ordered with qubit 0 at the right-hand end.
    """
    if not isinstance(num_nodes, int) or num_nodes < 2:
        raise ValueError("num_nodes must be an integer >= 2")
    normalized_edges = sorted({tuple(sorted(edge)) for edge in edges})
    if not normalized_edges:
        raise ValueError("edges must contain at least one edge")
    for edge in normalized_edges:
        if len(edge) != 2 or edge[0] == edge[1]:
            raise ValueError(f"Invalid edge: {edge}")
        if edge[0] < 0 or edge[1] >= num_nodes:
            raise ValueError(f"Edge {edge} is outside the graph")

    terms = [("I" * num_nodes, -0.5 * len(normalized_edges))]
    for left, right in normalized_edges:
        label = ["I"] * num_nodes
        label[num_nodes - 1 - left] = "Z"
        label[num_nodes - 1 - right] = "Z"
        terms.append(("".join(label), 0.5))
    return SparsePauliOp.from_list(terms)


def exact_maxcut(num_nodes: int, edges) -> int:
    """Enumerate all bit assignments; suitable only for small benchmark graphs."""
    best = 0
    for bits in product((0, 1), repeat=num_nodes):
        value = sum(bits[u] != bits[v] for u, v in edges)
        best = max(best, value)
    return int(best)


def run_qaoa(
    num_nodes: int = 3,
    edges=((0, 1), (1, 2), (0, 2)),
    reps: int = 2,
    seed: int = 0,
    maxiter: int = 200,
) -> dict:
    """Run QAOA on a supplied graph and report the exact MaxCut reference."""
    operator = build_maxcut_operator(num_nodes, edges)
    solver = QAOA(
        sampler=StatevectorSampler(seed=seed),
        optimizer=COBYLA(maxiter=maxiter),
        reps=reps,
    )
    result = solver.compute_minimum_eigenvalue(operator)
    expected_cut = float(-result.eigenvalue.real)
    return {
        "num_nodes": num_nodes,
        "edges": [list(edge) for edge in edges],
        "reps": reps,
        "seed": seed,
        "maxiter": maxiter,
        "qaoa_expected_cut": expected_cut,
        "exact_maxcut": exact_maxcut(num_nodes, edges),
        "objective_evaluations": int(getattr(result, "cost_function_evals", 0)),
    }
