#!/usr/bin/env python3
"""Exact checks for the derived forms of the family

    R_n(t) = n!^(mu-2*beta*r) (2t+n) prod_{k=1}^{rn} ((t-k)(t+n+k))^beta / prod_{k=0}^{n} (t+k)^mu
           = sum_{j,s} A_{s,j}/(t+j)^s,

    S = sum_{t>=1} (1/l!) R_n^{(l)}(t)
      = (-1)^l [ sum_s binom(s+l-1,l) Q_s zeta(s+l)  -  P_l ],
    Q_s = sum_j A_{s,j},   P_l = sum_{s,j} binom(s+l-1,l) A_{s,j} H_j^{(s+l)}.

Rivoal's series (Acta Arith. 103) is S/2 for (beta, r, l) = (3, 1, 2), mu = a.

Checks, all in exact rational arithmetic unless said otherwise:
 [sym]   A_{s,n-j} = (-1)^(s+1) A_{s,j};  Q_s = 0 for s = 1 and s even.
 [cong]  for every prime p with n < p^2 (p <= pmax), every s, j=cp+d:
         p^(mu-s) A_{s,j} in Z_(p) and  == C_d^{(b)} B_{s,c} (d<=b),  == 0 (d>b)  mod p.
 [triv]  d_n^(mu-s) A_{s,j} in Z.
 [den]   Estar_n d_n^(mu-1-s) Q_s in Z,   Estar_n d_n^(mu+l-1) P_l in Z.
 [sharp] reports whether d_n^(mu+l-1) P_l in Z (the sharp statement of Krattenthaler-Rivoal),
         whether d_n^(mu+l-2) P_l in Z (is the exponent mu+l-1 needed?), and the largest
         power of p in the denominator of a single term A_{s,j} H_j^{(s+l)} for primes sqrt(n)<p<=n
         (to see that the saving is a cancellation in the sum over j).
 [form]  floating point (mpmath, 260 digits, series summed to t = 4000 plus an extrapolated tail; only when beta > l,
         n <= 8): the series S against the linear form; relative error printed, required < 1e-15.
"""
import sys
from fractions import Fraction as Fr
from math import comb, factorial, gcd, isqrt

try:
    import mpmath as mp
except ImportError:
    mp = None


def primes_upto(m):
    return [p for p in range(2, m + 1) if all(p % q for q in range(2, isqrt(p) + 1))]


def lcm_upto(n):
    d = 1
    for k in range(1, n + 1):
        d = d * k // gcd(d, k)
    return d


def mul_lin(poly, c, N):
    """poly * (c + x), truncated to degree < N."""
    out = [Fr(0)] * N
    for i, v in enumerate(poly):
        if v:
            out[i] += v * c
            if i + 1 < N:
                out[i + 1] += v
    return out


def mul(p1, p2, N):
    out = [Fr(0)] * N
    for i, u in enumerate(p1):
        if u:
            for k, v in enumerate(p2):
                if i + k >= N:
                    break
                out[i + k] += u * v
    return out


def inv_pow(c, m, N):
    """(c + x)^(-m) truncated to degree < N, c != 0."""
    c = Fr(c)
    out = []
    for i in range(N):
        # binom(-m, i) = (-1)^i binom(m+i-1, i)
        out.append(Fr((-1) ** i * comb(m + i - 1, i)) / c ** (m + i))
    return out


def coeffs(n, mu, beta, r, with_linear=True):
    """A[s][j] (s = 1..mu, j = 0..n) for R_n; with_linear=False gives G_n (no factor 2t+n)."""
    N = mu
    A = [[None] * (n + 1) for _ in range(mu + 1)]
    pref = Fr(factorial(n)) ** (mu - 2 * beta * r)
    for j in range(n + 1):
        poly = [pref] + [Fr(0)] * (N - 1)
        if with_linear:
            poly = mul(poly, [Fr(n - 2 * j), Fr(2)], N)
        for k in range(1, r * n + 1):
            for _ in range(beta):
                poly = mul_lin(poly, Fr(-j - k), N)
                poly = mul_lin(poly, Fr(n - j + k), N)
        for h in range(n + 1):
            if h != j:
                poly = mul(poly, inv_pow(h - j, mu, N), N)
        for s in range(1, mu + 1):
            A[s][j] = poly[mu - s]
    return A


def top_coeff(b, mu, beta, r):
    """C_d^{(b)}, d = 0..b: the value of (t+d)^mu R_b(t) at t=-d."""
    out = []
    for d in range(b + 1):
        v = Fr(factorial(b)) ** (mu - 2 * beta * r) * (b - 2 * d)
        for k in range(1, r * b + 1):
            v *= Fr((-d - k) * (b - d + k)) ** beta
        for k in range(b + 1):
            if k != d:
                v /= Fr(k - d) ** mu
        out.append(v)
    return out


def vp(x, p):
    """p-adic valuation of a nonzero Fraction."""
    v = 0
    a, b = x.numerator, x.denominator
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v


def H(j, s):
    return sum(Fr(1, k ** s) for k in range(1, j + 1))


def estar(n):
    e = 1
    for p in primes_upto(isqrt(n)):
        q = p
        while q * p <= n:
            q *= p
        e *= q
    return e


_cache = {}


def cached(n, mu, beta, r, lin):
    key = (n, mu, beta, r, lin)
    if key not in _cache:
        _cache[key] = coeffs(n, mu, beta, r, lin)
    return _cache[key]


def check(n, mu, beta, r, l, do_form=True):
    A = cached(n, mu, beta, r, True)
    dn = lcm_upto(n)
    E = estar(n)
    res = {}
    # [sym]
    ok = all(A[s][n - j] == (-1) ** (s + 1) * A[s][j] for s in range(1, mu + 1) for j in range(n + 1))
    Q = [None] + [sum(A[s]) for s in range(1, mu + 1)]
    ok = ok and Q[1] == 0 and all(Q[s] == 0 for s in range(2, mu + 1, 2))
    res["sym"] = ok
    # [triv]
    res["triv"] = all((dn ** (mu - s) * A[s][j]).denominator == 1
                      for s in range(1, mu + 1) for j in range(n + 1))
    # [cong]
    ok = True
    nprimes = 0
    for p in primes_upto(max(2 * n + 3, 7)):
        if not n < p * p:
            continue
        nprimes += 1
        a, b = divmod(n, p)
        Bc = cached(a, mu, beta, r, False)
        Cd = top_coeff(b, mu, beta, r)
        for s in range(1, mu + 1):
            for j in range(n + 1):
                c, d = divmod(j, p)
                x = Fr(p) ** (mu - s) * A[s][j]
                rhs = Cd[d] * Bc[s][c] if d <= b else Fr(0)
                if x.denominator % p == 0 or rhs.denominator % p == 0:
                    ok = False
                    continue
                diff = x - rhs
                if diff != 0 and vp(diff, p) < 1:
                    ok = False
    res["cong"] = ok
    res["cong_primes"] = nprimes
    # P_l
    P = Fr(0)
    for s in range(1, mu + 1):
        w = comb(s + l - 1, l)
        for j in range(1, n + 1):
            P += w * A[s][j] * H(j, s + l)
    # [den]
    ok = all((E * dn ** (mu - 1 - s) * Q[s]).denominator == 1 for s in range(1, mu))
    ok = ok and (E * dn ** (mu + l - 1) * P).denominator == 1
    res["den"] = ok
    # [sharp]
    res["KR_P"] = (dn ** (mu + l - 1) * P).denominator == 1
    res["KR_Q"] = all((dn ** (mu - 1 - s) * Q[s]).denominator == 1 for s in range(1, mu))
    res["P_one_less"] = (dn ** (mu + l - 2) * P).denominator == 1
    # valuation of P and worst single term at the primes sqrt(n) < p <= n
    worst_term, worst_sum = 0, 0
    for p in primes_upto(n):
        if p * p <= n:
            continue
        if P != 0:
            worst_sum = min(worst_sum, vp(P, p))
        for s in range(1, mu + 1):
            for j in range(1, n + 1):
                t = A[s][j] * H(j, s + l)
                if t != 0:
                    worst_term = min(worst_term, vp(t, p))
    res["min_vp_term"] = worst_term
    res["min_vp_P"] = worst_sum
    # [form]
    if do_form and mp is not None:
        mp.mp.dps = 260
        nf = mp.mpf(factorial(n)) ** (mu - 2 * beta * r)

        def term(t):
            t = mp.mpf(t)
            # R = exp(sum of logs) with sign; derivatives through L = R'/R
            val = nf * (2 * t + n)
            L1 = 2 / (2 * t + n)
            L2 = -4 / (2 * t + n) ** 2
            L3 = 16 / (2 * t + n) ** 3
            for k in range(1, r * n + 1):
                for u in (t - k, t + n + k):
                    val *= u ** beta
                    L1 += beta / u
                    L2 -= beta / u ** 2
                    L3 += 2 * beta / u ** 3
            for k in range(n + 1):
                u = t + k
                val /= u ** mu
                L1 -= mu / u
                L2 += mu / u ** 2
                L3 -= 2 * mu / u ** 3
            if l == 0:
                return val
            if l == 1:
                return val * L1
            if l == 2:
                return val * (L1 ** 2 + L2) / 2
            if l == 3:
                return val * (L1 ** 3 + 3 * L1 * L2 + L3) / 6
            raise ValueError

        # beta > l here, so R^{(l)}(t) = 0 for t = 1..rn; the tail beyond t = 4000 is added by nsum
        S = mp.mpf(0)
        for t in range(r * n + 1, 4001):
            S += term(t)
        with mp.workdps(40):
            tail = mp.nsum(term, [4001, mp.inf])
        S += tail
        lin = -mp.mpf(P.numerator) / P.denominator
        for s in range(3, mu, 2):
            lin += comb(s + l - 1, l) * mp.mpf(Q[s].numerator) / Q[s].denominator * mp.zeta(s + l)
        lin *= (-1) ** l
        res["form_relerr"] = float(abs(S - lin) / abs(S)) if S != 0 else None
        res["S"] = mp.nstr(S, 12)
    return res


def main():
    runs = []
    # Rivoal's shape (beta, r, l) = (3, 1, 2)
    for mu, nmax in [(8, 14), (10, 14), (12, 12), (14, 10), (16, 10), (18, 10), (20, 10)]:
        runs.append((mu, 3, 1, 2, nmax))
    # other members: the report's family (beta = 1) with and without derivatives, and beta = 2
    runs += [(4, 1, 1, 0, 14), (4, 1, 1, 2, 14), (6, 1, 1, 2, 12), (6, 1, 2, 1, 10),
             (6, 2, 1, 2, 12), (8, 2, 1, 3, 10), (10, 2, 2, 2, 8), (8, 1, 3, 2, 8)]
    quick = "--quick" in sys.argv
    allok = True
    print("mu beta r l | n : sym triv cong(#primes) den | KR_Q KR_P d^(mu+l-2)P | min vp single term, min vp P"
          " (primes sqrt n<p<=n) | S, rel.err of the form")
    for mu, beta, r, l, nmax in runs:
        if quick:
            nmax = min(nmax, 6)
        for n in range(1, nmax + 1):
            res = check(n, mu, beta, r, l, do_form=(beta > l and n <= 8))
            ok = res["sym"] and res["triv"] and res["cong"] and res["den"]
            ok = ok and res["KR_Q"] and res["KR_P"]
            if res.get("form_relerr") is not None:
                ok = ok and res["form_relerr"] < 1e-15
            allok = allok and ok
            print(f"{mu:2d} {beta} {r} {l} | {n:2d} : {res['sym']!s:5} {res['triv']!s:5} "
                  f"{res['cong']!s:5}({res['cong_primes']}) {res['den']!s:5} | "
                  f"{res['KR_Q']!s:5} {res['KR_P']!s:5} {res['P_one_less']!s:5} | "
                  f"{res['min_vp_term']:3d} {res['min_vp_P']:3d} | "
                  f"{res.get('S', '-')} {res.get('form_relerr', '-')}", flush=True)
    print("ALL CHECKS PASSED" if allok else "SOME CHECK FAILED")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
