# Roadmap

This is a **learning roadmap first and a build plan second**. Every phase follows the same loop:

> **Understand** (paper-and-pencil) → **Program** (own implementation) → **Test** (prove it works) → **Visualize** (one figure worth committing) → **Write down** (what we learned, in `docs/`)

A phase is "done" only when you can explain it without the code in front of you. Each phase ends with a short self-check ("You should be able to…").

Status legend: ✅ done · 🔄 in progress · ⬜ planned

---

## Phase 0 — Foundations 🔄

**What it represents:** the workshop. Nothing to learn mathematically; this is about reproducibility.

| Item | Status |
|------|--------|
| Directory skeleton, `README.md`, `AGENTS.md` | ✅ |
| `uv` available | ✅ (found on this machine) |
| Python 3.12 via `uv python install 3.12` | ⬜ |
| `pyproject.toml` (extras: `quantum`, `dashboard`, `dev`), lockfile | ⬜ |
| `ruff`, `mypy`, `pytest` configured; first trivial passing test | ⬜ |
| `git init`, `.gitignore`, first commit | ⬜ |
| LICENSE (maintainer chooses) | ⬜ |
| GitHub Actions: lint + tests | ⬜ |
| Image folders and conventions (see [IMAGES.md](IMAGES.md)) | ✅ |

**Next steps:** install Python 3.12, write `pyproject.toml`, run `pytest` on an empty-but-green suite.

---

## Phase 1 — Classical cryptography ⬜ (Module 1)

**What it represents:** the lock that quantum computers threaten. Without it, Shor's algorithm has no target.

**Order inside the phase** (each step builds on the previous):
1. **Modular arithmetic** — clock arithmetic, `a mod n`, gcd, extended Euclid, modular inverse, fast exponentiation, Euler's totient φ(n).
2. **Primes** — sieve of Eratosthenes, Miller–Rabin primality test.
3. **RSA** — key generation, encryption, decryption. Worked example p=61, q=53, N=3233, φ=3120, e=17, d=2753; m=65 → c=2790 → 65.
4. **Factoring baselines** — trial division, Pollard's rho. Time them as N grows.
5. **Concept comparison** — RSA vs. AES vs. ECC vs. SHA-256 (docs only).

**Files:** `classical/modular_arithmetic.py`, `prime_generator.py`, `rsa.py`, `factorization.py`; notebook `01_classical_cryptography`; `docs/classical_cryptography.md`.

**Tests to write:** known values (the example above), `a * modinv(a, n) % n == 1` (property test), `modpow` against Python's `pow`, Miller–Rabin against a sieve for n < 10⁵, `decrypt(encrypt(m)) == m` for all m < N.

**You should be able to…** derive d from e and φ(N) by hand; explain why knowing p and q breaks the key; explain why this toy example is insecure.

**Figures:** factoring time vs. digits (log scale); a "clock" diagram of modular arithmetic.

---

## Phase 2 — Qubits and gates ⬜ (Module 2)

**What it represents:** the vocabulary of quantum computing. One state-vector codebase, taught in two steps.

1. **Qubits and superposition** — a state is a vector of complex amplitudes |ψ⟩ = α|0⟩ + β|1⟩, with |α|² + |β|² = 1. Measurement gives a probability, not a hidden value.
2. **Gates** — unitary matrices: H, X, Y, Z, CNOT. Applying a gate = matrix × vector. Multi-qubit states via the tensor (Kronecker) product.
3. **Entanglement** — build a Bell state with H then CNOT; see why it cannot be written as two independent qubits.

**Files:** `quantum/state.py`, `quantum/gates.py`; notebook `02_quantum_basics`; `docs/quantum_computing.md`.

**Tests:** every gate is unitary (U†U = I); H·H = I; X·Y = iZ; probabilities sum to 1; Bell state amplitudes; **cross-check against Qiskit** on random small circuits.

**You should be able to…** write H|0⟩ by hand; explain what measurement does to the state; explain why a Bell state is entangled.

**Figures:** Bloch sphere before/after gates; Bell-state probability bars.

---

## Phase 3 — Interference and amplitudes ⬜ (Module 3)

**What it represents:** *the* idea that makes quantum algorithms work. Not "all answers at once" — amplitudes add and cancel.

1. Complex amplitudes: real part, imaginary part, magnitude, phase.
2. P(i) = |αᵢ|².
3. **H–H experiment:** H|0⟩ gives 50/50; a second H gives back |0⟩ with certainty, because the |1⟩ paths cancel (destructive) and the |0⟩ paths add (constructive). Add a Z or phase gate between the two to steer the result.
4. Visualize amplitudes before and after each gate.

**Files:** `quantum/interference.py`, `visualization/amplitudes.py`, `probability.py`; notebook `03_quantum_interference`.

**Tests:** H·H|0⟩ = |0⟩ exactly; the phase-shifted variant predicts the correct probabilities; the path-by-path amplitude table sums to the final amplitude.

**You should be able to…** explain, without the phrase "tries every answer", why the second Hadamard changes the outcome.

**Figures (hero candidates):** animated GIF of amplitude bars (real/imaginary/probability) through a circuit; side-by-side constructive vs. destructive interference.

---

## Phase 4 — Quantum Fourier Transform ⬜ (Module 4)

**What it represents:** the tool that turns hidden periodicity into a measurable peak.

1. Classical discrete Fourier transform: signal → frequencies.
2. QFT: the same linear map as a unitary on n qubits, built from H and controlled-phase gates.
3. Periodic input → peaks at multiples of 2ⁿ/r.

**Files:** `quantum/qft.py`; notebook `04_quantum_fourier_transform`; section in `docs/quantum_computing.md`.

**Tests:** own QFT matrix equals the normalized NumPy FFT matrix (up to convention); QFT is unitary; QFT·QFT† = I; circuit version equals matrix version; Qiskit cross-check.

**You should be able to…** explain why a state with period r gives a spectrum with peaks every 2ⁿ/r.

**Figures:** input state vs. QFT output for periods 2, 4, 8.

---

## Phase 5 — Shor's algorithm ⬜ (Module 5)

**What it represents:** the payoff. Factoring becomes period finding.

Build it in layers, each runnable on its own:
1. **Classical reduction:** pick a coprime to N, find the period r of f(x) = aˣ mod N by brute force, use gcd(a^(r/2) ± 1, N) to get factors. Works for 15, 21, 35, 143.
2. **Simulated quantum order finding** (own NumPy simulator): superposition → modular exponentiation (permutation unitary, labeled as a non-scalable shortcut) → QFT → measurement → continued fractions to recover r.
3. **Qiskit circuit** for N=15, run on Aer; compare with step 2.
4. Scale to 21, 35, 143; observe the failure cases (odd r, a^(r/2) ≡ −1) and retry logic.

**Files:** `quantum/shor.py`; notebook `05_shors_algorithm`; `docs/shors_algorithm.md`.

**Tests:** period of 7 mod 15 is 4; recovered factors multiply to N; every run carries a provenance label; failure cases handled; seeded runs are reproducible.

**You should be able to…** explain every line of "N=15, a=7"; say which part is quantum and which is classical; explain what *is not* demonstrated (scalable modular exponentiation).

**Figures:** the measurement histogram with peaks; a flow diagram marking the classical vs. quantum steps.

---

## Phase 6 — Classical vs. quantum ⬜ (Module 6)

**What it represents:** perspective. Shor is not magic, and "faster" depends on N.

1. Asymptotic scaling: trial division, Pollard's rho, the number field sieve, Shor. Cite sources; no wall-clock promises.
2. Measure our own classical baselines from Phase 1 against input size.
3. Why a simulator of n qubits costs ~2ⁿ memory, and what that means for the demos.

**Files:** notebook and `docs/` section; a small comparison module if needed.

**You should be able to…** explain what "quantum advantage" claims and what they do not.

**Figures:** scaling curves (labeled as asymptotic shapes, not benchmarks).

---

## Phase 7 — Resource estimator ⬜ (Module 7)

**What it represents:** the reality check. How far are today's machines from breaking RSA-2048?

1. **Research first:** find, fetch and verify the key papers (publication dates, assumptions). Record them in `docs/research_references.md` and `estimator/data/` with `verified` flags. No number enters the code unverified.
2. Concepts: logical vs. physical qubits, error rates, surface code, circuit depth, gate counts.
3. Estimator: user-adjustable hardware assumptions (physical error rate, cycle time, …) applied to published formulas. RSA-512/1024/2048/4096; sizes without a published figure are labeled **derived**.
4. Separate "demonstrated experiments" from "theoretical projections" in the UI and docs.

**Files:** `estimator/*`, `docs/research_references.md`.

**Tests:** estimator reproduces the published figure for its reference parameters; monotonic behavior (larger key → more resources).

**You should be able to…** explain why millions of physical qubits can be needed for thousands of logical ones.

**Figures:** estimate chart with assumption bands; physical-vs-logical qubit diagram.

---

## Phase 8 — Dashboard ⬜

Streamlit multipage app, one page per module, **no maths in the pages** (they call `src/`). Screenshots and a short screen recording go in the README.

## Phase 9 — Portfolio polish ⬜

README rewrite with hero image and badges, reference audit, docs read-through, license and contribution notes, a tagged `v0.1.0`.

---

## Where we go next

1. Finish Phase 0: Python 3.12, `pyproject.toml`, `git init`, green empty test suite.
2. Start Phase 1, step 1 (modular arithmetic): explain it, you implement `gcd` and `modpow` yourself with me reviewing, then we write the tests together.

**How we will work through each phase:** I explain the idea first, you try the implementation, and I review it and add tests with you. You can ask for the reference solution whenever you want.
