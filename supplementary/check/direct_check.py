"""Check every formula of the appendix "The recurrence without half-steps: one identity instead of two".

Run (from the directory compute/ of the repository):
    uv run python ../zeta3/check/direct_check.py
Prints one line per check ("ok" or "FAIL", then what was checked), ends with "ALL OK", and exits
with status 1 if any check fails.

What is checked, and over what range:
  symbolic in n and t   the polynomial equation (called (D.1) below) obtained from the three-squares identity, its
                        degree, the five conditions (values and first derivatives at t = n and
                        t = -n-1, value at t = 0), the solution a : b : c = 4(n+1) : 12(2n+1) : 4n,
                        (A, B, C) = ((n+1)^3, -b_n, n^3), p = s, the forms of b_n, and that the
                        solutions of the linear system form a line (rank 5 of a 5 x 6 matrix);
  exact, n = 1..6       the identity (n+1)^3 rho_{n+1}^2 - b_n rho_n^2 + n^3 rho_{n-1}^2
                        = s(t+1) rho_n(t+1)^2 - s(t) rho_n(t)^2 as rational functions of t; the
                        hypotheses of Lemma 3 for H(t) = s(t+1) rho_n(t+1)^2; the recurrence (A) for
                        u_n and for the rational parts v_n (Lemma 2), hence for z_n;
  symbolic in n and t   the direct identity as the sum of the three half-step identities with
                        weights (n+1)^3, n^3, 6; the coefficients of the mixed products;
  symbolic; n = 1..6    the zeta(2) analogue: one identity for rho_n sigma_n with a quadratic
                        certificate (symbolic after division by rho_n sigma_n; exact in t for
                        n = 1..6, with the hypotheses of Lemma 3').
"""
import sys
from fractions import Fraction
from math import comb, factorial

from sympy import Matrix, Poly, Rational, cancel, denom, diff, expand, limit, oo, prod, roots, symbols, together

t, n = symbols('t n')
A, B, C, a, b, c = symbols('A B C a b c')
FAILED = []


def check(cond, what):
    ok = bool(cond)
    print(('ok   ' if ok else 'FAIL ') + what)
    if not ok:
        FAILED.append(what)


def zero(e):
    return cancel(together(e)) == 0


N = n * (n + 1)
bn = 34 * n**3 + 51 * n**2 + 27 * n + 5
cn = (2 * n + 1) * (3 * n**2 + 3 * n + 1)
x = n + 1 - t
y = n + t
p = a * x**2 + b * x * y + c * y**2
s = 4 * (2 * n + 1) * (-2 * t**2 + t + (2 * n + 1)**2)


def rho(k, T):
    return prod([(j - T) for j in range(1, k + 1)]) / prod([(T + j) for j in range(0, k + 1)])


# ---------------------------------------------------------------- 1. the polynomial equation (D.1)
print('1. the polynomial equation (D.1), symbolic in n and t')
lhs = A * (n + 1 - t)**2 * (n - t)**2 + B * (n - t)**2 * (n + 1 + t)**2 + C * (n + t)**2 * (n + 1 + t)**2
rhs = p.subs(t, t + 1) * t**4 - p * (n - t)**2 * (n + 1 + t)**2
D = expand(lhs - rhs)
check(zero((n - t) * (n + 1 + t) - (N - t - t**2)), '(n-t)(n+1+t) = N - t - t^2')
check(Poly(expand(rhs), t).degree() <= 4, 'right side of (D.1) has degree <= 4 in t (the terms t^6, t^5 cancel)')
check(Poly(D, t).degree() <= 4, 'both sides of (D.1) have degree <= 4 in t')
check(zero(x + y - (2 * n + 1)), 'x + y = 2n+1')
check(zero(p.subs(t, -n) - a * (2 * n + 1)**2), 'p(-n) = a (2n+1)^2')
check(zero(p.subs(t, n + 1) - c * (2 * n + 1)**2), 'p(n+1) = c (2n+1)^2')
check(zero(diff(p, t).subs(t, -n) - (2 * n + 1) * (b - 2 * a)), "p'(-n) = (2n+1)(b-2a)")
check(zero(diff(p, t).subs(t, n + 1) - (2 * n + 1) * (2 * c - b)), "p'(n+1) = (2n+1)(2c-b)")
check(zero(p.subs(t, 0) - (a * (n + 1)**2 + b * N + c * n**2)), 'p(0) = a(n+1)^2 + bN + cn^2')
# x^2, xy, y^2 span the polynomials of degree <= 2
M3 = Matrix([[Poly(expand(q), t).coeff_monomial(t**k) for k in range(3)] for q in (x**2, x * y, y**2)])
check(zero(M3.det() - (2 * n + 1)**3),
      'x^2, xy, y^2 are a basis of the polynomials of degree <= 2 (determinant (2n+1)^3)')

# ---------------------------------------------------------------- 2. the five conditions
print('2. the five conditions, symbolic in n')
# value at t = n
check(zero(lhs.subs(t, n) - C * 4 * n**2 * (2 * n + 1)**2), 'left side at t = n is C 4n^2(2n+1)^2')
check(zero(rhs.subs(t, n) - c * (2 * n + 1)**2 * n**4), 'right side at t = n is c (2n+1)^2 n^4')
# value at t = -n-1
check(zero(lhs.subs(t, -n - 1) - A * 4 * (n + 1)**2 * (2 * n + 1)**2), 'left side at t = -n-1 is A 4(n+1)^2(2n+1)^2')
check(zero(rhs.subs(t, -n - 1) - a * (2 * n + 1)**2 * (n + 1)**4), 'right side at t = -n-1 is a (2n+1)^2 (n+1)^4')
# derivative at t = n
check(zero(diff(lhs, t).subs(t, n) - C * 4 * n * (2 * n + 1) * (4 * n + 1)),
      "derivative of the left side at t = n is C 4n(2n+1)(4n+1)")
check(zero(diff(rhs, t).subs(t, n) - (n**4 * (2 * n + 1) * (2 * c - b) + 4 * n**3 * c * (2 * n + 1)**2)),
      "derivative of the right side at t = n is n^4(2n+1)(2c-b) + 4n^3 c(2n+1)^2")
e_n = (diff(lhs, t) - diff(rhs, t)).subs(t, n).subs(C, c * n**2 / 4)
check(zero(e_n - n**3 * (2 * n + 1) * (n * b - 3 * (2 * n + 1) * c)),
      'with C = c n^2/4 the derivative condition at t = n is  n b = 3(2n+1) c')
# derivative at t = -n-1
check(zero(diff(lhs, t).subs(t, -n - 1) + A * 4 * (n + 1) * (2 * n + 1) * (4 * n + 3)),
      "derivative of the left side at t = -n-1 is -A 4(n+1)(2n+1)(4n+3)")
check(zero(diff(rhs, t).subs(t, -n - 1) - ((n + 1)**4 * (2 * n + 1) * (b - 2 * a) - 4 * (n + 1)**3 * a * (2 * n + 1)**2)),
      "derivative of the right side at t = -n-1 is (n+1)^4(2n+1)(b-2a) - 4(n+1)^3 a(2n+1)^2")
e_m = (diff(lhs, t) - diff(rhs, t)).subs(t, -n - 1).subs(A, a * (n + 1)**2 / 4)
check(zero(e_m + (n + 1)**3 * (2 * n + 1) * ((n + 1) * b - 3 * (2 * n + 1) * a)),
      'with A = a (n+1)^2/4 the derivative condition at t = -n-1 is  (n+1) b = 3(2n+1) a')
# the counts 4 - 1 = 3 in the text: logarithmic derivatives
check(zero(Rational(2) / (2 * n) + Rational(2) / (2 * n + 1) - 4 / n - (2 / (2 * n + 1) - 3 / n)),
      "log-derivative count at t = n: 1/n + 2/(2n+1) - 4/n = 2/(2n+1) - 3/n")
# value at t = 0
check(zero(lhs.subs(t, 0) - N**2 * (A + B + C)), 'left side at t = 0 is N^2 (A+B+C)')
check(zero(rhs.subs(t, 0) + N**2 * p.subs(t, 0)), 'right side at t = 0 is -N^2 p(0)')

# ---------------------------------------------------------------- 3. the solution
print('3. the solution, symbolic in n')
sol = {a: 4 * (n + 1), b: 12 * (2 * n + 1), c: 4 * n, A: (n + 1)**3, B: -bn, C: n**3}
check(zero(sol[b] * n - 3 * (2 * n + 1) * sol[c]) and zero(sol[b] * (n + 1) - 3 * (2 * n + 1) * sol[a]),
      'a = 4(n+1), b = 12(2n+1), c = 4n satisfy both derivative conditions')
check(zero(sol[A] - sol[a] * (n + 1)**2 / 4) and zero(sol[C] - sol[c] * n**2 / 4), 'A = a(n+1)^2/4 = (n+1)^3, C = c n^2/4 = n^3')
check(zero(p.subs(sol) - s), 'p = 4(n+1)x^2 + 12(2n+1)xy + 4n y^2 = 4(2n+1)(-2t^2+t+(2n+1)^2) = s')
check(zero(s.subs(t, 0) - 4 * (2 * n + 1)**3), 's(0) = 4(2n+1)^3')
check(zero(4 * (n + 1)**3 + 12 * (2 * n + 1) * N + 4 * n**3 - 4 * (2 * n + 1)**3), '4(n+1)^3 + 12(2n+1)N + 4n^3 = 4(2n+1)^3')
check(zero((n + 1)**3 + n**3 - (2 * n + 1) * (N + 1)), '(n+1)^3 + n^3 = (2n+1)(N+1)')
check(zero(4 * N + 1 - (2 * n + 1)**2), '4N+1 = (2n+1)^2')
check(zero(bn - (4 * (2 * n + 1)**3 + (n + 1)**3 + n**3)), 'b_n = 4(2n+1)^3 + (n+1)^3 + n^3')
check(zero(bn - (2 * n + 1) * (17 * N + 5)), 'b_n = (2n+1)(17N+5)')
check(zero(bn - (6 * cn - n**3 - (n + 1)**3)), 'b_n = 6 c_n - n^3 - (n+1)^3')
check(zero(6 * cn - (4 * (2 * n + 1)**3 + 2 * ((n + 1)**3 + n**3))), '6 c_n = 4(2n+1)^3 + 2(n^3 + (n+1)^3)')
check(zero(s.subs(t, -n) - 4 * (2 * n + 1)**2 * (n + 1)) and zero(s.subs(t, n + 1) - 4 * (2 * n + 1)**2 * n),
      's(-n) = 4(2n+1)^2 (n+1), s(n+1) = 4(2n+1)^2 n')
check(expand(D.subs(sol)) == 0, '(D.1) holds identically in n and t with these six values')
# the solutions form a line
unk = [A, B, C, a, b, c]
rows = [[Poly(D, t).coeff_monomial(t**k).coeff(u) for u in unk] for k in range(5)]
M = Matrix(rows)
check(all(expand(Poly(D, t).coeff_monomial(t**k) - sum(r * u for r, u in zip(rows[k], unk))) == 0 for k in range(5)),
      '(D.1) is five linear equations (coefficients of t^0..t^4) in A, B, C, a, b, c')
ns = M.nullspace()
check(len(ns) == 1, 'the 5 x 6 system has rank 5 for symbolic n: its solutions form a line')
v = ns[0]
v = (v * (sol[c] / v[5])).applyfunc(cancel)
check(all(zero(v[i] - sol[u]) for i, u in enumerate(unk)), 'the line is spanned by ((n+1)^3, -b_n, n^3; 4(n+1), 12(2n+1), 4n)')
for nn in range(1, 7):
    check(M.subs(n, nn).rank() == 5, f'rank 5 at n = {nn}')

# ---------------------------------------------------------------- 4. the identity as rational functions
print('4. the identity of the lemma')
# symbolic: quotients by rho_n(t)^2 from rules (a), (b)
q_up = (n + 1 - t)**2 / (n + 1 + t)**2
q_dn = (n + t)**2 / (n - t)**2
q_sh = t**4 / ((n - t)**2 * (n + 1 + t)**2)
check(zero((n + 1)**3 * q_up - bn + n**3 * q_dn - (s.subs(t, t + 1) * q_sh - s)),
      'divided by rho_n(t)^2 (rules (a), (b)): identity holds, symbolic in n and t')
for nn in range(1, 7):
    sn = s.subs(n, nn)
    L = (nn + 1)**3 * rho(nn + 1, t)**2 - bn.subs(n, nn) * rho(nn, t)**2 + nn**3 * rho(nn - 1, t)**2
    R = sn.subs(t, t + 1) * rho(nn, t + 1)**2 - sn * rho(nn, t)**2
    check(zero(L - R), f'n = {nn}: (n+1)^3 rho_(n+1)^2 - b_n rho_n^2 + n^3 rho_(n-1)^2 = H(t) - H(t-1), exact in t')
    check(zero(rho(nn + 1, t) - rho(nn, t) * (nn + 1 - t) / (nn + 1 + t))
          and zero(t**2 * rho(nn, t) - (t - nn) * (t + nn + 1) * rho(nn, t + 1)), f'n = {nn}: rules (a) and (b)')
    H = cancel(sn.subs(t, t + 1) * rho(nn, t + 1)**2)
    den = Poly(denom(H), t)
    rts = roots(den)
    check(set(rts.keys()) == set(range(-nn - 1, 0)) and all(m <= 2 for m in rts.values()),
          f'n = {nn}: poles of H at -1..-{nn + 1}, order <= 2')
    check(limit(H, t, oo) == -8 * (2 * nn + 1), f'n = {nn}: H has the finite limit -8(2n+1) at infinity')
    check(H.subs(t, 0) == 0 and diff(H, t).subs(t, 0) == 0, f"n = {nn}: H(0) = 0 and H'(0) = 0")


# the recurrence (A) for u and v (Lemma 2), exact
def ak(m, k):
    return comb(m, k) * comb(m + k, k)


def Hk(k, r):
    return sum(Fraction(1, j**r) for j in range(1, k + 1))


def u(m):
    return sum(ak(m, k)**2 for k in range(m + 1))


def vv(m):
    tot = sum(ak(m, k)**2 * Hk(k, 3) for k in range(m + 1))
    for k in range(m + 1):
        for l in range(m + 1):
            if k != l:
                tot += Fraction((-1)**(k + l) * ak(m, k) * ak(m, l), l - k) * Hk(k, 2)
    return tot


check(u(0) == 1 and u(1) == 5 and vv(0) == 0 and vv(1) == 6, 'u_0 = 1, u_1 = 5, v_0 = 0, v_1 = 6')
for nn in range(1, 7):
    bb = 34 * nn**3 + 51 * nn**2 + 27 * nn + 5
    check((nn + 1)**3 * u(nn + 1) - bb * u(nn) + nn**3 * u(nn - 1) == 0
          and (nn + 1)**3 * vv(nn + 1) - bb * vv(nn) + nn**3 * vv(nn - 1) == 0,
          f'n = {nn}: (A) for u_n and for v_n (hence for z_n = u_n zeta(3) - v_n)')

# ---------------------------------------------------------------- 5. comparison with the half-steps
print('5. the comparison, symbolic in n and t (quotients by rho_n(t)^2)')
m_up = (n + 1 - t) / (n + 1 + t)      # rho_{n+1} / rho_n
m_dn = (n + t) / (n - t)              # rho_{n-1} / rho_n
Fmix_n = (x**2, (n + 1)**2 / 4 * (m_up**2 - 6 * m_up + 1))                   # p, relation: Lemma 5 at n
Fmix_n1 = (y**2, n**2 / 4 * (1 - 6 * m_dn + m_dn**2))                        # Lemma 5 at n-1
Fsq = (x * y, ((n + 1)**3 * m_up - cn + n**3 * m_dn) / (2 * (2 * n + 1)))    # Lemma 4
for name, (pp, rel) in (('Lemma 5 at n, p = x^2', Fmix_n), ('Lemma 5 at n-1, p = y^2', Fmix_n1), ('Lemma 4, p = xy', Fsq)):
    check(zero(pp.subs(t, t + 1) * q_sh - pp - rel), name + ': H_p(t) - H_p(t-1) is the stated combination')
wsum = 4 * (n + 1) * Fmix_n[1] + 4 * n * Fmix_n1[1] + 12 * (2 * n + 1) * Fsq[1]
check(zero(wsum - ((n + 1)**3 * q_up - bn + n**3 * q_dn)),
      '(n+1)^3 [MIX-id at n] + n^3 [MIX-id at n-1] + 6 [SQ-id] = the direct identity (mixed products cancel)')
check(zero(4 * (n + 1) * x**2 + 12 * (2 * n + 1) * x * y + 4 * n * y**2 - s), 's = 4(n+1)x^2 + 12(2n+1)xy + 4n y^2')
# coefficients of the two mixed products for p = a x^2 + b xy + c y^2
co_up = -Rational(3, 2) * (n + 1)**2 * a + (n + 1)**3 / (2 * (2 * n + 1)) * b
co_dn = -Rational(3, 2) * n**2 * c + n**3 / (2 * (2 * n + 1)) * b
check(zero(co_up.subs(sol)) and zero(co_dn.subs(sol)), 'both mixed coefficients vanish for a, b, c = 4(n+1), 12(2n+1), 4n')
check(zero(co_up * 2 * (2 * n + 1) / (n + 1)**2 - ((n + 1) * b - 3 * (2 * n + 1) * a))
      and zero(co_dn * 2 * (2 * n + 1) / n**2 - (n * b - 3 * (2 * n + 1) * c)),
      'the two derivative conditions are, up to factors, the vanishing of the two mixed coefficients')
# numbers in the comparison
check(all(Poly(expand(e), t).degree() == 2 for e in (
    (n + 1 - t) * (n - t), (n - t) * (n + 1 + t), (n + t) * (n + 1 + t), (n + 1 - t)**2, (n + 1 + t)**2)),
      'half-steps: the polynomials compared in Sections 7.3, 7.4 are quadratic')
check(Poly(expand(lhs), t).degree() == 4, 'direct: the polynomials compared are quartic')
check(8 * 73 == 117 * 5 - 1 and 117 == 4 * 27 + 8 + 1, 'n = 1: 8*73 = 117*5 - 1, and b_1 = 117 = 4*27 + 8 + 1')

# ---------------------------------------------------------------- 6. zeta(2)
print('6. the zeta(2) analogue, exact for n = 1..6')


def sigma(k, T):
    return factorial(k) / prod([(T + j) for j in range(0, k + 1)])


s2 = -t**2 + 3 * (2 * n + 1) * t + 11 * n**2 + 9 * n + 2
# symbolic, divided by rho_n sigma_n
r_up = (n + 1 - t) * (n + 1) / (n + 1 + t)**2
r_dn = (n + t)**2 / ((n - t) * n)
r_sh = t**3 / ((t - n) * (t + n + 1)**2)
check(zero((n + 1)**2 * r_up - (11 * n**2 + 11 * n + 3) - n**2 * r_dn - (s2.subs(t, t + 1) * r_sh - s2)),
      'divided by rho_n sigma_n: (n+1)^2 rho_(n+1)sigma_(n+1) - (11n^2+11n+3) rho_n sigma_n - n^2 rho_(n-1)sigma_(n-1) '
      '= H(t) - H(t-1), H(t-1) = (-t^2 + 3(2n+1)t + 11n^2+9n+2) rho_n sigma_n, symbolic in n and t')
for nn in range(1, 7):
    s2n = s2.subs(n, nn)
    L = ((nn + 1)**2 * rho(nn + 1, t) * sigma(nn + 1, t) - (11 * nn**2 + 11 * nn + 3) * rho(nn, t) * sigma(nn, t)
         - nn**2 * rho(nn - 1, t) * sigma(nn - 1, t))
    H2 = s2n.subs(t, t + 1) * rho(nn, t + 1) * sigma(nn, t + 1)
    R = H2 - s2n * rho(nn, t) * sigma(nn, t)
    check(zero(L - R), f'n = {nn}: the zeta(2) identity, exact in t')
    H2c = cancel(H2)
    rts = roots(Poly(denom(H2c), t))
    check(set(rts.keys()) <= set(range(-nn - 1, 0)) and all(m <= 2 for m in rts.values())
          and limit(H2c, t, oo) == 0 and H2c.subs(t, 0) == 0,
          f"n = {nn}: its H satisfies the hypotheses of Lemma 3' and H(0) = 0")

print()
if FAILED:
    print(f'{len(FAILED)} FAILED')
    sys.exit(1)
print('ALL OK')
