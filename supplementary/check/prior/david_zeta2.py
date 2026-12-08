# Compare O. David's zeta(2) conservative matrix field (arXiv:2303.09318, Example 19 table and
# Example 25) with the two-index table f(n,m) = sum_k C(n,k)C(n+k,k)C(m,k) of the zeta(2) passage.
# Checks over 0 <= n <= 7, 1 <= m <= 7 (exact rationals).
from fractions import Fraction as Fr
from math import comb, factorial
import sympy as sp

x, y = sp.symbols('x y')

def f_tab(n, m):
    return sum(comb(n, k) * comb(n + k, k) * comb(m, k) for k in range(0, min(n, m) + 1))

def field(fpol, fbar):
    b = sp.expand(fpol * fbar)
    bX = sp.expand(b.subs(y, 0))
    bY = sp.expand(b - bX)
    assert sp.expand(b - bX - bY) == 0 and not bX.has(y) and not bY.has(x), "not conjugate"
    a = sp.expand(fpol - fbar.subs(x, x + 1))
    MX = lambda X, Y: sp.Matrix([[0, 1], [bX.subs(x, X + 1), a.subs({x: X, y: Y})]])
    MY = lambda X, Y: sp.Matrix([[fbar.subs({x: X, y: Y}), 1], [bX.subs(x, X), fpol.subs({x: X, y: Y})]])
    # conservativeness MX(x,y) MY(x+1,y) = MY(x,y) MX(x,y+1)
    for X in range(0, 4):
        for Y in range(0, 4):
            assert MX(X, Y) * MY(X + 1, Y) == MY(X, Y) * MX(X, Y + 1)
    return a, bX, bY, MX, MY

def PQ(MX, MY, n, m):
    v = sp.Matrix([0, 1])
    L = sp.eye(2)
    for k in range(1, m):
        L = L * MY(0, k)
    R = sp.eye(2)
    for k in range(0, n):
        R = R * MX(k, m)
    w = L * R * v
    return w[0], w[1]

print("Field A (dual form, table row 'gbar=g(x,-y)', C=0): f = x^2+2xy+2y^2, fbar = x^2-2xy+2y^2")
fA = x**2 + 2*x*y + 2*y**2; fbA = x**2 - 2*x*y + 2*y**2
a, bX, bY, MX, MY = field(fA, fbA)
print("  a(x,y) =", sp.factor(a), "  b_X(x) =", bX, "  b_Y(y) =", bY, "  f(k,k) =", sp.factor(fA.subs(y, x)), " fbar(k,k) =", sp.factor(fbA.subs(y, x)))
ok = True
for n in range(0, 8):
    for m in range(1, 8):
        P, Q = PQ(MX, MY, n, m)
        # guess: Q(n,m) = (n!)^2 (m-1)!^2 * 4^(m-1)?  test ratio to f_tab(n, m-1)
        r = sp.Rational(Q, factorial(n)**2 * f_tab(n, m - 1))
        if n <= 3 and m <= 4:
            print(f"  n={n} m={m}: Q={Q}, f(n,m-1)={f_tab(n,m-1)}, Q/((n!)^2 f(n,m-1)) = {r}")
print()
print("Row recurrence of field A along y = m+1, divided by (n!)^2:")
print("  q_{n+1} = a(n,y) q_n + b_X(n) q_{n-1}  with a(n,m+1) =", sp.factor(a.subs(y, sp.Symbol('m') + 1)), ", b_X(n) = n^4")
# check our f satisfies (n+1)^2 F(n+1,m) = (2n+1)(2m+1)F(n,m) + n^2 F(n-1,m)
for n in range(1, 10):
    for m in range(0, 10):
        assert (n + 1)**2 * f_tab(n + 1, m) == (2*n + 1)*(2*m + 1)*f_tab(n, m) + n**2 * f_tab(n - 1, m)
print("  f_tab satisfies (5.4') for 1<=n<=9, 0<=m<=9: ok")

print()
print("Field B (Example 25, 'Example 19' zeta(2) field): f = 2x^2+2xy+y^2, fbar = -2x^2+2xy-y^2")
fB = 2*x**2 + 2*x*y + y**2; fbB = -2*x**2 + 2*x*y - y**2
a2, bX2, bY2, MX2, MY2 = field(fB, fbB)
print("  a(x,y) =", sp.factor(a2), "  b_X =", bX2, "  b_Y =", bY2, "  f(k,k) =", sp.factor(fB.subs(y, x)), " fbar(k,k) =", sp.factor(fbB.subs(y, x)))
for n in range(0, 4):
    for m in range(1, 5):
        P, Q = PQ(MX2, MY2, n, m)
        print(f"  n={n} m={m}: Q={Q}, P={P}, P/Q~{float(P/Q) if Q else None}")

print()
print("Field A: P-part versus V(n,m) = sum_{t>=1} rho_n(t) sigma_m(t) = f(n,m) zeta(2) - r(n,m)")
t = sp.Symbol('t')
def rho(n): return sp.prod([(j - t) for j in range(1, n + 1)]) / sp.prod([(t + j) for j in range(0, n + 1)])
def sigma(m): return sp.factorial(m) / sp.prod([(t + j) for j in range(0, m + 1)])
def r_of(n, m):
    Q = sp.apart(sp.together(rho(n) * sigma(m)), t)
    r = sp.Integer(0)
    for k in range(0, max(n, m) + 1):
        A = sp.residue(Q * (t + k), t, -k)  # coefficient of 1/(t+k)^2
        B = sp.residue(Q, t, -k)            # coefficient of 1/(t+k)
        H2 = sum(sp.Rational(1, j**2) for j in range(1, k + 1)); H1 = sum(sp.Rational(1, j) for j in range(1, k + 1))
        r += A * H2 + B * H1
    return r
for n in range(0, 5):
    for m in range(0, 5):
        P, Q = PQ(MX, MY, n, m + 1)
        norm = factorial(n)**2 * factorial(m)**2 * 2**m
        assert Q == norm * f_tab(n, m)
        r = r_of(n, m)
        # find c with P/norm = c*f - ... : test P/norm against r and against f - r etc.
        pn = sp.Rational(P, norm)
        print(f"  n={n} m={m}: f={f_tab(n,m)}, r={r}, P/norm={pn}")

print()
print("Vertical step of field A read in table coordinates: 2m^2 F(n,m) = n^2 F(n-1,m-1) + (n^2+2nm+2m^2) F(n,m-1)")
for n in range(1, 5):
    for m in range(1, 5):
        for F in (f_tab, r_of):
            assert 2*m*m*F(n, m) == n*n*F(n-1, m-1) + (n*n + 2*n*m + 2*m*m)*F(n, m-1)
print("  holds for f and r, 1<=n,m<=4: ok   (m = n gives 2F(n,n) = F(n-1,n-1) + 5F(n,n-1), i.e. (5.5'))")
