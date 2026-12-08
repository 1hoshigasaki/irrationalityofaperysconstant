"""Compare the text's table with the Pade approximants attributed to M. Prevost (J. Comp. Appl. Math. 67
(1996), 219-235) as quoted in S. Fischler, Seminaire Bourbaki exp. 910, arXiv:math/0303066, Sec. 1.2, p. 8:
  P_n(x) = sum_k C(n,k)C(n+k,k)C(x,k)C(x+k,k),
  Q_n(x) = sum_k C(n,k)C(n+k,k)C(x,k)C(x+k,k) sum_{j=1}^k (-1)^(j-1) / (2 j^3 C(x,j) C(x+j,j)),
  P_n(x) phi(x) - Q_n(x) = O(x^(-2n-1)),  phi(x) = sum_{k>=1} 1/(k+x)^3.
Checks, for 0 <= n, m <= 5:  U(n,m) = P_n(m)  and  Z(n,m) = P_n(m) phi(m) - Q_n(m),
where U = Pol[rho_n rho_m], Z = Val[rho_n rho_m] are computed from partial fractions of rho_n rho_m
(exact rationals; Z is compared as  Z = U*zeta(3) - V  with V rational)."""
import sympy as sp
from math import comb
from fractions import Fraction as Fr
t = sp.symbols('t')
def rho(n): return sp.prod([(j - t) for j in range(1, n+1)]) / sp.prod([(t + j) for j in range(0, n+1)])
def H(k, s): return sum(Fr(1, j**s) for j in range(1, k+1))
def table(n, m):
    Q = sp.apart(sp.together(rho(n)*rho(m)), t, full=False)
    A = {}; B = {}
    for term in sp.Add.make_args(Q):
        num, den = sp.fraction(sp.factor(term))
        # den = c*(t+k)^e
        poly = sp.Poly(den, t); e = poly.degree(); root = sp.solve(den, t)[0]; k = int(-root)
        c = sp.Rational(num) / poly.LC()
        (A if e == 2 else B)[k] = (A if e == 2 else B).get(k, 0) + c
    U = sum(A.values())
    # Val: -1/2 sum_t d/dt -> A/(t+k)^3 + (B/2)/(t+k)^2 ; zeta(2) part must vanish
    assert sum(B.values()) == 0
    V = sum(Fr(int(sp.numer(a)), int(sp.denom(a))) * H(k, 3) for k, a in A.items()) \
        + sum(Fr(int(sp.numer(b)), int(sp.denom(b))) * H(k, 2) for k, b in B.items()) / 2
    return Fr(int(U)), V          # Z = U*zeta(3) - V
def P(n, x): return sum(comb(n,k)*comb(n+k,k)*comb(x,k)*comb(x+k,k) for k in range(min(n,x)+1))
def ratio(x, k, j):
    # C(x,k)C(x+k,k) / (C(x,j)C(x+j,j)) as the polynomial (j!/k!)^2 prod_{i=j}^{k-1}(x-i) prod_{i=j+1}^{k}(x+i)
    from math import factorial, prod
    return Fr(factorial(j)**2, factorial(k)**2) * prod([x-i for i in range(j,k)]) * prod([x+i for i in range(j+1,k+1)])
def Qp(n, x):   # Q_n as a polynomial in x, evaluated at the integer x (k runs to n, not to min(n,x))
    return sum(comb(n,k)*comb(n+k,k) * sum(Fr((-1)**(j-1), 2*j**3) * ratio(x,k,j) for j in range(1,k+1))
               for k in range(n+1))
ok = True
for n in range(6):
    for m in range(6):
        U, V = table(n, m)
        # P_n(m) phi(m) - Q_n(m) = P_n(m) zeta(3) - [P_n(m) H_m^(3) + Q_n(m)]
        U2, V2 = Fr(P(n, m)), P(n, m)*H(m, 3) + Qp(n, m)
        if (U, V) != (U2, V2): ok = False; print("mismatch", n, m, U, V, U2, V2)
print("range 0<=n,m<=5: U(n,m)=P_n(m) and Z(n,m)=P_n(m)phi(m)-Q_n(m):", ok)
