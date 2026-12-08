"""Symbolic check: in H. Cohen, arXiv:2401.17720, Sec. 3 (staircase formulas, m = 0) with the zeta(3)
arrays of Sec. 4.3, the coefficients of
   u(n+1, n+1) = R(n+1, n) u(n, n+1) - d(n+1, n) u(n, n)
are compared with relation (5.5) written for Q(n,m) = (n! m!)^3 U(n,m):
   Q(n+1,n+1) = 6 (n+1)^3 Q(n+1,n) - (n+1)^6 Q(n,n).
Also checks that Cohen's row recurrence coefficient a(n+1,l) equals the bracket of (5.4),
and his column step u(n,l+1) = r(n+1,l)u(n+1,l) + u(n,l) against U."""
import sympy as sp
n,l,N = sp.symbols('n l N')
a = lambda N,l: 2*N**3-3*N**2+(4*l**2+4*l+3)*N-(2*l**2+2*l+1)
r = lambda N,l: -N**3+2*(l+1)*N**2-2*(l+1)**2*N+(l+1)**3
d = lambda N,l: (l+1)**6
R = lambda N,l: a(N+1,l)+r(N+1,l)
print("a(n+1,l) - [n^3+(n+1)^3+2l(l+1)(2n+1)] =", sp.expand(a(n+1,l)-(n**3+(n+1)**3+2*l*(l+1)*(2*n+1))))
print("R(n+1,n) =", sp.factor(sp.expand(R(n+1,n))))
print("d(n+1,n) =", sp.factor(d(n+1,n)))
print("R(n,l) general =", sp.factor(sp.expand(R(n,l))))
print("d(n,l) - r(n,l)R(n,l) (should be -b = n^6) :", sp.factor(sp.expand(r(n,l)*R(n,l)-d(n,l))))
print("r(n,l) factored:", sp.factor(r(n,l)))
