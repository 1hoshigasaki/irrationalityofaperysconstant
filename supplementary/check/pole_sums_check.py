"""Remark of section 14.6 (second statement): valuations of single terms and of whole pole
contributions of V_n in Ball's series, in exact rational arithmetic.

For a prime p with sqrt(2n) < p <= n it prints nu_p(V_n), the smallest valuation of a single term
A_{s,j} H_j^(s), and the smallest valuation of a pole contribution sum_s A_{s,j} H_j^(s).
It checks: sum_s B_{s,1} = -80 for n-hat = 1; for p <= n < 2p, p != 5 and p not dividing some
C_{j0} (j0 <= n0), some pole contribution has valuation -4; for p = 5, n = 6, 7 no pole
contribution has valuation below -3 although single terms have valuation -4.
Run: uv run python ../zeta3/check/pole_sums_check.py   (from compute/)
"""
from fractions import Fraction as F
from math import factorial, comb, isqrt

def mul(a, b):
    c = [F(0)] * 4
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if i + j < 4:
                    c[i + j] += x * y
    return c

def inv(a):
    b = [F(0)] * 4
    b[0] = 1 / a[0]
    for k in range(1, 4):
        b[k] = -sum(a[i] * b[k - i] for i in range(1, k + 1)) / a[0]
    return b

def lin(c0, c1=1):
    return [F(c0), F(c1), F(0), F(0)]

def coeffs(n, j, numer, scale):
    """A_{s,j}, s = 1..4: coefficients of x^(4-s) in x^4 R(x - j)."""
    s = [F(scale), F(0), F(0), F(0)]
    for c0, c1 in numer:
        s = mul(s, lin(c0, c1))
    for k in range(n + 1):
        if k != j:
            iv = inv(lin(k - j))
            for _ in range(4):
                s = mul(s, iv)
    return [s[4 - ss] for ss in range(1, 5)]

def ball(n, j):
    numer = [(n - 2 * j, 2)] + [(-j - r, 1) for r in range(1, n + 1)] + [(-j + n + r, 1) for r in range(1, n + 1)]
    return coeffs(n, j, numer, factorial(n) ** 2)

def G(a, c):
    numer = [(-c - r, 1) for r in range(1, a + 1)] + [(-c + a + r, 1) for r in range(1, a + 1)]
    return coeffs(a, c, numer, factorial(a) ** 2)

def vp(q, p):
    if q == 0:
        return 99
    n, d, v = q.numerator, q.denominator, 0
    while n % p == 0:
        n //= p; v += 1
    while d % p == 0:
        d //= p; v -= 1
    return v

def H(j, s):
    return sum(F(1, k ** s) for k in range(1, j + 1))

def C(n0, j0):
    return (-1) ** n0 * (n0 - 2 * j0) * comb(n0, j0) ** 4 * comb(n0 + j0, n0) * comb(2 * n0 - j0, n0)

ok = True
B = G(1, 1)
print("B_{s,1} (n-hat = 1), s = 1..4:", [int(b) for b in B], " sum:", int(sum(B)))
ok &= [int(b) for b in B] == [-46, -23, -9, -2] and sum(B) == -80

primes = [p for p in range(3, 60) if all(p % q for q in range(2, isqrt(p) + 1))]
for n in range(3, 41):
    for p in primes:
        if not (p * p > 2 * n and p <= n):
            continue
        V, poles, term = F(0), [], 99
        for j in range(n + 1):
            A = ball(n, j)
            ps = sum(A[s - 1] * H(j, s) for s in range(1, 5))
            V += ps
            if j >= 1:
                poles.append(vp(ps, p))
                term = min([term] + [vp(A[s - 1] * H(j, s), p) for s in range(1, 5) if A[s - 1] != 0])
        nh, n0 = divmod(n, p)
        unit = any(C(n0, j0) % p for j0 in range(n0 + 1))
        ok &= vp(V, p) >= -3
        if unit:
            ok &= term == -4
            if nh == 1 and p != 5:
                ok &= min(poles) == -4
        if p == 5 and n in (6, 7):
            ok &= min(poles) >= -3 and term == -4
        print(f"n={n:2d} p={p:2d} n-hat={nh} n0={n0:2d} some C_j0 unit: {unit!s:5}  nu_p(V)={vp(V, p):3d}  "
              f"min term={term:3d}  min pole={min(poles):3d}")
print("ALL CHECKS PASSED" if ok else "CHECK FAILED")
