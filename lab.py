"""Inspect a unitary circuit, then sample independent preparations."""
from qiskit.quantum_info import Statevector


def observe(circuit, shots=256, seed=7):
    state = Statevector.from_instruction(circuit)
    state.seed(seed)
    counts = state.sample_counts(shots)
    print(circuit.draw(output="text", fold=-1))
    print("bits   amplitude      exact     shots   observed")
    for i, amplitude in enumerate(state.data):
        label = format(i, f"0{circuit.num_qubits}b")
        n = counts.get(label, 0)
        print(f"{label:4}  {amplitude:12.3f}  {abs(amplitude)**2:8.2%}  {n:6}   {n/shots:7.2%}")
    return state.probabilities()
