# AGENTS.md — Context for AI assistants

Read this before doing any work in this repository. Keep it updated when decisions change.

## 1. Project

**Quantum RSA Lab** — an open-source educational lab on classical cryptography, RSA, quantum computing, Shor's algorithm, and quantum resource estimation. Everything (code, comments, docs, UI) is written in **English**, aimed at undergraduates and developers learning the subject. The maintainer converses in Portuguese; reply to them in Portuguese, write project files in English.

The maintainer wants to **understand the technology**, not just receive generated code. Explain the why.

## 2. Non-negotiable rules

1. **Educational, not offensive.** Never build tooling to attack real systems. Toy RSA is insecure and must be labeled so wherever it appears.
2. **Never fabricate references or numbers.** Resource estimates and citations must come from real papers that you fetched and verified. Record each in `docs/research_references.md` (and `estimator/data/`) with authors, title, date, assumptions, and a `verified` flag. If you cannot verify a figure, do not use it.
3. **Label provenance.** Every Shor/quantum result carries an execution label: `SIMULATED_CLASSICAL`, `SIMULATED_STATEVECTOR`, `QISKIT_AER`, or `REAL_HARDWARE`. Separate demonstrated experimental results from theoretical projections.
4. **No misleading quantum claims.** Do not say quantum computers "try every answer at once". Explain interference and algorithmic structure. Do not promise execution times.
5. **Incremental development.** Build one phase at a time. Never implement the whole project at once. Get the maintainer's approval before substantial changes, installs, or `git init`.
6. **Honest reporting.** If tests fail or a step was skipped, say so.

## 3. Architecture

Package: `src/quantum_rsa_lab/` (src layout; import as `quantum_rsa_lab`).

```
classical/      modular_arithmetic, prime_generator, rsa, factorization   (stdlib only)
quantum/        state, gates, interference, qft, shor                     (NumPy; Qiskit optional)
estimator/      logical_qubits, physical_qubits, error_correction,
                resource_estimator, data/ (cited figures as YAML/JSON)
visualization/  amplitudes, probability, quantum_circuits                 (plotting only)
dashboard/      Streamlit multipage app, no maths inside pages
experiments/    notebooks, thin wrappers over src/ (prefer jupytext .py sources)
tests/          pytest (+ hypothesis for property tests)
docs/           classical_cryptography.md, quantum_computing.md,
                shors_algorithm.md, research_references.md
```

Dependency direction (never reverse): `classical` → `quantum` → `visualization` → `dashboard`/`experiments`. `estimator` is standalone. Math/simulation code must not import plotting or Streamlit.

Design calls:
- **Own NumPy state-vector simulator is the teaching core.** Qiskit is used to build real circuits and to cross-check the simulator in tests (same state vectors). Pin the Qiskit version.
- Shor's modular exponentiation is built as a permutation unitary for small N. This is a non-scalable shortcut; label it as such.
- Shor on N=143 needs about 24 qubits as a state vector (~256 MB); acceptable.
- All randomness is seeded for reproducibility.
- Estimates for RSA sizes without a published figure are **derived** from a paper's published formulas and labeled "derived, not published".

## 4. Learning order (also the build order)

1. Classical cryptography — modular arithmetic → primes → RSA → factoring (RSA needs modular arithmetic first)
2. Quantum basics — qubits/superposition, then gates (one state-vector codebase)
3. Interference and amplitudes
4. Quantum Fourier Transform
5. Shor's algorithm (N = 15, 21, 35, 143)
6. Classical vs. quantum comparison
7. Resource estimator (RSA-512/1024/2048/4096)
8. Dashboard, then polish

## 5. Engineering standards

- Python 3.12+, type hints, docstrings, clear error handling (raise specific exceptions on bad input).
- `pyproject.toml` with extras (`quantum`, `dashboard`, `dev`); manage with `uv`; lock dependencies.
- `ruff` + `mypy` + `pytest`. Write tests with the code; property tests where useful (e.g. `a * modinv(a, n) % n == 1`).
- Prefer established libraries over re-implementation, except for core educational concepts, which get independent implementations cross-checked against libraries.
- No unnecessary abstractions.

## 5b. Per-algorithm documentation template

For every important algorithm: (1) problem it solves, (2) mathematical foundation, (3) equations, (4) implementation explanation, (5) practical example, (6) demonstrated output, (7) limitations.

## 6. Phase workflow

For each phase: explain what is being built and the maths → implement → write tests → run and show output → explain results → document what was learned (in `docs/`). Then update the status below and wait for the maintainer's go-ahead for the next phase.

## 7. Current status

Detailed roadmap: `docs/ROADMAP.md`. Image conventions and plan: `docs/IMAGES.md` (figures must be generated by code in this repo).

**Teaching mode:** the maintainer's goal is to LEARN. For each step: explain the concept first, let the maintainer try the implementation, then review and write tests together. Provide the reference solution only when asked.

- **Phase 0 (in progress):** directory skeleton, README, this file, ROADMAP and IMAGES docs created. `uv` is installed.
- **Not yet done:** Python 3.12 (`uv python install 3.12`; system Python is 3.9.6), `pyproject.toml`, `git init`, LICENSE (maintainer to choose), CI.
- **Next:** Phase 1 — Module 1 (worked example p=61, q=53, N=3233, φ=3120, e=17, d=2753; m=65 → c=2790).

## 8. Decisions log

- 2026-11-29: Adopted the src-layout package, own-simulator-first approach, provenance labels, and the learning order in section 4 (with the classical-vs-quantum comparison kept as its own step).
