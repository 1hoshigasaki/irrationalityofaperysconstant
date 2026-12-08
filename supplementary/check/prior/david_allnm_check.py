"""Tests every intermediate formula of the proof (notes.md) that O. David's table
(arXiv:2303.09318 v3, Def. 22, Def. 26, Ex. 16) is the table of the text:
    Q(n,m+1) = (n!m!)^3 U(n,m),   P(n,m+1) = (n!m!)^3 V(n,m),   Z = U*zeta(3) - V.
All checks are exact (rational arithmetic); range 0 <= n, m <= 6.
U, V are computed independently from the partial fractions of rho_n*rho_m (Pol, Val)."""
import sympy as sp
from fractions import Fraction as Fr
from math import factorial, comb

X, Y, t = sp.symbols('x y t')
def f(x, y): return x**3 + 2*x**2*y + 2*x*y**2 + y**3
def fb(x, y): return f(-x, y)
def b(x): return -x**6
def MX(x, y): return sp.Matrix([[0, 1], [b(x+1), f(x, y) - fb(x+1, y)]])
def MY(x, y): return sp.Matrix([[fb(x, y), 1], [b(x), f(x, y)]])
e1, e2 = sp.Matrix([1, 0]), sp.Matrix([0, 1])
NMAX = 6

def H(k, s): return sum(Fr(1, j**s) for j in range(1, k+1))

# --- the table of the text, from partial fractions of rho_n rho_m -------------------
def rho(n): return sp.prod([(j - t) for j in range(1, n+1)]) / sp.prod([(t + j) for j in range(0, n+1)])
def table(n, m):
    """U = Pol[rho_n rho_m]; V with Val[rho_n rho_m] = U zeta(3) - V (zeta(2) part checked to vanish)."""
    expr = sp.apart(sp.together(rho(n)*rho(m)), t)
    A, B = {}, {}
    for term in sp.Add.make_args(expr):
        num, den = sp.fraction(sp.factor(term))
        poly = sp.Poly(den, t); e = poly.degree(); k = int(-sp.solve(den, t)[0])
        c = sp.Rational(num) / poly.LC()
        D = A if e == 2 else B
        D[k] = D.get(k, 0) + c
    assert sum(B.values()) == 0
    U = Fr(int(sum(A.values())))
    V = sum((Fr(int(sp.numer(a)), int(sp.denom(a))) * H(k, 3) for k, a in A.items()), Fr(0)) \
        + sum((Fr(int(sp.numer(c)), int(sp.denom(c))) * H(k, 2) for k, c in B.items()), Fr(0)) / 2
    return U, V
TAB = {(n, m): table(n, m) for n in range(NMAX+1) for m in range(NMAX+1)}
def U(n, m): return TAB[(n, m)][0]
def V(n, m): return TAB[(n, m)][1]

ok = {}
def record(name, cond):
    ok[name] = ok.get(name, True) and bool(cond)

# Step 0: a(x,y) := f(x,y) - fb(x+1,y) = x^3+(x+1)^3+2y(y-1)(2x+1); at y=m+1 it is the bracket of (5.4)
a = sp.expand(f(X, Y) - fb(X+1, Y))
record("S0 a(x,y) formula", sp.expand(a - (X**3 + (X+1)**3 + 2*Y*(Y-1)*(2*X+1))) == 0)
# Step 1: M_Y(0,k) = [[k^3,1],[0,k^3]]
for k in range(1, NMAX+2):
    record("S1 MY(0,k)", MY(0, k) == sp.Matrix([[k**3, 1], [0, k**3]]))
# Step 2: A_{m+1} := MY(0,1)...MY(0,m) = (m!)^3 [[1, H_m^(3)], [0, 1]]
for m in range(NMAX+1):
    A = sp.eye(2)
    for k in range(1, m+1): A = A * MY(0, k)
    Hm = sp.Rational(H(m, 3).numerator, H(m, 3).denominator)
    record("S2 A_{m+1}", A == factorial(m)**3 * sp.Matrix([[1, Hm], [0, 1]]))

def PQ(n, mm):   # Definition 26, verbatim: [prod_{k=1}^{mm-1} MY(0,k)] [prod_{k=0}^{n-1} MX(k,mm)] e2
    S = sp.eye(2)
    for k in range(1, mm): S = S * MY(0, k)
    for k in range(0, n): S = S * MX(k, mm)
    v = S * e2
    return sp.Rational(v[0]), sp.Rational(v[1])

for m in range(NMAX+1):
    M = m*(m+1); Hm = sp.Rational(H(m, 3).numerator, H(m, 3).denominator); c = factorial(m)**3
    # Step 3: start vectors
    record("S3 w(0,m+1)", PQ(0, m+1) == (c*Hm, c))
    record("S3 w(1,m+1)", PQ(1, m+1) == (c*(1 + (1+2*M)*Hm), c*(1+2*M)))
    # Step 4: row recurrence of David's vectors, n >= 1
    for n in range(1, NMAX):
        P1, Q1 = PQ(n+1, m+1); P0, Q0 = PQ(n, m+1); Pm, Qm = PQ(n-1, m+1)
        an = n**3 + (n+1)**3 + 2*M*(2*n+1)
        record("S4 recurrence", P1 == an*P0 - n**6*Pm and Q1 == an*Q0 - n**6*Qm)
    # Step 5: the text's values in column 0 and 1: U(0,m)=1, V(0,m)=H_m, U(1,m)=1+2M, V(1,m)=1+(1+2M)H_m
    record("S5 U(0,m), V(0,m)", U(0, m) == 1 and V(0, m) == H(m, 3))
    record("S5 U(1,m), V(1,m)", U(1, m) == 1 + 2*M and V(1, m) == 1 + (1+2*M)*H(m, 3))
    # Step 6: (5.4) for U and V, n >= 1
    for n in range(1, NMAX):
        br = n**3 + (n+1)**3 + 2*M*(2*n+1)
        record("S6 (5.4) for U", (n+1)**3*U(n+1, m) + n**3*U(n-1, m) == br*U(n, m))
        record("S6 (5.4) for V", (n+1)**3*V(n+1, m) + n**3*V(n-1, m) == br*V(n, m))
    # Conclusion
    for n in range(NMAX+1):
        P, Q = PQ(n, m+1); nrm = (factorial(n)*factorial(m))**3
        record("THM Q(n,m+1)=(n!m!)^3 U", Q == nrm*U(n, m))
        record("THM P(n,m+1)=(n!m!)^3 V", P == nrm*sp.Rational(V(n, m).numerator, V(n, m).denominator))
        record("U binomial formula", U(n, m) == sum(comb(n,k)*comb(n+k,k)*comb(m,k)*comb(m+k,k) for k in range(min(n,m)+1)))

print(f"range: 0 <= n, m <= {NMAX} (recurrence checks 1 <= n <= {NMAX-1}); exact arithmetic")
for k, v in ok.items(): print(f"{k:32s} {v}")
print("ALL PASS" if all(ok.values()) else "SOME FAIL")
