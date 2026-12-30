# Quantum lab • Four experiments in Qiskit

Can a circuit give you two perfectly random bits that always agree? Build it in lesson 3. Everything runs on your laptop with ideal statevector simulation. No cloud account or API key is required.

## Start on macOS

Install Python 3.12 from [python.org](https://www.python.org/downloads/macos/) if needed. Unzip the archive. In Terminal, type `cd `, drag the extracted Qiskit folder into Terminal and press Return. Run these commands from the folder containing this README.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m unittest -v
python -m jupyterlab
```

Open the first notebook and choose Python 3. Press **Shift + Enter** to run one cell. Predict the result before each circuit. Edit the challenge cell until its feedback confirms your answer. Expand the hint only after trying. The starter challenges intentionally begin unsolved.

| Notebook | Experiment | Success criterion |
| --- | --- | --- |
| [01 · Qubit](01_Qubit.ipynb) | Tune a rotation | 25% chance of one |
| [02 · Phase](02_Phase.ipynb) | Make paths interfere | Equal probabilities after the second H |
| [03 · Bell](03_Bell.ipynb) | Change a correlated pair | Only 01 and 10 remain |
| [04 · Grover](04_Grover.ipynb) | Rewrite a search oracle | 10 on every shot |

## Reading the output

The diagram shows the gates before sampling. Each row below it gives an outcome, its complex amplitude, the exact probability, a count and the observed frequency. For example, 9 ones in 16 shots gives 56.25% even if the theoretical probability is 50%. Change the seed for a new sample. Tiny values near zero come from rounding.

[lab.py](lab.py) uses Qiskit's Statevector.sample_counts to simulate measurement in the computational basis. You can inspect the full amplitudes because this is a simulator. Real devices return measurement outcomes and can have noise.

## Return or troubleshoot

Reactivate with `source .venv/bin/activate` and start `python -m jupyterlab` again. Keep lab.py beside the notebooks. If imports fail, check `import sys; print(sys.executable)` in the notebook. It should point inside .venv. If necessary register a dedicated kernel with `python -m ipykernel install --user --name quantum-lab` from the activated environment and select quantum-lab.

Run `python -m unittest -v` from the project folder to execute all four notebooks in fresh Python processes and verify Bell amplitudes, counts and bit order. Tests execute your saved code and leave notebook files unchanged. Use **Restart Kernel and Run All Cells** to clear stale variables.

[Qiskit SDK](https://pypi.org/project/qiskit/2.6.3/) · [Bit ordering](https://quantum.cloud.ibm.com/docs/en/guides/bit-ordering)
