"""Tables for the zeta(2) and log 2 analogues: the two readings, exactly and numerically.

Run: cd compute && uv run python ../zeta3/work/transfer-zeta2/tables.py
zeta(2):  f(n,m) = Pol[rho_n sigma_m] = sum_k a_k(n) C(m,k)   (double-pole coefficients)
          V(n,m) = Val[rho_n sigma_m] = sum_{t>=1} rho_n(t) sigma_m(t) = f(n,m) zeta(2) - r(n,m)
          r(n,m) computed exactly from partial fractions; V also summed numerically (mpmath nsum).
log 2:    l(n)  = sum_k a_k(n);  Lam(n) = sum_{t>=1} (-1)^(t-1) rho_n(t) = l(n) log 2 - s(n).
Ranges: tables for 0 <= n, m <= 8; recurrences checked exactly for n <= 8 (and n <= 30 for the
integer sequences); numerical agreement to 30 digits for n, m <= 6.
"""
import sys
from fractions import Fraction as Fr
from math import comb, factorial, lcm
from functools import reduce
import mpmath as mp

mp.mp.dps = 40
FAILED = []
Z2, L2 = mp.zeta(2), mp.log(2)


def check(label, cond):
    print(('ok    ' if cond else 'FAIL  ') + label)
    if not cond:
        FAILED.append(label)


def a(n, k):
    return comb(n, k) * comb(n + k, k)


def H(k, s=1):
    return sum(Fr(1, j**s) for j in range(1, k + 1))


def pf(n, m):
    """Partial fractions of rho_n sigma_m: dict k -> (A_k, B_k), coeffs of 1/(t+k)^2, 1/(t+k)."""
    # rho_n = sum (-1)^k a_k(n)/(t+k), sigma_m = sum (-1)^k C(m,k)/(t+k)
    P = {k: (-1)**k * a(n, k) for k in range(n + 1)}
    Q = {k: (-1)**k * comb(m, k) for k in range(m + 1)}
    A, B = {}, {}
    for k, p in P.items():
        for l, q in Q.items():
            if k == l:
                A[k] = A.get(k, 0) + p * q
            else:  # 1/((t+k)(t+l)) = [1/(t+k) - 1/(t+l)]/(l-k)
                B[k] = B.get(k, 0) + Fr(p * q, l - k)
                B[l] = B.get(l, 0) - Fr(p * q, l - k)
    return A, B


def f(n, m):
    return sum(a(n, k) * comb(m, k) for k in range(min(n, m) + 1))


def r(n, m):
    """V(n,m) = f(n,m) zeta(2) - r(n,m)."""
    A, B = pf(n, m)
    assert sum(B.values()) == 0
    # sum_t A/(t+k)^2 = A(zeta2 - H_k^(2));  sum_t sum_k B_k/(t+k) = -sum_k B_k H_k  (sum B_k = 0)
    return sum(Fr(Ak) * H(k, 2) for k, Ak in A.items()) + sum(Bk * H(k) for k, Bk in B.items())


def V(n, m):
    return f(n, m) * Z2 - mp.mpf(r(n, m).numerator) / r(n, m).denominator


def rho_num(n, t):
    v = mp.mpf(1) / t
    for j in range(1, n + 1):
        v *= mp.mpf(j - t) / (t + j)
    return v


def sig_num(m, t):
    v = mp.mpf(factorial(m))
    for j in range(0, m + 1):
        v /= (t + j)
    return v


# ---- zeta(2): the integers ----
print("f(n,m) = Pol[rho_n sigma_m], 0 <= n,m <= 6 (rows n):")
for n in range(7):
    print("   ", [f(n, m) for m in range(7)])
b = [f(n, n) for n in range(31)]
print("diagonal b_n:", b[:8])
check("b_0..b_4 = 1, 3, 19, 147, 1251", b[:5] == [1, 3, 19, 147, 1251])

# numerical agreement of the exact formula with direct summation
err = 0
for n in range(0, 7):
    for m in range(0, 7):
        # sum the first 60 terms exactly-ish, the tail by nsum (Euler-Maclaurin / Richardson)
        head = mp.fsum(rho_num(n, t) * sig_num(m, t) for t in range(1, 61))
        tail = mp.nsum(lambda t: rho_num(n, t) * sig_num(m, t), [61, mp.inf])
        err = max(err, abs(head + tail - V(n, m)))
print("      max |direct - formula| =", mp.nstr(err, 3))
check("V(n,m) = f(n,m) zeta(2) - r(n,m) agrees with direct summation to 1e-25, n,m <= 6", err < mp.mpf(10)**-25)

# denominators of r(n,m): d_max(n,m)^2
ok = True
for n in range(0, 9):
    for m in range(0, 9):
        d = reduce(lcm, range(1, max(n, m, 1) + 1))
        ok &= (r(n, m) * d * d).denominator == 1
check("d_max(n,m)^2 r(n,m) is an integer, n,m <= 8", ok)

# ---- the relations, for f and for V (exact on both parts) ----
def rel_row(F, n, m):
    return (n + 1)**2 * F(n + 1, m) - (2 * n + 1) * (2 * m + 1) * F(n, m) - n**2 * F(n - 1, m)


ok_f = all(rel_row(f, n, m) == 0 for n in range(1, 9) for m in range(0, 9))
ok_r = all(rel_row(r, n, m) == 0 for n in range(1, 9) for m in range(0, 9))
check("ROW2 for f: (n+1)^2 f(n+1,m) = (2n+1)(2m+1) f(n,m) + n^2 f(n-1,m), n = 1..8, m = 0..8", ok_f)
check("ROW2 for r (hence for V), same range", ok_r)
ok0 = all(f(1, m) - (2 * m + 1) * f(0, m) == 0 for m in range(9))
ok0v = all(abs(V(1, m) - (2 * m + 1) * V(0, m) + 2) < mp.mpf(10)**-30 for m in range(9))
check("n = 0: f(1,m) = (2m+1) f(0,m), but V(1,m) - (2m+1) V(0,m) = -2 (boundary -S(0) = -1, times 2)", ok0 and ok0v)

okT = all(f(n, n) + f(n + 1, n) == 2 * f(n, n + 1) and r(n, n) + r(n + 1, n) == 2 * r(n, n + 1)
          for n in range(0, 12))
check("(T): f(n,n) + f(n+1,n) = 2 f(n,n+1), and the same for r, n = 0..11", okT)
ok5 = all(2 * F(n + 1, n + 1) - F(n, n) == 5 * F(n + 1, n) for F in (f, r) for n in range(0, 12))
check("(FIVE): 2 F(n+1,n+1) - F(n,n) = 5 F(n+1,n) for F = f and F = r, n = 0..11", ok5)

# ---- the diagonal recurrence ----
def apery2(y, n):
    return (n + 1)**2 * y[n + 1] - (11 * n * n + 11 * n + 3) * y[n] - n * n * y[n - 1]


check("b_n satisfies (n+1)^2 y_{n+1} = (11n^2+11n+3) y_n + n^2 y_{n-1}, n = 1..29",
      all(apery2(b, n) == 0 for n in range(1, 30)))
rr = [r(n, n) for n in range(13)]
print("diagonal r_n (so z_n = b_n zeta(2) - r_n):", [str(x) for x in rr[:5]])
check("r_n satisfies the same recurrence, n = 1..11", all(apery2(rr, n) == 0 for n in range(1, 12)))
# independent check against Apery's formula for the zeta(2) numerators (van der Poorten 1979, Sect. 4):
# a_n = sum_k C(n,k)^2 C(n+k,k) c_{n,k},
# c_{n,k} = 2 sum_{j=1}^n (-1)^(j-1)/j^2 + sum_{j=1}^k (-1)^(n+j-1)/(j^2 C(n,j) C(n+j,j))
def apery_num(n):
    tot = Fr(0)
    for k in range(n + 1):
        c = 2 * sum(Fr((-1)**(j - 1), j * j) for j in range(1, n + 1))
        c += sum(Fr((-1)**(n + j - 1), j * j * comb(n, j) * comb(n + j, j)) for j in range(1, k + 1))
        tot += comb(n, k)**2 * comb(n + k, k) * c
    return tot
check("r_n equals Apery's a_n (formula quoted from memory, see notes), n = 0..12",
      all(rr[n] == apery_num(n) for n in range(13)))
check("r_1 = 5, r_2 = 125/4", rr[1] == 5 and rr[2] == Fr(125, 4))
z = [b[n] * Z2 - mp.mpf(rr[n].numerator) / rr[n].denominator for n in range(13)]
print("z_n = b_n zeta(2) - r_n, n = 0..8:", [mp.nstr(x, 6) for x in z[:9]])
print("ratios z_n/z_{n+1}:", [mp.nstr(z[n] / z[n + 1], 5) for n in range(1, 12)])
print("golden ratio^5 =", mp.nstr(((1 + mp.sqrt(5)) / 2)**5, 8))
# 6.3: z_1 = 3 zeta(2) - 5 by hand
check("z_1 = 3 zeta(2) - 5 = -0.0651...", abs(z[1] - (3 * Z2 - 5)) < mp.mpf(10)**-35)

# ---- log 2 ----
def l(n):
    return sum(a(n, k) for k in range(n + 1))


def s(n):
    # sum_{t>=1} (-1)^(t-1)/(t+k) = (-1)^k (log 2 - sum_{j<=k} (-1)^(j-1)/j)
    # Lam_n = sum_k (-1)^k a_k (-1)^k (log2 - h_k) = l(n) log 2 - sum_k a_k h_k
    return sum(a(n, k) * sum(Fr((-1)**(j - 1), j) for j in range(1, k + 1)) for k in range(n + 1))


ll = [l(n) for n in range(31)]
ss = [s(n) for n in range(13)]
print("log 2: l_n =", ll[:6], " s_n =", [str(x) for x in ss[:5]])
check("l_0..l_3 = 1, 3, 13, 63", ll[:4] == [1, 3, 13, 63])
lam = [ll[n] * L2 - mp.mpf(ss[n].numerator) / ss[n].denominator for n in range(13)]
err = 0
for n in range(0, 7):
    head = mp.fsum((-1)**(t - 1) * rho_num(n, t) for t in range(1, 61))   # t = 1..60
    tail = mp.nsum(lambda u: rho_num(n, 2 * u + 59) - rho_num(n, 2 * u + 60), [1, mp.inf])
    err = max(err, abs(head + tail - lam[n]))
print("      max |direct - formula| =", mp.nstr(err, 3))
check("Lam_n = sum (-1)^(t-1) rho_n(t) = l_n log2 - s_n agrees with direct summation to 1e-25, n <= 6",
      err < mp.mpf(10)**-25)
rec = lambda y, n: (n + 1) * y[n + 1] - 3 * (2 * n + 1) * y[n] + n * y[n - 1]
check("l_n satisfies (n+1)y_{n+1} = 3(2n+1)y_n - n y_{n-1}, n = 1..29", all(rec(ll, n) == 0 for n in range(1, 30)))
check("s_n satisfies it too, n = 1..11", all(rec(ss, n) == 0 for n in range(1, 12)))
check("n = 0: Lam_1 - 3 Lam_0 = -2 (boundary F(0) = rho_0(1) = 1, times -2)", abs(lam[1] - 3 * lam[0] + 2) < mp.mpf(10)**-30)
print("Lam_n, n = 0..6:", [mp.nstr(x, 6) for x in lam[:7]])

print("FAILED:", FAILED if FAILED else "none")
sys.exit(1 if FAILED else 0)
