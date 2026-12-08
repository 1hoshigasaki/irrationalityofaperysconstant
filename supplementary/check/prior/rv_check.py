# Numerical check: the Rhin-Viola integral I(h,j,k,l,m,q,r,s) of Acta Arith. 97 (2001), eq. (2.1),
# at (h,j,k,l,m,q,r,s) = (n,n,n,n,m,m,m,m), compared with 2*Z(n,m), where Z(n,m) = -1/2 sum_{t>=1} (rho_n rho_m)'(t)
# has the exact values used in the text: Z(1,0)=z3-1, Z(2,0)=z3-9/8, Z(1,1)=5z3-6, Z(2,1)=13z3-125/8, Z(2,2)=73z3-351/4.
# Integrand set to 0 where xy < 1e-12 (an integrable corner; error far below the digits compared).
# The z-integral is done in closed form (Euler integral -> Beta * 2F1), the (x,y) integral by mpmath quad.
import mpmath as mp
mp.mp.dps = 18
z3 = mp.zeta(3)
exact = {(1,0): z3-1, (2,0): z3-mp.mpf(9)/8, (1,1): 5*z3-6, (2,1): 13*z3-mp.mpf(125)/8, (2,2): 73*z3-mp.mpf(351)/4}
def I(h,j,k,l,mm,q,r,s):
    e = q+h-r+1
    B = mp.beta(j+1,q+1)
    g = lambda x,y: (x**h*(1-x)**l*y**k*(1-y)**s*B*mp.hyp2f1(e, j+1, j+q+2, 1-x*y)) if x*y > mp.mpf(10)**-12 else mp.mpf(0)
    return mp.quad(g,[0,1],[0,1])
for (n,m),Z in exact.items():
    v = I(n,n,n,n,m,m,m,m)
    print((n,m), 'I(n,n,n,n,m,m,m,m) =', mp.nstr(v,14), '  2Z(n,m) =', mp.nstr(2*Z,14), '  diff =', mp.nstr(v-2*Z,3))
print('range checked: (n,m) in', sorted(exact))
# Exact check of the parameter map (Zudilin, math/0206176, (2.4), (3.8)): with a=(n+1,n+1,n+1,n+1), b=(1,n-m+1,2n+2,n+m+2),
# R(a,b;t-n-1) * (-1)^(n+m) equals rho_n(t) rho_m(t) as rational functions (sympy, n,m <= 4).
import sympy as sp
t = sp.symbols('t')
def rho(n,t): return sp.prod([(j-t) for j in range(1,n+1)])/sp.prod([(t+j) for j in range(0,n+1)])
ok = True
for n in range(0,5):
    for m in range(0,n+1):
        a=[n+1]*4; b=[1,n-m+1,2*n+2,n+m+2]
        R = sp.factorial(b[2]-a[2]-1)*sp.factorial(b[3]-a[3]-1)/(sp.factorial(a[0]-b[0])*sp.factorial(a[1]-b[1]))
        R = R*sp.prod([sp.gamma(t-n-1+ai) for ai in a])/sp.prod([sp.gamma(t-n-1+bi) for bi in b])
        R = sp.gammasimp(R)
        ok &= sp.simplify(R*(-1)**(n+m) - rho(n,t)*rho(m,t)) == 0
        h,j,k,l,mm,q,r,s_ = a[2]-b[0],a[1]-b[0],a[3]-b[0],b[2]-a[2]-1,a[3]-b[1],a[0]-b[1],a[2]-b[1],b[3]-a[3]-1
        assert (h,j,k,l,mm,q,r,s_)==(n,n,n,n,m,m,m,m)
print('parameter map exact for 0 <= m <= n <= 4:', ok)
