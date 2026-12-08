"""Exact check of every displayed statement of the report section "A Lucas congruence for the
rational parts v_n" (sec:lucas).  Pure Python, fractions only.  Run:
    cd compute && uv run python ../zeta3/check/research/check_lucas_section.py
What is checked, and the range (printed again at the end):
 [def]   u_n, v_n from Apery's recurrence agree with the definitions (Lemma 2) for n <= 30;
         the form v_n = sum_j [alpha_j^2 H_j^(3) + alpha_j beta_j H_j^(2)].
 [fact]  factorisation lemma: kappa, lambda in Z_(p), kappa = (-1)^d a_d(b) [d<=b] mod p,
         for p in {2,3,5,7,11}, n < min(p^3, 160), all j <= n.
 [thm]   p^{3k} v_n = u_b p^{3k-3} v_{floor(n/p)} = prod u_{n_i} v_{n_k} (mod p),
         all primes p <= NMAX, p <= n <= NMAX (NMAX = 600).
 [cons]  (a) valuation criterion against the true denominators; (b) v_p(v_{p^k}) = -3k, p >= 5;
         (c) d_n^3 v_n even (n>=2), divisible by 3 (n>=3), den(v_n) = d_n^3 only at n = 1;
         (d) convergents, one digit.
 [gess]  u_n = u_a u_b (mod p), same range as [thm].
 [short] primes < 100 dividing no u_b, b < p.
 [table] p^3 V(n,m) = U(b,b') V(a,a') (mod p), p in {2,3,5,7}, n, m < p^2 (p = 2 included).
 [zeta2] p^2 r_n = u*_b r_a (mod p), primes p < 40, p <= n <= min(p^2-1, 60).
 [super] p^3 v_{pm} = v_m (mod p^3), 1 <= m < p, primes p <= 23.
 [ex]    the numerical examples printed in the section.
"""
from fractions import Fraction as Fr
from math import comb, gcd
import sys

NMAX = 600
def primes_upto(N):
    return [q for q in range(2, N + 1) if all(q % r for r in range(2, int(q ** .5) + 1))]
def vp(x, p):
    x = Fr(x)
    if x == 0: return 10 ** 9
    e = 0; n, d = x.numerator, x.denominator
    while n % p == 0: n //= p; e += 1
    while d % p == 0: d //= p; e -= 1
    return e
def res(x, p, k=1):
    """residue of x in Z_(p) modulo p^k (asserts p-integrality)"""
    x = Fr(x); assert x.denominator % p, ("not p-integral", x, p)
    m = p ** k
    return x.numerator * pow(x.denominator, -1, m) % m
def a(n, k): return comb(n, k) * comb(n + k, k)
def al(n, k): return (-1) ** k * a(n, k)
def H(m, s): return sum(Fr(1, i ** s) for i in range(1, m + 1))
def beta(n, j):
    if j <= n: return sum(Fr(al(n, l), l - j) for l in range(n + 1) if l != j)
    return sum(Fr(al(n, l), l - j) for l in range(n + 1))          # = rho_n(-j)
def v_def(n):
    return sum(al(n, j) ** 2 * H(j, 3) + al(n, j) * beta(n, j) * H(j, 2) for j in range(n + 1))
def v_lemma2(n):   # Lemma 2(ii) literally
    s = sum(a(n, k) ** 2 * H(k, 3) for k in range(n + 1))
    s += sum(Fr((-1) ** (k + l) * a(n, k) * a(n, l), l - k) * H(k, 2)
             for k in range(n + 1) for l in range(n + 1) if k != l)
    return s
fails = 0
def check(cond, msg):
    global fails
    if not cond:
        fails += 1; print("FAIL", msg)

# sequences by recurrence
u = [1, 5]; v = [Fr(0), Fr(6)]
for n in range(1, NMAX + 1):
    c = 34 * n ** 3 + 51 * n ** 2 + 27 * n + 5
    u.append((c * u[n] - n ** 3 * u[n - 1]) // (n + 1) ** 3)
    assert (c * u[n] - n ** 3 * u[n - 1]) % (n + 1) ** 3 == 0
    v.append((c * v[n] - n ** 3 * v[n - 1]) / (n + 1) ** 3)
cnt = 0
for n in range(0, 31):
    check(u[n] == sum(a(n, k) ** 2 for k in range(n + 1)), ("u", n))
    check(v[n] == v_def(n) == v_lemma2(n), ("v", n)); cnt += 1
print(f"[def] u_n, v_n: recurrence = Lemma 2 = alpha/beta form, n <= 30: {cnt} values; v1,v2,v3 =", v[1], v[2], v[3])

# [fact]
cnt = 0
for p in (2, 3, 5, 7, 11):
    for n in range(0, min(p ** 3, 160)):
        aa, b = divmod(n, p)
        for j in range(n + 1):
            c, d = divmod(j, p)
            kap = Fr(al(n, j), al(aa, c))
            lam = (p * beta(n, j) - kap * beta(aa, c)) / (p * al(aa, c))
            check(kap.denominator % p != 0 and lam.denominator % p != 0, ("fact integrality", p, n, j))
            target = ((-1) ** d * a(b, d)) % p if d <= b else 0
            check(res(kap, p) == target, ("fact kappa", p, n, j)); cnt += 1
print(f"[fact] factorisation lemma, p in 2,3,5,7,11, n < min(p^3,160): {cnt} pairs (n,j)")

# [thm], [gess]
P = primes_upto(NMAX)
def digits(n, p):
    ds = []
    while n: ds.append(n % p); n //= p
    return ds
cnt = cnt1 = 0
for p in P:
    for n in range(p, NMAX + 1):
        ds = digits(n, p); k = len(ds) - 1; aa, b = divmod(n, p)
        lhs = res(p ** (3 * k) * v[n], p)
        mid = u[b] * res(p ** (3 * k - 3) * v[aa], p) % p
        prod = res(v[ds[-1]], p)
        for x in ds[:-1]: prod = prod * u[x] % p
        check(lhs == mid == prod, ("thm", p, n)); cnt += 1
        if k == 1: cnt1 += 1
        gp = 1
        for x in ds: gp = gp * u[x] % p
        check(u[n] % p == gp, ("gessel", p, n))
print(f"[thm] digit congruence, all primes p <= {NMAX}, p <= n <= {NMAX}: {cnt} pairs (n,p), of which {cnt1} with one step (n < p^2); [gess] same range")

# [cons]
def dn(n):
    L = 1
    for i in range(1, n + 1): L = L * i // gcd(L, i)
    return L
cnt = 0
for p in P:
    for n in range(p, NMAX + 1):
        ds = digits(n, p); k = len(ds) - 1
        t = v[ds[-1]].numerator
        for x in ds[:-1]: t *= u[x]
        check(vp(v[n], p) >= -3 * k, ("cons a ineq", p, n))
        check((vp(v[n], p) == -3 * k) == (t % p != 0), ("cons a", p, n)); cnt += 1
print(f"[cons a] valuation criterion vs true denominators: {cnt} pairs (n,p), p <= n <= {NMAX}")
cnt = 0
for p in P:
    if p < 5: continue
    k = 1
    while p ** k <= NMAX:
        check(vp(v[p ** k], p) == -3 * k, ("cons b", p, k)); cnt += 1; k += 1
print(f"[cons b] v_p(v_(p^k)) = -3k, p >= 5, p^k <= {NMAX}: {cnt} cases")
exact = []
L = 1
for n in range(1, NMAX + 1):
    L = L * n // gcd(L, n)
    x = L ** 3 * v[n]
    check(x.denominator == 1, ("d_n^3 v_n integer", n))
    if n >= 2: check(x.numerator % 2 == 0, ("cons c even", n))
    if n >= 3: check(x.numerator % 3 == 0, ("cons c three", n))
    if v[n].denominator == L ** 3: exact.append(n)
print(f"[cons c] d_n^3 v_n even for 2 <= n <= {NMAX}, divisible by 3 for 3 <= n <= {NMAX}; den(v_n) = d_n^3 exactly for n in {exact}; d_2^3 v_2 = {8*v[2]}, d_3^3 v_3 = {216*v[3]}")
cnt = 0
for p in P:
    for n in range(p, min(p * p, NMAX + 1)):
        aa, b = divmod(n, p)
        if u[aa] % p == 0 or u[b] % p == 0: continue
        check(res(p ** 3 * v[n] / u[n], p) == res(v[aa] / u[aa], p), ("cons d", p, n)); cnt += 1
print(f"[cons d] p^3 v_n/u_n = v_a/u_a when p does not divide u_a u_b: {cnt} pairs, n < p^2, n <= {NMAX}")
cnt = 0
for p in P:
    for n in range(p, NMAX + 1):
        ds = digits(n, p); k = len(ds) - 1
        if any(u[x] % p == 0 for x in ds): continue
        check(res(p ** (3 * k) * v[n] / u[n], p) == res(v[ds[-1]] / u[ds[-1]], p), ("cons d digits", p, n)); cnt += 1
print(f"[cons d] digit form p^(3k) v_n/u_n = v_(n_k)/u_(n_k) when p divides no u_(n_i): {cnt} pairs, p <= n <= {NMAX}")

# [short]
good = [p for p in primes_upto(100) if all(u[b] % p for b in range(p))]
bad = [p for p in primes_upto(100) if p not in good]
print("[short] primes < 100 dividing no u_b (b < p):", good)
print("[short] the other primes < 100:", bad)
# the three-line argument for a good prime, checked directly: one digit
cnt = 0
for p in good:
    for n in range(p, min(p * p, NMAX + 1)):
        aa, b = divmod(n, p)
        s = sum(Fr(6 * p ** 3, k ** 3 * u[k] * u[k - 1]) for k in range(1, n + 1))
        check(v[n] * p ** 3 == u[n] * s, ("wronskian series", n))
        for k in range(1, n + 1):
            check(u[k] % p != 0, ("unit", p, k))
        cnt += 1
        if cnt > 400: break
print(f"[short] v_n = 6 u_n sum 1/(k^3 u_k u_(k-1)) and p does not divide u_k (k <= n) on {cnt} pairs")
# p = 5: number of non-integral summands
c5 = sum(1 for n in range(5, 25) for k in range(1, n + 1)
         if Fr(125 * 6 * u[n], k ** 3 * u[k] * u[k - 1]).denominator % 5 == 0)
print("[short] p = 5, 5 <= n < 25: summands 125*6u_n/(k^3 u_k u_(k-1)) not 5-integral:", c5)

# [table]
def g_and_gprime(n, j):
    """value and derivative at t = -j of (t+j) rho_n(t)"""
    if j <= n: return Fr(al(n, j)), beta(n, j)
    return Fr(0), beta(n, j)
def UV(n, m):
    U = sum(a(n, k) * a(m, k) for k in range(min(n, m) + 1))
    V = Fr(0)
    for j in range(max(n, m) + 1):
        gn, dgn = g_and_gprime(n, j); gm, dgm = g_and_gprime(m, j)
        V += gn * gm * H(j, 3) + Fr(1, 2) * (gn * dgm + gm * dgn) * H(j, 2)
    return U, V
# independent test that V(n,m) is the rational part of Val[rho_n rho_m] = -1/2 sum_{t>=1} (rho_n rho_m)'(t)
# (the report's table, off the diagonal as well): numerical derivative of the exact product
def rho(n, t):
    x = Fr(1)
    for r in range(1, n + 1): x *= Fr(r - t, t + r)
    return x / t
zeta3 = 1.2020569031595942
hh = Fr(1, 10 ** 6); maxerr = 0.0
for (n, m) in ((1, 0), (2, 1), (3, 1), (2, 4), (5, 2)):
    U, V = UV(n, m)
    val = 0.0
    for t in range(1, 2001):
        q = (rho(n, t + hh) * rho(m, t + hh) - rho(n, t - hh) * rho(m, t - hh)) / (2 * hh)
        val += -0.5 * float(q)
    err = abs(val - (U * zeta3 - float(V))); maxerr = max(maxerr, err)
    check(err < 1e-5, ("V(n,m) is not the rational part of Val", n, m, err))
print(f"[table] V(n,m) = rational part of Val[rho_n rho_m] off the diagonal, 5 pairs, numerically: max error {maxerr:.1e}")
for n in range(0, 12):
    check(UV(n, n) == (u[n], v[n]), ("V(n,n)", n))
cnt = 0
for p in (2, 3, 5, 7):
    tab = {(n, m): UV(n, m) for n in range(p * p) for m in range(n + 1)}
    for (n, m), (U, V) in tab.items():
        aa, b = divmod(n, p); a2, b2 = divmod(m, p)
        Ub = tab[(max(b, b2), min(b, b2))][0]; Va = tab[(max(aa, a2), min(aa, a2))][1]
        ok = (p ** 3 * V).denominator % p != 0 and res(p ** 3 * V, p) == Ub * res(Va, p) % p
        check(ok, ("table", p, n, m)); cnt += 1
print(f"[table] p^3 V(n,m) = U(b,b') V(a,a') mod p, p in 2,3,5,7, m <= n < p^2: {cnt} cases (V(n,n) = v_n checked n < 12)")

# [zeta2]
def gam(n, j):
    return sum(Fr((-1) ** l * comb(n, l), l - j) for l in range(n + 1) if l != j)
def ustar(n): return sum(a(n, k) * comb(n, k) for k in range(n + 1))
def r_def(n):
    s = Fr(0)
    for j in range(n + 1):
        A = a(n, j) * comb(n, j)
        B = al(n, j) * gam(n, j) + (-1) ** j * comb(n, j) * beta(n, j)
        s += A * H(j, 2) + B * H(j, 1)
    return s
R = [r_def(n) for n in range(61)]
check(R[1] == 5 and R[2] == Fr(125, 4), "r_1, r_2")
cnt = 0
for p in primes_upto(40):
    for n in range(p, min(p * p, 61)):
        aa, b = divmod(n, p)
        check(res(p * p * R[n], p) == ustar(b) * res(R[aa], p) % p, ("zeta2", p, n)); cnt += 1
print(f"[zeta2] p^2 r_n = u*_b r_a mod p, primes p < 40, p <= n <= min(p^2-1, 60): {cnt} cases; r_1, r_2 = {R[1]}, {R[2]}")

# [super]
cnt = 0; sharp = 0
for p in primes_upto(23):
    for m in range(1, p):
        if p * m > NMAX: break
        x = p ** 3 * v[p * m] - v[m]
        check(vp(x, p) >= 3, ("super", p, m)); cnt += 1
        if vp(x, p) == 3: sharp += 1
print(f"[super] p^3 v_(pm) = v_m mod p^3, 1 <= m < p, p <= 23: {cnt} cases ({sharp} with valuation exactly 3)")

# [ex]
print("[ex] p=5, n=7: 125 v_7 =", 125 * v[7], "residue", res(125 * v[7], 5), "; u_2 v_1 =", u[2] * v[1], "residue", u[2] * v[1] % 5)
print("[ex] p=2, n=6 (a=3 >= p): 8 v_6 =", 8 * v[6], " 2-adic valuation", vp(8 * v[6], 2), "; 2^6 v_6 residue", res(64 * v[6], 2), "= u_0 u_1 v_1 mod 2 =", u[0] * u[1] * 6 % 2)
print("[ex] p=5: u_1 =", u[1], "; n=6=1*5+1: v_5(v_6) =", vp(v[6], 5), " (criterion: 5 | u_1)")
print("[ex] p=13: num v_2 = 351 = 27*13; v_13(v_26) =", vp(v[26], 13))
print("FAILURES:", fails)
sys.exit(1 if fails else 0)
