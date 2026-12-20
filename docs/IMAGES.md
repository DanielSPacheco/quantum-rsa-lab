# Image plan (GitHub portfolio)

Images are what make a GitHub project read as a portfolio. The rule: **every committed figure is produced by code in this repo**, so it is reproducible and honest.

## Conventions

- Location: `docs/images/<area>/`, named `<topic>-<what>.png|svg|gif` in lowercase kebab-case.
- Generate figures with scripts or notebooks (planned: `scripts/make_figures.py`), never by hand-editing screenshots.
- Prefer **SVG** for diagrams and **PNG** for plots. GIFs only for evolution over time; keep each under ~2 MB.
- Render on a background that works in both GitHub light and dark themes (transparent, or a neutral card), and use a colorblind-safe palette.
- Every figure has alt text in the markdown and a caption saying what to notice.
- Simulated vs. real: any figure from a quantum run says so in its caption (`SIMULATED_STATEVECTOR`, etc.).

## Where images go

| # | Image | Folder | Used in | Phase |
|---|-------|--------|---------|-------|
| 1 | **Hero banner**: project name, tagline, a motif of an amplitude/interference curve | `brand/` | Top of README | 9 (placeholder earlier) |
| 2 | **Architecture diagram**: the dependency flow `classical → quantum → visualization → dashboard`, with `estimator` standalone | `architecture/` | README, AGENTS.md | 0 |
| 3 | **Learning path**: the 7 modules as a progression strip | `architecture/` | README | 0 |
| 4 | Factoring time vs. digits (log scale) | `m1-classical/` | `docs/classical_cryptography.md` | 1 |
| 5 | RSA flow diagram: p, q → N, φ → e, d → encrypt/decrypt with 3233 numbers | `m1-classical/` | README (the "30-second RSA" section) | 1 |
| 6 | Bloch sphere before/after H, X, Z | `m2-qubits/` | docs, notebook 02 | 2 |
| 7 | Bell-state circuit and probabilities | `m2-qubits/` | docs | 2 |
| 8 | **Interference GIF**: amplitude bars (real / imaginary / probability) through H → phase → H | `m3-interference/` | **README, second image after the hero** | 3 |
| 9 | Constructive vs. destructive interference side by side | `m3-interference/` | docs | 3 |
| 10 | QFT input vs. output for periods 2, 4, 8 | `m4-qft/` | docs | 4 |
| 11 | **Shor flow diagram**: classical steps vs. quantum step, color-coded | `m5-shor/` | README, `docs/shors_algorithm.md` | 5 |
| 12 | Measurement histogram with period peaks (N=15, a=7) | `m5-shor/` | README, docs | 5 |
| 13 | Scaling curves (labeled as asymptotic shapes) | `m6-comparison/` | docs | 6 |
| 14 | Resource estimate chart with assumption bands, labeled "theoretical" | `m7-estimator/` | README, docs | 7 |
| 15 | Logical vs. physical qubits (surface-code patch diagram) | `m7-estimator/` | docs | 7 |
| 16 | Dashboard screenshots (one per page) and a short screen recording | `dashboard/` | README | 8 |

## Priorities for the README

If we only get a few images, the README should show, in this order:
1. Hero banner (identity),
2. the interference GIF (the "wow, I understand it now" moment),
3. the Shor flow diagram (the project's central idea),
4. a dashboard screenshot (it is a working product),
5. the architecture diagram (engineering quality).

Also add badges (Python version, tests, license) once CI exists.

## Things to avoid

- Stock quantum imagery (glowing orbs, circuit-board art): it looks generic and says nothing.
- Screenshots of code. Link to the code instead.
- Resource-estimate charts without the paper, date, and assumptions in the caption.
