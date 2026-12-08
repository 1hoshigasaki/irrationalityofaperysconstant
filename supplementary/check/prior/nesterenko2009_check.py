"""Compare Yu. V. Nesterenko, "An elementary proof of the irrationality of zeta(3)", Vestnik Moskov. Univ.
Ser. I Mat. Mekh. 2009 no. 4, 28-35, with the text.
 His R_{u,v}(s) = s^-2 prod_{k<=u} (s-k)/(s+k) prod_{k<=v} (s-k)/(s+k)   (= (-1)^{u+v} rho_u rho_v),
 his Q(s) = s^-2 prod_{k<=u}(s-k)/prod_{k<=u-1}(s+k) * prod_{k<=v}(s-k)/prod_{k<=v-1}(s+k)   (Lemma 2),
 the rational-function identity behind his (9), (11) and s^4 T(s) = Q(s+1):
   u^3 R_{u-1,v-1} + f(u,v) R_{u,v-1} + v^3 R_{u,v} = 2(u+v) [Q(s+1) - Q(s)],  f = u^3+2u^2v+2uv^2+v^3.
Checks: that identity (symbolically in s, 1 <= u, v <= 6); at u = v = n+1 it is (SIX) of the text with
G(t) = (n-t)^2 rho_n(t+1)^2 = Q(t+1); for general u, v, Q(t+1) = +-G_COL(t) of (COL) with n = u-1, l = v-1;
his r_n (eq. (6)) = 2 Z(floor(n/2), floor((n-1)/2)) for n <= 9 (rational parts exact); his (13)."""
import sympy as sp
from fractions import Fraction as Fr
s, t = sp.symbols('s t')

def R(u, v): return s**-2 * sp.prod([(s-k)/(s+k) for k in range(1, u+1)]) * sp.prod([(s-k)/(s+k) for k in range(1, v+1)])
def Q(u, v): return s**-2 * sp.prod([s-k for k in range(1, u+1)]) / sp.prod([s+k for k in range(1, u)]) \
                          * sp.prod([s-k for k in range(1, v+1)]) / sp.prod([s+k for k in range(1, v)])
def rho(n, x): return sp.prod([(j - x) for j in range(1, n+1)]) / sp.prod([(x + j) for j in range(0, n+1)])
def f(u, v): return u**3 + 2*u*u*v + 2*u*v*v + v**3
ok = {}
def rec(k, c): ok[k] = ok.get(k, True) and bool(c)

for u in range(1, 7):
    for v in range(1, 7):
        lhs = u**3*R(u-1, v-1) + f(u, v)*R(u, v-1) + v**3*R(u, v)
        rhs = 2*(u+v)*(Q(u, v).subs(s, s+1) - Q(u, v))
        rec("N identity (9)/(11)", sp.simplify(sp.together(lhs - rhs)) == 0)
        rec("R_{u,v} = (-1)^{u+v} rho_u rho_v", sp.simplify(R(u, v) - (-1)**(u+v)*rho(u, s)*rho(v, s)) == 0)
        n, l = u-1, v-1
        Gcol = (t-n)*(t-l)*rho(n, t+1)*rho(l, t+1)
        rec("Q(t+1) = +-G_COL(t)", sp.simplify(Q(u, v).subs(s, t+1) - (-1)**(u+v)*Gcol) == 0)
for n in range(0, 6):
    G = (n-t)**2*rho(n, t+1)**2
    rec("Q(t+1) = G of (SIX) at u=v=n+1", sp.simplify(Q(n+1, n+1).subs(s, t+1) - G) == 0)

# r_n = (-1)^n sum_nu R'(nu) with u = floor((n-1)/2), v = floor(n/2); compare with 2 Z(v, u) of the text
def H(k, p): return sum((Fr(1, j**p) for j in range(1, k+1)), Fr(0))
def Zparts(expr):
    """expr rational in s; return (a, c) with -1/2 sum_{nu>=1} expr'(nu) = a zeta(3) - c."""
    e = sp.apart(sp.together(expr), s); A, B = {}, {}
    for term in sp.Add.make_args(e):
        num, den = sp.fraction(sp.factor(term)); P = sp.Poly(den, s); k = int(-sp.solve(den, s)[0])
        c = sp.Rational(num)/P.LC(); D = A if P.degree() == 2 else B; D[k] = D.get(k, 0) + c
    assert sum(B.values()) == 0
    fr = lambda x: Fr(int(sp.numer(x)), int(sp.denom(x)))
    return (sum((fr(a) for a in A.values()), Fr(0)),
            sum((fr(a)*H(k, 3) for k, a in A.items()), Fr(0)) + sum((fr(c)*H(k, 2) for k, c in B.items()), Fr(0))/2)
r = {}
for n in range(1, 10):
    u, v = (n-1)//2, n//2
    a, c = Zparts(R(u, v))            # -1/2 sum R' = a zeta3 - c  ->  sum R' = -2(a zeta3 - c)
    r[n] = ((-1)**n * -2*a, (-1)**n * -2*c)   # r_n = A zeta3 - C, stored (A, C)
    a2, c2 = Zparts(rho(v, s)*rho(u, s))      # Z(v,u) = a2 zeta3 - c2
    rec("r_n = 2 Z(floor(n/2), floor((n-1)/2))", r[n] == (2*a2, 2*c2))
rec("r_1 = 2zeta3, r_2 = 2zeta3 - 2", r[1] == (2, 0) and r[2] == (2, 2))
for n in range(1, 8):
    u, v = (n+1)//2, (n+2)//2
    al = Fr(u, v)   # alpha_n = floor((n+1)/2)/floor((n+2)/2): the reading that makes (13) follow from (12)
    co = 1 + 2*al + 2*al**2 + al**3
    rec("(13)", all(r[n+2][i] - co*r[n+1][i] + al**3*r[n][i] == 0 for i in (0, 1)))
print("ranges: identity 1 <= u, v <= 6 (symbolic in s); (SIX) n <= 5; r_n n <= 9; (13) n <= 7")
for k, v in ok.items(): print(f"{k:45s} {v}")
print("ALL PASS" if all(ok.values()) else "SOME FAIL")

# Added: the case v = u+1 of his identity versus (ROW) at m = n, and the case u = v versus (SIX), as
# rational-function identities (both sides), n = 1..5.
ok2 = {}
for n in range(1, 6):
    # his identity at (u, v) = (n, n+1), divided by (-1)^{u+v} = -1, written with rho's in t
    u, v = n, n+1
    lhsN = (u**3*R(u-1, v-1) + f(u, v)*R(u, v-1) + v**3*R(u, v)).subs(s, t)
    rhsN = (2*(u+v)*(Q(u, v).subs(s, s+1) - Q(u, v))).subs(s, t)
    N_ = n*(n+1)
    S = lambda x: x**2*rho(n, x)*rho(n, x+1)
    lhsROW = (n+1)**3*(rho(n+1, t)*rho(n, t) - rho(n, t)**2) - n**3*(rho(n, t)**2 - rho(n-1, t)*rho(n, t)) - 2*N_*(2*n+1)*rho(n, t)**2
    rhsROW = -2*(2*n+1)*(S(t) - S(t-1))
    # (ROW) left side = (n+1)^3 rho_{n+1}rho_n - P(n,n) rho_n^2 + n^3 rho_{n-1} rho_n ; his = -(same) with signs of R
    ok2.setdefault("ROW at m=n is -(his identity at (n,n+1))", True)
    ok2["ROW at m=n is -(his identity at (n,n+1))"] &= (sp.simplify(lhsROW + lhsN) == 0 and sp.simplify(rhsROW + rhsN) == 0)
    ok2.setdefault("S(t) of ROW at m=n = Q(t+1) at (n,n+1)", True)
    ok2["S(t) of ROW at m=n = Q(t+1) at (n,n+1)"] &= sp.simplify(S(t) - Q(u, v).subs(s, t+1)) == 0
print("added: (u,v) = (n,n+1) versus (ROW) at m = n, n = 1..5")
for k, v in ok2.items(): print(f"{k:45s} {v}")
