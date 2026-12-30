from pathlib import Path
import unittest
import nbformat
import numpy as np
import subprocess
import sys
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

ROOT = Path(__file__).parent.resolve()


class LabTests(unittest.TestCase):
    def test_notebooks(self):
        paths = sorted(ROOT.glob("0*.ipynb"))
        self.assertEqual(len(paths), 4)
        for path in paths:
            with self.subTest(name=path.name):
                book = nbformat.read(path, as_version=4)
                nbformat.validate(book)
                code = "\n".join(c.source for c in book.cells if c.cell_type == "code")
                subprocess.run([sys.executable, "-c", code], cwd=ROOT, check=True, timeout=60)

    def test_entangled_phase_and_counts(self):
        q = QuantumCircuit(2)
        q.h(0)
        q.cx(0, 1)
        state = Statevector.from_instruction(q)
        np.testing.assert_allclose(state.data, np.array([1, 0, 0, 1])/np.sqrt(2))
        state.seed(7)
        counts = state.sample_counts(1024)
        self.assertEqual(set(counts), {"00", "11"})
        self.assertEqual(sum(counts.values()), 1024)

    def test_bit_order(self):
        q = QuantumCircuit(2)
        q.x(0)
        self.assertEqual(Statevector.from_instruction(q).probabilities_dict(), {"01": 1})
