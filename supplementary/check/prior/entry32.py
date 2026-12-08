# Check the continued fraction (A.7) of Bhatnagar-Rajkumar (attributed to Ramanujan, Entry 32(iii)) at x=m+1/2
from mpmath import mp, mpf, zeta
mp.dps=30
for m in [0,1,2,5]:
  x=mpf(m)+mpf(1)/2
  t=mpf(0)
  for n in range(2000,0,-1):
    t=(-mpf(n)**6/(4*(2*n-1)*(2*n+1)))/(x*x+mpf(2*n*n+2*n+1)/4+t)
  cf=(mpf(1)/2)/(x*x+mpf(1)/4+t)
  print(m, cf, zeta(3)-sum(mpf(1)/k**3 for k in range(1,m+1)))
