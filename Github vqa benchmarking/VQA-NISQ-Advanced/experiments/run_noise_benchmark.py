"""Compare ideal and depolarizing-noise Bell-state measurement results."""

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error


def run_noise_simulation(error_1q: float = 0.01, error_2q: float = 0.02,
                         shots: int = 4096, seed: int = 7) -> dict:
    if not 0.0 <= error_1q <= 1.0 or not 0.0 <= error_2q <= 1.0:
        raise ValueError("Depolarizing error probabilities must be in [0, 1]")
    if not isinstance(shots, int) or shots < 1:
        raise ValueError("shots must be a positive integer")

    circuit = QuantumCircuit(2)
    circuit.h(0)
    circuit.cx(0, 1)
    circuit.measure_all()

    noise_model = NoiseModel()
    noise_model.add_all_qubit_quantum_error(depolarizing_error(error_1q, 1), ["h"])
    noise_model.add_all_qubit_quantum_error(depolarizing_error(error_2q, 2), ["cx"])

    ideal_simulator = AerSimulator(seed_simulator=seed)
    noisy_simulator = AerSimulator(noise_model=noise_model, seed_simulator=seed)
    ideal_circuit = transpile(circuit, ideal_simulator)
    noisy_circuit = transpile(circuit, noisy_simulator)

    ideal_counts = ideal_simulator.run(ideal_circuit, shots=shots).result().get_counts()
    noisy_counts = noisy_simulator.run(noisy_circuit, shots=shots).result().get_counts()

    def correlated_probability(counts):
        return sum(count for bitstring, count in counts.items()
                   if bitstring.replace(" ", "") in {"00", "11"}) / shots

    return {
        "shots": shots,
        "error_1q": error_1q,
        "error_2q": error_2q,
        "ideal_counts": ideal_counts,
        "noisy_counts": noisy_counts,
        "ideal_correlated_probability": correlated_probability(ideal_counts),
        "noisy_correlated_probability": correlated_probability(noisy_counts),
    }


if __name__ == "__main__":
    print(run_noise_simulation())
