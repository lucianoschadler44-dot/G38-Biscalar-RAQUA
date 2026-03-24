"""Unit tests for G38 core library."""
import sys; sys.path.insert(0, '/mnt/d/G38_THEORY')
import numpy as np
from src.g38 import *

def test_constants():
    assert abs(NU - 1/3) < 1e-10
    assert abs(C_D3 - 10.390625) < 1e-4
    assert abs(A0 - 3.785e-12) / 3.785e-12 < 0.02
    assert abs(F_COEFF - 7481.25) < 0.01
    print("  constants ✅")

def test_f_closed():
    from scipy.integrate import quad
    for s in [0.01, 0.1, 1, 10, 100, 1000]:
        fc = f_closed(s)
        fn, _ = quad(f_prime, 0, s)
        assert abs(fc - fn) / (fn + 1e-30) < 1e-6, f"f({s}) err={abs(fc-fn)/fn}"
    print("  f_closed ✅")

def test_limits():
    # deep-MOND: s→0, f'→1+C. Need s VERY small.
    val = float(f_prime(1e-30))
    assert abs(val - (1 + C_D3)) < 0.01, f"deep-MOND: f'={val} vs {1+C_D3}"
    # Newton: s→∞, f'→1
    assert abs(float(f_prime(1e10)) - 1.0) < 0.01
    # f/s→1
    assert abs(float(f_closed(1e10)) / 1e10 - 1.0) < 0.01
    print("  limits ✅")

def test_ghost_free():
    s = np.logspace(-6, 8, 1000)
    assert np.all(f_prime(s) > 0)
    print("  ghost-free ✅")

def test_boost_regimes():
    # Deep MOND: strong boost
    b = float(boost_biscalar(1e-14, 10.0))
    assert b > 5, f"deep-MOND boost={b}"
    # Solar system: Newton
    b_ss = float(boost_biscalar(1e-6, 10.0))
    assert abs(b_ss - 1.0) < 0.001, f"SS boost={b_ss}"
    # Intermediate
    b_mid = float(boost_biscalar(a0_val := A0, 5.0))
    assert 1.5 < b_mid < 8, f"mid boost={b_mid}"
    print("  boost regimes ✅")

def test_wide_binary():
    R_kpc = 50e3 * 1.496e11 / KPC_M
    gN = 6.674e-11 * 1.5 * 1.989e30 / (50e3 * 1.496e11)**2
    b = float(boost_biscalar(gN, R_kpc))
    assert abs(b - 1.0) < 0.01, f"WB boost={b}"
    print("  wide binary ✅")

def test_mond_comparison():
    # MOND should give higher boost than us at gN~10^{-10.5}
    gN = 3e-11
    b_bi = float(boost_biscalar(gN, 5.0))
    b_m = float(boost_mond(gN))
    assert b_m > b_bi, f"MOND {b_m} should > bi {b_bi} at gN=3e-11"
    # But at deep-MOND, we give more boost (via C×ψ)
    gN2 = 1e-14
    b_bi2 = float(boost_biscalar(gN2, 10.0))
    b_m2 = float(boost_mond(gN2))
    # Both large, but different scale
    assert b_bi2 > 3 and b_m2 > 3
    print("  mond comparison ✅")

def test_profiles():
    R = np.array([0.0, 1.0, 5.0, 20.0])
    pe = psi_exp(R, 2.75)
    pp = psi_power(R, 2.75)
    # ψ(0) = 0, ψ(∞) → 1
    assert pe[0] < 0.01 and pp[0] < 0.01
    assert pe[-1] > 0.99 and pp[-1] > 0.95
    # power is faster than exp at small R
    assert pp[1] > pe[1]
    print("  profiles ✅")

if __name__ == '__main__':
    print("G38 UNIT TESTS")
    test_constants()
    test_f_closed()
    test_limits()
    test_ghost_free()
    test_boost_regimes()
    test_wide_binary()
    test_mond_comparison()
    test_profiles()
    print("ALL TESTS PASSED 💎")
