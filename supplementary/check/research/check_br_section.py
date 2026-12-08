"""Exact check of every displayed statement of the report section "The Ball--Rivoal family"
(sec:br).  Pure Python, fractions only; written independently of research/work/ball-rivoal/check_br.py.
Run:  cd compute && uv run python ../zeta3/check/research/check_br_section.py
For each (s, r, N) in CASES, every 1 <= n <= N, every prime p with n < p^2 and p <= n
(and, for the congruence, also the primes n < p <= n+2 where it is trivial), every 0 <= j <= n,
every 1 <= i <= s:
 [pf]    the coefficients A_{i,j} (computed as Taylor coefficients of x^s R_n(x-j)) reproduce
         R_n at two rational points;
 [cong]  p^{s-i} A_{i,cp+d} in Z_(p), and = C_d^{(b)} B_{i,c} (d <= b), = 0 (d > b) modulo p;
 [C]     C_d^{(b)} = closed product formula; C_{b-d} = -C_d; sum_d C_d = 0;  (b <= 12)
 [sym]   A_{i,n-j} = (-1)^{i+1} A_{i,j}; Q_i = 0 for even i and for i = 1;
 [crude] d_n^{s-i} A_{i,j} integer;
 [sav]   v_p(Q_i) >= -(s-1-i), v_p(P) >= -(s-1) for sqrt(n) < p <= n;
 [fin]   E_n d_n^{s-1-i} Q_i and E_n d_n^{s-1} P integers, E_n = prod_{p^2 <= n} p^floor(log_p n) <= n^sqrt(n);
 [sharp] (the known sharp statement, Krattenthaler-Rivoal) d_n^{s-1-i} Q_i and d_n^{s-1} P integers;
 [form]  sum_{t>=1} R_n(t) = sum_{i odd} Q_i zeta(i) - P numerically (n <= 3, relative error printed);
 [apery] for (s,r) = (4,1): Q_3 = 2 u_n, P = 2 v_n (n <= 12).
 [ctrl]  control: with -C_d in place of C_d the congruence fails (count printed).
"""
from fractions import Fraction as Fr
from math import comb, gcd, factorial, isqrt
import sys

CASES = [(4, 1, 24), (6, 1, 14), (6, 2, 14), (8, 1, 10), (8, 2, 10), (8, 3, 10), (10, 4, 8)]

def primes_upto(N):
    return [q for q in range(2, N + 1) if all(q % r for r in range(2, isqrt(q) + 1))]
def vp(x, p):
    x = Fr(x)
    if x == 0: return 10 ** 9
    e = 0; n, d = x.numerator, x.denominator
    while n % p == 0: n //= p; e += 1
    while d % p == 0: d //= p; e -= 1
    return e
def res(x, p):
    x = Fr(x); assert x.denominator % p
    return x.numerator * pow(x.denominator, -1, p) % p
def H(m, s): return sum(Fr(1, i ** s) for i in range(1, m + 1))

# truncated power series (lists of Fractions, length D)
def mul(f, g, D):
    h = [Fr(0)] * D
    for i, x in enumerate(f):
        if x == 0: continue
        for k, y in enumerate(g[:D - i]):
            h[i + k] += x * y
    return h
def lin(c, m, D):            # c + m x
    f = [Fr(0)] * D; f[0] = Fr(c)
    if D > 1: f[1] = Fr(m)
    return f
def inv_lin(c, D):           # 1/(c + x), c != 0
    return [Fr((-1) ** q, c ** (q + 1)) for q in range(D)]
def spow(f, e, D):
    h = [Fr(0)] * D; h[0] = Fr(1)
    for _ in range(e): h = mul(h, f, D)
    return h

def coeffs(s, r, n, with_factor=True):
    """A[i][j] = coefficient of (t+j)^(-i) in R_n (with_factor) or in G_n (without (2t+n))."""
    D = s
    A = [[None] * (n + 1) for _ in range(s + 1)]
    for j in range(n + 1):
        f = [Fr(0)] * D; f[0] = Fr(factorial(n) ** (s - 2 * r))
        if with_factor: f = mul(f, lin(n - 2 * j, 2, D), D)
        for k in range(1, r * n + 1):
            f = mul(f, lin(-j - k, 1, D), D)
            f = mul(f, lin(-j + n + k, 1, D), D)
        g = [Fr(0)] * D; g[0] = Fr(1)
        for k in range(n + 1):
            if k != j: g = mul(g, inv_lin(k - j, D), D)
        f = mul(f, spow(g, s, D), D)
        for i in range(1, s + 1): A[i][j] = f[s - i]
    return A
def R(s, r, n, t):
    x = Fr(factorial(n) ** (s - 2 * r)) * (2 * t + n)
    for k in range(1, r * n + 1): x *= (t - k) * (t + n + k)
    for k in range(n + 1): x /= Fr(t + k) ** s
    return x
def Cprod(s, r, b, d):
    x = Fr(factorial(b) ** (s - 2 * r)) * (b - 2 * d)
    for k in range(1, r * b + 1): x *= (-d - k) * (b - d + k)
    for k in range(b + 1):
        if k != d: x /= Fr(k - d) ** s
    return x

fails = 0
def check(cond, msg):
    global fails
    if not cond:
        fails += 1
        if fails < 30: print("FAIL", msg)

zeta = {3: 1.2020569031595942, 5: 1.0369277551433699, 7: 1.0083492773819228, 9: 1.0020083928260822}
u = [1, 5]; v = [Fr(0), Fr(6)]
for n in range(1, 30):
    c = 34 * n ** 3 + 51 * n ** 2 + 27 * n + 5
    u.append((c * u[n] - n ** 3 * u[n - 1]) // (n + 1) ** 3); v.append((c * v[n] - n ** 3 * v[n - 1]) / (n + 1) ** 3)

for (s, r, N) in CASES:
    AA = {n: coeffs(s, r, n) for n in range(0, N + 1)}
    BB = {a: coeffs(s, r, a, with_factor=False) for a in range(0, N + 1)}
    n_cong = n_sav = n_ctrl = n_pairs = 0
    for b in range(0, min(N, 12) + 1):
        Cs = [AA[b][s][d] for d in range(b + 1)]
        for d in range(b + 1):
            check(Cs[d] == Cprod(s, r, b, d), ("C product", s, r, b, d))
            check(Cs[b - d] == -Cs[d], ("C antisym", s, r, b, d))
        check(sum(Cs) == 0, ("C sum", s, r, b))
    dn = 1
    for n in range(1, N + 1):
        dn = dn * n // gcd(dn, n)
        A = AA[n]
        for t in (Fr(7, 3), Fr(-5, 11)):
            check(R(s, r, n, t) == sum(A[i][j] / (t + j) ** i for i in range(1, s + 1) for j in range(n + 1)), ("pf", s, r, n))
        Q = [None] + [sum(A[i]) for i in range(1, s + 1)]
        P = sum(A[i][j] * H(j, i) for i in range(1, s + 1) for j in range(n + 1))
        for i in range(1, s + 1):
            for j in range(n + 1):
                check(A[i][n - j] == (-1) ** (i + 1) * A[i][j], ("sym", s, r, n, i, j))
                check((dn ** (s - i) * A[i][j]).denominator == 1, ("crude", s, r, n, i, j))
            if i % 2 == 0 or i == 1: check(Q[i] == 0, ("Q even", s, r, n, i))
        E = 1
        for p in primes_upto(isqrt(n)):
            e = 0
            while p ** (e + 1) <= n: e += 1
            E *= p ** e
        check(E <= n ** (n ** 0.5) + 1e-9, ("E bound", n))
        for i in range(1, s):
            check((E * dn ** (s - 1 - i) * Q[i]).denominator == 1, ("fin Q", s, r, n, i))
            check((dn ** (s - 1 - i) * Q[i]).denominator == 1, ("sharp Q", s, r, n, i))
        check((E * dn ** (s - 1) * P).denominator == 1, ("fin P", s, r, n))
        check((dn ** (s - 1) * P).denominator == 1, ("sharp P", s, r, n))
        if (s, r) == (4, 1) and n <= 12:
            check(Q[3] == 2 * u[n] and P == 2 * v[n], ("apery", n))
        if n <= 3:
            T = 4000
            S = sum(float(R(s, r, n, t)) for t in range(1, T))
            rhs = sum(float(Q[i]) * zeta[i] for i in range(3, s, 2)) - float(P)
            # terms are O(t^-2... ) at worst t^{-(s(n+1)-2rn-1)}; tail negligible only if exponent >= 3
            expo = s * (n + 1) - 2 * r * n - 1
            if expo >= 5:
                scale = max(abs(float(Q[i])) for i in range(3, s, 2))
                check(abs(S - rhs) < 1e-9 * max(1.0, scale), ("form", s, r, n, S, rhs))
        for p in primes_upto(n + 2):
            if not n < p * p: continue
            a, b = divmod(n, p); n_pairs += 1
            B = BB[a]
            for j in range(n + 1):
                c, d = divmod(j, p)
                for i in range(1, s + 1):
                    x = p ** (s - i) * A[i][j]
                    check(x.denominator % p != 0, ("integrality", s, r, n, p, i, j))
                    if x.denominator % p == 0: continue
                    tgt = res(AA[b][s][d] * B[i][c], p) if d <= b else 0
                    check(res(x, p) == tgt, ("cong", s, r, n, p, i, j)); n_cong += 1
                    if d <= b and res(x, p) != (-tgt) % p: n_ctrl += 1
            if p <= n:
                for i in range(1, s):
                    check(vp(Q[i], p) >= -(s - 1 - i), ("sav Q", s, r, n, p, i))
                check(vp(P, p) >= -(s - 1), ("sav P", s, r, n, p)); n_sav += 1
    print(f"(s,r) = ({s},{r}), 1 <= n <= {N}: {n_pairs} pairs (n,p) with n < p^2, p <= n+2; "
          f"[cong] {n_cong} coefficients; [ctrl] sign-flipped target fails at {n_ctrl} of them; "
          f"[sav] {n_sav} pairs with p <= n; [pf],[C],[sym],[crude],[fin],[sharp],[form] checked")
print("[apery] (4,1): Q_3 = 2u_n, P = 2v_n for n <= 12")
print("FAILURES:", fails)
sys.exit(1 if fails else 0)
