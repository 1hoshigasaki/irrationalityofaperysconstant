"""Recompute every formula and number of the section "A second route: Ball's series with the
denominators proved directly" (section.tex of this package).

Run (from the directory that holds the project's Python environment):
    uv run python check_ball_series.py [NMAX]
Default NMAX = 40. Exact rational arithmetic (fractions.Fraction) everywhere, except the blocks
marked NUMERICAL (mpmath; 60 digits, 400 digits for F_n), which compare F_n with Ball's bound and evaluate the
constants of the "Relation to known work" paragraph.

Blocks:
  1  n = 1: the table of A_{s,j}, U_1 = 10, V_1 = 12, F_1 = 10 zeta(3) - 12 against the direct sum
  2  partial fractions for n = 1..NMAX (spot check at t = 15/2 for n <= 12); Lemma (crude):
     D_n^(4-s) A_{s,j} in Z; symmetry A_{s,n-j} = (-1)^(s+1) A_{s,j}; sum_j A_{s,j} = 0 for s = 1, 2, 4
  3  cross-check NOT USED IN THE PROOF: U_n = 2 u_n, V_n = 2 v_n with Apery's numbers from the recurrence
  4  C_d: formula (C) = factorial form (Cfact) = (t+d)^4 T_b(t) at t = -d (b >= 1) = coefficient of
     (t+d)^-4 in T_b; C_{b-d} = -C_d; sum_d C_d = 0; for b = 0..NMAX
  5  for every prime p with sqrt(2n) < p <= n, n <= NMAX: the coefficient congruence (coeff), the
     harmonic congruence (harmonic), the saving v_p(U_n) >= 0, v_p(V_n) >= -3
  6  E_n U_n in Z, E_n D_n^3 V_n in Z; E_n <= n^sqrt(2n); E_1, E_2, E_8, E_12 and lcm values (as in the Lean file)
  7  worked example n = 7, p = 5 and n = 5, p = 5
  8  NUMERICAL: 0 < F_n < 20 (n+1)^4 rho^n for n = 1..NMAX; 27 rho < 1 (exactly: 2*162^2 > 229^2)
  9  NUMERICAL: the constants 0.241 (psi(1) - psi(2/3) - 1/2, and the prime sum for N = 10^5) and
     0.4745 = 4 + 4 log(sqrt 2 - 1); e^4 rho > 1, e^(4 - 0.241) rho > 1, e^3 rho < 1
"""
import sys
from fractions import Fraction as Fr
from math import comb, gcd, isqrt, log, sqrt, factorial

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 40
DEG = 4

fails = []
counts = {}


def ok(label, cond, detail=""):
    counts[label] = counts.get(label, 0) + 1
    if not cond:
        fails.append(f"{label}: {detail}")


def mul(f, g):
    h = [Fr(0)] * DEG
    for i, a in enumerate(f):
        if a:
            for k, b in enumerate(g[:DEG - i]):
                h[i + k] += a * b
    return h


def lin(c, m=1):
    return [Fr(c), Fr(m)] + [Fr(0)] * (DEG - 2)


def inv_lin(c):
    c = Fr(c)
    return [(-1) ** k / c ** (k + 1) for k in range(DEG)]


def principal_parts(n, very=True):
    """A[s][j], s = 1..4, j = 0..n: coefficient of x^(4-s) in x^4 T_n(-j+x) (very=True) or in
    x^4 G_n(-j+x) (very=False, no factor 2t+n)."""
    A = {s: [Fr(0)] * (n + 1) for s in (1, 2, 3, 4)}
    for j in range(n + 1):
        f = [Fr(factorial(n) ** 2)] + [Fr(0)] * (DEG - 1)
        if very:
            f = mul(f, lin(n - 2 * j, 2))
        for r in range(1, n + 1):
            f = mul(f, lin(-j - r))
            f = mul(f, lin(-j + n + r))
        for r in range(n + 1):
            if r != j:
                g = inv_lin(r - j)
                g2 = mul(g, g)
                f = mul(f, mul(g2, g2))
        for s in (1, 2, 3, 4):
            A[s][j] = f[4 - s]
    return A


def T(n, t):
    num = Fr(factorial(n) ** 2) * (2 * t + n)
    den = Fr(1)
    for r in range(1, n + 1):
        num *= (t - r) * (t + n + r)
    for r in range(n + 1):
        den *= (t + r) ** 4
    return num / den


def lcm_upto(n):
    d = 1
    for k in range(2, n + 1):
        d = d * k // gcd(d, k)
    return d


def vp(q, p):
    v, a, b = 0, q.numerator, q.denominator
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v


def zero_mod_p(q, p):
    return q == 0 or vp(q, p) >= 1


def is_prime(p):
    return p >= 2 and all(p % q for q in range(2, isqrt(p) + 1))


def primes_upto(n):
    return [p for p in range(2, n + 1) if is_prime(p)]


HC = {}


def harm(j, s):
    if (j, s) not in HC:
        HC[(j, s)] = sum((Fr(1, k ** s) for k in range(1, j + 1)), Fr(0))
    return HC[(j, s)]


def C_formula(b, d):
    return (-1) ** b * (b - 2 * d) * comb(b, d) ** 4 * comb(b + d, b) * comb(2 * b - d, b)


def C_fact(b, d):
    return Fr((-1) ** b * (b - 2 * d) * factorial(b) ** 2 * factorial(b + d) * factorial(2 * b - d),
              factorial(d) ** 5 * factorial(b - d) ** 5)


def C_product(b, d):
    """(b-2d) b!^2 prod_{r=1}^b (-d-r)(b-d+r) / prod_{0<=r<=b, r!=d} (r-d)^4: the middle of (constant)."""
    num = Fr((b - 2 * d) * factorial(b) ** 2)
    for r in range(1, b + 1):
        num *= (-d - r) * (b - d + r)
    den = Fr(1)
    for r in range(b + 1):
        if r != d:
            den *= (r - d) ** 4
    return num / den


def E_of(n):
    E = 1
    for p in primes_upto(n):
        if p * p <= 2 * n:
            k = 0
            while p ** (k + 1) <= n:
                k += 1
            E *= p ** k
    return E


T_cache, G_cache, UV = {}, {}, {}


def UV_of(n):
    if n not in UV:
        A = T_cache.setdefault(n, principal_parts(n))
        U = sum(A[3])
        V = sum(A[s][j] * harm(j, s) for s in (1, 2, 3, 4) for j in range(n + 1))
        UV[n] = (U, V)
    return UV[n]


# ---------------------------------------------------------------- block 1: n = 1
A1 = principal_parts(1)
table = [[A1[s][j] for s in (1, 2, 3, 4)] for j in (0, 1)]
ok("1 n=1 table A_{s,0} = (0,-5,5,-2), A_{s,1} = (0,5,5,2)", table == [[0, -5, 5, -2], [0, 5, 5, 2]], str(table))
U1, V1 = UV_of(1)
ok("1 U_1 = 10, V_1 = 12", (U1, V1) == (10, 12), f"{U1}, {V1}")
ok("1 T_1(t) = (2t+1)(t-1)(t+2)/(t^4(t+1)^4) at t = 3, 7/2",
   all(T(1, t) == (2 * t + 1) * (t - 1) * (t + 2) / (t ** 4 * (t + 1) ** 4) for t in (Fr(3), Fr(7, 2))))
try:
    import mpmath as mp
    mp.mp.dps = 60
    F1_direct = mp.nsum(lambda t: (2 * t + 1) * (t - 1) * (t + 2) / (t ** 4 * (t + 1) ** 4), [1, mp.inf])
    F1_form = 10 * mp.zeta(3) - 12
    ok("1 NUMERICAL F_1 = 10 zeta(3) - 12 = direct sum (30 digits)", abs(F1_direct - F1_form) < mp.mpf(10) ** -30,
       mp.nstr(F1_direct - F1_form, 5))
    print(f"block 1: F_1 = 10 zeta(3) - 12 = {mp.nstr(F1_form, 12)}, direct sum = {mp.nstr(F1_direct, 12)}")
except ImportError:
    mp = None
    print("mpmath not available: numerical blocks skipped")
    fails.append("mpmath missing")

# ---------------------------------------------------------------- blocks 2, 3: partial fractions, (crude), symmetry
u, v = [Fr(1), Fr(5)], [Fr(0), Fr(6)]
for m in range(1, NMAX + 1):
    c = 34 * m ** 3 + 51 * m ** 2 + 27 * m + 5
    u.append((c * u[m] - m ** 3 * u[m - 1]) / (m + 1) ** 3)
    v.append((c * v[m] - m ** 3 * v[m - 1]) / (m + 1) ** 3)

for n in range(1, NMAX + 1):
    A = T_cache.setdefault(n, principal_parts(n))
    D = lcm_upto(n)
    if n <= 12:
        t0 = Fr(15, 2)
        ok("2 (pf) holds at t = 15/2 (n <= 12)",
           sum(A[s][j] / (t0 + j) ** s for s in (1, 2, 3, 4) for j in range(n + 1)) == T(n, t0), f"n={n}")
    if n % 2 == 0:
        ok("2 A_{4,n/2} = 0 for n even", A[4][n // 2] == 0, f"n={n}")
    for s in (1, 2, 3, 4):
        for j in range(n + 1):
            ok("2 (crude) D_n^(4-s) A_{s,j} in Z", (D ** (4 - s) * A[s][j]).denominator == 1, f"n={n} s={s} j={j}")
            ok("2 (sym) A_{s,n-j} = (-1)^(s+1) A_{s,j}", A[s][n - j] == (-1) ** (s + 1) * A[s][j], f"n={n} s={s} j={j}")
    for s in (1, 2, 4):
        ok("2 sum_j A_{s,j} = 0 for s = 1, 2, 4", sum(A[s]) == 0, f"n={n} s={s}")
    U, V = UV_of(n)
    ok("2 (initial) D_n U_n, D_n^4 V_n in Z", (D * U).denominator == 1 and (D ** 4 * V).denominator == 1, f"n={n}")
    ok("3 cross-check (not used in the proof): U_n = 2u_n, V_n = 2v_n", U == 2 * u[n] and V == 2 * v[n], f"n={n}")
print(f"blocks 2-3: n = 1..{NMAX}")

# ---------------------------------------------------------------- block 4: C_d
for b in range(0, NMAX + 1):
    Ab = T_cache.setdefault(b, principal_parts(b)) if b >= 1 else None
    Cs = [C_formula(b, d) for d in range(b + 1)]
    for d in range(b + 1):
        ok("4 (C) = (Cfact) = (constant) middle expression", Cs[d] == C_fact(b, d) == C_product(b, d), f"b={b} d={d}")
        if Ab is not None:
            ok("4 C_d = coefficient of (t+d)^-4 in T_b (b >= 1)", Ab[4][d] == Cs[d], f"b={b} d={d}")
        ok("4 C_{b-d} = -C_d", Cs[b - d] == -Cs[d], f"b={b} d={d}")
    ok("4 sum_d C_d = 0", sum(Cs) == 0, f"b={b}")
print(f"block 4: b = 0..{NMAX}")

# ---------------------------------------------------------------- block 5: congruence and saving
npairs = 0
for n in range(1, NMAX + 1):
    A = T_cache[n]
    U, V = UV_of(n)
    for p in primes_upto(n):
        if p * p <= 2 * n:
            continue
        npairs += 1
        a, b = divmod(n, p)
        B = G_cache.setdefault(a, principal_parts(a, very=False))
        Cs = [C_formula(b, d) for d in range(b + 1)]
        for j in range(n + 1):
            c, d = divmod(j, p)
            for s in (1, 2, 3, 4):
                lhs = p ** (4 - s) * A[s][j]
                rhs = Cs[d] * B[s][c] if d <= b else Fr(0)
                ok("5 p^(4-s) A_{s,j} in A (p-integral)", lhs == 0 or vp(lhs, p) >= 0, f"n={n} p={p} j={j} s={s}")
                ok("5 (coeff) p^(4-s) A_{s,cp+d} = C_d B_{s,c} (d <= b), 0 (d > b) mod p", zero_mod_p(lhs - rhs, p),
                   f"n={n} p={p} j={j} s={s}")
                ok("5 (harmonic) p^s H_j^(s) = H_c^(s) mod p", zero_mod_p(p ** s * harm(j, s) - harm(c, s), p),
                   f"n={n} p={p} j={j} s={s}")
        ok("5 (saving) v_p(U_n) >= 0", U == 0 or vp(U, p) >= 0, f"n={n} p={p}")
        ok("5 (saving) v_p(V_n) >= -3", V == 0 or vp(V, p) >= -3, f"n={n} p={p}")
print(f"block 5: n = 1..{NMAX}, {npairs} pairs (n, p) with p prime, sqrt(2n) < p <= n")

# ---------------------------------------------------------------- block 6: corrected denominators, E_n
for n in range(1, NMAX + 1):
    U, V = UV_of(n)
    D, E = lcm_upto(n), E_of(n)
    ok("6 (finalarith) E_n U_n in Z, E_n D_n^3 V_n in Z", (E * U).denominator == 1 and (E * D ** 3 * V).denominator == 1,
       f"n={n}")
    ok("6 (E) E_n <= n^sqrt(2n)", log(E) <= sqrt(2 * n) * log(n) + 1e-12, f"n={n} E={E}")
NE = 1000
ok(f"6 (E) E_n <= n^sqrt(2n) for n <= {NE}", all(log(E_of(n)) <= sqrt(2 * n) * log(n) + 1e-12 for n in range(1, NE + 1)))
ok("6 E_1, E_2, E_8, E_12 = 1, 2, 24, 72", [E_of(n) for n in (1, 2, 8, 12)] == [1, 2, 24, 72])
ok("6 lcm(1..n) for n = 1, 4, 6, 10 = 1, 12, 60, 2520", [lcm_upto(n) for n in (1, 4, 6, 10)] == [1, 12, 60, 2520])
ok("6 D_n < 3^n for n <= 1000 (Hanson's bound, numerically)", all(lcm_upto(n) < 3 ** n for n in range(1, NE + 1)))
print(f"block 6: n = 1..{NMAX}; E_n <= n^sqrt(2n) and D_n < 3^n also for n <= {NE}")

# ---------------------------------------------------------------- block 7: worked examples
A7 = T_cache[7]
ok("7 n=7, p=5: C = (12, 0, -12)", [C_formula(2, d) for d in range(3)] == [12, 0, -12])
B1 = G_cache.setdefault(1, principal_parts(1, very=False))
ok("7 B_{.,0} = (46,-23,9,-2), B_{.,1} = (-46,-23,-9,-2)",
   [B1[s][0] for s in (1, 2, 3, 4)] == [46, -23, 9, -2] and [B1[s][1] for s in (1, 2, 3, 4)] == [-46, -23, -9, -2])
j0 = [5 ** (4 - s) * A7[s][0] for s in (1, 2, 3, 4)]
ok("7 (p^3 A_{1,0}, p^2 A_{2,0}, p A_{3,0}, A_{4,0}) = (137423622623/144, -2816395048/63, 4331479/3, -24024)",
   j0 == [Fr(137423622623, 144), Fr(-2816395048, 63), Fr(4331479, 3), Fr(-24024)], str(j0))


def res5(q):
    return (q.numerator * pow(q.denominator, -1, 5)) % 5


row = ["".join(str(res5(5 ** (4 - s) * A7[s][j])) for s in (1, 2, 3, 4)) for j in range(8)]
ok("7 residue row 2431 0000 3124 0000 0000 3421 0000 2134", row == "2431 0000 3124 0000 0000 3421 0000 2134".split(),
   " ".join(row))
ok("7 C_0 B_{.,0} = (552,-276,108,-24) = (2,4,3,1) mod 5",
   [12 * B1[s][0] for s in (1, 2, 3, 4)] == [552, -276, 108, -24] and [res5(Fr(12 * B1[s][0])) for s in (1, 2, 3, 4)] == [2, 4, 3, 1])
U7, V7 = UV_of(7)
ok("7 U_7 = 1168614730, V_7 = 963652602684713/686000, 686000 = 2^4 5^3 7^3",
   U7 == 1168614730 and V7 == Fr(963652602684713, 686000) and V7.denominator == 686000 == 2 ** 4 * 5 ** 3 * 7 ** 3)
A5 = T_cache[5]
ok("7 n=5, p=5: all p^(4-s) A_{s,j} = 0 mod 5", all(zero_mod_p(5 ** (4 - s) * A5[s][j], 5) for s in (1, 2, 3, 4) for j in range(6)))
print("block 7: n = 7, p = 5 and n = 5, p = 5; residue row", " ".join(row))

# ---------------------------------------------------------------- blocks 8, 9: numerical
ok("8 27 rho < 1 exactly: 27 rho = 459 - 324 sqrt2 < 1 <=> 2*162^2 = 52488 > 52441 = 229^2",
   2 * 162 ** 2 == 52488 > 52441 == 229 ** 2 and 27 * 17 == 459 and 27 * 12 == 324 and 324 * 229 == 458 * 162)
if mp is not None:
    mp.mp.dps = 400  # F_n = U_n zeta(3) - V_n cancels about 1.5 n digits
    z3 = mp.zeta(3)
    rho = (mp.sqrt(2) - 1) ** 4
    ok("8 NUMERICAL rho = 17 - 12 sqrt2", abs(rho - (17 - 12 * mp.sqrt(2))) < mp.mpf(10) ** -50)
    for n in range(1, NMAX + 1):
        U, V = UV_of(n)
        F = mp.mpf(U.numerator) / U.denominator * z3 - mp.mpf(V.numerator) / V.denominator
        ok("8 NUMERICAL 0 < F_n < 20 (n+1)^4 rho^n", 0 < F < 20 * (n + 1) ** 4 * rho ** n, f"n={n} F={mp.nstr(F, 6)}")
    print(f"block 8: 27 rho = {mp.nstr(27 * rho, 10)}; Ball's bound checked for n = 1..{NMAX}; "
          f"F_{NMAX} = {mp.nstr(F, 6)} < {mp.nstr(20 * (NMAX + 1) ** 4 * rho ** NMAX, 6)}")
    phi = mp.digamma(1) - mp.digamma(mp.mpf(2) / 3) - mp.mpf(1) / 2
    need = 4 + 4 * mp.log(mp.sqrt(2) - 1)
    Nn = 10 ** 5
    sv = bytearray([1]) * (Nn + 1)
    sv[0] = sv[1] = 0
    for i in range(2, isqrt(Nn) + 1):
        if sv[i]:
            sv[i * i::i] = bytearray(len(sv[i * i::i]))
    S = sum(log(p) for p in range(isqrt(Nn) + 1, Nn + 1) if sv[p] and 3 * (Nn % p) >= 2 * p) / Nn
    ok("9 NUMERICAL psi(1) - psi(2/3) - 1/2 = 0.241 (to 3 digits)", abs(phi - mp.mpf("0.24102")) < mp.mpf("0.00001"), mp.nstr(phi, 8))
    ok("9 NUMERICAL prime sum (1/N) sum_{sqrt N < p <= N, {N/p} >= 2/3} log p near 0.241 (N = 10^5)", abs(S - 0.241) < 0.002, f"{S:.4f}")
    ok("9 NUMERICAL needed gain 4 + 4 log(sqrt2 - 1) = 0.4745", abs(need - mp.mpf("0.4745")) < mp.mpf("0.0001"), mp.nstr(need, 8))
    ok("9 NUMERICAL e^4 rho > 1 (coefficientwise bounds D_n^4 insufficient)", mp.e ** 4 * rho > 1)
    ok("9 NUMERICAL e^(4 - 0.241) rho > 1 (termwise large-prime gain insufficient)", mp.e ** (4 - phi) * rho > 1)
    ok("9 NUMERICAL e^3 rho < 1 (saving at every large prime suffices)", mp.e ** 3 * rho < 1)
    print(f"block 9: psi(1)-psi(2/3)-1/2 = {mp.nstr(phi, 6)}; prime sum (N = 10^5) = {S:.4f}; "
          f"needed 4+4log(sqrt2-1) = {mp.nstr(need, 6)}; e^4 rho = {mp.nstr(mp.e ** 4 * rho, 5)}; "
          f"e^(4-0.241) rho = {mp.nstr(mp.e ** (4 - phi) * rho, 5)}; e^3 rho = {mp.nstr(mp.e ** 3 * rho, 5)}")

# ---------------------------------------------------------------- summary
sharpU = all(UV_of(n)[0].denominator == 1 for n in range(1, NMAX + 1))
sharpV = all((lcm_upto(n) ** 3 * UV_of(n)[1]).denominator == 1 for n in range(1, NMAX + 1))
print(f"information (not claimed, not used): U_n in Z for all n <= {NMAX}: {sharpU}; D_n^3 V_n in Z: {sharpV}")
print()
for label in sorted(counts):
    bad = sum(1 for f in fails if f.startswith(label + ":"))
    print(f"{'ok  ' if not bad else 'FAIL'} {label}: {counts[label] - bad}/{counts[label]}")
for f in fails[:20]:
    print("FAILED", f)
print("ALL CHECKS PASSED" if not fails else f"FAILURES: {len(fails)}")
sys.exit(0 if not fails else 1)
