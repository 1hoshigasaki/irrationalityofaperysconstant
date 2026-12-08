# Check: U(n,m) = 4F3(-n,n+1,-m,m+1;1,1,1;1) satisfies Koekoek-Swarttouw (1.1.4) with a=b=c=d=1/2, x^2=-(m+1/2)^2
from fractions import Fraction as F
from math import comb
def U(n,m): return sum(comb(n,k)*comb(n+k,k)*comb(m,k)*comb(m+k,k) for k in range(min(n,m)+1))
a=b=c=d=F(1,2); s=a+b+c+d
ok=True
for m in range(0,8):
  x2=-(m+F(1,2))**2
  for n in range(1,10):
    A=(n+s-1)*(n+a+b)*(n+a+c)*(n+a+d)/((2*n+s-1)*(2*n+s))
    C=n*(n+b+c-1)*(n+b+d-1)*(n+c+d-1)/((2*n+s-2)*(2*n+s-1))
    ok &= (-(a*a+x2)*U(n,m) == A*U(n+1,m)-(A+C)*U(n,m)+C*U(n-1,m))
print("KS (1.1.4) holds for U, 0<=m<8, 1<=n<10:", ok)
