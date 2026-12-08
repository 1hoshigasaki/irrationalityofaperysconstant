from fractions import Fraction as F
from math import comb, factorial
def U2(n,m): return sum(comb(n,k)*comb(n+k,k)*comb(m,k) for k in range(n+1))
f=lambda x,y: x*x+2*x*y+2*y*y; fb=lambda x,y: x*x-2*x*y+2*y*y; b=lambda x: x**4
def mul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
MX=lambda x,y: [[0,1],[b(x+1), f(x,y)-fb(x+1,y)]]
MY=lambda x,y: [[fb(x,y),1],[b(x), f(x,y)]]
def W(n,y):
    A=[[1,0],[0,1]]
    for k in range(1,y): A=mul(A,MY(0,k))
    for k in range(n): A=mul(A,MX(k,y))
    return A
ok=True
for n in range(0,7):
  for y in range(1,7):
    if mul(W(n,y),MY(n,y))!=W(n,y+1): ok=False
    m=y-1
    if W(n,y)[1][1]!=factorial(n)**2*factorial(m)**2*2**m*U2(n,m): ok=False
for n in range(7):
  for m in range(7):
    a,bb=n+1,m+1
    if 2*bb*bb*U2(n,m+1)!=a*a*U2(n+1,m)+(2*bb*bb-2*a*bb+a*a)*U2(n,m): ok=False
print("W(n,y)M_Y(n,y)=W(n,y+1), Q=(n!)^2(m!)^2 2^m U2, COL2 for U2; 0<=n<=6,1<=y<=6:", ok)
