"""Compare the tables of K. Rajkumar, arXiv:1212.5881 (2012), with the tables of the text.

Rajkumar's Prop. 1: the recurrence (6)
    [[f(i,j), g(0,j)], [f(0,j), g(i,j)]] (u_{i-1,j}, u_{i-1,j-1})^T = f(i,0) (u_{i,j}, u_{i,j-1})^T,  i,j >= 1,
with f(i,j) = i^3+2i^2 j+2ij^2+j^3, g(i,j) = i^3-2i^2 j+2ij^2-j^3 (his (3)),
boundary (a) u_{0,j} = u_{i,0} = 1 -> q;  (b) u_{0,j} = H_j^(3), u_{i,0} = H_i^(3) -> p.
We build row i from row i-1 with the TOP row of (6) (u_{i,j} from u_{i-1,j}, u_{i-1,j-1}), take u_{i,0}
from the boundary, and check the BOTTOM row of (6), his (7), (9), (13), (14), (18), (21) and the
column condition as consistency checks.  Then compare with
    U(n,m) = Pol[rho_n rho_m] = sum_k C(n,k)C(n+k,k)C(m,k)C(m+k,k),   V = U zeta(3) - Z,
computed from the partial fractions of rho_n rho_m (as in check/prior/david_allnm_check.py).
Generalisations (his Sec. 4): zeta(2), f = i^2+ij+j^2/2, g printed as -i^2+ij-j^2/2; log 2, f = i+j,
g printed as i-j.  Both printed g and the sign-flipped g are tested against his conditions (4), (5).
All arithmetic exact.  Ranges are printed."""
import sympy as sp
from fractions import Fraction as Fr
from math import comb, factorial

t = sp.symbols('t')
NMAX = 6
JEXT = 2 * NMAX + 4

def H(k, s): return sum((Fr(1, j**s) for j in range(1, k + 1)), Fr(0))

ok = {}
def record(name, cond):
    ok[name] = ok.get(name, True) and bool(cond)

# ---------------- generic Rajkumar table from (6) --------------------------------
def build(f, g, row0, col0, imax, jmax):
    u = {}
    for j in range(jmax + 1): u[(0, j)] = row0(j)
    for i in range(1, imax + 1):
        u[(i, 0)] = col0(i)
        for j in range(1, jmax + 1 - i):
            u[(i, j)] = (f(i, j) * u[(i-1, j)] + g(0, j) * u[(i-1, j-1)]) / f(i, 0)
    return u

def bottom_row_ok(f, g, u, imax, jmax):
    good = True
    for i in range(1, imax + 1):
        for j in range(1, jmax + 1 - i):
            good &= (f(0, j) * u[(i-1, j)] + g(i, j) * u[(i-1, j-1)] == f(i, 0) * u[(i, j-1)])
    return good

# ---------------- zeta(3) ---------------------------------------------------------
def f3(i, j): return Fr(i**3 + 2*i*i*j + 2*i*j*j + j**3)
def g3(i, j): return Fr(i**3 - 2*i*i*j + 2*i*j*j - j**3)

# his (4), (5), (11) as polynomial identities / inequality on a grid
I, J = sp.symbols('i j')
F3 = I**3 + 2*I**2*J + 2*I*J**2 + J**3; G3 = I**3 - 2*I**2*J + 2*I*J**2 - J**3
record("z3 (4) f g = f(i,0)g(i,0)+f(0,j)g(0,j)", sp.expand(F3*G3 - (I**6 - J**6)) == 0)
record("z3 (5) f(i+1,j)-f(i,j+1) = g(i+1,j+1)-g(i,j)",
       sp.expand(F3.subs({I: I+1}) - F3.subs({J: J+1}) - G3.subs({I: I+1, J: J+1}, simultaneous=True) + G3) == 0)
# (21): f(i+1,j) - g(i+1,j+1) = P(j,i) = j^3+(j+1)^3+(4j+2)i(i+1)
P = J**3 + (J+1)**3 + (4*J+2)*I*(I+1)
record("z3 (21) f(i+1,j)-g(i+1,j+1) = P(j,i)",
       sp.expand(F3.subs({I: I+1}) - G3.subs({I: I+1, J: J+1}, simultaneous=True) - P) == 0)
# coefficient in (9): f(i,j+1) - g(i,j) equals P(j,i) too
record("z3 (9) coeff f(i,j+1)-g(i,j) = P(j,i)", sp.expand(F3.subs({J: J+1}) - G3 - P) == 0)
record("z3 f(n,n) = 6n^3", sp.expand(F3.subs({I: J}) - 6*J**3) == 0)

q = build(f3, g3, lambda j: Fr(1), lambda i: Fr(1), NMAX, JEXT)
p = build(f3, g3, lambda j: H(j, 3), lambda i: H(i, 3), NMAX, JEXT)
record("z3 bottom row of (6), q", bottom_row_ok(f3, g3, q, NMAX, JEXT))
record("z3 bottom row of (6), p", bottom_row_ok(f3, g3, p, NMAX, JEXT))

def rho(n): return sp.prod([(j - t) for j in range(1, n+1)]) / sp.prod([(t + j) for j in range(0, n+1)])
def pf_table(expr, kind):
    """Return (Pol, rational part c) with Val = Pol*zeta(s) - c.
    kind 'z3': Val[Q] = -1/2 sum Q'(t); kind 'z2': Val[Q] = sum Q(t)."""
    e = sp.apart(sp.together(expr), t)
    A, B = {}, {}
    for term in sp.Add.make_args(e):
        num, den = sp.fraction(sp.factor(term))
        poly = sp.Poly(den, t); deg = poly.degree(); k = int(-sp.solve(den, t)[0])
        c = sp.Rational(num) / poly.LC()
        D = A if deg == 2 else B
        D[k] = D.get(k, 0) + c
    assert sum(B.values()) == 0
    fr = lambda x: Fr(int(sp.numer(x)), int(sp.denom(x)))
    U = sum((fr(a) for a in A.values()), Fr(0))
    if kind == 'z3':
        V = sum((fr(a) * H(k, 3) for k, a in A.items()), Fr(0)) + sum((fr(c) * H(k, 2) for k, c in B.items()), Fr(0)) / 2
    else:  # sum over t>=1 of A/(t+k)^2 + B/(t+k): A(zeta2 - H_k^(2)) + B*(-H_k) (sum B = 0)
        V = sum((fr(a) * H(k, 2) for k, a in A.items()), Fr(0)) + sum((fr(c) * H(k, 1) for k, c in B.items()), Fr(0))
    return U, V

for i in range(NMAX + 1):
    for j in range(NMAX + 1):
        Uo, Vo = pf_table(rho(i) * rho(j), 'z3')
        record("z3 q_{i,j} = U(i,j)", q[(i, j)] == Uo)
        record("z3 p_{i,j} = V(i,j)", p[(i, j)] == Vo)
        record("z3 U binomial", Uo == sum(comb(i,k)*comb(i+k,k)*comb(j,k)*comb(j+k,k) for k in range(min(i,j)+1)))

# (5.5) in his form: n^3 u_{n,n} = 6n^3 u_{n-1,n} - n^3 u_{n-1,n-1}
for n in range(1, NMAX + 1):
    for u in (q, p):
        record("z3 diag (6) at i=j=n  <=> (5.5)", u[(n, n)] == 6*u[(n-1, n)] - u[(n-1, n-1)])
# (18): first matrix from (7) at i = n+1, j = n:  (n+1)^3 u_{n,n+1} = (6n^3+9n^2+5n+1) u_{n,n} - n^3 u_{n,n-1}
for n in range(1, NMAX):
    for u in (q, p):
        record("z3 (18) first matrix", (n+1)**3 * u[(n, n+1)] == (6*n**3+9*n**2+5*n+1) * u[(n, n)] - n**3 * u[(n, n-1)])
record("z3 6n^3+9n^2+5n+1 = f(n+1,n)-g(n+1,n+1)",
       sp.expand(F3.subs({I: J+1}) - G3.subs({I: J+1, J: J+1}, simultaneous=True) - (6*J**3+9*J**2+5*J+1)) == 0)
# (9) for q,p and (21) for j!^3 u
for i in range(NMAX + 1):
    for j in range(1, JEXT - i - 1):
        for u in (q, p):
            if (i, j+1) in u:
                record("z3 (9) row recurrence", f3(0, j+1)*u[(i, j+1)] == (f3(i, j+1) - g3(i, j))*u[(i, j)] + g3(0, j)*u[(i, j-1)])
# delta^row_{i,j} = j^-3, delta^col_{i,j} = i^-3 (his Prop. 3)
for i in range(1, NMAX + 1):
    for j in range(1, NMAX + 1):
        dr = p[(i-1, j)]*q[(i-1, j-1)] - p[(i-1, j-1)]*q[(i-1, j)]
        dc = p[(i, j-1)]*q[(i-1, j-1)] - p[(i-1, j-1)]*q[(i, j-1)]
        record("z3 delta_row = j^-3", dr == Fr(1, j**3))
        record("z3 delta_col = i^-3", dc == Fr(1, i**3))
# Apery recurrence on the diagonal from the two relations
for n in range(1, NMAX):
    for u in (q, p):
        record("z3 Apery (1) on diagonal", (n+1)**3*u[(n+1, n+1)] == (34*n**3+51*n**2+27*n+5)*u[(n, n)] - n**3*u[(n-1, n-1)])
print("zeta(3): q_{i,j}, p_{i,j} for 0 <= i, j <= %d; recurrences up to j <= %d" % (NMAX, JEXT))
print("  diagonal q:", [int(q[(n, n)]) for n in range(NMAX+1)])
print("  q_{1,j}:", [int(q[(1, j)]) for j in range(NMAX+1)], " p_{1,1} =", p[(1, 1)], " p_{2,1} =", p[(2, 1)])

# ---------------- zeta(2) ---------------------------------------------------------
F2 = I**2 + I*J + J**2/2
for label, G2 in (("printed g=-i^2+ij-j^2/2", -I**2 + I*J - J**2/2), ("flipped g=i^2-ij+j^2/2", I**2 - I*J + J**2/2)):
    c4 = sp.expand(F2*G2 - F2.subs(J, 0)*G2.subs(J, 0) - F2.subs(I, 0)*G2.subs(I, 0)) == 0
    c5 = sp.expand(F2.subs(I, I+1) - F2.subs(J, J+1) - G2.subs({I: I+1, J: J+1}, simultaneous=True) + G2) == 0
    print("zeta(2), %s: (4) holds: %s; (5) holds: %s" % (label, c4, c5))
    record("z2 (4) %s" % label, c4)  # informational
f2 = lambda i, j: Fr(2*i*i + 2*i*j + j*j, 2)
g2 = lambda i, j: Fr(2*i*i - 2*i*j + j*j, 2)   # flipped sign (the one satisfying (5))
def b2row(j):   # (b)-type boundary: sum_{n<=j} 1/f(0,n) prod_{k<n} (-g(0,k)/f(0,k)) = 2 sum (-1)^{n-1}/n^2
    return sum((Fr(2*(-1)**(n-1), n*n) for n in range(1, j+1)), Fr(0))
def b2col(i):   # sum_{n<=i} 1/f(n,0) prod_{k<n} g(k,0)/f(k,0) = H_i^(2)
    return H(i, 2)
q2 = build(f2, g2, lambda j: Fr(1), lambda i: Fr(1), 5, 14)
p2 = build(f2, g2, b2row, b2col, 5, 14)
record("z2 bottom row (6), q", bottom_row_ok(f2, g2, q2, 5, 14))
record("z2 bottom row (6), p", bottom_row_ok(f2, g2, p2, 5, 14))
def sigma(m): return factorial(m) / sp.prod([(t + j) for j in range(0, m+1)])
for i in range(6):
    for j in range(6):
        fo, Vo = pf_table(rho(j) * sigma(i), 'z2')   # our f(n,m) with n = j, m = i
        record("z2 q2_{i,j} = f_ours(j,i)", q2[(i, j)] == fo)
        record("z2 p2_{i,j} = rational part of V_ours(j,i)", p2[(i, j)] == Vo)
        record("z2 f binomial", fo == sum(comb(j,k)*comb(j+k,k)*comb(i,k) for k in range(min(i,j)+1)))
for n in range(1, 6):
    for u in (q2, p2):
        record("z2 diag (6) i=j=n: 2u_{n,n} - u_{n-1,n-1} = 5u_{n-1,n}", 2*u[(n, n)] - u[(n-1, n-1)] == 5*u[(n-1, n)])
for n in range(1, 5):
    for u in (q2, p2):
        record("z2 Apery 11n^2+11n+3", (n+1)**2*u[(n+1, n+1)] == (11*n*n+11*n+3)*u[(n, n)] + n*n*u[(n-1, n-1)])
print("zeta(2) (flipped g): q2 diagonal", [int(q2[(n, n)]) for n in range(6)], " p2 diag", [str(p2[(n, n)]) for n in range(4)])

# ---------------- log 2 -----------------------------------------------------------
for label, gsign in (("printed g=i-j", 1), ("flipped g=j-i", -1)):
    f1 = lambda i, j: Fr(i + j)
    g1 = lambda i, j, s=gsign: Fr(s * (i - j))
    rowb = lambda j, g1=g1, f1=f1: sum((Fr(1) / f1(0, n) * sp.prod([(-g1(0, k) / f1(0, k)) for k in range(1, n)]) for n in range(1, j+1)), Fr(0))
    colb = lambda i, g1=g1, f1=f1: sum((Fr(1) / f1(n, 0) * sp.prod([(g1(k, 0) / f1(k, 0)) for k in range(1, n)]) for n in range(1, i+1)), Fr(0))
    q1 = build(f1, g1, lambda j: Fr(1), lambda i: Fr(1), 5, 14)
    p1 = build(f1, g1, rowb, colb, 5, 14)
    print("log 2, %s: bottom row of (6) consistent: q %s, p %s; q diag %s; row0 of p %s; col0 of p %s" % (
        label, bottom_row_ok(f1, g1, q1, 5, 14), bottom_row_ok(f1, g1, p1, 5, 14),
        [str(q1[(n, n)]) for n in range(6)], [str(rowb(j)) for j in range(4)], [str(colb(i)) for i in range(4)]))
    if gsign == -1:
        for i in range(6):
            for j in range(6):
                record("log2 q1 = Delannoy sum_k C(i,k)C(j,k)2^k", q1[(i, j)] == sum(comb(i,k)*comb(j,k)*2**k for k in range(min(i,j)+1)))

print()
for k, v in ok.items(): print(f"{k:58s} {v}")
print("ALL PASS" if all(ok.values()) else "SOME FAIL (see above; z2 (4) printed/flipped lines are informational)")
