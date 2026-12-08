"""Recompute the identities and numbers of sections 3 to 11.4 of proof/zeta3.md.

Run (from the directory compute/ of the repository):
    uv run python ../zeta3/check/identities_check.py
Prints one line per check ("ok" or "FAIL", then the passage of the text it belongs to), ends with
"all checks passed", and exits with status 1 if any check fails.

Three kinds of check:
  symbolic   an identity between rational functions of t, for the stated values of n (and m, l),
             or between polynomials with n as a symbol ("symbolic in n");
  exact      rational arithmetic. Z(n,m) = U(n,m) zeta(3) - V(n,m), and a relation "for Z" is checked
             exactly as the same relation for U and for the rational parts V;
  numerical  to the stated number of digits; a number printed in the text is compared after
             rounding to the digits printed.
U(n,m), V(n,m) are computed from the partial fractions of rho_n rho_m as in Lemma 2. An independent
routine (val_exact) reads any rational function at its poles and returns Val as a combination of
zeta(3), zeta(2) and 1; the two are compared, and a direct numerical summation is compared with both.
"""
import sys
from fractions import Fraction
from functools import reduce
from math import comb, factorial, lcm

import mpmath as mp
from sympy import (Integer, Matrix, Poly, Rational, cancel, diff, exp, expand, lambdify, limit, oo,
                   prod, real_roots, solve, symbols, together, fraction)

t, n_ = symbols('t n_')
FAILED = []


def check(label, cond):
    cond = bool(cond)
    print(('ok    ' if cond else 'FAIL  ') + label)
    if not cond:
        FAILED.append(label)


def zero(e):
    """True if the rational function e is identically 0."""
    return expand(fraction(together(e))[0]) == 0


def rho(n, tt=t):
    num = prod([(j - tt) for j in range(1, n + 1)]) if n > 0 else Integer(1)
    den = prod([(tt + j) for j in range(0, n + 1)])
    return num / den


def a(n, k):
    return comb(n, k) * comb(n + k, k) if 0 <= k <= n else 0


def b(n):
    return 34 * n**3 + 51 * n**2 + 27 * n + 5


def c(n):
    return (2 * n + 1) * (3 * n**2 + 3 * n + 1)


def d(n):
    return reduce(lcm, range(1, n + 1), 1)


def H(k, s):
    return sum((Fraction(1, j**s) for j in range(1, k + 1)), Fraction(0))


def U(n, m):
    return sum(a(n, k) * a(m, k) for k in range(min(n, m) + 1))


def V(n, m):
    """Rational part of Z(n,m) = U(n,m) zeta(3) - V(n,m) (Lemma 2 (ii), for a product rho_n rho_m)."""
    top = max(n, m)
    s = sum((a(n, k) * a(m, k) * H(k, 3) for k in range(top + 1)), Fraction(0))
    bsum = Fraction(0)
    for k in range(top + 1):
        bk = sum((Fraction((-1)**(k + l) * (a(n, k) * a(m, l) + a(n, l) * a(m, k)), l - k)
                  for l in range(top + 1) if l != k), Fraction(0))
        bsum += bk
        s += bk * H(k, 2) / 2
    assert bsum == 0
    return s


def R(fr):
    return Rational(fr.numerator, fr.denominator)


def mpq(fr):
    return mp.mpf(fr.numerator) / fr.denominator


def poles(Q, K):
    """Coefficients (double, simple) of Q at t = -k, k = 0..K; checks that Q is their sum plus a constant."""
    out = []
    for k in range(K + 1):
        g = cancel((t + k)**2 * Q)
        out.append((g.subs(t, -k), diff(g, t).subs(t, -k)))
    rest = cancel(together(Q - sum(c2 / (t + k)**2 + c1 / (t + k) for k, (c2, c1) in enumerate(out))))
    assert not rest.has(t)          # nothing is left but a constant (the limit at infinity)
    return out


def pol(Q, K):
    return sum(c2 for c2, _ in poles(Q, K))


def val_exact(Q, K):
    """Val[Q] = -1/2 sum_{t>=1} Q'(t) as (x, y, r), meaning x zeta(3) + y zeta(2) + r, by (3.1)."""
    ps = poles(Q, K)
    x = sum(c2 for c2, _ in ps)
    y = sum(c1 for _, c1 in ps) / 2
    r = -sum(c2 * R(H(k, 3)) + c1 * R(H(k, 2)) / 2 for k, (c2, c1) in enumerate(ps))
    return (x, y, r)


def val_num(Q):
    f = lambdify(t, diff(Q, t), 'mpmath')
    return -mp.nsum(lambda x: f(x), [1, mp.inf]) / 2


def printed(val, s):
    """val, rounded to the digits printed in s, is s."""
    mant, _, ex = s.partition('e')
    dec = len(mant.split('.')[1]) if '.' in mant else 0
    unit = mp.mpf(10)**(-dec + (int(ex) if ex else 0))
    return abs(val - mp.mpf(s)) <= unit * mp.mpf('0.5000001')


mp.mp.dps = 80
Z3, Z2 = mp.zeta(3), mp.zeta(2)


def Z(n, m):
    return U(n, m) * Z3 - mpq(V(n, m))


NMAX = 14
u = [U(n, n) for n in range(NMAX + 1)]
v = [V(n, n) for n in range(NMAX + 1)]
uh = [U(n + 1, n) for n in range(NMAX)]       # u_{n+1/2}
vh = [V(n + 1, n) for n in range(NMAX)]       # v_{n+1/2}
z = [Z(n, n) for n in range(NMAX + 1)]
zh = [Z(n + 1, n) for n in range(NMAX)]
u_long = [U(n, n) for n in range(0, 42)]
N_ = n_ * (n_ + 1)
b_ = 34 * n_**3 + 51 * n_**2 + 27 * n_ + 5
c_ = (2 * n_ + 1) * (3 * n_**2 + 3 * n_ + 1)

# =====================================================================================
# Section 3
# =====================================================================================
mp.mp.dps = 40
check('section 3.1 (3.1): sum_{t>=1} 1/(t+k)^3 = zeta(3) - H_k^(3), k = 0..12 (Hurwitz zeta, 35 digits; '
      'k = 0..3 also by direct summation, 25 digits)',
      all(abs(mp.zeta(3, k + 1) - (mp.zeta(3) - mpq(H(k, 3)))) < mp.mpf(10)**(-35) for k in range(13))
      and all(abs(mp.nsum(lambda x: 1 / (x + k)**3, [1, mp.inf]) - (mp.zeta(3) - mpq(H(k, 3)))) < mp.mpf(10)**(-25)
              for k in range(4)))
mp.mp.dps = 80
check('section 3.1: d_n^3 H_k^(3) is an integer for k <= n <= 20',
      all((d(n)**3 * H(k, 3)).denominator == 1 for n in range(21) for k in range(n + 1)))
okP = True
for n in range(1, 6):
    cs = symbols('c0:%d' % (n + 1))
    Pg = sum(cs[i] * t**i for i in range(n + 1))
    sol = solve([Pg.subs(t, j) for j in range(1, n + 1)], cs[:n], dict=True)[0]
    okP &= expand(Pg.subs(sol) - cs[n] * (-1)**n * prod([(j - t) for j in range(1, n + 1)])) == 0
check('section 3.3: a polynomial of degree <= n with zeros at 1..n is a constant times (1-t)...(n-t), n = 1..5', okP)
check('section 3.3: rho_0 = 1/t; rho_n vanishes at t = 1..n, n = 1..6',
      zero(rho(0) - 1 / t) and all(rho(n).subs(t, j) == 0 for n in range(1, 7) for j in range(1, n + 1)))
check('section 3.3 (3.2): rho_n = sum_k (-1)^k a_k(n)/(t+k), a_k(n) = C(n,k) C(n+k,k), n = 0..6',
      all(zero(rho(n) - sum((-1)**k * a(n, k) / (t + k) for k in range(n + 1))) for n in range(7)))
check('section 3.3, proof of (3.2): (k+1)...(k+n)/prod_{j != k}(j-k) = (-1)^k (n+k)!/(k!^2 (n-k)!) = (-1)^k a_k(n), '
      'and prod_{j != k}(j-k) = (-1)^k k! (n-k)!, k <= n <= 8',
      all(prod([Integer(j - k) for j in range(n + 1) if j != k]) == (-1)**k * factorial(k) * factorial(n - k)
          and Fraction(factorial(n + k) // factorial(k), int(prod([Integer(j - k) for j in range(n + 1) if j != k])))
          == Fraction((-1)**k * factorial(n + k), factorial(k)**2 * factorial(n - k)) == (-1)**k * a(n, k)
          and cancel((t + k) * rho(n)).subs(t, -k) == (-1)**k * a(n, k)
          for n in range(9) for k in range(n + 1)))
check('section 3.3, example: rho_1 = (1-t)/(t(t+1)) = 1/t - 2/(t+1), rho_2 = 1/t - 6/(t+1) + 6/(t+2)',
      zero(rho(1) - (1 - t) / (t * (t + 1))) and zero(rho(1) - (1 / t - 2 / (t + 1)))
      and zero(rho(2) - (1 / t - 6 / (t + 1) + 6 / (t + 2))))
check('section 3.4, rule (a): rho_{n+1}(t) = rho_n(t) (n+1-t)/(n+1+t), n = 0..6',
      all(zero(rho(n + 1) - rho(n) * (n + 1 - t) / (n + 1 + t)) for n in range(7)))
check('section 3.4, rule (b): t^2 rho_n(t) = (t-n)(t+n+1) rho_n(t+1) = (t^2 + t - N) rho_n(t+1), n = 0..6',
      all(zero(t**2 * rho(n) - (t - n) * (t + n + 1) * rho(n, t + 1))
          and expand((t - n) * (t + n + 1) - (t**2 + t - n * (n + 1))) == 0 for n in range(7)))
check('section 3.4, reason for (b): from t to t+1 the numerator is multiplied by -t/(n-t) and the denominator '
      'by (t+n+1)/t, n = 1..6',
      all(zero(prod([(j - t - 1) for j in range(1, n + 1)]) / prod([(j - t) for j in range(1, n + 1)]) + t / (n - t))
          and zero(prod([(t + 1 + j) for j in range(n + 1)]) / prod([(t + j) for j in range(n + 1)]) - (t + n + 1) / t)
          for n in range(1, 7)))

# =====================================================================================
# Section 4: the three candidates
# =====================================================================================


def half_second(n):
    """sum over t >= 1 of rho_n''/2 as (coefficient of zeta(3), rational term), by (3.2) and (3.1)."""
    return (sum((-1)**k * a(n, k) for k in range(n + 1)), -sum(((-1)**k * a(n, k) * H(k, 3) for k in range(n + 1)), Fraction(0)))


check("section 4, table, first candidate: (1/2) rho_n'' = sum_k (-1)^k a_k(n)/(t+k)^3 (n = 1..4); its sum over t >= 1 "
      'is 2 - zeta(3) = 0.80 for n = 1 and zeta(3) - 3/4 = 0.45 for n = 2',
      all(zero(diff(rho(n), t, 2) / 2 - sum((-1)**k * a(n, k) / (t + k)**3 for k in range(n + 1))) for n in range(1, 5))
      and half_second(1) == (-1, Fraction(2)) and half_second(2) == (1, Fraction(-3, 4))
      and printed(2 - Z3, '0.80') and printed(Z3 - mp.mpf(3) / 4, '0.45'))
mp.mp.dps = 30
check("section 4, table, first candidate: the same two sums by direct summation of rho_n''/2 (20 digits)",
      abs(mp.nsum(lambdify(t, diff(rho(1), t, 2) / 2, 'mpmath'), [1, mp.inf]) - (2 - mp.zeta(3))) < mp.mpf(10)**(-20)
      and abs(mp.nsum(lambdify(t, diff(rho(2), t, 2) / 2, 'mpmath'), [1, mp.inf]) - (mp.zeta(3) - mp.mpf(3) / 4)) < mp.mpf(10)**(-20))
mp.mp.dps = 80
check("section 4, table: a simple zero does not survive a derivative (rho_n'(j) != 0, rho_n''(1) != 0), "
      "a double zero survives one ((rho_n^2)'(j) = 0), j = 1..n, n = 1..5",
      all(diff(rho(n), t).subs(t, j) != 0 and diff(rho(n)**2, t).subs(t, j) == 0
          for n in range(1, 6) for j in range(1, n + 1))
      and all(diff(rho(n), t, 2).subs(t, 1) != 0 for n in range(1, 6)))
_r13 = 1 / t**3 - 6 / (t**2 * (t + 1)) + 12 / (t * (t + 1)**2) - 8 / (t + 1)**3
_r13pf = 1 / t**3 - 6 / t**2 + 18 / t - 8 / (t + 1)**3 - 12 / (t + 1)**2 - 18 / (t + 1)
mp.mp.dps = 30
check('section 4, table, second candidate: rho_1^3 = 1/t^3 - 6/t^2 + 18/t - 8/(t+1)^3 - 12/(t+1)^2 - 18/(t+1) '
      '(triple, double and simple poles); its sum over t >= 1 is -7 zeta(3) - 18 zeta(2) + 38 '
      '(exactly from the partial fractions, and by direct summation to 15 digits)',
      zero(rho(1)**3 - _r13) and zero(rho(1)**3 - _r13pf)
      and (1 - 8, -6 - 12, 8 + 12 + 18) == (-7, -18, 38)
      and abs(mp.nsum(lambda x: (1 / x - 2 / (x + 1))**3, [1, mp.inf]) - (-7 * mp.zeta(3) - 18 * mp.zeta(2) + 38)) < mp.mpf(10)**(-15))
mp.mp.dps = 80
check('section 4: sum_k (-1)^k a_k(n) = (-1)^n, n = 0..40, and it is the limit of t rho_n(t) at infinity (n = 0..6)',
      all(sum((-1)**k * a(n, k) for k in range(n + 1)) == (-1)**n for n in range(41))
      and all(limit(t * rho(n), t, oo) == (-1)**n for n in range(7)))
check('section 4: -1/2 times the derivative of 1/(t+k)^2 is 1/(t+k)^3',
      zero(-diff(1 / (t + symbols('k'))**2, t) / 2 - 1 / (t + symbols('k'))**3))

# =====================================================================================
# Section 5: Pol, Val, Lemma 2
# =====================================================================================
check('section 5.1/5.2, Lemma 2 (i): Pol[rho_n^2] = sum_k a_k(n)^2 (double-pole coefficients read off the function, '
      'n = 0..5); u_0..u_4 = 1, 5, 73, 1445, 33001',
      all(pol(rho(n)**2, n) == u[n] for n in range(6)) and u[:5] == [1, 5, 73, 1445, 33001])
check('section 5.2, Lemma 2 (i): a_k(n+1)/a_k(n) = (n+1+k)/(n+1-k), k <= n <= 12; u_n <= u_{n+1}, n = 0..40',
      all(Fraction(a(n + 1, k), a(n, k)) == Fraction(n + 1 + k, n + 1 - k) for n in range(13) for k in range(n + 1))
      and all(u_long[n] <= u_long[n + 1] for n in range(41)))
_k, _l = symbols('k l')
check('section 5.2, proof of (ii): 1/((t+k)(t+l)) = [1/(t+k) - 1/(t+l)]/(l-k) (symbolic in k, l)',
      zero(1 / ((t + _k) * (t + _l)) - (1 / (t + _k) - 1 / (t + _l)) / (_l - _k)))
okB = True
for n in range(0, 6):
    A = [a(n, k)**2 for k in range(n + 1)]
    B = [2 * sum((Fraction((-1)**(k + l) * a(n, k) * a(n, l), l - k) for l in range(n + 1) if l != k), Fraction(0))
         for k in range(n + 1)]
    okB &= zero(rho(n)**2 - sum(A[k] / (t + k)**2 + R(B[k]) / (t + k) for k in range(n + 1)))
    okB &= sum(B) == 0 and limit(t * rho(n)**2, t, oo) == 0
    okB &= zero(-diff(rho(n)**2, t) / 2 - sum(A[k] / (t + k)**3 + R(B[k]) / 2 / (t + k)**2 for k in range(n + 1)))
check('section 5.2, proof of (ii): rho_n^2 = sum_k [A_k/(t+k)^2 + B_k/(t+k)] with A_k = a_k^2, '
      'B_k = 2 sum_{l != k} (-1)^(k+l) a_k a_l/(l-k); -1/2 (rho_n^2)\' = sum_k [A_k/(t+k)^3 + (1/2) B_k/(t+k)^2]; '
      'sum_k B_k = 0; t rho_n^2 -> 0 (n = 0..5)', okB)
mp.mp.dps = 40
check('section 5.2, proof of (ii): sum_{t>=1} 1/(t+k)^2 = zeta(2) - H_k^(2), k = 0..12 (Hurwitz zeta, 35 digits)',
      all(abs(mp.zeta(2, k + 1) - (mp.zeta(2) - mpq(H(k, 2)))) < mp.mpf(10)**(-35) for k in range(13)))
mp.mp.dps = 80
check('section 5.2, Lemma 2 (ii): v_0 = 0, v_1 = 6 = 4*1 + (-1)*2*1/(0-1), v_2 = 351/4, v_3 = 62531/36',
      v[:4] == [0, 6, Fraction(351, 4), Fraction(62531, 36)] and 4 * 1 + Fraction((-1) * 2 * 1, 0 - 1) == 6)
check('section 5.2, Lemma 2 (ii): d_n^3 v_n is an integer, n = 0..14; d_n/(l-k) and d_n^2 H_k^(2) are integers, k, l <= n <= 14',
      all((d(n)**3 * v[n]).denominator == 1 for n in range(NMAX + 1))
      and all((d(n)**2 * H(k, 2)).denominator == 1 and all(d(n) % (l - k) == 0 for l in range(n + 1) if l != k)
              for n in range(NMAX + 1) for k in range(n + 1)))
okV = True
for n in range(0, 4):
    for m in range(0, n + 1):
        okV &= val_exact(rho(n) * rho(m), n) == (U(n, m), 0, -R(V(n, m)))
check('section 5.2, Lemma 2 (ii) and section 11.4: reading rho_n rho_m at its poles gives Val = U(n,m) zeta(3) - V(n,m), '
      'with no zeta(2), and V as in the formula of Lemma 2 (exact, m <= n <= 3)', okV)
mp.mp.dps = 30
_pairs = [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2), (3, 3), (4, 4)]     # used again in section 8
_zd = {p: val_num(rho(p[0]) * rho(p[1])) for p in _pairs}
check('section 5.2, Lemma 2 (ii): z_n = u_n zeta(3) - v_n against the direct sum -1/2 sum_{t>=1} (rho_n^2)\'(t), '
      'n = 0..4, and the same for rho_{n+1} rho_n, n = 0..2 (20 digits)',
      all(abs(_zd[p] - (U(*p) * mp.zeta(3) - mpq(V(*p)))) < mp.mpf(10)**(-20) for p in _pairs))
mp.mp.dps = 80
_e1 = 1 / t**3 + 4 / (t + 1)**3 - 2 / t**2 + 2 / (t + 1)**2
check('section 5.2, example n = 1: rho_1^2 = 1/t^2 + 4/(t+1)^2 - 4/t + 4/(t+1); -1/2 (rho_1^2)\' = 1/t^3 + 4/(t+1)^3 '
      '- 2/t^2 + 2/(t+1)^2; at t = 1 this is 1 + 1/2 - 2 + 1/2 = 0; the sum is 5 zeta(3) - 6 = 0.0103',
      zero(rho(1)**2 - (1 / t**2 + 4 / (t + 1)**2 - 4 / t + 4 / (t + 1))) and zero(-diff(rho(1)**2, t) / 2 - _e1)
      and _e1.subs(t, 1) == 0 and 1 + Rational(1, 2) - 2 + Rational(1, 2) == 0
      and (u[1], v[1]) == (5, 6) and (1 + 4, -2 + 2, 4 + 2) == (5, 0, 6) and printed(z[1], '0.0103'))

# =====================================================================================
# Section 6
# =====================================================================================
_f3 = -rho(3) * diff(rho(3), t)
_near = sum(Fraction(int(x.p), int(x.q)) for x in [_f3.subs(t, tt) for tt in range(4, 13)])
_far = z[3] - mpq(_near)                       # the terms with t <= 3 vanish
_g3 = together(sum(1 / (t - j) for j in range(1, 4)) - sum(1 / (t + j) for j in range(0, 4)))   # rho_3'/rho_3
_num3, _den3 = fraction(_g3)
_roots = [r.evalf() for r in real_roots(Poly(_num3, t))]
_firstpos = next(tt for tt in range(4, 200) if all(_f3.subs(t, s) > 0 for s in range(tt, tt + 40)))
print('      section 6.1, n = 3: the terms -rho_3 rho_3\'(t) are positive from t = %d on; real zeros of rho_3\'/rho_3: %s'
      % (_firstpos, ', '.join(mp.nstr(mp.mpf(str(r)), 5) for r in _roots)))
print('      section 6.1, n = 3: sum over t >= 13 = %s, sum over 4 <= t <= 12 = %s, z_3 = %s, ratio = %s'
      % (mp.nstr(_far, 5), mp.nstr(mpq(_near), 5), mp.nstr(z[3], 5), mp.nstr(_far / z[3], 4)))
check('section 6.1: for n = 3 the terms with 4 <= t <= 12 are negative and add up to -4.55e-4, those with t >= 13 are positive '
      '(rho_3\'/rho_3 has no zero beyond 13 and is negative there) and add up to 4.58e-4; z_3 = 2.8e-6; each part is about 160 times z_3',
      max(_roots) < 13 and _g3.subs(t, 13) < 0 and _g3.subs(t, 10**6) < 0 and _firstpos == 13
      and all(_f3.subs(t, tt) < 0 for tt in range(4, 13))
      and printed(_far, '4.58e-4') and printed(mpq(_near), '-4.55e-4') and printed(z[3], '2.8e-6')
      and 155 < _far / z[3] < 165 and 155 < -mpq(_near) / z[3] < 165)
_near24 = sum(Fraction(int(x.p), int(x.q)) for x in [_f3.subs(t, tt) for tt in range(4, 24)])
_far24 = z[3] - mpq(_near24)
check('section 6.1: for n = 3 the terms with t >= 24 alone add up to 3.2e-4, more than a hundred times z_3',
      printed(_far24, '3.2e-4') and 100 < _far24 / z[3] < 120)
mp.mp.dps = 30
check('section 6.1: the same number by direct summation of -rho_3 rho_3\'(t) over t >= 13 (15 digits)',
      abs(mp.nsum(lambdify(t, _f3, 'mpmath'), [13, mp.inf]) - _far) < mp.mpf(10)**(-15))
mp.mp.dps = 80
check('section 6.1: (rho_n^2)\' vanishes at t = 1..n and rho_n(n) = 0 (n = 1..6); |z_n| <= 1 for n = 1..14',
      all(diff(rho(n)**2, t).subs(t, j) == 0 for n in range(1, 7) for j in range(1, n + 1))
      and all(rho(n).subs(t, n) == 0 for n in range(1, 7)) and all(abs(z[n]) <= 1 for n in range(1, NMAX + 1)))
check('section 6.2: the Wronskian u_n z_{n-1} - u_{n-1} z_n = u_{n-1} v_n - u_n v_{n-1} is 6/n^3 exactly, n = 1..14',
      all(u[n - 1] * v[n] - u[n] * v[n - 1] == Fraction(6, n**3) for n in range(1, NMAX + 1)))
_x, _s = symbols('x s', positive=True)
check('section 6.3: x^s e^(-x) - s x^(s-1) e^(-x) = -d/dx (x^s e^(-x))',
      (_x**_s * exp(-_x) - _s * _x**(_s - 1) * exp(-_x) + diff(_x**_s * exp(-_x), _x)).simplify() == 0)


def F_sq(n, tt=t):      # the F of Lemma 4
    return (n - tt) * (n + 1 + tt) * rho(n, tt + 1)**2


def F_mix(n, tt=t):     # the F of Lemma 5
    return (n - tt)**2 * rho(n, tt + 1)**2


def lemma3(F, K):
    """Val and Pol of F(t) - F(t-1), read at the poles, against Lemma 3."""
    x, y, r = val_exact(F - F.subs(t, t - 1), K)
    return x == 0 and y == 0 and r == diff(F, t).subs(t, 0) / 2 and pol(F - F.subs(t, t - 1), K) == 0


_F2 = 1 / (t + 1)**2
ok3 = lemma3(_F2, 1) and diff(_F2, t).subs(t, 0) == -2
ok3 &= lemma3(t**2 / (t + 1)**2, 1) and lemma3(-t / (t + 1), 1)
for n in range(1, 4):
    ok3 &= lemma3(F_sq(n), n + 1) and lemma3(F_mix(n), n + 1)
for n in range(0, 3):
    for m in range(0, 3):
        ok3 &= lemma3(t**2 * rho(m) * rho(n, t + 1), max(n + 1, m))
        ok3 &= lemma3((t - n) * (t - m) * rho(n, t + 1) * rho(m, t + 1), max(n, m) + 1)
check("section 6.3, Lemma 3: Pol[F(t) - F(t-1)] = 0 and Val[F(t) - F(t-1)] = F'(0)/2, read exactly at the poles, "
      'for F = 1/(t+1)^2 (F\'(0) = -2), t^2/(t+1)^2, -t/(t+1), the F of Lemmas 4 and 5 (n = 1..3), '
      'S of (ROW) and K of (COL) (indices 0..2)', ok3)
mp.mp.dps = 30
_F1 = t**2 / (t + 1)**2
_F0 = -t / (t + 1)
check("section 6.3, Lemma 3: the same by direct summation (20 digits): Val = 0 for F = t^2/(t+1)^2 and for the F of "
      'Lemma 4 at n = 1; Val = -1 for F = 1/(t+1)^2; Val = -1/2 for F = -t/(t+1)',
      abs(val_num(_F1 - _F1.subs(t, t - 1))) < mp.mpf(10)**(-20)
      and abs(val_num(F_sq(1) - F_sq(1).subs(t, t - 1))) < mp.mpf(10)**(-20)
      and abs(val_num(_F2 - _F2.subs(t, t - 1)) + 1) < mp.mpf(10)**(-20)
      and abs(val_num(_F0 - _F0.subs(t, t - 1)) + mp.mpf(1) / 2) < mp.mpf(10)**(-20))
mp.mp.dps = 80
check('section 6.3, proof of Lemma 3: the coefficient of 1/(t+k)^2 in F(t-1) is c_{k+1}(F) (F of Lemmas 4, 5, n = 1..3)',
      all([p[0] for p in poles(F.subs(t, t - 1), n + 1)][:n + 1] == [p[0] for p in poles(F, n + 1)][1:]
          and poles(F, n + 1)[0] == (0, 0)
          for n in range(1, 4) for F in (F_sq(n), F_mix(n))))

# =====================================================================================
# Section 7
# =====================================================================================
check('section 7.1: u_{n+1/2} = Pol[rho_{n+1} rho_n] = sum_k a_k(n+1) a_k(n) (read off the function, n = 0..4); '
      'u_{1/2}, u_{1 1/2}, u_{2 1/2}, u_{3 1/2} = 1, 13, 253, 5741',
      all(pol(rho(n + 1) * rho(n), n + 1) == uh[n] for n in range(5)) and uh[:4] == [1, 13, 253, 5741])
ok = True
for n in range(1, 7):
    ok &= zero(rho(n + 1) - rho(n) * (n + 1 - t) / (n + 1 + t)) and zero(rho(n - 1) - rho(n) * (n + t) / (n - t))
    ok &= zero(rho(n, t + 1)**2 - rho(n)**2 * t**4 / ((n - t)**2 * (n + 1 + t)**2))
    ok &= limit(t**2 * rho(n)**2, t, oo) == 1
check('section 7.2: rho_{n+1} = rho_n (n+1-t)/(n+1+t), rho_{n-1} = rho_n (n+t)/(n-t), '
      'rho_n(t+1)^2 = rho_n(t)^2 t^4/((n-t)^2 (n+1+t)^2); t^2 rho_n^2 -> 1 (n = 1..6)', ok)
ok = True
for n in range(0, 7):
    ok &= zero(F_sq(n).subs(t, t - 1) - (n + 1 - t) * (n + t) * rho(n)**2)
    ok &= zero(F_mix(n).subs(t, t - 1) - (n + 1 - t)**2 * rho(n)**2)
check('section 7.2: F(t-1) = (n+1-t)(n+t) rho_n(t)^2 for F = (n-t)(n+1+t) rho_n(t+1)^2, and '
      'F(t-1) = (n+1-t)^2 rho_n(t)^2 for F = (n-t)^2 rho_n(t+1)^2 (n = 0..6)', ok)
ok = True
for n in range(1, 7):
    for F, lim in ((F_sq(n), -1), (F_mix(n), 1)):
        den = fraction(cancel(F))[1]
        ok &= Poly(prod([(t + j)**2 for j in range(1, n + 2)]), t).rem(Poly(den, t)) == 0
        ok &= limit(F, t, oo) == lim
        ok &= cancel(F).subs(t, 0) == 0 and diff(cancel(F), t).subs(t, 0) == 0
check("section 7.2: hypotheses of Lemma 3 for both F, n = 1..6: poles at -1..-n-1, at most double; a finite limit at "
      "infinity (-1 and 1); F(0) = 0 and F'(0) = 0", ok)

# ---- 7.3
al_, be_, ga_ = symbols('alpha beta gamma')
rhs_sq = t**4 - (n_ + 1 - t) * (n_ + t) * (n_ - t) * (n_ + 1 + t)
check('section 7.3: (n+1-t)(n+t) = N + t - t^2, (n-t)(n+1+t) = N - t - t^2, their product is (N - t^2)^2 - t^2, '
      'and t^4 - (n+1-t)(n+t)(n-t)(n+1+t) = (2N+1) t^2 - N^2 (symbolic in n)',
      expand((n_ + 1 - t) * (n_ + t) - (N_ + t - t**2)) == 0 and expand((n_ - t) * (n_ + 1 + t) - (N_ - t - t**2)) == 0
      and expand((N_ + t - t**2) * (N_ - t - t**2) - ((N_ - t**2)**2 - t**2)) == 0
      and expand(rhs_sq - ((2 * N_ + 1) * t**2 - N_**2)) == 0)
ok = True
for n in range(1, 7):
    q = t**4 / ((n - t) * (n + 1 + t)) - (n + 1 - t) * (n + t)
    ok &= zero((F_sq(n) - F_sq(n).subs(t, t - 1)) / rho(n)**2 - q)
    ok &= zero((al_ * rho(n + 1) * rho(n) + be_ * rho(n)**2 + ga_ * rho(n) * rho(n - 1)) / rho(n)**2
               - (al_ * (n + 1 - t) / (n + 1 + t) + be_ + ga_ * (n + t) / (n - t)))
    ok &= zero(q * (n - t) * (n + 1 + t) - rhs_sq.subs(n_, n))
check('section 7.3: dividing by rho_n^2: left side alpha (n+1-t)/(n+1+t) + beta + gamma (n+t)/(n-t), right side '
      't^4/((n-t)(n+1+t)) - (n+1-t)(n+t); times (n-t)(n+1+t) it is t^4 - (n+1-t)(n+t)(n-t)(n+1+t) (n = 1..6)', ok)
lhs_sq = al_ * (n_ + 1 - t) * (n_ - t) + be_ * (n_ - t) * (n_ + 1 + t) + ga_ * (n_ + t) * (n_ + 1 + t)
_al = (n_ + 1)**3 / (2 * (2 * n_ + 1))
_ga = n_**3 / (2 * (2 * n_ + 1))
_be = -(3 * N_ + 1) / 2
ok = True
ok &= zero(lhs_sq.subs(t, n_) - ga_ * 2 * n_ * (2 * n_ + 1)) and expand(rhs_sq.subs(t, n_) - n_**4) == 0
ok &= zero(lhs_sq.subs(t, -n_ - 1) - al_ * (2 * n_ + 2) * (2 * n_ + 1)) and expand(rhs_sq.subs(t, -n_ - 1) - (n_ + 1)**4) == 0
ok &= expand(Poly(lhs_sq, t).coeff_monomial(t**2) - (al_ - be_ + ga_)) == 0
ok &= expand(Poly(expand(rhs_sq), t).coeff_monomial(t**2) - (2 * N_ + 1)) == 0
ok &= zero(_al + _ga - (N_ + 1) / 2) and zero(_al - _be + _ga - (2 * N_ + 1)) and zero(_be + c_ / (2 * (2 * n_ + 1)))
ok &= zero(lhs_sq.subs({al_: _al, be_: _be, ga_: _ga}) - rhs_sq)
for n in range(1, 7):
    sol = solve(Poly(expand((lhs_sq - rhs_sq).subs(n_, n)), t).all_coeffs(), [al_, be_, ga_], dict=True)
    ok &= len(sol) == 1 and sol[0] == {al_: _al.subs(n_, n), be_: _be.subs(n_, n), ga_: _ga.subs(n_, n)}
check('section 7.3, the weights: at t = n: gamma 2n(2n+1) = n^4; at t = -n-1: alpha (2n+2)(2n+1) = (n+1)^4; '
      'coefficient of t^2: alpha - beta + gamma = 2N+1; alpha + gamma = (N+1)/2; '
      'gamma = n^3/(2(2n+1)), alpha = (n+1)^3/(2(2n+1)), beta = -(3N+1)/2 = -c_n/(2(2n+1)); with them the two sides '
      'are equal (symbolic in n); they are the only solution (n = 1..6)', ok)
check('section 7.3, Lemma 4 (SQ-id): (n+1)^3 rho_{n+1} rho_n - c_n rho_n^2 + n^3 rho_n rho_{n-1} = 2(2n+1) [F(t) - F(t-1)], '
      'F(t) = (n-t)(n+1+t) rho_n(t+1)^2, c_n = (2n+1)(3n^2+3n+1), n = 1..6',
      all(zero((n + 1)**3 * rho(n + 1) * rho(n) - c(n) * rho(n)**2 + n**3 * rho(n) * rho(n - 1)
               - 2 * (2 * n + 1) * (F_sq(n) - F_sq(n).subs(t, t - 1))) for n in range(1, 7)))
check('section 7.3, Lemma 4 (SQ) for y = u: (n+1)^3 u_{n+1/2} + n^3 u_{n-1/2} = c_n u_n, exactly, n = 1..13',
      all((n + 1)**3 * uh[n] + n**3 * uh[n - 1] == c(n) * u[n] for n in range(1, NMAX)))
check('section 7.3, Lemma 4 (SQ) for y = z: the same relation for the rational parts v (z = u zeta(3) - v), exactly, n = 1..13',
      all((n + 1)**3 * vh[n] + n**3 * vh[n - 1] == c(n) * v[n] for n in range(1, NMAX)))
check('section 7.3, check n = 1, y = u: 8*13 + 1*1 = 105 = 21*5 (c_1 = 21, u_{1/2} = 1, u_1 = 5, u_{1 1/2} = 13)',
      8 * 13 + 1 * 1 == 105 == 21 * 5 and c(1) == 21 and (uh[0], u[1], uh[1]) == (1, 5, 13))
check('section 7.3, check n = 1, y = z: z_{1/2} = zeta(3) - 1, z_1 = 5 zeta(3) - 6, z_{1 1/2} = 13 zeta(3) - 125/8, '
      'and 8 z_{1 1/2} + z_{1/2} = 21 z_1 (8*125/8 + 1 = 126 = 21*6)',
      (uh[0], vh[0]) == (1, 1) and (u[1], v[1]) == (5, 6) and (uh[1], vh[1]) == (13, Fraction(125, 8))
      and 8 * vh[1] + vh[0] == 21 * v[1] == 126 and abs(8 * zh[1] + zh[0] - 21 * z[1]) < mp.mpf(10)**(-70))

# ---- 7.4
rhs_mix = t**4 - (n_ + 1 - t)**2 * (n_ + 1 + t)**2
lhs_mix = al_ * (n_ + 1 - t)**2 + be_ * (n_ + 1 - t) * (n_ + 1 + t) + ga_ * (n_ + 1 + t)**2
check('section 7.4: (n+1-t)(n+1+t) = (n+1)^2 - t^2 and t^4 - ((n+1)^2 - t^2)^2 = 2(n+1)^2 t^2 - (n+1)^4 (symbolic in n)',
      expand((n_ + 1 - t) * (n_ + 1 + t) - ((n_ + 1)**2 - t**2)) == 0
      and expand(rhs_mix - (2 * (n_ + 1)**2 * t**2 - (n_ + 1)**4)) == 0)
ok = True
for n in range(0, 7):
    q = t**4 / (n + 1 + t)**2 - (n + 1 - t)**2
    ok &= zero((F_mix(n) - F_mix(n).subs(t, t - 1)) / rho(n)**2 - q)
    ok &= zero((al_ * rho(n + 1)**2 + be_ * rho(n + 1) * rho(n) + ga_ * rho(n)**2) / rho(n)**2
               - (al_ * (n + 1 - t)**2 / (n + 1 + t)**2 + be_ * (n + 1 - t) / (n + 1 + t) + ga_))
    ok &= zero(q * (n + 1 + t)**2 - rhs_mix.subs(n_, n))
check('section 7.4: dividing by rho_n^2: left side alpha (n+1-t)^2/(n+1+t)^2 + beta (n+1-t)/(n+1+t) + gamma, right side '
      't^4/(n+1+t)^2 - (n+1-t)^2; times (n+1+t)^2 it is t^4 - (n+1-t)^2 (n+1+t)^2 (n = 0..6)', ok)
_pm = Poly(expand(lhs_mix), t)
ok = True
ok &= expand(_pm.coeff_monomial(1) - (al_ + be_ + ga_) * (n_ + 1)**2) == 0
ok &= expand(_pm.coeff_monomial(t) - (-2 * (n_ + 1) * al_ + 2 * (n_ + 1) * ga_)) == 0
ok &= expand(_pm.coeff_monomial(t**2) - (al_ - be_ + ga_)) == 0
ok &= expand(rhs_mix.subs(t, 0) + (n_ + 1)**4) == 0
sol = solve([al_ + be_ + ga_ + (n_ + 1)**2, al_ - ga_, al_ - be_ + ga_ - 2 * (n_ + 1)**2], [al_, be_, ga_], dict=True)
ok &= len(sol) == 1 and all(zero(sol[0][s] - val) for s, val in
                            ((al_, (n_ + 1)**2 / 4), (ga_, (n_ + 1)**2 / 4), (be_, -Rational(3, 2) * (n_ + 1)**2)))
ok &= zero(lhs_mix.subs({al_: (n_ + 1)**2 / 4, ga_: (n_ + 1)**2 / 4, be_: -Rational(3, 2) * (n_ + 1)**2}) - rhs_mix)
ok &= (-Rational(3, 2)) / Rational(1, 4) == -6
check('section 7.4, the weights: at t = 0: (alpha + beta + gamma)(n+1)^2 = -(n+1)^4; coefficient of t: '
      '-2(n+1) alpha + 2(n+1) gamma = 0; coefficient of t^2: alpha - beta + gamma = 2(n+1)^2; the only solution is '
      'alpha = gamma = (n+1)^2/4, beta = -(3/2)(n+1)^2, and with it the two sides are equal (symbolic in n); beta/alpha = -6', ok)
check('section 7.4, Lemma 5 (MIX-id): rho_{n+1}^2 - 6 rho_{n+1} rho_n + rho_n^2 = (4/(n+1)^2) [F(t) - F(t-1)], '
      'F(t) = (n-t)^2 rho_n(t+1)^2, n = 0..6',
      all(zero(rho(n + 1)**2 - 6 * rho(n + 1) * rho(n) + rho(n)**2
               - Rational(4, (n + 1)**2) * (F_mix(n) - F_mix(n).subs(t, t - 1))) for n in range(0, 7)))
check('section 7.4, Lemma 5 (MIX) for y = u: u_{n+1} + u_n = 6 u_{n+1/2}, exactly, n = 0..13',
      all(u[n + 1] + u[n] == 6 * uh[n] for n in range(0, NMAX)))
check('section 7.4, Lemma 5 (MIX) for y = z: the same relation for the rational parts v, exactly, n = 0..13',
      all(v[n + 1] + v[n] == 6 * vh[n] for n in range(0, NMAX)))
check("section 7.4, proof of Lemma 5 and example, n = 0: F = t^2/(t+1)^2, F' = 2t/(t+1)^3, F'(0) = 0; F has one double pole, "
      'at -1, and F(t-1) one, at 0; u_1 + u_0 - 6 u_{1/2} = 5 + 1 - 6 = 0; z_1 + z_0 = (5 zeta(3) - 6) + zeta(3) = 6 (zeta(3) - 1) = 6 z_{1/2}',
      zero(F_mix(0) - t**2 / (t + 1)**2) and zero(diff(F_mix(0), t) - 2 * t / (t + 1)**3)
      and [p[0] for p in poles(F_mix(0) - 1, 1)] == [0, 1]
      and [p[0] for p in poles(F_mix(0).subs(t, t - 1) - 1, 1)] == [1, 0]
      and u[1] + u[0] - 6 * uh[0] == 5 + 1 - 6 == 0
      and (u[0], v[0], u[1], v[1], uh[0], vh[0]) == (1, 0, 5, 6, 1, 1) and (5 + 1, 6 + 0) == (6 * 1, 6 * 1))

# =====================================================================================
# Section 8
# =====================================================================================
check('section 8, Proposition 6: 6 c_n - n^3 - (n+1)^3 = 6(2n+1)(3n^2+3n+1) - n^3 - (n+1)^3 = 34n^3 + 51n^2 + 27n + 5 (symbolic in n)',
      expand(6 * c_ - n_**3 - (n_ + 1)**3 - b_) == 0)
check('section 8, Proposition 6 (A) for y = u: (n+1)^3 u_{n+1} - b_n u_n + n^3 u_{n-1} = 0, exactly, n = 1..40',
      all((n + 1)**3 * u_long[n + 1] - b(n) * u_long[n] + n**3 * u_long[n - 1] == 0 for n in range(1, 41)))
check('section 8, Proposition 6 (A) for y = z: the same for the rational parts v, exactly, n = 1..13',
      all((n + 1)**3 * v[n + 1] - b(n) * v[n] + n**3 * v[n - 1] == 0 for n in range(1, NMAX)))
check('section 8, Proposition 6 (A) for y = z, with z_0..z_4 from the direct sums: n = 1, 2, 3 (20 digits)',
      all(abs((n + 1)**3 * _zd[(n + 1, n + 1)] - b(n) * _zd[(n, n)] + n**3 * _zd[(n - 1, n - 1)]) < mp.mpf(10)**(-20)
          for n in range(1, 4)))
check('section 8, check n = 1: 8 y_2 = 117 y_1 - y_0; 8*73 = 584 = 117*5 - 1; 8 (73 zeta(3) - 351/4) and '
      '117 (5 zeta(3) - 6) - zeta(3) are both 584 zeta(3) - 702',
      b(1) == 117 and 8 * 73 == 584 == 117 * 5 - 1 and 8 * Fraction(351, 4) == 702 == 117 * 6
      and (u[2], v[2]) == (73, Fraction(351, 4)))
s_ = 4 * (n_ + 1) * (n_ + 1 - t)**2 + 12 * (2 * n_ + 1) * (n_ + 1 - t) * (n_ + t) + 4 * n_ * (n_ + t)**2
check('section 8, certificate: s(t) = 4(n+1)(n+1-t)^2 + 12(2n+1)(n+1-t)(n+t) + 4n(n+t)^2 = 4(2n+1)(-2t^2 + t + (2n+1)^2) (symbolic in n)',
      expand(s_ - 4 * (2 * n_ + 1) * (-2 * t**2 + t + (2 * n_ + 1)**2)) == 0)
check('section 8, certificate: the weights (n+1)^3, n^3, 6 on Lemma 5 at n, Lemma 5 at n-1, Lemma 4 give the left side of (A) '
      'and the factors 4(n+1), 4n, 12(2n+1) (symbolic in n)',
      expand((n_ + 1)**3 + n_**3 - 6 * c_ + b_) == 0
      and zero((n_ + 1)**3 * 4 / (n_ + 1)**2 - 4 * (n_ + 1)) and zero(n_**3 * 4 / n_**2 - 4 * n_)
      and expand(6 * 2 * (2 * n_ + 1) - 12 * (2 * n_ + 1)) == 0)
okh = True
for n in range(1, 5):
    Rn = rho(n)**2
    okh &= zero(F_mix(n).subs(t, t - 1) - (n + 1 - t)**2 * Rn)
    okh &= zero(F_mix(n - 1).subs(t, t - 1) - (n - t)**2 * rho(n - 1)**2) and zero((n - t)**2 * rho(n - 1)**2 - (n + t)**2 * Rn)
    okh &= zero(F_sq(n).subs(t, t - 1) - (n + 1 - t) * (n + t) * Rn)
    sn = s_.subs(n_, n)
    Hm = sn * Rn                                   # H(t-1)
    okh &= zero(4 * (n + 1) * F_mix(n).subs(t, t - 1) + 4 * n * F_mix(n - 1).subs(t, t - 1)
                + 12 * (2 * n + 1) * F_sq(n).subs(t, t - 1) - Hm)
    okh &= zero((n + 1)**3 * rho(n + 1)**2 - b(n) * Rn + n**3 * rho(n - 1)**2 - (Hm.subs(t, t + 1) - Hm))
check('section 8, certificate: the three terms of s are the three functions F(t-1) (4n (n-t)^2 rho_{n-1}^2 = 4n (n+t)^2 rho_n^2), '
      'and (n+1)^3 rho_{n+1}^2 - b_n rho_n^2 + n^3 rho_{n-1}^2 = H(t) - H(t-1) with H(t-1) = s(t) rho_n(t)^2, n = 1..4', okh)


def s_cert(n, tt):
    return 4 * (2 * n + 1) * (-2 * tt**2 + tt + (2 * n + 1)**2)


def Bcert(n, k):
    return -s_cert(n, -k) * a(n, k)**2


okB = True
for n in range(1, 5):
    rhs = s_cert(n, t + 1) * rho(n, t + 1)**2 - s_cert(n, t) * rho(n)**2
    for k in range(0, n + 2):
        okB &= cancel((t + k)**2 * rhs).subs(t, -k) == Bcert(n, k) - Bcert(n, k - 1)
okB &= all(Bcert(n, k) - Bcert(n, k - 1) == (n + 1)**3 * a(n + 1, k)**2 - b(n) * a(n, k)**2 + n**3 * a(n - 1, k)**2
           for n in range(1, 13) for k in range(0, n + 3))
check('section 8, certificate read at the poles: B(n,k) = -s(-k) a_k(n)^2; the double-pole coefficient of H(t) - H(t-1) at t = -k '
      'is B(n,k) - B(n,k-1) (n = 1..4), and B(n,k) - B(n,k-1) is the k-th term of (A) for u (n = 1..12, k = 0..n+2)', okB)

# =====================================================================================
# Section 9
# =====================================================================================
ok = True
for n in range(1, 9):
    g = sum(1 / (t - j) for j in range(1, n + 1)) - sum(1 / (t + j) for j in range(0, n + 1))
    if n <= 5:
        ok &= zero(diff(rho(n), t) / rho(n) - g)
    for tt in range(n + 1, n + 61):
        ok &= abs(rho(n).subs(t, tt)) <= Rational(1, tt)
        s1 = sum(Fraction(1, tt - j) for j in range(1, n + 1))
        s2 = sum(Fraction(1, tt + j) for j in range(0, n + 1))
        ok &= 0 <= s1 <= H(n, 1) <= n and 0 <= s2 <= Fraction(n + 1, tt) <= 1 and abs(s1 - s2) <= n
check("section 9, Lemma 7: rho_n'/rho_n = sum_{j=1..n} 1/(t-j) - sum_{j=0..n} 1/(t+j) (n = 1..5); for integers n < t <= n+60: "
      "|rho_n(t)| <= 1/t, the first sum is between 0 and 1 + 1/2 + ... + 1/n <= n, the second between 0 and (n+1)/t <= 1 (n = 1..8)", ok)
check('section 9, Lemma 7: 1/t^2 < 1/(t-1) - 1/t for t = 2..2000; |z_n| <= 1 for n = 1..14',
      all(Fraction(1, tt**2) < Fraction(1, tt - 1) - Fraction(1, tt) for tt in range(2, 2001))
      and all(abs(z[n]) <= 1 for n in range(1, NMAX + 1)))
check('section 9, Proposition 8: w_1 = u_1 z_0 - u_0 z_1 = u_0 v_1 - u_1 v_0 = 6, and k^3 w_k = 6 with '
      'w_k = u_{k-1} v_k - u_k v_{k-1}, exactly, k = 1..14',
      u[0] * v[1] - u[1] * v[0] == 6
      and all(k**3 * (u[k - 1] * v[k] - u[k] * v[k - 1]) == 6 for k in range(1, NMAX + 1)))
_series = lambda n: sum(mpq(Fraction(6, k**3 * u_long[k] * u_long[k - 1])) for k in range(n + 1, 41))
check('section 9, Proposition 8: z_n/u_n = sum_{k>n} 6/(k^3 u_k u_{k-1}), n = 0..10 (the series summed to k = 40; 50 digits)',
      all(abs(z[n] / u[n] - _series(n)) < mp.mpf(10)**(-50) for n in range(0, 11)))
check('section 9, Proposition 8: 0 < z_n < 3/(n^2 u_n), n = 1..14; u_K >= a_1(K)^2 = K^2 (K+1)^2, K = 1..40',
      all(0 < z[n] < mp.mpf(3) / (n**2 * u[n]) for n in range(1, NMAX + 1))
      and all(a(K, 1)**2 == K**2 * (K + 1)**2 <= u_long[K] for K in range(1, 41)))
check('section 9, Proposition 8: 1/k^3 < 1/((k-1)k(k+1)) = (1/2)[1/((k-1)k) - 1/(k(k+1))], k = 2..300; summed over n < k <= 300 '
      'this is 1/(2n(n+1)) - 1/(2*300*301) < 1/(2n^2), n = 1..20',
      all(Fraction(1, k**3) < Fraction(1, (k - 1) * k * (k + 1))
          == (Fraction(1, (k - 1) * k) - Fraction(1, k * (k + 1))) / 2 for k in range(2, 301))
      and all(sum(Fraction(1, (k - 1) * k * (k + 1)) for k in range(n + 1, 301))
              == Fraction(1, 2 * n * (n + 1)) - Fraction(1, 2 * 300 * 301) and Fraction(1, 2 * n * (n + 1)) < Fraction(1, 2 * n * n)
              for n in range(1, 21)))
check('section 9: the partial sums of 6 sum 1/(k^3 u_k u_{k-1}) are v_n/u_n (exactly, n = 1..14): 6/5 = 1.2, 351/292 = 1.2020548, '
      '62531/52020 = 1.20205690119; zeta(3) = 1.20205690316',
      all(sum(Fraction(6, k**3 * u[k] * u[k - 1]) for k in range(1, n + 1)) == v[n] / u[n] for n in range(1, NMAX + 1))
      and [v[n] / u[n] for n in (1, 2, 3)] == [Fraction(6, 5), Fraction(351, 292), Fraction(62531, 52020)]
      and printed(mp.mpf(351) / 292, '1.2020548') and printed(mp.mpf(62531) / 52020, '1.20205690119')
      and printed(Z3, '1.20205690316'))
_p9 = 33 * n_**3 + 51 * n_**2 + 27 * n_ + 5 - 30 * (n_ + 1)**3
check('section 9, Lemma 9: b_n - n^3 = 33n^3 + 51n^2 + 27n + 5; minus 30(n+1)^3 it is 3n^3 - 39n^2 - 63n - 25, which is 380 at n = 15; '
      'its derivative 9n^2 - 78n - 63 is positive for n >= 15 (larger root below 15)',
      expand(b_ - n_**3 - (33 * n_**3 + 51 * n_**2 + 27 * n_ + 5)) == 0
      and expand(_p9 - (3 * n_**3 - 39 * n_**2 - 63 * n_ - 25)) == 0 and _p9.subs(n_, 15) == 380
      and expand(diff(_p9, n_) - (9 * n_**2 - 78 * n_ - 63)) == 0
      and max(real_roots(Poly(9 * n_**2 - 78 * n_ - 63, n_))) < 15 and (9 * 15**2 - 78 * 15 - 63) > 0)
check('section 9, Lemma 9: u_{n+1} >= 30 u_n for n = 15..40; u_15 >= 1; it already holds from n = 12 and fails at n = 11',
      all(u_long[n + 1] >= 30 * u_long[n] for n in range(12, 41)) and u_long[15] >= 1 and u_long[12] < 30 * u_long[11])
mp.mp.dps = 30
_lam4 = (1 + mp.sqrt(2))**4
check('section 9: the ratios u_{n+1}/u_n are 5, 14.6, 19.8 at n = 0, 1, 2 and 30.9 at n = 15; (1+sqrt 2)^4 = 33.97 is the larger '
      'root of x + 1/x = 34',
      all(printed(mp.mpf(u_long[n + 1]) / u_long[n], s) for n, s in ((0, '5'), (1, '14.6'), (2, '19.8'), (15, '30.9')))
      and abs(_lam4 + 1 / _lam4 - 34) < mp.mpf(10)**(-25) and _lam4 > 1 and printed(_lam4, '33.97'))
mp.mp.dps = 80

# =====================================================================================
# Section 10
# =====================================================================================
check('section 10: d_n = lcm(1..n) < 3^n for n = 1..500 (the imported fact, on a range); e^3 = 20.09 < 21 < 27 < 30; 4^3 = 64',
      all(d(n) < 3**n for n in range(1, 501)) and printed(mp.e**3, '20.09') and mp.e**3 < 21 < 27 < 30 and 4**3 == 64)
check('section 10, the theorem: q_n = d_n^3 u_n and p_n = d_n^3 v_n are integers (n <= 14); 3 d_n^3/(n^2 u_n) <= 3*27^n/30^(n-15) '
      '= 3*30^15*(27/30)^n for n = 15..41',
      all((d(n)**3 * v[n]).denominator == 1 for n in range(NMAX + 1))
      and all(Fraction(3 * d(n)**3, n**2 * u_long[n]) <= Fraction(3 * 27**n, 30**(n - 15)) == 3 * 30**15 * Fraction(27, 30)**n
              for n in range(15, 42)))
check('section 10: the bound 3*30^15*(27/30)^n falls below 1 only at n = 495',
      3 * 30**15 * Fraction(27, 30)**495 < 1 <= 3 * 30**15 * Fraction(27, 30)**494)
check('section 10: d_n^3 = 1, 8, 216, 1728 and d_n^3 z_n = 0.0103, 0.0012, 0.00061, 0.00010 for n = 1, 2, 3, 4',
      [d(n)**3 for n in range(1, 5)] == [1, 8, 216, 1728]
      and all(printed(d(n)**3 * z[n], s) for n, s in ((1, '0.0103'), (2, '0.0012'), (3, '0.00061'), (4, '0.00010'))))

# =====================================================================================
# Section 11.1 - 11.3
# =====================================================================================
check('section 11.1: 34n^3 + 51n^2 + 27n + 5 = 6 c_n - (n^3 + (n+1)^3) = (2n+1)(17n^2 + 17n + 5); the leading coefficient of c_n '
      'is 6 and 34 = 6*6 - 2 = 6^2 - 2; u_0 v_1 - u_1 v_0 = v_1 = 6',
      expand(b_ - (2 * n_ + 1) * (17 * n_**2 + 17 * n_ + 5)) == 0 and expand(b_ - 6 * c_ + n_**3 + (n_ + 1)**3) == 0
      and Poly(expand(c_), n_).LC() == 6 and 34 == 6 * 6 - 2 and u[0] * v[1] - u[1] * v[0] == v[1] == 6)
_stair_u = [1, 1, 5, 13, 73, 253, 1445, 5741, 33001]
_stair_z = ['1.202', '0.2021', '0.01028', '0.00174', '1.54e-4', '2.61e-5', '2.84e-6', '4.84e-7', '5.87e-8']
_su = [u[i // 2] if i % 2 == 0 else uh[i // 2] for i in range(9)]
_sz = [z[i // 2] if i % 2 == 0 else zh[i // 2] for i in range(9)]
print('      section 11.2, staircase z recomputed:', ', '.join(mp.nstr(x, 5) for x in _sz))
check('section 11.2, table, row u (index 0, 1/2, ..., 4): 1, 1, 5, 13, 73, 253, 1445, 5741, 33001', _su == _stair_u)
check('section 11.2, table, row z: 1.202, 0.2021, 0.01028, 0.00174, 1.54e-4, 2.61e-5, 2.84e-6, 4.84e-7, 5.87e-8 '
      '(each entry rounded to the digits printed)', all(printed(x, s) for x, s in zip(_sz, _stair_z)))
check('section 11.2: 5 + 1 = 6*1, 73 + 5 = 6*13, 8*13 + 1*1 = 21*5, 27*253 + 8*13 = 95*73 (c_1 = 21, c_2 = 95)',
      5 + 1 == 6 * 1 and 73 + 5 == 6 * 13 and 8 * 13 + 1 * 1 == 21 * 5 and 27 * 253 + 8 * 13 == 95 * 73
      and c(1) == 21 and c(2) == 95)
_rat = [z[n] / z[n + 1] for n in range(0, 14)]
print('      section 11.2, z_n/z_{n+1}, n = 0..13:', ', '.join(mp.nstr(x, 4) for x in _rat))
check('section 11.2: the ratios z_n/z_{n+1} are 117, 67, 54, 48, 45 (n = 0..4), still decrease at n = 12, where the ratio is 38.1',
      all(printed(_rat[i], s) for i, s in enumerate(['117', '67', '54', '48', '45'])) and printed(_rat[12], '38.1')
      and all(_rat[i] > _rat[i + 1] for i in range(13)) and _rat[13] > _lam4)
ok = all(cancel(rho(n + 1) / rho(n)).subs(t, -k) == Rational(n + 1 + k, n + 1 - k) for n in range(1, 6) for k in range(n + 1))
_r = 3 + 2 * mp.sqrt(2)
ok &= abs(_r**2 + 1 - 6 * _r) < mp.mpf(10)**(-60) and abs(_r - (1 + mp.sqrt(2))**2) < mp.mpf(10)**(-60)
ok &= abs((1 + 1 / mp.sqrt(2)) / (1 - 1 / mp.sqrt(2)) - _r) < mp.mpf(10)**(-60) and abs(_r + 1 / _r - 6) < mp.mpf(10)**(-60)
check('section 11.3, What 6 means: at t = -k, rho_{n+1}/rho_n = (n+1+k)/(n+1-k) (n = 1..5); r^2 + 1 - 6r = 0 at '
      'r = 3 + 2 sqrt 2 = (1+sqrt 2)^2, which is the value at k = (n+1)/sqrt 2; 6 = lambda + 1/lambda', ok)
check('section 11.3, The 6 in the series: rho_1 rho_0 = 1/t^2 - 2/t + 2/(t+1), so z_{1/2} = zeta(3) - 1; '
      '(5 zeta(3) - v_1) + zeta(3) = 6 zeta(3) - 6 gives v_1 = 6',
      zero(rho(1) * rho(0) - (1 / t**2 - 2 / t + 2 / (t + 1)))
      and val_exact(rho(1) * rho(0), 1) == (1, 0, -1) and (uh[0], vh[0]) == (1, 1) and v[1] + v[0] == 6 * vh[0] == 6)
check('section 11.3: half-step Wronskian u_n z_{n+1/2} - z_n u_{n+1/2} = v_n u_{n+1/2} - u_n v_{n+1/2} = -1/(n+1)^3, exactly, n = 0..13',
      all(v[n] * uh[n] - u[n] * vh[n] == Fraction(-1, (n + 1)**3) for n in range(0, NMAX)))
check("section 11.3, Why Lemma 3 carries (1/2) F'(0): for n = 0, rho_1 rho_0 - rho_0^2 = 2 [F(t) - F(t-1)] with "
      "F = (0-t)(1+t) rho_0(t+1)^2 = -t/(t+1), F'(0) = -1; u_{1/2} - u_0 = 0; z_{1/2} - z_0 = -1 = 2 * (1/2) F'(0)",
      c(0) == 1 and zero(F_sq(0) + t / (t + 1)) and diff(F_sq(0), t).subs(t, 0) == -1
      and zero(rho(1) * rho(0) - rho(0)**2 - 2 * (F_sq(0) - F_sq(0).subs(t, t - 1)))
      and uh[0] - u[0] == 0 and -(vh[0] - v[0]) == -1
      and val_exact(F_sq(0) - F_sq(0).subs(t, t - 1), 1) == (0, 0, Rational(-1, 2)))
qs = symbols('q0:4')
p0, p1, p2 = symbols('p0 p1 p2')
okf = True
for n in range(1, 5):
    pg = p0 + p1 * t + p2 * t**2
    Fg = pg * rho(n, t + 1)**2
    okf &= zero(Fg - Fg.subs(t, t - 1) - rho(n)**2 / (n + 1 + t)**2
                * (pg * t**4 / (t - n)**2 - pg.subs(t, t - 1) * (n + 1 + t)**2))
    okf &= Poly(t**4, t).rem(Poly(t - n, t)) != 0
    for dd in range(1, 4):
        q = sum(qs[i] * t**i for i in range(dd + 1))
        Fq = (t - n)**2 * q * rho(n, t + 1)**2
        br = t**4 * (q - q.subs(t, t - 1)) + (n + 1)**2 * (2 * t**2 - (n + 1)**2) * q.subs(t, t - 1)
        okf &= zero(Fq - Fq.subs(t, t - 1) - rho(n)**2 * br / (n + 1 + t)**2)
        okf &= expand((t - n)**2 * q * t**4 / (t - n)**2 - ((t - 1 - n)**2 * q.subs(t, t - 1)) * (n + 1 + t)**2 - br) == 0
        okf &= Poly(expand(br), t).degree() == dd + 3 and Poly(expand(br), t).LC() == dd * qs[dd]
    br0 = (n + 1)**2 * (2 * t**2 - (n + 1)**2)       # q = 1
    okf &= zero(F_mix(n) - F_mix(n).subs(t, t - 1) - rho(n)**2 * br0 / (n + 1 + t)**2)
check('section 11.3, How far the choice of F is forced: for F = p(t) rho_n(t+1)^2, F(t) - F(t-1) = rho_n^2/(n+1+t)^2 times '
      'p(t) t^4/(t-n)^2 - p(t-1)(n+1+t)^2; t-n does not divide t^4; with p = (t-n)^2 q the bracket is '
      't^4 [q(t) - q(t-1)] + (n+1)^2 [2t^2 - (n+1)^2] q(t-1), of degree d+3 with leading coefficient d*l for q of degree d = 1, 2, 3 (n = 1..4)', okf)
cc = symbols('c1:6')
okc = True
for n in range(1, 6):
    pg = p0 + p1 * t + p2 * t**2
    basis = [(n + t)**2 / (n - t)**2, (n + t) / (n - t), Integer(1), (n + 1 - t) / (n + 1 + t), (n + 1 - t)**2 / (n + 1 + t)**2]
    stair = [rho(n - 1)**2, rho(n) * rho(n - 1), rho(n)**2, rho(n + 1) * rho(n), rho(n + 1)**2]
    okc &= all(zero(stair[i] - rho(n)**2 * basis[i]) for i in range(5))
    okc &= limit(t * (t**4 / ((n - t)**2 * (n + 1 + t)**2) - 1), t, oo) == -2
    E = pg.subs(t, t + 1) * t**4 / ((n - t)**2 * (n + 1 + t)**2) - pg - sum(cc[i] * basis[i] for i in range(5))
    num = Poly(expand(fraction(together(E))[0]), t)
    unknowns = [p0, p1, p2] + list(cc)
    M5 = Matrix([[co.coeff(x) for x in unknowns] for co in [expand(e) for e in num.all_coeffs()]])
    okc &= len(M5.nullspace()) == 3                      # every p gives a five-term relation, and only one
    M3 = M5.col_join(Matrix([[1 if x == cc[1] else 0 for x in unknowns], [1 if x == cc[3] else 0 for x in unknowns]]))
    ns = M3.nullspace()
    okc &= len(ns) == 1
    if len(ns) == 1:
        w = ns[0] / ns[0][2] * (-8 * (2 * n + 1))        # normalise the t^2 coefficient of p to that of s
        sn = Poly(expand(s_cert(n, t)), t)
        okc &= list(w) == [sn.coeff_monomial(1), sn.coeff_monomial(t), sn.coeff_monomial(t**2),
                           n**3, 0, -b(n), 0, (n + 1)**3]
check('section 11.3, the count: the five staircase terms are rho_n^2 times (n+t)^2/(n-t)^2, (n+t)/(n-t), 1, (n+1-t)/(n+1+t), '
      '(n+1-t)^2/(n+1+t)^2; t^4/((n-t)^2 (n+1+t)^2) = 1 - 2/t + O(1/t^2); every p of degree <= 2 gives exactly one five-term relation '
      'with H(t-1) = p(t) rho_n(t)^2; the p whose two mixed coefficients vanish is s of section 8 up to a factor, and the relation is (A) (n = 1..5)', okc)

# =====================================================================================
# Section 11.4
# =====================================================================================
check('section 11.4: U(n,m) = Pol[rho_n rho_m] = sum_k a_k(n) a_k(m) (read off the function, n, m <= 3); U, V symmetric; '
      'u_n = U(n,n), u_{n+1/2} = U(n+1,n); U(1,0) = 1, U(2,1) = 13',
      all(pol(rho(n) * rho(m), max(n, m)) == U(n, m) for n in range(4) for m in range(4))
      and all(U(n, m) == U(m, n) and V(n, m) == V(m, n) for n in range(7) for m in range(7))
      and U(1, 0) == 1 and U(2, 1) == 13)


def S_row(n, m, tt=t):
    return tt**2 * rho(m, tt) * rho(n, tt + 1)


okrow = okstep = True
for n in range(1, 6):
    N = n * (n + 1)
    W = t * ((N + 1) * t - N) / (t**2 + t - N)
    okstep &= zero(rho(n + 1) - rho(n) + 2 * t * rho(n) / (n + 1 + t)) and zero(rho(n) - rho(n - 1) + 2 * t * rho(n) / (n - t))
    lhs = (n + 1)**3 * (rho(n + 1) - rho(n)) - n**3 * (rho(n) - rho(n - 1))
    okstep &= zero(lhs + 2 * t * rho(n) * ((n + 1)**3 * (n - t) - n**3 * (n + 1 + t)) / ((n + 1 + t) * (n - t)))
    okstep &= zero(lhs + 2 * (2 * n + 1) * W * rho(n))
    for m in range(0, 4):
        M = m * (m + 1)
        S = S_row(n, m)
        okrow &= zero((n + 1)**3 * (rho(n + 1) * rho(m) - rho(n) * rho(m)) - n**3 * (rho(n) * rho(m) - rho(n - 1) * rho(m))
                      - 2 * M * (2 * n + 1) * rho(n) * rho(m) + 2 * (2 * n + 1) * (S - S.subs(t, t - 1)))
        okstep &= zero(S.subs(t, t - 1) - (t**2 - t - M) * rho(m) * rho(n))
        okstep &= zero(S - t**4 * rho(m) * rho(n) / (t**2 + t - N))
        okstep &= zero(S - S.subs(t, t - 1) - (W + M) * rho(n) * rho(m))
        okstep &= cancel(t * rho(m)).subs(t, 0) == 1 and diff(cancel(S), t).subs(t, 0) == rho(n).subs(t, 1) == 0
        okstep &= limit(S, t, oo) == (-1)**(n + m)
okstep &= expand((n_ + 1)**3 * (n_ - t) - n_**3 * (n_ + 1 + t) - (2 * n_ + 1) * (N_ - (N_ + 1) * t)) == 0
okstep &= expand((n_ + 1 + t) * (n_ - t) + (t**2 + t - N_)) == 0
okstep &= expand(t**4 - (t**2 - t) * (t**2 + t - N_) - t * ((N_ + 1) * t - N_)) == 0
check('section 11.4 (ROW): (n+1)^3 (rho_{n+1} rho_m - rho_n rho_m) - n^3 (rho_n rho_m - rho_{n-1} rho_m) - 2M(2n+1) rho_n rho_m '
      '= -2(2n+1) [S(t) - S(t-1)], S(t) = t^2 rho_m(t) rho_n(t+1), n = 1..5, m = 0..3', okrow)
check('section 11.4, proof of (ROW): rho_{n+1} - rho_n = -2t rho_n/(n+1+t), rho_n - rho_{n-1} = -2t rho_n/(n-t); the form '
      '-2(2n+1) W(t) rho_n with W = t[(N+1)t - N]/(t^2+t-N); the bracket (2n+1)[N - (N+1)t] and the denominator -(t^2+t-N) (symbolic in n); '
      'S(t-1) = (t^2-t-M) rho_m rho_n; S(t) = t^4 rho_m rho_n/(t^2+t-N); t^4 - (t^2-t)(t^2+t-N) = t[(N+1)t - N]; '
      "S(t) - S(t-1) = (W + M) rho_n rho_m; t rho_m(t) = 1 at t = 0; S'(0) = rho_n(1) = 0; finite limit (n = 1..5, m = 0..3)", okstep)
check('section 11.4 (R) for f = U: (n+1)^3 U(n+1,m) + n^3 U(n-1,m) = [n^3 + (n+1)^3 + 2m(m+1)(2n+1)] U(n,m), exactly, n = 1..10, m = 0..10',
      all((n + 1)**3 * U(n + 1, m) + n**3 * U(n - 1, m) == (n**3 + (n + 1)**3 + 2 * m * (m + 1) * (2 * n + 1)) * U(n, m)
          for n in range(1, 11) for m in range(0, 11)))
check('section 11.4 (R) for f = Z: the same relation for the rational parts V, exactly, n = 1..8, m = 0..8',
      all((n + 1)**3 * V(n + 1, m) + n**3 * V(n - 1, m) == (n**3 + (n + 1)**3 + 2 * m * (m + 1) * (2 * n + 1)) * V(n, m)
          for n in range(1, 9) for m in range(0, 9)))
check('section 11.4, at m = n: S(t) = t^2 rho_n(t) rho_n(t+1) = -(n-t)(n+1+t) rho_n(t+1)^2 = -F of Lemma 4 (n = 1..6), '
      'and n^3 + (n+1)^3 + 2N(2n+1) = c_n (symbolic in n)',
      all(zero(S_row(n, n) + F_sq(n)) for n in range(1, 7))
      and expand(n_**3 + (n_ + 1)**3 + 2 * N_ * (2 * n_ + 1) - c_) == 0)
c1, c0, kap, gam = symbols('c1 c0 kappa gamma_')
N0, M0 = symbols('N0 M0')
okw = True
for n in range(1, 7):
    N = n * (n + 1)
    L = (n * c1 - (n + 1) * c0) - (c1 + c0) * t
    okw &= zero(c1 * (rho(n + 1) - rho(n)) - c0 * (rho(n) - rho(n - 1)) - 2 * t * rho(n) * L / (t**2 + t - N))
    okw &= expand((n * c1 - (n + 1) * c0) * (N + 1) - (c1 + c0) * N - (n**3 * c1 - (n + 1)**3 * c0)) == 0
    okw &= expand(c1 * (n * (N + 1) - N) - c0 * ((n + 1) * (N + 1) + N) - (n**3 * c1 - (n + 1)**3 * c0)) == 0
    okw &= n * (N + 1) - N == n**3 and (n + 1) * (N + 1) + N == (n + 1)**3
    # 2 t L + kappa (t^2+t-N) = gamma (t[(N+1)t - N] + M (t^2+t-N)): solve for kappa, gamma, c1 with c0 free
    for m in range(0, 4):
        M = m * (m + 1)
        eq = Poly(expand(2 * t * L + kap * (t**2 + t - N) - gam * (t * ((N + 1) * t - N) + M * (t**2 + t - N))), t).all_coeffs()
        sol = solve(eq, [kap, gam, c1], dict=True)
        okw &= len(sol) == 1 and sol[0][c1] == Rational((n + 1)**3, n**3) * c0 and expand(sol[0][kap] - sol[0][gam] * M) == 0
_Lg = symbols('L0')
okw &= expand((2 * t * _Lg + kap * (t**2 + t - N0) - gam * (t * ((N0 + 1) * t - N0) + M0 * (t**2 + t - N0))).subs(t, 0)
              - (-N0) * (kap - gam * M0)) == 0
check("section 11.4, the weights are forced: c'(rho_{n+1} - rho_n) - c(rho_n - rho_{n-1}) = 2t rho_n L(t)/(t^2+t-N), "
      "L = (n c' - (n+1)c) - (c' + c)t; the condition 2t L + kappa (t^2+t-N) = gamma (t[(N+1)t - N] + M(t^2+t-N)) gives kappa = gamma M "
      "(at t = 0) and n^3 c' = (n+1)^3 c; n(N+1) - N = n^3, (n+1)(N+1) + N = (n+1)^3 (n = 1..6, m = 0..3)", okw)
check('section 11.4, row 0: U(n,0) = 1 and V(n,0) = H_n^(3), so Z(n,0) = zeta(3) - H_n^(3) (exactly, n = 0..14); Z(1,0) = z_{1/2} = zeta(3) - 1; '
      'at m = 0 (R) reads (n+1)^3 (y_{n+1} - y_n) = n^3 (y_n - y_{n-1}), and y_{n+1} - y_n = -1/(n+1)^3',
      all(U(n, 0) == 1 and V(n, 0) == H(n, 3) for n in range(0, NMAX + 1)) and (U(1, 0), V(1, 0)) == (1, 1)
      and all((n + 1)**3 * (-H(n + 1, 3) + H(n, 3)) == n**3 * (-H(n, 3) + H(n - 1, 3)) == -1 for n in range(1, 30)))
ok0 = zero(rho(1) - rho(0) + 2 * t * rho(0) / (1 + t))
for m in range(0, 4):
    M = m * (m + 1)
    S = S_row(0, m)
    ok0 &= zero(rho(1) * rho(m) - (1 + 2 * M) * rho(0) * rho(m) + 2 * (S - S.subs(t, t - 1)))
    ok0 &= diff(cancel(S), t).subs(t, 0) == rho(0).subs(t, 1) == 1
    ok0 &= val_exact(S - S.subs(t, t - 1), m + 1) == (0, 0, Rational(1, 2))
check("section 11.4, the case n = 0: rho_1 - rho_0 = -2t rho_0/(1+t); rho_1 rho_m - (1+2M) rho_0 rho_m = -2 [S(t) - S(t-1)], "
      "S(t) = t^2 rho_m(t) rho_0(t+1); S'(0) = rho_0(1) = 1 and Val[S(t) - S(t-1)] = 1/2 (m = 0..3)", ok0)
check('section 11.4, the case n = 0: U(1,m) = (1+2M) U(0,m) and Z(1,m) - (1+2M) Z(0,m) = -1, that is '
      'V(1,m) = (1+2M) V(0,m) + 1, exactly, m = 0..12',
      all(U(1, m) == (1 + 2 * m * (m + 1)) * U(0, m) and V(1, m) == (1 + 2 * m * (m + 1)) * V(0, m) + 1 for m in range(13)))


def K_col(n, l, tt=t):
    return (tt - n) * (tt - l) * rho(n, tt + 1) * rho(l, tt + 1)


okcol = okcs = True
for n in range(0, 5):
    for l in range(0, 5):
        aa, bb = n + 1, l + 1
        r = (bb - aa) * (aa**2 - aa * bb + bb**2)
        K = K_col(n, l)
        left = bb**3 * rho(n) * rho(l + 1) - aa**3 * rho(n + 1) * rho(l) - r * rho(n) * rho(l)
        okcol &= zero(left - 2 * (aa - bb) * (K - K.subs(t, t - 1)))
        okcs &= zero(left - 2 * (aa - bb) * rho(n) * rho(l) * ((aa**2 + bb**2) * t**2 - aa**2 * bb**2) / ((t + aa) * (t + bb)))
        okcs &= zero(K - t**4 * rho(n) * rho(l) / ((t + aa) * (t + bb))) and zero(K.subs(t, t - 1) - (t - aa) * (t - bb) * rho(n) * rho(l))
        okcs &= zero((t - n) * rho(n, t + 1) - t**2 * rho(n) / (t + aa))
        okcs &= cancel((t - n) * rho(n, t + 1)).subs(t, 0) == 0 and diff(cancel(K), t).subs(t, 0) == 0 and limit(K, t, oo) == (-1)**(n + l)
        if l == n:
            okcs &= r == 0 and zero(K - F_mix(n))
_a, _b = symbols('a b')
okcs &= expand(t**4 - (t**2 - _a**2) * (t**2 - _b**2) - ((_a**2 + _b**2) * t**2 - _a**2 * _b**2)) == 0
check('section 11.4 (COL): b^3 rho_n rho_{l+1} - a^3 rho_{n+1} rho_l - r rho_n rho_l = 2(a-b) [K(t) - K(t-1)], a = n+1, b = l+1, '
      'r = (b-a)(a^2 - ab + b^2), K(t) = (t-n)(t-l) rho_n(t+1) rho_l(t+1), n, l = 0..4', okcol)
check('section 11.4, proof of (COL): the left side is 2(a-b) rho_n rho_l [(a^2+b^2)t^2 - a^2 b^2]/((t+a)(t+b)); '
      '(t-n) rho_n(t+1) = t^2 rho_n(t)/(t+a); K(t) = t^4 rho_n rho_l/((t+a)(t+b)); K(t-1) = (t-a)(t-b) rho_n rho_l; '
      "t^4 - (t^2-a^2)(t^2-b^2) = (a^2+b^2)t^2 - a^2 b^2; K'(0) = 0; finite limit; at l = n, r = 0 and K is the F of Lemma 5 (n, l = 0..4)", okcs)
check('section 11.4 (COL) for f = U and f = Z: (l+1)^3 f(n,l+1) = (n+1)^3 f(n+1,l) + r f(n,l), exactly for U and for the '
      'rational parts V, n, l = 0..6',
      all((l + 1)**3 * f(n, l + 1) == (n + 1)**3 * f(n + 1, l) + (l - n) * ((n + 1)**2 - (n + 1) * (l + 1) + (l + 1)**2) * f(n, l)
          for f in (U, V) for n in range(7) for l in range(7)))

print()
if FAILED:
    print('FAILED:', len(FAILED))
    for f in FAILED:
        print('  -', f)
    sys.exit(1)
print('all checks passed')
