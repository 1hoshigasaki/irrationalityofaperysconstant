# Proposition 12 (section 11.3): the growth rates. Numbers quoted there, recomputed.
#   x_n = u_{n+1}/u_n -> lambda = (1+sqrt 2)^4,   z_{n+1}/z_n -> 1/lambda,
#   (n+1)^3 u_n z_n -> 6*lambda/(lambda^2 - 1),
# with u_n, v_n from Apery's recurrence (A) (exact rationals, u_0 = 1, u_1 = 5, v_0 = 0, v_1 = 6)
# and z_n = u_n*zeta(3) - v_n in 1500-digit arithmetic. Also the contraction inequality of the proof,
#   |x_n - lambda| <= |eps_n| + |x_{n-1} - lambda|/900   for 16 <= n <= 200,
# and the bound tau_j(n) <= 6*30^-(2j-1) for 15 <= n <= 60, 1 <= j <= 20.
# Run: cd compute && uv run python ../zeta3/check/growth_rates.py     Range checked: n <= 200.
from fractions import Fraction as F
from mpmath import mp, mpf, zeta, sqrt
mp.dps = 1500
NMAX = 221
b = lambda n: 34 * n**3 + 51 * n**2 + 27 * n + 5
u = [F(1), F(5)]; v = [F(0), F(6)]
for n in range(1, NMAX):
    u.append((b(n) * u[n] - n**3 * u[n - 1]) / (n + 1) ** 3)
    v.append((b(n) * v[n] - n**3 * v[n - 1]) / (n + 1) ** 3)
assert all(x.denominator == 1 for x in u)
z3 = zeta(3)
z = [mpf(u[n].numerator) * z3 - mpf(v[n].numerator) / mpf(v[n].denominator) for n in range(NMAX + 1)]
lam = (1 + sqrt(2)) ** 4
lim = 6 * lam / (lam**2 - 1)
print("lambda =", mp.nstr(lam, 10), "  1/lambda =", mp.nstr(1 / lam, 10), "  6*lambda/(lambda^2-1) =", mp.nstr(lim, 10))
x = [mpf(u[n + 1].numerator) / mpf(u[n].numerator) for n in range(NMAX)]
for n in (12, 50, 100, 200):
    print(f"n = {n}: u_(n+1)/u_n = {mp.nstr(x[n], 8)}, z_n/z_(n+1) = {mp.nstr(z[n] / z[n + 1], 8)}, "
          f"(n+1)^3 u_n z_n = {mp.nstr((n + 1) ** 3 * mpf(u[n].numerator) * z[n], 8)}")
for n in range(16, 201):
    beta = mpf(b(n)) / (n + 1) ** 3; gamma = mpf(n) ** 3 / (n + 1) ** 3
    eps = (beta - 34) - (gamma - 1) / x[n - 1]
    assert x[n] >= 30 and x[n] < beta < 34
    assert abs(x[n] - lam) <= abs(eps) + abs(x[n - 1] - lam) / 900 + mpf(10) ** -1000
for n in range(15, 61):
    for j in range(1, 21):
        tau = 6 * F((n + 1) ** 3, (n + j) ** 3) * u[n] / u[n + j] * u[n] / u[n + j - 1]
        assert 0 < tau <= 6 * F(1, 30 ** (2 * j - 1))
print("ok contraction inequality, 16 <= n <= 200")
print("ok bound on tau_j(n), 15 <= n <= 60, 1 <= j <= 20")
print("range checked: n <= 200; all assertions passed")
