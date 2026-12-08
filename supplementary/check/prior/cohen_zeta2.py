# H. Cohen, arXiv:2401.17720, Sec. 4.2 (zeta(2)): compare his arrays with the table
# f(n,m) = sum_k C(n,k)C(n+k,k)C(m,k) and the rational parts r(n,m) (V = f zeta(2) - r).
# Ranges printed below.
from fractions import Fraction as Fr
from math import comb, factorial
def f_tab(n, m): return sum(comb(n,k)*comb(n+k,k)*comb(m,k) for k in range(min(n,m)+1))
# (1) column recurrence of the table in m (n fixed) against Cohen's a(n,l), b(n,l) = (2n^2-2n+1+l^2+l, -n^4)
ok = True
for n in range(0, 10):
    for m in range(1, 12):
        lhs = (m+1)**2*f_tab(n, m+1)
        rhs = (2*(m+1)**2 - 2*(m+1) + 1 + n*n + n)*f_tab(n, m) - m**4//(m*m)*f_tab(n, m-1)
        ok &= (lhs == rhs)
print("(1) (m+1)^2 f(n,m+1) = a(m+1, n) f(n,m) - m^2 f(n,m-1), a(N,l) = 2N^2-2N+1+l^2+l [Cohen's a(n,l) with N=m+1, l=n]; 0<=n<=9, 1<=m<=11:", ok)
# (2) Cohen's arrays directly: q(n,0) from the CF ((0, 2n^2-2n+1), (1, -n^4)); q(n,l+1) = r(n+1,l) q(n+1,l) + q(n,l)
def a(n,l): return Fr(2*n*n-2*n+1+l*l+l)
def b(n,l): return Fr(-n**4)
def r(n,l): return Fr(-n*n + (l+1)*n) - Fr((l+1)**2, 2)
L, NN = 6, 16
q = {}; p = {}
q[(-1,0)] = Fr(0); q[(0,0)] = Fr(1); p[(-1,0)] = Fr(1); p[(0,0)] = Fr(0)
for n in range(0, NN+L):
    q[(n+1,0)] = a(n+1,0)*q[(n,0)] + (b(n,0) if n>=1 else Fr(1))*q[(n-1,0)]
    p[(n+1,0)] = a(n+1,0)*p[(n,0)] + (b(n,0) if n>=1 else Fr(1))*p[(n-1,0)]
for l in range(0, L):
    for n in range(0, NN+L-l-1):
        q[(n,l+1)] = r(n+1,l)*q[(n+1,l)] + q[(n,l)]
        p[(n,l+1)] = r(n+1,l)*p[(n+1,l)] + p[(n,l)]
print("(2) Cohen q(n,l) divided by f(l, n+?):")
for l in range(0, 4):
    row = []
    for n in range(1, 7):
        row.append(str(q[(n,l)]/f_tab(l, n)) if f_tab(l,n) else '-')
    print("   l=%d: q(n,l)/f(l,n), n=1..6:" % l, row)
print("    p/q at (12,4):", float(p[(12,4)]/q[(12,4)]), " zeta(2) =", 1.6449340668482264)
