# Rosser-Schoenfeld Theorem 12 consequences. Run: uv run python rosser_schoenfeld.py
import mpmath as mp
from math import lcm
mp.mp.dps = 30
print('exp(1.03883) =', mp.nstr(mp.e ** mp.mpf('1.03883'), 12))
L = 1; best = (0, 0)
for n in range(1, 20001):
    L = lcm(L, n)
    r = mp.log(L) / n
    if r > best[0]: best = (r, n)
print('max over 1<=n<=20000 of psi(n)/n = log lcm(1..n)/n:', mp.nstr(best[0], 12), 'at n =', best[1])
print('exp of that max:', mp.nstr(mp.e ** best[0], 12))
