"""Recompute the numbers of proof/zeta3.md that identities_check.py does not cover, or covers by another
route: the heuristic paragraph "What 6 means" of section 11.3, the staircase table and the ratios of
section 11.2 (here from an independent implementation in plain fractions), the remark on Legendre
polynomials and Beukers' integral in section 3.4, the certificate of section 8 against the explicit
formula quoted in section 12, and the constants of section 10.

Run (from the directory compute/ of the repository):  uv run python ../zeta3/check/numbers_check.py
Exits with status 1 if any check fails. Everything here supports statements that the text marks as
heuristic, numerical or "not used"; nothing here is part of the proof.

Method. Z(n,m) is computed exactly as U(n,m) zeta(3) - V(n,m) from the partial fractions of
rho_n rho_m (as in the proof of Lemma 2), with zeta(3) to 80 digits, and cross-checked for
n, m <= 2 against the direct sum -1/2 sum_{t>=1} (rho_n rho_m)'(t).
"""
import sys
from fractions import Fraction
from math import comb
import mpmath as mp

mp.mp.dps = 80
FAILED = []


def check(label, cond):
    print(('ok    ' if cond else 'FAIL  ') + label)
    if not cond:
        FAILED.append(label)


def a(n, k):
    return comb(n, k) * comb(n + k, k) if 0 <= k <= n else 0


def U(n, m):
    return sum(a(n, k) * a(m, k) for k in range(min(n, m) + 1))


def H(k, s):
    return sum((Fraction(1, j**s) for j in range(1, k + 1)), Fraction(0))


def V(n, m):
    """Rational part: Z(n,m) = U(n,m) zeta(3) - V(n,m)."""
    top = max(n, m)
    s = sum((a(n, k) * a(m, k) * H(k, 3) for k in range(top + 1)), Fraction(0))
    esum = Fraction(0)
    for k in range(top + 1):
        e = sum((Fraction((-1)**(k + l) * (a(n, k) * a(m, l) + a(n, l) * a(m, k)), l - k)
                 for l in range(top + 1) if l != k), Fraction(0))
        esum += e
        s += e * H(k, 2) / 2
    assert esum == 0          # the zeta(2) term disappears
    return s


Z3 = mp.zeta(3)


def Z(n, m):
    v = V(n, m)
    return U(n, m) * Z3 - mp.mpf(v.numerator) / v.denominator


def rho(n, t):
    num = mp.mpf(1)
    for j in range(1, n + 1):
        num *= (j - t)
    den = mp.mpf(1)
    for j in range(0, n + 1):
        den *= (t + j)
    return num / den


def Zdirect(n, m):
    f = lambda t: mp.diff(lambda x: rho(n, x) * rho(m, x), t)
    return -mp.nsum(f, [1, mp.inf]) / 2


# ---- cross-check of the exact formula against the direct sum
mp.mp.dps = 30
ok = all(abs(Zdirect(n, m) - Z(n, m)) < mp.mpf(10)**(-20) for n in range(3) for m in range(3))
mp.mp.dps = 80
check('sections 5.2, 11.4: Z(n,m) = U(n,m) zeta(3) - V(n,m) agrees with the direct sum, n, m <= 2 (20 digits)', ok)

# ---- section 11.2: the row z of the staircase table, as printed
table = {
    (0, 0): '1.202', (0, 1): '0.2021', (1, 1): '0.01028', (1, 2): '0.00174', (2, 2): '0.000154',
    (2, 3): '2.61e-5', (3, 3): '2.84e-6', (3, 4): '4.84e-7', (4, 4): '5.87e-8',
}


def sig(s):
    m = s.split('e')[0].replace('.', '').lstrip('0')
    return len(m)


ok = True
print('      staircase of section 11.2, recomputed:')
for (n, m), s in sorted(table.items()):
    val = Z(n, m)
    printed = mp.mpf(s)
    good = abs(val - printed) <= abs(printed) * mp.mpf(10)**(1 - sig(s)) * mp.mpf('0.51')
    ok &= bool(good)
    print(f'        Z({n},{m}) = {mp.nstr(val, 6)}   text: {s}' + ('' if good else '   <-- differs'))
check('section 11.2: the 9 entries of the row z of the staircase table (index 0, 1/2, ..., 4), to the digits printed', ok)
check('section 11.4, row 0: Z(0,m) = zeta(3) - H_m^(3), m <= 4 (Z is symmetric by construction)',
      all(abs(Z(0, m) - (Z3 - mp.mpf(H(m, 3).numerator) / H(m, 3).denominator)) < mp.mpf(10)**(-60)
          for m in range(5)))

# ---- section 11.2: the ratios z_n / z_{n+1}
z = [Z(n, n) for n in range(0, 14)]
r = [z[n] / z[n + 1] for n in range(0, 13)]
print('      z_n/z_{n+1}, n = 0..12:', [mp.nstr(x, 4) for x in r])
check('section 11.2: z_n/z_{n+1} = 117, 67, 54, 48, 45 for n = 0..4 (rounded) and 38.1 at n = 12',
      [int(mp.nint(x)) for x in r[:5]] == [117, 67, 54, 48, 45] and abs(r[12] - mp.mpf('38.1')) < 0.05)
check('section 11.2: the ratios decrease for n = 0..12 and stay above (1+sqrt 2)^4',
      all(r[i] > r[i + 1] for i in range(12)) and r[12] > (1 + mp.sqrt(2))**4)

# ---- section 11.3, "What 6 means (heuristic)"
n = 800
kmax = max(range(n + 1), key=lambda k: a(n, k))
print(f'      a_k(800) is largest at k = {kmax}, k/n = {kmax / n:.4f}; 1/sqrt 2 = {float(1 / mp.sqrt(2)):.4f}')
check('section 11.3, What 6 means: a_k(n) peaks at k/n = 0.7075 for n = 800 (1/sqrt 2 = 0.7071)', abs(kmax / n - 0.7075) < 0.00005)
lam = (1 + mp.sqrt(2))**2
check('section 11.3, What 6 means: lambda = (1+sqrt 2)^2 = 3 + 2 sqrt 2 satisfies lambda + 1/lambda = 6',
      abs(lam + 1 / lam - 6) < mp.mpf(10)**(-60) and abs(lam - (3 + 2 * mp.sqrt(2))) < mp.mpf(10)**(-60))
check('sections 9, 10, 11.1: lambda^2 = (1+sqrt 2)^4 = 33.97 and lambda^2 + lambda^-2 = 34 = 6*6 - 2',
      abs(lam**2 + lam**-2 - 34) < mp.mpf(10)**(-60) and abs(lam**2 - mp.mpf('33.97')) < 0.005)

# ---- section 3.4: the remark on Legendre polynomials and Beukers' integral, n = 1
# int_0^1 int_0^1 -log(xy)/(1-xy) x^i y^j dx dy = sum_{r>=0} [ 1/((r+i+1)^2 (r+j+1)) + 1/((r+i+1)(r+j+1)^2) ]
def I(i, j):
    return mp.nsum(lambda r: 1 / ((r + i + 1)**2 * (r + j + 1)) + 1 / ((r + i + 1) * (r + j + 1)**2), [0, mp.inf])


mp.mp.dps = 30
L1 = {0: 1, 1: -2}            # L_1(x) = 1 - 2x
beukers = sum(L1[i] * L1[j] * I(i, j) for i in L1 for j in L1)
z1 = 5 * mp.zeta(3) - 6
print(f'      Beukers double integral with L_1 L_1 = {mp.nstr(beukers, 12)};  2 z_1 = {mp.nstr(2 * z1, 12)}')
check('section 3.4 (remark): z_1 is half of the double integral with L_1(x) L_1(y) (25 digits, by the series for the integral)',
      abs(beukers - 2 * z1) < mp.mpf(10)**(-25))
check('section 3.4 (remark): rho_1(t) = int_0^1 x^(t-1) (1 - 2x) dx = 1/t - 2/(t+1) at t = 1/2, 2, 7',
      all(abs(mp.quad(lambda x: x**(tt - 1) * (1 - 2 * x), [0, 1]) - (1 / tt - 2 / (tt + 1))) < mp.mpf(10)**(-15)
          for tt in (mp.mpf(1) / 2, mp.mpf(2), mp.mpf(7))))

# ---- sections 8 and 12: the certificate s(t) of section 8 against the explicit B(n,k) quoted in section 12
def bnk(n, k):
    return a(n, k)**2 if n >= 0 else 0


def B(n, k):
    return 4 * (2 * n + 1) * (k * (2 * k + 1) - (2 * n + 1)**2) * bnk(n, k)


def s_cert(n, tt):
    return 4 * (2 * n + 1) * (-2 * tt**2 + tt + (2 * n + 1)**2)


check('sections 8, 12: with B(n,k) = 4(2n+1)(k(2k+1) - (2n+1)^2) C(n,k)^2 C(n+k,k)^2, B(n,k) - B(n,k-1) is the k-th term of (A), n = 1..8, k = 0..n+2',
      all(B(n, k) - B(n, k - 1) == (n + 1)**3 * bnk(n + 1, k)
          - (34 * n**3 + 51 * n**2 + 27 * n + 5) * bnk(n, k) + n**3 * bnk(n - 1, k)
          for n in range(1, 9) for k in range(0, n + 3)))
check('sections 8, 12: B(n,k) = -s(-k) a_k(n)^2 with s(t) = 4(2n+1)(-2t^2 + t + (2n+1)^2), n = 0..8, k = 0..n',
      all(B(n, k) == -s_cert(n, -k) * bnk(n, k) for n in range(0, 9) for k in range(0, n + 1)))

# ---- section 10: the constants of the race
check('section 10: e^3 = 20.09 < 21, (1+sqrt 2)^4 = 33.97, 27 < 30, 4^3 = 64 > 30',
      abs(mp.e**3 - mp.mpf('20.09')) < 0.005 and mp.e**3 < 21 and abs((1 + mp.sqrt(2))**4 - mp.mpf('33.97')) < 0.005
      and 27 < 30 < 4**3 == 64)
bound = lambda n: 3 * mp.mpf(27)**n / mp.mpf(30)**(n - 15)
check('section 10: the final bound 3 * 30^15 * (27/30)^n is decreasing and drops below 1 at n = 495',
      bound(495) < 1 <= bound(494))

print()
if FAILED:
    print('FAILED:', FAILED)
    sys.exit(1)
print('all checks passed')
