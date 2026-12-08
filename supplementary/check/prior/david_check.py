# Check: entries of O. David's zeta(3) matrix field (arXiv:2303.09318, Def. 22/26, Ex. 16)
# against U(n,m)=sum_k a_k(n)a_k(m) and V(n,m) with Z = U*zeta(3) - V.
from fractions import Fraction as F
from math import comb, factorial
import sympy as sp
def f(x,y): return x**3+2*x*x*y+2*x*y*y+y**3
def fb(x,y): return -x**3+2*x*x*y-2*x*y*y+y**3
def b(x): return -x**6
def MX(x,y): return sp.Matrix([[0,1],[b(x+1), f(x,y)-fb(x+1,y)]])
def MY(x,y): return sp.Matrix([[fb(x,y),1],[b(x), f(x,y)]])
# conservativeness check
X,Y=sp.symbols('x y')
print("conservative:", sp.simplify(MX(X,Y)*MY(X+1,Y)-MY(X,Y)*MX(X,Y+1))==sp.zeros(2,2))
def PQ(n,m):
    S=sp.eye(2)
    for k in range(1,m): S=S*MY(0,k)
    for k in range(0,n): S=S*MX(k,m)
    v=S*sp.Matrix([0,1]); return v[0],v[1]
def U(n,m): return sum(comb(n,k)*comb(n+k,k)*comb(m,k)*comb(m+k,k) for k in range(0,min(n,m)+1))
z3=sp.zeta(3)
# Z(n,m) = -1/2 sum_{t>=1} (rho_n rho_m)'(t), rho_n(t)=sum_k (-1)^k a_k(n)/(t+k)
import mpmath as mp
mp.mp.dps=30
def Z(n,m):
    t=sp.symbols('t')
    r=lambda N: sum((-1)**k*comb(N,k)*comb(N+k,k)/(t+k) for k in range(N+1))
    g=sp.diff(r(n)*r(m),t)
    gf=sp.lambdify(t,g,'mpmath')
    return -mp.nsum(gf,[1,mp.inf])/2
for n in range(0,5):
    for m in range(0,5):
        P,Q=PQ(n,m+1)
        nrm=(factorial(n)*factorial(m))**3
        u=sp.Rational(Q,nrm); v=sp.Rational(P,nrm)
        ok_u = (u==U(n,m))
        zz = Z(n,m); vv = U(n,m)*mp.zeta(3)-zz
        print(n,m,"Q/(n!m!)^3=",u,"U=",U(n,m),ok_u,"P/(n!m!)^3=",v,"U*z3-Z=",mp.nstr(vv,20))
