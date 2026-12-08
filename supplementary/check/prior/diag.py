import sympy as sp
k=sp.symbols('k')
def f(x,y): return x**3+2*x*x*y+2*x*y*y+y**3
def fb(x,y): return -x**3+2*x*x*y-2*x*y*y+y**3
def b(x): return -x**6
MX=lambda x,y: sp.Matrix([[0,1],[b(x+1), f(x,y)-fb(x+1,y)]])
MY=lambda x,y: sp.Matrix([[fb(x,y),1],[b(x), f(x,y)]])
print(sp.factor(MX(k-1,k)*MY(k,k)))
print(sp.expand(MX(k-1,k)), sp.factor(f(k,k)), fb(k,k))
n=sp.symbols('n'); print(sp.expand(6*f(n,n+1)-(n+1)**3-n**3), sp.expand(f(n,n+1)-(n**3+(n+1)**3+2*n*(n+1)*(2*n+1))))
