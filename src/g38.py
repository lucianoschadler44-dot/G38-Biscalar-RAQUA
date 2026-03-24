"""
G38 Biscalar RAQUAL k-Essence Theory — Core Library.

Closed-form Lagrangian f(s) = s + 7481.25 * P(6, s^{1/6})
derived from D=3 spatial dimensions.

Schadler Tech | Schadler.Tech.IA@gmail.com | (45) 99113-3461
"""
import numpy as np
from scipy.special import gammainc, gamma as Gamma

# Spatial dimensions
D = 3

# Derived constants
NU = 1.0 / D                          # 1/3
C_D3 = (D / 2.0) ** (2 * D) - 1       # 10.390625
A_GAMMA = 2.0 / NU                    # 6
F_COEFF = C_D3 * A_GAMMA * Gamma(A_GAMMA)  # 7481.25

# Cosmological
C_LIGHT = 2.998e8        # m/s
H0_SI = 67.4e3 / 3.086e22  # 1/s
CH0 = C_LIGHT * H0_SI    # 6.55e-10 m/s²

# Derived acceleration scale
LAMBDA_D3 = 2 * CH0 / D**2
A0 = LAMBDA_D3 / (1 + C_D3)**1.5      # 3.785e-12 m/s²
A0_MOND = 1.2e-10                     # m/s²

# Conversion
KPC_M = 3.0857e19  # m per kpc


def f_prime(s):
    """Derivative f'(s) = 1 + C * exp(-s^{ν/2})."""
    s = np.maximum(np.asarray(s, dtype=float), 1e-30)
    return 1.0 + C_D3 * np.exp(-s ** (NU / 2))


def f_closed(s):
    """Closed-form Lagrangian f(s) = s + 7481.25 * P(6, s^{1/6})."""
    s = np.maximum(np.asarray(s, dtype=float), 1e-30)
    return s + F_COEFF * gammainc(A_GAMMA, s ** (NU / 2))


def psi_exp(R_kpc, L0=1.9):
    """Exponential radial profile."""
    return 1.0 - np.exp(-np.asarray(R_kpc) / L0)


def psi_power(R_kpc, L0=1.9):
    """Power-law radial profile."""
    r = np.asarray(R_kpc)
    return 1.0 - 1.0 / (1.0 + r / L0) ** 2


def gamma_screening(gN_ms2, a0=A0, nu=NU):
    """Exponential screening Γ = exp(-(gN/a₀)^ν)."""
    x = np.maximum(np.abs(gN_ms2) / a0, 1e-30)
    return np.exp(-x ** nu)


def boost_biscalar(gN_ms2, R_kpc, A=C_D3, L0=1.9, a0=A0,
                   profile='exp'):
    """Full biscalar boost: 1 + A * ψ(R) * Γ(gN/a₀)."""
    psi = psi_exp(R_kpc, L0) if profile == 'exp' else psi_power(R_kpc, L0)
    Gam = gamma_screening(gN_ms2, a0)
    return 1.0 + A * psi * Gam


def boost_raqual(gN_ms2, a0=A0, C=C_D3, nu=NU):
    """RAQUAL boost without ψ: 1 + C * exp(-(gN/a₀)^ν)."""
    x = np.maximum(np.abs(gN_ms2) / a0, 1e-30)
    return 1.0 + C * np.exp(-x ** nu)


def boost_mond(gN_ms2, a0_mond=A0_MOND):
    """MOND RAR interpolating function ν(y) = 1/(1-exp(-√y))."""
    y = np.maximum(np.abs(gN_ms2) / a0_mond, 1e-30)
    return 1.0 / (1.0 - np.exp(-np.sqrt(y)))


def gN_from_velocities(Vgas, Vdisk, Vbul, Yd=1.0, Yb=1.0):
    """Newtonian gN in (km/s)² units from SPARC velocity components."""
    Vg2 = Vgas ** 2 * np.sign(Vgas)
    return np.abs(Vg2 + Vdisk ** 2 * Yd + Vbul ** 2 * Yb)


def gN_to_ms2(gN_v2, R_kpc):
    """Convert gN from (km/s)² to m/s²."""
    return gN_v2 * 1e6 / (np.asarray(R_kpc) * KPC_M + 1e-30)


def vpred(gN_v2, boost):
    """Predicted circular velocity in km/s."""
    return np.sqrt(np.maximum(0, gN_v2 * boost))

# MCMC best-fit values (P105, 24/Mar/2026)
A0_MCMC = 4.5886e-12       # m/s² (MCMC median)
C_MCMC = 9.6427             # A_psi (MCMC median)
L0_MCMC = 3.0133            # kpc (MCMC median)

# D3-derived values (theoretical)
A0_D3 = A0                  # 3.785e-12
C_D3_DERIVED = C_D3         # 10.390625
L0_D3 = 1.9                 # kpc (grid scan best)
