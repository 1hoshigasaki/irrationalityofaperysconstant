"""Tests the column identity (COL) of notes.md, section C:
  b^3 rho_n rho_{l+1} - a^3 rho_{n+1} rho_l - r rho_n rho_l = 2(a-b) [G(t) - G(t-1)],
  a = n+1, b = l+1, r = (b-a)(a^2-ab+b^2), G(t) = (t-n)(t-l) rho_n(t+1) rho_l(t+1),
and its readings  b^3 f(n,l+1) = a^3 f(n+1,l) + r f(n,l)  for f = U and f = V (hence Z = U zeta(3) - V),
which is H. Cohen's column step u(n,l+1) = u(n+1,l) + r(n+1,l) u(n,l) (arXiv:2401.17720, order of his Sec. 2,
r(n,l) = -n^3 + 2(l+1)n^2 - 2(l+1)^2 n + (l+1)^3) for u = (n! l!)^3 f(n,l).  Also G'(0) = 0 unless n = l = 0.
Exact; range 0 <= n, l <= 6."""
import sympy as sp
from fractions import Fraction as Fr
t = sp.symbols('t')
def rho(n): return sp.prod([(j - t) for j in range(1, n+1)]) / sp.prod([(t + j) for j in range(0, n+1)])
def H(k, s): return sum((Fr(1, j**s) for j in range(1, k+1)), Fr(0))
def toF(x): x = sp.Rational(x); return Fr(int(x.p), int(x.q))
def val(expr):
    pf = sp.apart(sp.together(expr), t); A, B = {}, {}
    for term in sp.Add.make_args(pf):
        num, den = sp.fraction(sp.factor(term)); poly = sp.Poly(den, t); e = poly.degree(); k = int(-sp.solve(den, t)[0])
        c = toF(sp.Rational(num)/poly.LC()); D = A if e == 2 else B; D[k] = D.get(k, Fr(0)) + c
    assert sum(B.values(), Fr(0)) == 0
    return sum(A.values(), Fr(0)), sum((a*H(k, 3) for k, a in A.items()), Fr(0)) + sum((c*H(k, 2) for k, c in B.items()), Fr(0))/2
N = 6
UV = {(n, l): val(rho(n)*rho(l)) for n in range(N+2) for l in range(N+2)}
ok = {"identity": True, "G'(0)=0 (n,l not both 0)": True, "U column": True, "V column": True, "Cohen r": True}
nn, ll = sp.symbols('n l')
rC = lambda n, l: -n**3 + 2*(l+1)*n**2 - 2*(l+1)**2*n + (l+1)**3
for n in range(N+1):
    for l in range(N+1):
        a, b = n+1, l+1; r = (b-a)*(a*a-a*b+b*b)
        if r != rC(n+1, l): ok["Cohen r"] = False
        G = (t-n)*(t-l)*rho(n).subs(t, t+1)*rho(l).subs(t, t+1)
        lhs = b**3*rho(n)*rho(l+1) - a**3*rho(n+1)*rho(l) - r*rho(n)*rho(l)
        if sp.simplify(lhs - 2*(a-b)*(G - G.subs(t, t-1))) != 0: ok["identity"] = False
        if (n, l) != (0, 0) and sp.limit(sp.diff(G, t), t, 0) != 0: ok["G'(0)=0 (n,l not both 0)"] = False
        for i, name in ((0, "U column"), (1, "V column")):
            if b**3*UV[(n, l+1)][i] != a**3*UV[(n+1, l)][i] + r*UV[(n, l)][i]: ok[name] = False
print(f"range 0 <= n, l <= {N}; exact")
for k, v in ok.items(): print(f"{k:30s} {v}")
print("ALL PASS" if all(ok.values()) else "SOME FAIL")
