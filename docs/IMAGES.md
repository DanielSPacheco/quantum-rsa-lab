# Image plan and tracker (GitHub portfolio)

Images make a GitHub project read as a portfolio. The rule: **every committed figure is either produced by code in this repo or is clearly decorative.** Technical figures must be correct, reproducible, and ours to publish.

## Conventions

- Location: `assets/<area>/`, named `<topic>-<what>.png|svg|gif` in lowercase kebab-case.
- `assets/_reference/` holds third-party images used only as inspiration. It is git-ignored and never committed (licensing).
- Prefer **SVG** for diagrams and **PNG** for plots. GIFs only for evolution over time; keep each under ~2 MB.
- Every figure has alt text in the markdown and a caption saying what to notice.
- Any figure from a quantum run says so in its caption (`SIMULATED_STATEVECTOR`, etc.).
- Resource-estimate charts always carry paper, date, and assumptions in the caption.

## Palette (shared by all figures)

Dark navy background `#00112E`, orange `#C8702E`, steel blue `#8EB1C7`, white for axes and text. Define it once in `visualization/style.py` (Phase 3) so every plot matches. Check colorblind contrast before using orange and blue together as the only distinction (add labels or hatching).

## How each image is made

| Method | Use for | Why |
|--------|---------|-----|
| **matplotlib / Plotly** | Plots: spectra, histograms, scaling curves, estimates | Reproducible from the same code that computes the data |
| **Qiskit `circuit.draw("mpl")`** | Circuit diagrams | Always matches the circuit actually run |
| **Manim Community Edition** | Animations and GIFs (interference, QFT) | Open source; lets us build the wave-interference style we want ourselves |
| **Mermaid in Markdown** | Architecture and flow diagrams | GitHub renders it natively; no image file to maintain |
| **Hand-made SVG** | The RSA flow with real numbers | Full control, tiny files |
| **AI image generator** | **Only** the decorative hero banner and social card, with no text and no technical content | Generators garble text and formulas |

## Tracker

Status: ⬜ to do · 🔄 in progress · ✅ added to the repo

| # | Image | File | Method | Phase | Status |
|---|-------|------|--------|-------|--------|
| 1 | Hero banner (abstract interference curves, no text) | `assets/brand/hero-banner.png` | AI generator (prompt below) + text added in an editor | 9 | ✅ |
| 2 | Social preview card, 1280×640 | `assets/brand/social-preview.png` | AI generator (prompt below) | 9 | ✅ (upload it in GitHub Settings → Social preview) |
| 3 | Architecture: `classical → quantum → visualization → dashboard`, `estimator` standalone | in `README.md` | Mermaid | 0 | 🔄 (check it renders on GitHub) |
| 4 | Learning path: the 7 modules as a strip | in `README.md` | Mermaid | 0 | 🔄 (check it renders on GitHub) |
| 5 | Factoring time vs. digits (log scale) | `assets/m1-classical/factoring-time-vs-digits.png` | matplotlib | 1 | ⬜ |
| 6 | RSA flow with the real numbers (p=61, q=53, N=3233, e=17, d=2753) | `assets/m1-classical/rsa-flow-3233.svg` | hand-made SVG | 1 | ⬜ |
| 7 | Euclid's algorithm as squares cutting a rectangle (48×18) | `assets/m1-classical/euclid-rectangle.png` | matplotlib | 1 | ⬜ |
| 8 | Bloch sphere before/after H, X, Z | `assets/m2-qubits/bloch-gates.png` | Qiskit `plot_bloch_multivector` or matplotlib | 2 | ⬜ |
| 9 | Bell-state circuit and probabilities | `assets/m2-qubits/bell-circuit.png` | Qiskit drawer + matplotlib | 2 | ⬜ |
| 10 | **Interference GIF**: amplitude bars through H → phase → H | `assets/m3-interference/hh-interference.gif` | matplotlib animation or Manim | 3 | ⬜ |
| 11 | Constructive vs. destructive interference, side by side | `assets/m3-interference/constructive-destructive.png` | matplotlib | 3 | ⬜ |
| 12 | QFT input vs. output for periods 2, 4, 8 | `assets/m4-qft/qft-periods.png` | matplotlib | 4 | ⬜ |
| 13 | QFT circuit for 3–4 qubits | `assets/m4-qft/qft-circuit.png` | Qiskit drawer | 4 | ⬜ |
| 14 | **Shor flow**: classical steps vs. quantum step, color-coded | `assets/m5-shor/shor-flow.svg` | hand-made SVG or Mermaid | 5 | ⬜ |
| 15 | Measurement histogram with period peaks (N=15, a=7) | `assets/m5-shor/shor-histogram-15.png` | matplotlib | 5 | ⬜ |
| 16 | Scaling curves (labeled as asymptotic shapes) | `assets/m6-comparison/scaling-curves.png` | matplotlib | 6 | ⬜ |
| 17 | Resource estimate with assumption bands, labeled "theoretical" | `assets/m7-estimator/rsa-resource-estimate.png` | matplotlib / Plotly | 7 | ⬜ |
| 18 | Logical vs. physical qubits (surface-code patch) | `assets/m7-estimator/surface-code-patch.svg` | hand-made SVG | 7 | ⬜ |
| 19 | Dashboard screenshots (one per page) and a short recording | `assets/dashboard/` | screenshots | 8 | ⬜ |

## Priorities for the README

1. Hero banner (identity)
2. The interference GIF (#10), the "now I understand it" moment
3. The Shor flow (#14), the project's central idea
4. A dashboard screenshot (#19)
5. The architecture diagram (#3)

Add badges (Python version, tests, license) once CI exists.

## Prompts for the decorative images

Use these in any image generator. They ask for **no text**, because generators misspell. Add the name and tagline afterwards in an editor, using a real font.

**Hero banner** (wide, 3:1, for the top of the README):

> Abstract wide banner, 3:1 aspect ratio. Deep navy background (#00112E). Two smooth sinusoidal wave bands crossing each other, one in warm orange (#C8702E) and one in muted steel blue (#8EB1C7), overlapping so they visibly reinforce each other in some regions and cancel in others, like a wave interference pattern. Clean flat vector style, soft subtle glow, generous empty space on the left third for a title. Minimal, scientific, elegant. No text, no letters, no numbers, no logos, no circuit-board patterns, no glowing orbs, no atoms, no padlocks.

**Social preview card** (1280×640, shown when the repository link is shared):

> Abstract 2:1 composition, 1280 by 640. Deep navy background (#00112E). A single horizontal white axis line crossing the middle, with orange (#C8702E) and steel blue (#8EB1C7) filled sine-wave lobes above and below it, alternating, with a very slightly darker vignette at the edges. Flat vector style, high contrast, centered, with a clear empty band across the middle for overlaid text. No text, no letters, no numbers, no logos, no clichéd quantum imagery.

If the generator ignores "no text", regenerate or crop. Keep the final files under 1 MB.

## Things to avoid

- Stock quantum imagery (glowing orbs, circuit-board art): it looks generic and says nothing.
- AI-generated technical diagrams (circuits, formulas, labeled states). They often contain wrong labels and garbled text, which is unacceptable in an educational project.
- Images from other people's videos, articles, or Wikimedia without checking the license. If one is truly needed, keep the attribution next to it.
- Screenshots of code. Link to the code instead.
