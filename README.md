![Two sinusoidal waves, orange and blue, reinforcing and cancelling each other like a quantum interference pattern](assets/brand/hero-banner.png)

# Quantum RSA Lab

**Understanding Classical Cryptography, Quantum Computing, and the Future of Digital Security.**

An open-source, interactive educational laboratory that explains RSA, prime factorization, quantum computing, Shor's algorithm, and what quantum computers could mean for modern cryptography.

> **Status: Phase 1 in progress.** Modular arithmetic (`gcd`, `extended_gcd`, `modinv`) is implemented and tested; modular exponentiation, RSA, and the other modules are next. See the [roadmap](#roadmap).

## What this project is (and is not)

- **Is:** a scientific and educational lab. It teaches the mathematics, algorithms, simulations, and hardware requirements behind quantum cryptanalysis research, using small numbers you can follow by hand.
- **Is not:** a tool for attacking real systems. Toy RSA keys here are insecure by design and must never be used for real security.
- **Honesty rules:** simulated quantum runs are always labeled as simulations; resource estimates are always labeled theoretical and assumption-dependent, and are taken from cited papers, never invented.

## Learning path

```mermaid
flowchart LR
    M1["1 · Classical<br/>cryptography"] --> M2["2 · Qubits<br/>and gates"]
    M2 --> M3["3 · Interference"]
    M3 --> M4["4 · QFT"]
    M4 --> M5["5 · Shor's<br/>algorithm"]
    M5 --> M6["6 · Classical<br/>vs. quantum"]
    M6 --> M7["7 · Resource<br/>estimator"]
```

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
| 0 | Skeleton, README, AI context file, toolchain | done |
| 1 | Module 1: modular arithmetic, primes, toy RSA, factoring baselines | in progress |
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

Dependencies point one way. An arrow means "is used by": the quantum code reuses the classical number theory, plots only read results, and the UI sits on top. The estimator stands alone.

```mermaid
flowchart LR
    classical["<b>classical</b><br/>number theory, RSA,<br/>factoring"] --> quantum["<b>quantum</b><br/>state vector, gates,<br/>QFT, Shor"]
    quantum --> visualization["<b>visualization</b><br/>plots only"]
    visualization --> ui["<b>dashboard</b> and<br/><b>experiments</b>"]
    estimator["<b>estimator</b><br/>cited resource<br/>estimates"] --> ui
```

## Planned stack

Python 3.12+, NumPy, Qiskit (pinned; used to cross-check the NumPy simulator), Matplotlib, Plotly, Streamlit, Jupyter, pytest. Managed with `uv`.

## For AI assistants

Read [AGENTS.md](AGENTS.md) first.

## License

[MIT](LICENSE). Free to use, copy, and modify; just keep the copyright notice.
