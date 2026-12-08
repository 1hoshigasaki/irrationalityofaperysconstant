"""Checks for the by-hand instance n = 1 (zeta(2)) and the integral representations.

Run: cd compute && uv run python ../zeta3/work/transfer-zeta2/byhand.py
"""
import sys
from sympy import symbols, Rational, factor, cancel, together, apart, zeta, log, nsimplify, S as SS
import mpmath as mp

t = symbols('t')
FAILED = []


def check(label, cond):
    print(('ok    ' if cond else 'FAIL  ') + label)
    if not cond:
        FAILED.append(label)


r0, s0 = 1 / t, 1 / t
r1, s1 = (1 - t) / (t * (t + 1)), 1 / (t * (t + 1))
r2, s2 = (1 - t) * (2 - t) / (t * (t + 1) * (t + 2)), 2 / (t * (t + 1) * (t + 2))

# (FIVE) at n = 0
lhs = 2 * r1 * s1 - r0 * s0 - 5 * r1 * s0
G = lambda x: x / (x + 1)**2
print("FIVE n=0: lhs =", factor(lhs), "; G(t)-G(t-1) =", factor(G(t) - G(t - 1)))
check("FIVE n=0: lhs = -4[G(t)-G(t-1)], numerator 4(t^2-t-1)", cancel(lhs + 4 * (G(t) - G(t - 1))) == 0)
# (T) at n = 0
check("(T) n=0: r0 s0 + r1 s0 = 2 r0 s1", cancel(r0 * s0 + r1 * s0 - 2 * r0 * s1) == 0)
# ROW2 at n = 1, m = 1
lhs = 4 * r2 * s1 - 9 * r1 * s1 - r0 * s1
Sf = lambda x: -x / ((x + 1)**2 * (x + 2))
print("ROW2 n=1,m=1: lhs =", factor(lhs), "; S(t)-S(t-1) =", factor(Sf(t) - Sf(t - 1)))
check("ROW2 n=m=1: lhs = 6[S(t)-S(t-1)], S(t) = -t/((t+1)^2(t+2))", cancel(lhs - 6 * (Sf(t) - Sf(t - 1))) == 0)
# FIVE at n = 1
G1 = lambda x: (x - 1) * ((-x) / ((x + 1) * (x + 2))) * (1 / ((x + 1) * (x + 2)))  # (t-1) rho1(t+1) sigma1(t+1)
lhs = 2 * r2 * s2 - r1 * s1 - 5 * r2 * s1
check("FIVE n=1: lhs = -2[G(t)-G(t-1)], G = -t(t-1)/((t+1)^2(t+2)^2)", cancel(lhs + 2 * (G1(t) - G1(t - 1))) == 0)
print("partial fractions:")
for name, e in [("rho1 s1", r1 * s1), ("rho1 s0", r1 * s0), ("rho0 s1", r0 * s1), ("rho2 s1", r2 * s1), ("rho2 s2", r2 * s2)]:
    print("   ", name, "=", apart(e, t))

# values V by direct numerical summation
mp.mp.dps = 30
Z2 = mp.zeta(2)
def V(e):
    fn = mp.lambdify if False else None
    from sympy import lambdify
    g = lambdify(t, e, 'mpmath')
    return mp.nsum(g, [1, mp.inf])
check("V(1,1) = 3 zeta(2) - 5", abs(V(r1 * s1) - (3 * Z2 - 5)) < 1e-25)
check("V(1,0) = zeta(2) - 2", abs(V(r1 * s0) - (Z2 - 2)) < 1e-25)
check("V(0,1) = zeta(2) - 1", abs(V(r0 * s1) - (Z2 - 1)) < 1e-25)
check("V(2,1) = 7 zeta(2) - 23/2", abs(V(r2 * s1) - (7 * Z2 - mp.mpf(23) / 2)) < 1e-25)
check("V(2,2) = 19 zeta(2) - 125/4", abs(V(r2 * s2) - (19 * Z2 - mp.mpf(125) / 4)) < 1e-25)

# Beukers' integral and the log 2 integral (L_n(x) = sum (-1)^k a_k(n) x^k)
from math import comb
mp.mp.dps = 20
def L(n, x):
    return sum((-1)**k * comb(n, k) * comb(n + k, k) * x**k for k in range(n + 1))
zl = [Z2, 3 * Z2 - 5, 19 * Z2 - mp.mpf(125) / 4]
for n in range(3):
    I = mp.quad(lambda x, y: L(n, x) * (1 - y)**n / (1 - x * y), [0, 1], [0, 1])
    check("n=%d: double integral of L_n(x)(1-y)^n/(1-xy) over [0,1]^2 = z_n (to 1e-12)" % n, abs(I - zl[n]) < 1e-12)
lam = [mp.log(2), 3 * mp.log(2) - 2]
for n in range(2):
    I = mp.quad(lambda x: L(n, x) / (1 + x), [0, 1])
    check("n=%d: integral of L_n(x)/(1+x) over [0,1] = Lam_n" % n, abs(I - lam[n]) < 1e-15)

print("FAILED:", FAILED if FAILED else "none")
sys.exit(1 if FAILED else 0)
