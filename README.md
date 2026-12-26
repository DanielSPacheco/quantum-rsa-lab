# Quantum RSA Lab

**Understanding Classical Cryptography, Quantum Computing, and the Future of Digital Security.**

An open-source, interactive educational laboratory that explains RSA, prime factorization, quantum computing, Shor's algorithm, and what quantum computers could mean for modern cryptography.

> **Status: Phase 0 — project skeleton only.** No module is implemented yet. See the [roadmap](#roadmap).

## What this project is (and is not)

- **Is:** a scientific and educational lab. It teaches the mathematics, algorithms, simulations, and hardware requirements behind quantum cryptanalysis research, using small numbers you can follow by hand.
- **Is not:** a tool for attacking real systems. Toy RSA keys here are insecure by design and must never be used for real security.
- **Honesty rules:** simulated quantum runs are always labeled as simulations; resource estimates are always labeled theoretical and assumption-dependent, and are taken from cited papers, never invented.

## Learning path

| # | Module | You will learn |
|---|--------|----------------|
| 1 | Classical cryptography | Modular arithmetic, primes, RSA (toy example: p=61, q=53, N=3233), why factoring is hard |
| 2 | Quantum basics | Qubits, superposition, measurement, gates (H, X, Y, Z, CNOT), entanglement |
| 3 | Interference & amplitudes | Complex amplitudes, P(i)=\|αᵢ\|², constructive/destructive interference |
| 4 | Quantum Fourier Transform | Fourier transform, QFT, periodicity |
| 5 | Shor's algorithm | Period finding on f(x)=aˣ mod N, recovering factors (15, 21, 35, 143) |
| 6 | Classical vs. quantum | Factoring algorithms, complexity, simulation limits, theoretical advantage |
| 7 | Resource estimator | Logical vs. physical qubits, error correction, surface code, RSA-512 to RSA-4096 |

## Roadmap

| Phase | Deliverable | Status |
|-------|-------------|--------|
| 0 | Skeleton, README, AI context file, toolchain | in progress |
| 1 | Module 1: modular arithmetic, primes, toy RSA, factoring baselines | planned |
| 2 | Module 2: state-vector simulator and gates | planned |
| 3 | Module 3: interference visualizations | planned |
| 4 | Module 4: QFT | planned |
| 5 | Module 5: Shor's algorithm | planned |
| 6 | Module 6: classical vs. quantum comparison | planned |
| 7 | Module 7: resource estimator | planned |
| 8 | Streamlit dashboard | planned |
| 9 | Polish and reference audit | planned |

Detailed learning roadmap with per-phase concepts, tests and next steps: [docs/ROADMAP.md](docs/ROADMAP.md). Image plan for the portfolio: [docs/IMAGES.md](docs/IMAGES.md).

## Project structure

```
quantum-rsa-lab/
├── src/quantum_rsa_lab/
│   ├── classical/        # number theory, primes, RSA, factoring (stdlib only)
│   ├── quantum/          # state vector, gates, interference, QFT, Shor
│   ├── estimator/        # resource estimation; data/ holds cited paper figures
│   └── visualization/    # plotting only; never imported by the packages above
├── experiments/          # Jupyter notebooks (thin; logic lives in src/)
├── dashboard/            # Streamlit app, one page per module
├── tests/                # pytest
├── docs/                 # per-module write-ups and research references
├── AGENTS.md             # context and rules for AI assistants
└── README.md
```

Dependencies point one way: `classical` → `quantum` → `visualization` → `dashboard` / `experiments`. `estimator` is standalone.

## Planned stack

Python 3.12+, NumPy, Qiskit (pinned; used to cross-check the NumPy simulator), Matplotlib, Plotly, Streamlit, Jupyter, pytest. Managed with `uv`.

## For AI assistants

Read [AGENTS.md](AGENTS.md) first.

## License

[MIT](LICENSE). Free to use, copy, and modify; just keep the copyright notice.
