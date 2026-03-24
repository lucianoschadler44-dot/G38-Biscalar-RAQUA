# A Biscalar RAQUAL k-Essence Theory with Closed-Form Lagrangian
# from Dimensional Analysis: Fitting 166 SPARC Galaxies with One Free Parameter

## Authors
Luciano A. Schadler (FAG, CREA-PR)

## Abstract
~200 palavras: k-essence biscalar, f(s) fechada, D=3, 1 param, +35% vs MOND

## 1. Introduction
- Problema da matéria escura em galáxias
- MOND: sucesso + limitações (sem Lagrangiana covariante por 20 anos)
- RAQUAL (Skordis & Złośnik 2021): framework covariante
- Este trabalho: primeira realização explícita com f(s) fechada
- Estrutura do paper

## 2. Theory
### 2.1 Action
S = S_EH + S_φ[f(X)] + S_ψ[m_ψ] + S_int[λ_c] + S_m

### 2.2 Closed-form Lagrangian
f(s) = s + C·(2/ν)·Γ(2/ν)·P(2/ν, s^{ν/2})
Derivação analítica de f'(s) = 1 + C·exp(-s^{ν/2})

### 2.3 Parameters from D=3
ν = 1/D, C = (D/2)^{2D}-1, a₀ = 2cH₀/(D²(1+C)^{3/2})

### 2.4 Radial profile ψ(R)
Klein-Gordon motivation, perfil fenomenológico

### 2.5 Properties
Ghost-free, c_T=c, PPN, Newton limit, Deep-MOND limit

## 3. Data and Method
### 3.1 SPARC database
166 galáxias, 3227 pontos, EXCLUDE_5

### 3.2 Fitting procedure
Yd scan logspace, Yb livre para bulge, chi² minimization

### 3.3 Model comparison
BIC, H2H, cross-validation 10-fold

## 4. Results
### 4.1 Scoreboard
Tabela: biscalar 4p, 1p, G38, RAQUAL, MOND

### 4.2 Cross-validation
Python + Julia: bi≈5.0, MOND≈7.5

### 4.3 Rotation curves
6 exemplos (Fig 7)

### 4.4 Radial Acceleration Relation
Fig 6: RAR com biscalar vs MOND

### 4.5 Baryonic Tully-Fisher
slope 3.53 vs observado 3.43

## 5. Observational Tests
### 5.1 Wide binaries
ψ→0, Newton, consistente com Gaia DR3

### 5.2 Galaxy lensing
boost = rotation curve

### 5.3 N-body stability
10 Gyr, flatness 5%

### 5.4 PPN constraints
|γ-1| ~ 0

## 6. Discussion
### 6.1 Comparison with MOND
+35%, 1p vs 1p, 66 galáxias onde MOND vence

### 6.2 Comparison with RAQUAL
Primeira realização explícita

### 6.3 Cluster mass problem
Deficit 3-6×, DM residual necessário

### 6.4 CMB compatibility
ψ congelado, φ̇₀=0, FRW intocado

### 6.5 Superluminal scalar sound speed
c_s > 1, refs Adams 2006, Babichev 2018, Skordis 2021

### 6.6 L₀ as free parameter
Analogia com a₀ em MOND

## 7. Conclusions
1 param, forma fechada, +35% vs MOND, testável em wide binaries

## Appendix A: Derivation of f(s)
Integral analítica completa

## Appendix B: Parameter derivations from D=3
ν, C, a₀ detalhados

## Appendix C: Per-galaxy results
Tabela 166 galáxias

## Figures
1. f'(s) e f(s)/s
2. boost vs gN
3. ψ profiles
4. BIC comparison
5. Wide binary prediction
6. RAR plot
7. Rotation curves (6 gals)
8. Corner plot (MCMC, quando P105 terminar)

## References
Milgrom 1983, Bekenstein 2004, Skordis & Złośnik 2021,
McGaugh+ 2016 (SPARC), Lelli+ 2017 (RAR),
Adams+ 2006 (superluminal), Babichev+ 2018,
Pittordis & Sutherland 2023 (wide binaries)
