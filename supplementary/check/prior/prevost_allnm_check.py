"""Tests every intermediate formula of the proof of (II) in notes.md:
   Z(n,m) = P_n(m) phi(m) - Q_n(m)   (Prevost's Pade polynomials as quoted by Fischler, math/0303066, p. 8),
   phi(m) = sum_{k>=1} 1/(k+m)^3 = zeta(3) - H_m^(3).
Steps:  h_k(m) := (-1)^k Val[rho_m(t)/(t+k)],  D_k(m) := a_k(m) phi(m) - sum_{j=1}^k (-1)^(j-1) R_{k,j}(m)/(2 j^3),
   R_{k,j}(x) = C(x,k)C(x+k,k)/(C(x,j)C(x+j,j)) as a polynomial in x.
   (T1) F(t) - F(t-1) = rho_m(t) [k^2/(t+k) + (M-k^2+k)/(t+k-1)],  F(t) = t^2 rho_m(t)/(t+k), k>=1   (symbolic)
   (T2) F'(0) = 1/k
   (T3) h_k(m) = D_k(m)   (exact: zeta(3)-coefficient and rational part separately)
   (T4) the recursion D_k = r_k D_{k-1} + (-1)^k/(2k^3), r_k = (M - k(k-1))/k^2
   (T5) Z(n,m) = sum_k a_k(n) h_k(m)  and  = P_n(m)phi(m) - Q_n(m)
   (T6) van der Poorten's array: Z(n,m) = sum_k a_k(n)a_k(m)(zeta(3) - c_{n,k}) for m <= n
All exact; ranges printed at the end."""
import sympy as sp
from fractions import Fraction as Fr
from math import comb, factorial, prod

t = sp.symbols('t')
KMAX, MMAX, NMAX = 8, 6, 6
def H(k, s): return sum((Fr(1, j**s) for j in range(1, k+1)), Fr(0))
def rho(n): return sp.prod([(j - t) for j in range(1, n+1)]) / sp.prod([(t + j) for j in range(0, n+1)])
def ak(n, k): return comb(n, k)*comb(n+k, k) if 0 <= k <= n else 0
def toF(x): x = sp.Rational(x); return Fr(int(x.p), int(x.q))

def val(expr):
    """Val[expr] = -1/2 sum_{t>=1} expr'(t) for expr with poles at integers <= 0 of order <= 2, O(1/t^2).
    Returns (c3, r) with Val = c3*zeta(3) - r (the zeta(2) part is asserted to vanish)."""
    pf = sp.apart(sp.together(expr), t)
    A, B = {}, {}
    for term in sp.Add.make_args(pf):
        num, den = sp.fraction(sp.factor(term))
        poly = sp.Poly(den, t); e = poly.degree(); k = int(-sp.solve(den, t)[0])
        c = toF(sp.Rational(num) / poly.LC())
        D = A if e == 2 else B
        D[k] = D.get(k, Fr(0)) + c
    assert sum(B.values(), Fr(0)) == 0
    c3 = sum(A.values(), Fr(0))
    r = sum((a*H(k, 3) for k, a in A.items()), Fr(0)) + sum((c*H(k, 2) for k, c in B.items()), Fr(0))/2
    return c3, r

def R(x, k, j):  # C(x,k)C(x+k,k)/(C(x,j)C(x+j,j)) as a polynomial, j <= k
    return Fr(factorial(j)**2, factorial(k)**2) * prod([x-i for i in range(j, k)]) * prod([x+i for i in range(j+1, k+1)])
def D(k, m):     # returns (c3, r): D = c3*zeta(3) - r, using phi(m) = zeta(3) - H_m^(3)
    c3 = Fr(ak(m, k))
    r = c3*H(m, 3) + sum((Fr((-1)**(j-1), 2*j**3)*R(m, k, j) for j in range(1, k+1)), Fr(0))
    return c3, r

ok = {}
def record(name, cond): ok[name] = ok.get(name, True) and bool(cond)

h = {}
for m in range(MMAX+1):
    M = m*(m+1)
    for k in range(KMAX+1):
        if k >= 1:
            F = t**2*rho(m)/(t+k)
            lhs = F - F.subs(t, t-1)
            rhs = rho(m)*(sp.Integer(k**2)/(t+k) + sp.Integer(M-k**2+k)/(t+k-1))
            record("T1 F(t)-F(t-1)", sp.simplify(lhs - rhs) == 0)
            record("T2 F'(0)=1/k", sp.simplify(sp.limit(sp.diff(F, t), t, 0) - sp.Rational(1, k)) == 0)
        c3, r = val(rho(m)/(t+k))
        h[(k, m)] = ((-1)**k*c3, (-1)**k*r)
        record("T3 h_k(m)=D_k(m)", h[(k, m)] == D(k, m))
        if k >= 1:
            rk = Fr(M - k*(k-1), k**2)
            Dk, Dk1 = D(k, m), D(k-1, m)
            record("T4 D recursion", Dk[0] == rk*Dk1[0] and Dk[1] == rk*Dk1[1] - Fr((-1)**k, 2*k**3))

for n in range(NMAX+1):
    for m in range(MMAX+1):
        Z = val(rho(n)*rho(m))
        S = (sum((ak(n, k)*h[(k, m)][0] for k in range(n+1)), Fr(0)), sum((ak(n, k)*h[(k, m)][1] for k in range(n+1)), Fr(0)))
        record("T5 Z = sum a_k(n) h_k(m)", Z == S)
        Pn = sum(ak(n, k)*ak(m, k) for k in range(n+1))
        Qn = sum((ak(n, k)*sum((Fr((-1)**(j-1), 2*j**3)*R(m, k, j) for j in range(1, k+1)), Fr(0)) for k in range(n+1)), Fr(0))
        record("T5 Z = P_n(m)phi(m) - Q_n(m)", Z == (Fr(Pn), Pn*H(m, 3) + Qn))
        if m <= n:
            c = lambda kk: H(n, 3) + sum((Fr((-1)**(j-1), 2*j**3*ak(n, j)) for j in range(1, kk+1)), Fr(0))
            vdp = (Fr(sum(ak(n, k)*ak(m, k) for k in range(m+1))), sum((ak(n, k)*ak(m, k)*c(k) for k in range(m+1)), Fr(0)))
            record("T6 vdP array (m<=n)", Z == vdp)

print(f"ranges: T1,T2 1<=k<={KMAX}, 0<=m<={MMAX}; T3,T4 0<=k<={KMAX}, 0<=m<={MMAX}; T5 0<=n<={NMAX}, 0<=m<={MMAX}; T6 same with m<=n; exact")
for k, v in ok.items(): print(f"{k:34s} {v}")
print("ALL PASS" if all(ok.values()) else "SOME FAIL")
