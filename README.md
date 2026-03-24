# G38 Biscalar RAQUAL

**Diamond Theory of Thermodynamic Gravity**
A biscalar k-essence + Yukawa framework for galaxy rotation curves.

## Core Equation
```
g_tot = g_N × [1 + A_ψ · ψ(R/L₀) · exp(-(g_N/a₀)^ν)]
```

where:
- `f(s) = s + C·(2/ν)·Γ(2/ν)·P(2/ν, s^{ν/2})` — closed-form Lagrangian
- `ψ(R) = 1 - exp(-R/L₀)` — phenomenological Yukawa-motivated profile
- `ν = 1/3` (D=3 derivation), `C = (3/2)⁶ - 1 = 10.390625`

## Results (166 SPARC galaxies)

| Model | chi2/pt | k params | vs MOND |
|-------|---------|----------|---------|
| MCMC best fit | 4.920 | 3 | +36% better |
| D3 derivation | 5.02 | 1 | +32% better |
| MOND RAR | 7.683 | 1 | reference |

Cross-validated across 3 independent pipelines (Python, Julia, grid search).
Overfitting ratio ~1.0.

## Structure
```
src/g38.py        - Core library (all tests passed)
src/sanity.py     - Anti-artifact framework (SanityGuard)
tests/test_g38.py - 8 unit tests
figures/           - Paper figures (7 PNGs)
paper/             - Paper outline
scripts/           - Template scripts
```

## Anti-Artifact Policy

Every script imports SanityGuard from src/sanity.py.
Output must contain [SANITY] PASSED or [SANITY] FAILED.
No hardcoded results. No placebo outputs. Ever.

## Author

**Luciano Andrey Schadler** - L.A. Schadler Engenharia
Developed by Schadler Tech | Schadler.Tech.IA@gmail.com | (45) 99113-3461

The diamond shines where the vacuum reigns.
