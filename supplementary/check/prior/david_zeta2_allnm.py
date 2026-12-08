# /// script
# requires-python = ">=3.10"
# dependencies = ["sympy", "mpmath"]
# ///
"""(DAVID-2): the zeta(2) table of Section 11.6 is O. David's zeta(2) matrix field.

David, "The conservative matrix field", arXiv:2303.09318 v3:
  Example 19, item 2 (p. 14), table row  gbar(x,y) = g(x,-y), C = 0:
      f(x,y) = x^2 + 2xy + 2y^2,  fbar(x,y) = f(x,-y) = x^2 - 2xy + 2y^2,
      a(x,y) = (2x+1)(2y-1),      b(x) = x^4;
  the same pair is the dual (f^, fbar^) of Example 25 (p. 16), with a^ = (2y-1)(2x+1), b^_X(x) = x^4.
  Theorem 23 (p. 15): M_X(x,y) = [[0, 1], [b(x+1), f(x,y) - fbar(x+1,y)]],
                      M_Y(x,y) = [[fbar(x,y), 1], [b(x), f(x,y)]].
  Definition 26 (p. 17): (P(n,m), Q(n,m))^T = [prod_{k=1}^{m-1} M_Y(0,k)] [prod_{k=0}^{n-1} M_X(k,m)] e_2.

Our side (Section 11.6): rho_n(t) = prod_{j=1}^n (j-t) / prod_{j=0}^n (t+j), sigma_m(t) = m!/(t(t+1)...(t+m)),
  U2(n,m) = Pol[rho_n sigma_m] = sum_k C(n,k)C(n+k,k)C(m,k),
  Z2(n,m) = sum_{t>=1} rho_n(t) sigma_m(t) = U2(n,m) zeta(2) - V2(n,m), V2 rational.

Claim: Q(n,m+1) = (n!)^2 (m!)^2 2^m U2(n,m),  P(n,m+1) = (n!)^2 (m!)^2 2^m V2(n,m)/2, all n,m >= 0.

This script checks (exact rational arithmetic unless said otherwise):
  [1] the matrices: a(x,y) = f(x,y) - fbar(x+1,y) = (2x+1)(2y-1), f*fbar = x^4 + 4y^4 (so b_X = x^4),
      M_Y(0,k) = [[2k^2,1],[0,2k^2]]; conservativeness (not used in the proof) for 0<=x,y<=6, and symbolically;
  [2] the claim itself, 0 <= n,m <= NMAX, with V2 computed independently from partial fractions;
  [3] each step of the proof: the column recurrence g_{n+1} = (2n+1)(2m+1) g_n + n^4 g_{n-1},
      the product A of the M_Y, the start vectors g_0, g_1, U2(0,m)=1, U2(1,m)=2m+1,
      V2(0,m) = H_m^(2), V2(1,m) = (2m+1)V2(0,m) + 2, the row relation for U2 and V2;
  [4] the rational-function identities used, symbolically in n, m, t: the row identity of 11.6
      (via the shift ratios), its n = 0 case, S_2(0) = 1 at n = 0, and sum_{t>=1} sigma_m(t) = 1/m;
  [5] numerically (mpmath, 30 digits): Z2(n,m) = U2 zeta(2) - V2 for 0<=n,m<=5 (direct summation).
"""
from fractions import Fraction as Fr
from math import comb, factorial
import sys

import sympy as sp

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12

# ---------------------------------------------------------------- [1] David's matrices
x, y = sp.symbols('x y')
f = x**2 + 2*x*y + 2*y**2
fbar = f.subs(y, -y)                       # gbar(x,y) = g(x,-y)
assert sp.expand(fbar - (x**2 - 2*x*y + 2*y**2)) == 0
a_xy = sp.expand(f - fbar.subs(x, x + 1))
assert sp.expand(a_xy - (2*x + 1)*(2*y - 1)) == 0
assert sp.expand(f*fbar - (x**4 + 4*y**4)) == 0      # conjugate: b_X(x) = x^4, b_Y(y) = 4y^4
# Example 25: hat of f0 = 2x^2+2xy+y^2, f0bar = -2x^2+2xy-y^2 is f^(x,y) = f0(y,x), fbar^(x,y) = -f0bar(y,x)
f0 = 2*x**2 + 2*x*y + y**2; f0b = -2*x**2 + 2*x*y - y**2
assert sp.expand(f0.subs({x: y, y: x}, simultaneous=True) - f) == 0
assert sp.expand(-f0b.subs({x: y, y: x}, simultaneous=True) - fbar) == 0
b = lambda X: sp.Integer(X)**4


def MX(X, Y):
    return sp.Matrix([[0, 1], [b(X + 1), a_xy.subs({x: X, y: Y})]])


def MY(X, Y):
    return sp.Matrix([[fbar.subs({x: X, y: Y}), 1], [b(X), f.subs({x: X, y: Y})]])


X_, Y_ = sp.symbols('X Y')
MXs = sp.Matrix([[0, 1], [(X_ + 1)**4, a_xy.subs({x: X_, y: Y_})]])
MYs = lambda XX, YY: sp.Matrix([[fbar.subs({x: XX, y: YY}), 1], [XX**4, f.subs({x: XX, y: YY})]])
cons = sp.simplify(MXs * MYs(X_ + 1, Y_) - MYs(X_, Y_) * MXs.subs(Y_, Y_ + 1))
assert cons == sp.zeros(2, 2)
for X in range(0, 7):
    for Y in range(0, 7):
        assert MX(X, Y) * MY(X + 1, Y) == MY(X, Y) * MX(X, Y + 1)
for k in range(1, NMAX + 2):
    assert MY(0, k) == sp.Matrix([[2*k*k, 1], [0, 2*k*k]])
print("[1] a = (2x+1)(2y-1), f*fbar = x^4+4y^4, M_Y(0,k) = [[2k^2,1],[0,2k^2]], (f,fbar) = dual of Ex.25 pair;"
      " conservativeness symbolic and for 0<=x,y<=6: ok")


def PQ(n, Y):
    """David's (P(n,Y), Q(n,Y)), Definition 26, exact."""
    L = sp.eye(2)
    for k in range(1, Y):
        L = L * MY(0, k)
    R = sp.eye(2)
    for k in range(0, n):
        R = R * MX(k, Y)
    w = L * R * sp.Matrix([0, 1])
    return Fr(int(w[0])), Fr(int(w[1]))


# ---------------------------------------------------------------- our table, independently
def residues_rho(n):
    # rho_n(t) = sum_k al_k/(t+k)
    out = []
    for k in range(0, n + 1):
        num = 1
        for j in range(1, n + 1):
            num *= (j + k)
        den = 1
        for j in range(0, n + 1):
            if j != k:
                den *= (j - k)
        out.append(Fr(num, den))
    return out


def residues_sigma(m):
    out = []
    for k in range(0, m + 1):
        den = 1
        for j in range(0, m + 1):
            if j != k:
                den *= (j - k)
        out.append(Fr(factorial(m), den))
    return out


def H(k, s):
    return sum((Fr(1, j**s) for j in range(1, k + 1)), Fr(0))


def UV(n, m):
    """U2 = sum of double-pole coefficients of rho_n sigma_m; V2 with Z2 = U2*zeta(2) - V2."""
    al = residues_rho(n); be = residues_sigma(m)
    K = max(n, m)
    A = [Fr(0)] * (K + 1); B = [Fr(0)] * (K + 1)
    for k, ak in enumerate(al):
        for l, bl in enumerate(be):
            if k == l:
                A[k] += ak * bl
            else:
                c = ak * bl / (l - k)          # 1/((t+k)(t+l)) = [1/(t+k) - 1/(t+l)]/(l-k)
                B[k] += c; B[l] -= c
    assert sum(B) == 0                         # simple-pole coefficients add up to 0
    U = sum(A)
    # sum_{t>=1} A/(t+k)^2 = A(zeta2 - H_k^(2));  sum_{t>=1} B_k/(t+k) with sum B_k = 0 gives -sum B_k H_k
    V = sum(A[k] * H(k, 2) for k in range(K + 1)) + sum(B[k] * H(k, 1) for k in range(K + 1))
    return U, V


def U2_formula(n, m):
    return sum(comb(n, k) * comb(n + k, k) * comb(m, k) for k in range(0, min(n, m) + 1))


# ---------------------------------------------------------------- [2] the claim
tab = {}
for n in range(0, NMAX + 2):
    for m in range(0, NMAX + 1):
        U, V = UV(n, m)
        assert U == U2_formula(n, m)
        tab[n, m] = (U, V)
cnt = 0
for n in range(0, NMAX + 1):
    for m in range(0, NMAX + 1):
        P, Q = PQ(n, m + 1)
        c = factorial(n)**2 * factorial(m)**2 * 2**m
        U, V = tab[n, m]
        assert Q == c * U, (n, m)
        assert P == c * V / 2, (n, m)
        cnt += 1
print(f"[2] Q(n,m+1) = (n!)^2(m!)^2 2^m U2(n,m) and P(n,m+1) = (n!)^2(m!)^2 2^m V2(n,m)/2: exact, "
      f"{cnt} pairs, 0<=n,m<={NMAX}: ok")

# ---------------------------------------------------------------- [3] the steps of the proof
for m in range(0, NMAX + 1):
    Y = m + 1
    g = [PQ(n, Y) for n in range(0, NMAX + 2)]
    for n in range(1, NMAX + 1):
        for i in (0, 1):
            assert g[n + 1][i] == (2*n + 1)*(2*m + 1)*g[n][i] + n**4 * g[n - 1][i]
    A = sp.eye(2)
    for k in range(1, Y):
        A = A * MY(0, k)
    cm = factorial(m)**2 * 2**m
    assert A == cm * sp.Matrix([[1, sp.Rational(H(m, 2).numerator, H(m, 2).denominator) / 2], [0, 1]])
    assert g[0] == (cm * H(m, 2) / 2, Fr(cm))
    assert g[1] == (cm * (1 + (2*m + 1) * H(m, 2) / 2), Fr(cm * (2*m + 1)))
    U0, V0 = tab[0, m]; U1, V1 = tab[1, m]
    assert U0 == 1 and U1 == 2*m + 1 and V0 == H(m, 2) and V1 == (2*m + 1)*V0 + 2
for n in range(1, NMAX + 1):
    for m in range(0, NMAX + 1):
        for i in (0, 1):
            assert (n + 1)**2 * tab[n + 1, m][i] == (2*n + 1)*(2*m + 1)*tab[n, m][i] + n**2 * tab[n - 1, m][i]
print(f"[3] g_(n+1) = (2n+1)(2m+1)g_n + n^4 g_(n-1) (1<=n<={NMAX}); A = (m!)^2 2^m [[1,H_m^(2)/2],[0,1]];"
      f" g_0, g_1; U2(0,m)=1, U2(1,m)=2m+1, V2(0,m)=H_m^(2), V2(1,m)=(2m+1)V2(0,m)+2;"
      f" row relation for U2 and V2 (1<=n<={NMAX}): all for 0<=m<={NMAX}: ok")

# ---------------------------------------------------------------- [4] rational-function identities
t, n_, m_ = sp.symbols('t n m')
N = n_*(n_ + 1)
# ratios to rho_n(t) sigma_m(t):  rho_{n+1}/rho_n, rho_{n-1}/rho_n, S_2(t)/(rho_n sigma_m), S_2(t-1)/(rho_n sigma_m)
r_up = (n_ + 1 - t)/(n_ + 1 + t)
r_dn = (n_ + t)/(n_ - t)
S_t = t * t**2/(t**2 + t - N)              # t * rho_n(t+1)/rho_n(t) = t * t^2/(t^2+t-N)
S_tm1 = (t + m_)                           # (t-1) sigma_m(t-1) rho_n(t) = (t+m) sigma_m(t) rho_n(t)
lhs = (n_ + 1)**2 * r_up - (2*n_ + 1)*(2*m_ + 1) - n_**2 * r_dn
rhs = 2*(2*n_ + 1)*(S_t - S_tm1)
assert sp.simplify(lhs - rhs) == 0
lhs0 = lhs.subs(n_, 0); rhs0 = rhs.subs(n_, 0)
assert sp.simplify(lhs0 - rhs0) == 0
assert sp.simplify(lhs0 - ((1 - t)/(1 + t) - (2*m_ + 1))) == 0 and sp.simplify(rhs0 - 2*(t**2/(t + 1) - t - m_)) == 0
# the shift ratios themselves, for concrete n, m, as rational functions
def rho(n): return sp.prod([(j - t) for j in range(1, n + 1)]) / sp.prod([(t + j) for j in range(0, n + 1)])
def sig(m): return sp.factorial(m) / sp.prod([(t + j) for j in range(0, m + 1)])
for n in range(0, 7):
    for m in range(0, 7):
        if n >= 1:
            assert sp.simplify(rho(n + 1)/rho(n) - r_up.subs(n_, n)) == 0
            assert sp.simplify(rho(n - 1)/rho(n) - r_dn.subs(n_, n)) == 0
        assert sp.simplify(rho(n).subs(t, t + 1)/rho(n) - t**2/(t**2 + t - n*(n + 1))) == 0
        assert sp.simplify((t - 1)*sig(m).subs(t, t - 1)/sig(m) - (t + m)) == 0
        S2 = t*sig(m)*rho(n).subs(t, t + 1)
        assert sp.limit(S2, t, 0) == (1 if n == 0 else 0)
        assert sp.limit(S2, t, sp.oo) == 0
        # whole identity, as rational functions (n = 0: no rho_{-1} term)
        L = (n + 1)**2*rho(n + 1)*sig(m) - (2*n + 1)*(2*m + 1)*rho(n)*sig(m) - (n**2*rho(n - 1)*sig(m) if n >= 1 else 0)
        assert sp.simplify(L - 2*(2*n + 1)*(S2 - S2.subs(t, t - 1))) == 0
# telescoping: sigma_{m-1}(t) - sigma_{m-1}(t+1) = sigma_m(t), hence sum_{t>=1} sigma_m(t) = sigma_{m-1}(1) = 1/m
for m in range(1, 9):
    assert sp.simplify(sig(m - 1) - sig(m - 1).subs(t, t + 1) - sig(m)) == 0
    assert sig(m - 1).subs(t, 1) == sp.Rational(1, m)
    assert sp.simplify(sig(m - 1)/t - sig(m)/t - sig(m)/m) == 0
print("[4] row identity of 11.6 symbolic in n,m,t (via shift ratios) and as rational functions for 0<=n,m<=6,"
      " including n = 0; S_2(0) = 1 if n = 0 else 0; S_2 -> 0; sigma_{m-1}(t)-sigma_{m-1}(t+1) = sigma_m(t),"
      " sigma_{m-1}(1) = 1/m, sigma_{m-1}/t - sigma_m/t = sigma_m/m (1<=m<=8): ok")

# ---------------------------------------------------------------- [5] numerical check of V2 against the series
import mpmath as mp
mp.mp.dps = 30
z2 = mp.zeta(2)
for n in range(0, 6):
    for m in range(0, 6):
        fn = sp.lambdify(t, sp.together(rho(n)*sig(m)), 'mpmath')
        s = mp.nsum(lambda T: fn(T), [1, mp.inf])
        U, V = tab[n, m]
        assert abs(s - (U*z2 - mp.mpf(V.numerator)/V.denominator)) < mp.mpf(10)**-20, (n, m, s)
print("[5] sum_{t>=1} rho_n(t)sigma_m(t) = U2 zeta(2) - V2 to 20 digits, 0<=n,m<=5: ok")
print(f"ALL CHECKS PASSED (range 0<=n,m<={NMAX})")
