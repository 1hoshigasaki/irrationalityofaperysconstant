"""Test whether Q(n,l) = (n! l!)^3 U(n,l) satisfies H. Cohen's walk relations (arXiv:2401.17720, Sec. 3,
arrays of Sec. 4.3), for 0 <= n <= 6 and shifts 0 <= m <= 3:
 (S1) u(n+m+1,n+1) = R(n+1+m,n) u(n+m,n+1) - d(n+m+1,n) u(n+m,n)
 (S2) u(n+m,n+1)   = R(n+m,n) u(n+m,n) + b(n+m,n) u(n+m-1,n)
 (ROWREC) u(n+1,l) = a(n+1,l) u(n,l) + b(n,l) u(n-1,l)."""
from math import comb, factorial
def U(n,m): return sum(comb(n,k)*comb(n+k,k)*comb(m,k)*comb(m+k,k) for k in range(min(n,m)+1))
def Q(n,l): return (factorial(n)*factorial(l))**3*U(n,l)
a = lambda N,l: 2*N**3-3*N**2+(4*l*l+4*l+3)*N-(2*l*l+2*l+1)
r = lambda N,l: -N**3+2*(l+1)*N**2-2*(l+1)**2*N+(l+1)**3
d = lambda N,l: (l+1)**6
b = lambda N,l: -N**6
R = lambda N,l: a(N+1,l)+r(N+1,l)
for m in range(4):
    s1=[Q(n+m+1,n+1)-(R(n+1+m,n)*Q(n+m,n+1)-d(n+m+1,n)*Q(n+m,n)) for n in range(7)]
    s2=[Q(n+m,n+1)-(R(n+m,n)*Q(n+m,n)+b(n+m,n)*Q(n+m-1,n)) for n in range(1 if m==0 else 0,7)]
    print("m=%d S1 residuals:"%m, s1); print("     S2 residuals:", s2)
print("ROWREC residuals (l<=5, 1<=n<=6):", {(n,l):Q(n+1,l)-(a(n+1,l)*Q(n,l)+b(n,l)*Q(n-1,l)) for l in range(6) for n in range(1,7) if Q(n+1,l)-(a(n+1,l)*Q(n,l)+b(n,l)*Q(n-1,l))!=0} or "all zero")
# Variant of the column step consistent with (S2): u(n,l+1) = u(n+1,l) + r(n+1,l) u(n,l)
# (the printed order "r(n+1,l)u(n+1,l) + u(n,l)" in Sec. 3 is not consistent with (S2); see refs note).
res = {(n,l): Q(n,l+1)-(Q(n+1,l)+r(n+1,l)*Q(n,l)) for n in range(7) for l in range(7)}
print("variant column step residuals, 0<=n,l<=6:", {k:v for k,v in res.items() if v} or "all zero")
