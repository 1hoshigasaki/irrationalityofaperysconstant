"""Obstruction check: the plain sum (no derivative) of rho_n^2 is not small.
Run: cd compute && uv run python ../zeta3/work/transfer-zeta2/plainsquare.py
Prints sum_{t>=1} rho_n(t)^2 for n = 1..8 and the lower bound 1/(8N) (N = n(n+1)) for the terms t >= 2N.
"""
import mpmath as mp
mp.mp.dps = 30
def rho(n, t):
    v = mp.mpf(1) / t
    for j in range(1, n + 1):
        v *= mp.mpf(j - t) / (t + j)
    return v
for n in range(1, 9):
    N = n * (n + 1)
    head = mp.fsum(rho(n, t)**2 for t in range(1, 200))
    tail = mp.nsum(lambda t: rho(n, t)**2, [200, mp.inf])
    print("n=%d  sum rho_n^2 = %s   lower bound 1/(8N) = %s" % (n, mp.nstr(head + tail, 8), mp.nstr(mp.mpf(1) / (8 * N), 5)))
