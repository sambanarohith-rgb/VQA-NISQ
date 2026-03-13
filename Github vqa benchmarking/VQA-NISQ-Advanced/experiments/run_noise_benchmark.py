
from qiskit_aer.noise import NoiseModel, depolarizing_error
from qiskit_aer import AerSimulator
from qiskit import QuantumCircuit

def run_noise_simulation():
    noise_model = NoiseModel()
    error = depolarizing_error(0.01,1)
    noise_model.add_all_qubit_quantum_error(error,['h','cx'])

    sim = AerSimulator(noise_model=noise_model)

    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0,1)

    result = sim.run(qc).result()
    return result

if __name__ == "__main__":
    print(run_noise_simulation())
