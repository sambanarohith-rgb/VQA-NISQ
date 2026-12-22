"""Noisy Bell-state circuit with gate-specific depolarizing noise."""
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error

def build_noise_model(p_1q=0.001, p_2q=0.01):
    if not 0 <= p_1q <= 1 or not 0 <= p_2q <= 1:
        raise ValueError("Noise probabilities must be between 0 and 1")
    model = NoiseModel()
    model.add_all_qubit_quantum_error(depolarizing_error(p_1q, 1), ["h"])
    model.add_all_qubit_quantum_error(depolarizing_error(p_2q, 2), ["cx"])
    return model

def run_noise_simulation(shots=4096, seed=42):
    if shots < 1:
        raise ValueError("shots must be positive")
    backend = AerSimulator(noise_model=build_noise_model(), seed_simulator=seed)
    circuit = QuantumCircuit(2, 2)
    circuit.h(0)
    circuit.cx(0, 1)
    circuit.measure([0, 1], [0, 1])
    compiled = transpile(circuit, backend, seed_transpiler=seed)
    return backend.run(compiled, shots=shots).result().get_counts(compiled)

if __name__ == "__main__":
    print(run_noise_simulation())
