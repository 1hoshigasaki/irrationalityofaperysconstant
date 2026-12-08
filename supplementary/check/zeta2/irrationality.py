"""Checks for the irrationality proof of zeta(2) built on Section 11.6 of the text.

Run:  cd compute && uv run python ../zeta3/work/zeta2-irrational/zeta2_check.py
Exact rational arithmetic (fractions) everywhere except where mpmath is named.
Prints the range checked for every statement.
"""
from fractions import Fraction as Fr
from math import comb, lcm
import mpmath as mp

mp.mp.dps = 250  # z_n = u_n zeta(2) - r_n cancels ~2n digits
Z2 = mp.zeta(2)
NMAX = 40


def a(n, k):
    return comb(n, k) * comb(n + k, k)


def H(k, s=1):
    return sum(Fr(1, j ** s) for j in range(1, k + 1))


def d(n):
    out = 1
    for j in range(1, n + 1):
        out = lcm(out, j)
    return out


def partial_fractions(n):
    """Double-pole coefficients A_k and simple-pole coefficients B_k of rho_n*sigma_n."""
    A = [a(n, k) * comb(n, k) for k in range(n + 1)]
    B = []
    for k in range(n + 1):
        s = Fr(0)
        for l in range(n + 1):
            if l != k:
                s += Fr((-1) ** (k + l) * (a(n, k) * comb(n, l) + a(n, l) * comb(n, k)), l - k)
        B.append(s)
    return A, B


def rho(n, t):
    num = Fr(1)
    for j in range(1, n + 1):
        num *= (j - t)
    den = Fr(1)
    for j in range(0, n + 1):
        den *= (t + j)
    return num / den


def sigma(n, t):
    den = 1
    for j in range(0, n + 1):
        den *= (t + j)
    return Fr(comb(n, n) * __import__("math").factorial(n), den)


def u_closed(n):
    return sum(comb(n, k) ** 2 * comb(n + k, k) for k in range(n + 1))


def r_formula(n):
    A, B = partial_fractions(n)
    return sum(A[k] * H(k, 2) for k in range(n + 1)) + sum(B[k] * H(k, 1) for k in range(n + 1))


print("=== (a) partial fractions and denominators ===")
# check the partial-fraction expansion at several rational points, n <= 8
ok = True
for n in range(0, 9):
    A, B = partial_fractions(n)
    for t in [Fr(1, 3), Fr(5, 2), Fr(7), Fr(-1, 2) - n]:
        lhs = rho(n, t) * sigma(n, t)
        rhs = sum(A[k] / (t + k) ** 2 + B[k] / (t + k) for k in range(n + 1))
        ok &= (lhs == rhs)
    ok &= (sum(B) == 0)
print("partial fractions of rho_n sigma_n = sum A_k/(t+k)^2 + B_k/(t+k), and sum B_k = 0, n=0..8:", ok)
ok = True
for n in range(0, 13):
    A, B = partial_fractions(n)
    for k in range(n + 1):
        ok &= ((d(n) * B[k]).denominator == 1)
print("d_n * B_k integer, n=0..12:", ok)

us = [u_closed(n) for n in range(NMAX + 1)]
print("u_0..u_6 =", us[:7])
rs = [r_formula(n) for n in range(0, 13)]
print("r_0..r_4 =", rs[:5])
print("r_1 == 5:", rs[1] == 5, "  r_2 == 125/4:", rs[2] == Fr(125, 4))
print("d_n^2 r_n integer, n=0..12:", all((d(n) ** 2 * rs[n]).denominator == 1 for n in range(13)))
print("d_n r_n integer? (is one factor enough) n=0..12:",
      [(d(n) * rs[n]).denominator == 1 for n in range(13)])
print("d_n^2 r_n for n=0..6:", [d(n) ** 2 * rs[n] for n in range(7)])

# Z_2(n,n) numerically: direct sum over t (mpmath nsum) vs u_n zeta(2) - r_n
print("Z_2(n,n) = u_n zeta(2) - r_n, compared with direct sum over t > n, n=0..8:")
for n in range(0, 9):
    f = lambda t, n=n: mp.mpf(1) * mp.fprod([(j - t) for j in range(1, n + 1)]) * mp.factorial(n) / mp.fprod([(t + j) for j in range(n + 1)]) ** 2
    direct = mp.nsum(f, [n + 1, mp.inf])
    viaformula = us[n] * Z2 - mp.mpf(rs[n].numerator) / rs[n].denominator
    print(f"  n={n}: direct={mp.nstr(direct, 15)}  formula={mp.nstr(viaformula, 15)}  diff={mp.nstr(direct - viaformula, 3)}")

print("=== recurrence (n+1)^2 y_{n+1} = (11n^2+11n+3) y_n + n^2 y_{n-1}, n=1..11 ===")
print("for u:", all((n + 1) ** 2 * us[n + 1] == (11 * n * n + 11 * n + 3) * us[n] + n * n * us[n - 1] for n in range(1, NMAX)), "(n=1..%d)" % (NMAX - 1))
print("for r:", all((n + 1) ** 2 * rs[n + 1] == (11 * n * n + 11 * n + 3) * rs[n] + n * n * rs[n - 1] for n in range(1, 12)), "(n=1..11)")

# extend r by the recurrence for larger n
r_all = [Fr(0), Fr(5)]
for n in range(1, NMAX):
    r_all.append(((11 * n * n + 11 * n + 3) * r_all[n] + n * n * r_all[n - 1]) / (n + 1) ** 2)
assert r_all[:13] == rs
z = [us[n] * Z2 - mp.mpf(r_all[n].numerator) / r_all[n].denominator for n in range(NMAX + 1)]

print("=== (b) crude bound and sign ===")
print("(-1)^n z_n > 0 and |z_n| < 1/n, n=1..30:",
      all(((-1) ** n * z[n] > 0) and abs(z[n]) < mp.mpf(1) / n for n in range(1, 31)))
print("z_0..z_5:", [mp.nstr(x, 8) for x in z[:6]])

print("=== (c) Wronskian ===")
W = [None] + [us[k] * (r_all[k - 1]) * 0 for k in range(1, NMAX + 1)]
# w_k = u_k z_{k-1} - u_{k-1} z_k = -(u_k r_{k-1} - u_{k-1} r_k)   (the zeta(2) parts cancel)
okw = True
for k in range(1, NMAX + 1):
    wk = -(us[k] * r_all[k - 1] - us[k - 1] * r_all[k])
    okw &= (k * k * wk == 5 * (-1) ** (k - 1))
print("k^2 w_k = 5(-1)^(k-1) exactly, k=1..%d:" % NMAX, okw)
print("w_1 = u_1 z_0 - u_0 z_1 =", mp.nstr(us[1] * z[0] - us[0] * z[1], 20))
# series: zeta(2) = 5 sum (-1)^(k-1)/(k^2 u_k u_{k-1}); partial sums equal r_n/u_n
ok = True
s = Fr(0)
for n in range(1, NMAX + 1):
    s += Fr(5 * (-1) ** (n - 1), n * n * us[n] * us[n - 1])
    ok &= (s == r_all[n] / us[n])
print("partial sums of 5 sum_{k<=n} (-1)^(k-1)/(k^2 u_k u_{k-1}) equal r_n/u_n exactly, n=1..%d:" % NMAX, ok)
print("first partial sums:", [str(r_all[n] / us[n]) for n in range(1, 5)])
print("  as decimals:", [mp.nstr(mp.mpf(r_all[n].numerator) / r_all[n].denominator / us[n], 15) for n in range(1, 6)], " zeta(2) =", mp.nstr(Z2, 15))
print("|z_n| < 5/(n u_n), n=1..%d:" % NMAX, all(abs(z[n]) < mp.mpf(5) / (n * us[n]) for n in range(1, NMAX + 1)))
print("ratio |z_n| n u_n / 5, n=1..8:", [mp.nstr(abs(z[n]) * n * us[n] / 5, 4) for n in range(1, 9)])

print("=== (d) growth ===")
print("u_n <= u_{n+1}, n=0..%d:" % (NMAX - 1), all(us[n] <= us[n + 1] for n in range(NMAX)))
print("ratios u_{n+1}/u_n, n=0..15:", [round(us[n + 1] / us[n], 3) for n in range(16)])
gold5 = ((1 + mp.sqrt(5)) / 2) ** 5
print("((1+sqrt5)/2)^5 =", mp.nstr(gold5, 8), "; u_40/u_39 =", mp.nstr(mp.mpf(us[40]) / us[39], 8))
print("first n with u_{n+1} >= 10 u_n for all later n<=%d:" % (NMAX - 1),
      min(m for m in range(NMAX) if all(us[n + 1] >= 10 * us[n] for n in range(m, NMAX))))
pol = lambda n: (11 * n * n + 11 * n + 3) - 10 * (n + 1) ** 2   # = n^2 - 9n - 7
print("n^2 - 9n - 7 at n=9,10:", pol(9), pol(10), "; identity check:", all(pol(n) == n * n - 9 * n - 7 for n in range(50)))
print("u_10 =", us[10])
print("u_{n+1} < 12 u_n, n=0..%d:" % (NMAX - 1), all(us[n + 1] < 12 * us[n] for n in range(NMAX)))

print("=== (e) conclusion: q_n zeta(2) - p_n = d_n^2 z_n ===")
for n in range(1, 13):
    q = d(n) ** 2 * us[n]
    p = d(n) ** 2 * r_all[n]
    assert p.denominator == 1
    print(f"  n={n}: d_n={d(n)}, q_n={q}, p_n={p.numerator}, q_n zeta(2)-p_n = {mp.nstr(q * Z2 - p.numerator, 6)}")
print("d_n < 3^n, n=1..%d:" % NMAX, all(d(n) < 3 ** n for n in range(1, NMAX + 1)))
bound = lambda n: 5 * mp.mpf(9) ** n / (n * mp.mpf(10) ** (n - 10) * us[10])
print("final bound 5*9^n/(n*10^(n-10)*u_10) at n=10,50,100,200:", [mp.nstr(bound(n), 5) for n in (10, 50, 100, 200)])
first = next(n for n in range(10, 5000) if bound(n) < 1)
print("final bound < 1 first at n =", first)
print("crude bound 5*9^n*10^10/(n*10^n) (u_10>=1 replaced) < 1 first at n =",
      next(n for n in range(10, 5000) if 5 * mp.mpf(9) ** n * mp.mpf(10) ** 10 / (n * mp.mpf(10) ** n) < 1))
print("true d_n^2 |z_n|, n=1..8:", [mp.nstr(d(n) ** 2 * abs(z[n]), 4) for n in range(1, 9)])

print("=== (f) margin ===")
print("lower ratio bound (11n^2+11n+3)/(n+1)^2 at n=10,100:", [mp.nstr(mp.mpf(11 * n * n + 11 * n + 3) / (n + 1) ** 2, 6) for n in (10, 100)])
print("upper ratio bound (12n^2+11n+3)/(n+1)^2 < 12: ", all(12 * n * n + 11 * n + 3 < 12 * (n + 1) ** 2 for n in range(1000)), "(n=0..999; holds for all n since 13n+9>0)")
# lower bound for |z_n|: |z_n| >= (8/9) * 5/((n+1)^2 u_{n+1})
print("|z_n| >= (40/9)/((n+1)^2 u_{n+1}), n=0..%d:" % (NMAX - 1),
      all(abs(z[n]) >= mp.mpf(40) / 9 / ((n + 1) ** 2 * us[n + 1]) for n in range(NMAX)))
print("u_{n+1} >= 3 u_n, n=0..%d:" % (NMAX - 1), all(us[n + 1] >= 3 * us[n] for n in range(NMAX)))
print("16^n |z_n| (grows), n=5,10,20,39:", [mp.nstr(mp.mpf(16) ** n * abs(z[n]), 4) for n in (5, 10, 20, 39)])
print("e^2 =", mp.nstr(mp.e ** 2, 6), " sqrt(10) =", mp.nstr(mp.sqrt(10), 6), " sqrt(11) =", mp.nstr(mp.sqrt(11), 6), " sqrt(gold^5) =", mp.nstr(mp.sqrt(gold5), 6))

print("=== extra: two-sided bound from the alternating series ===")
print("(8/9)*5/((n+1)^2 u_{n+1}) <= |z_n| <= 5/((n+1)^2 u_{n+1}), n=0..%d:" % (NMAX - 1),
      all(mp.mpf(40) / 9 / ((n + 1) ** 2 * us[n + 1]) <= abs(z[n]) <= mp.mpf(5) / ((n + 1) ** 2 * us[n + 1]) for n in range(NMAX)))
print("ratio |z_n| (n+1)^2 u_{n+1}/5, n=0..8:", [mp.nstr(abs(z[n]) * (n + 1) ** 2 * us[n + 1] / 5, 6) for n in range(9)])
print("tau_{k+1}/tau_k <= 1/9, k=1..%d:" % (NMAX - 1),
      all(Fr(k * k * us[k - 1], (k + 1) ** 2 * us[k + 1]) <= Fr(1, 9) for k in range(1, NMAX)))
print("|z_n| > (10/27)/((n+1)^2 12^n), n=0..%d:" % (NMAX - 1),
      all(abs(z[n]) > mp.mpf(10) / 27 / ((n + 1) ** 2 * mp.mpf(12) ** n) for n in range(NMAX)))
print("=== extra: by hand n=1 ===")
A, B = partial_fractions(1)
print("n=1: A =", A, " B =", [str(b) for b in B], " value of rho_1 sigma_1 at t=1:", rho(1, 1) * sigma(1, 1))
print("n=2: A =", partial_fractions(2)[0], " B =", [str(b) for b in partial_fractions(2)[1]])
print("u_n zeta(2) - r_n for n=1,2:", mp.nstr(z[1], 12), mp.nstr(z[2], 12))
print("5/3 - 5/228 =", Fr(5, 3) - Fr(5, 228), "; third term 5/(9*147*19) =", Fr(5, 9 * 147 * 19))
