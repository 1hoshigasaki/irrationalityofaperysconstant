# Prior-art checks, cycle 3.
# (1) Beukers-type double integral  I_n = int int -log(xy)/(1-xy) L_n(x) L_n(y) dx dy
#     with L_n(x) = sum_k (-1)^k C(n,k) C(n+k,k) x^k = (1/n!) d^n/dx^n [x^n (1-x)^n],
#     compared with 2 z_n = 2(u_n zeta(3) - v_n).  n = 0..4 by series, n = 1 also by 2D quadrature.
# (3) van der Poorten's array c_{n,k} compared with the text's table U(n,m), Z(n,m), n, m <= 4.
# Run: uv run python beukers_vdp.py (from a directory with sympy and mpmath)
import mpmath as mp
from sympy import binomial, Rational, symbols, diff, factorial, expand, Poly, prod, Integer, lambdify

mp.mp.dps = 40
t, x = symbols('t x')
TOL = mp.mpf(10) ** -25


def a(n, k):
    return binomial(n, k) * binomial(n + k, k)


def U(n, m):
    return sum(a(n, k) * a(m, k) for k in range(min(n, m) + 1))


def H(k, s):
    return sum(Rational(1, j ** s) for j in range(1, k + 1))


def v(n):
    A = [a(n, k) for k in range(n + 1)]
    s = sum(A[k] ** 2 * H(k, 3) for k in range(n + 1))
    s += sum((-1) ** (k + l) * A[k] * A[l] * H(k, 2) / Integer(l - k)
             for k in range(n + 1) for l in range(n + 1) if k != l)
    return s


def rho(n):
    num = prod([(j - t) for j in range(1, n + 1)]) if n > 0 else Integer(1)
    den = prod([(t + j) for j in range(0, n + 1)])
    return num / den


def Z(n, m):
    f = lambdify(t, diff(rho(n) * rho(m), t), 'mpmath')
    return -mp.nsum(lambda y: f(y), [1, mp.inf]) / 2


z3 = mp.zeta(3)
print('=== (1) Beukers-type integral ===')
# Rodrigues form equals the binomial sum
for n in range(0, 6):
    rod = expand(diff(x ** n * (1 - x) ** n, x, n) / factorial(n))
    bsum = expand(sum((-1) ** k * a(n, k) * x ** k for k in range(n + 1)))
    print(f'n={n}: (1/n!) d^n[x^n(1-x)^n] == sum (-1)^k C(n,k)C(n+k,k) x^k :', expand(rod - bsum) == 0)


def J(r, s):
    # int int -log(xy)/(1-xy) x^r y^s = sum_{k>=0} [1/((k+r+1)^2 (k+s+1)) + 1/((k+r+1)(k+s+1)^2)]
    return mp.nsum(lambda k: 1 / ((k + r + 1) ** 2 * (k + s + 1)) + 1 / ((k + r + 1) * (k + s + 1) ** 2),
                   [0, mp.inf])


for n in range(0, 5):
    c = [(-1) ** k * int(a(n, k)) for k in range(n + 1)]
    I = sum(c[r] * c[s] * J(r, s) for r in range(n + 1) for s in range(n + 1))
    vn = v(n)
    zn = U(n, n) * z3 - mp.mpf(vn.p) / vn.q
    print(f'n={n}: I_n = {mp.nstr(I, 25)}   2 z_n = {mp.nstr(2 * zn, 25)}   |I_n - 2z_n| < 1e-25: {abs(I - 2 * zn) < TOL}')

mp.mp.dps = 20
I1q = mp.quad(lambda X, Y: -mp.log(X * Y) / (1 - X * Y) * (1 - 2 * X) * (1 - 2 * Y), [0, 1], [0, 1])
print('n=1 by 2D quadrature (20 digits):', mp.nstr(I1q, 15), ' 10*zeta(3)-12 =', mp.nstr(10 * mp.zeta(3) - 12, 15))
mp.mp.dps = 40

print()
print('=== (3) van der Poorten c_{n,k} vs the table ===')


def c(n, k):
    return H(n, 3) + sum(Rational((-1) ** (m - 1), 2 * m ** 3) / (binomial(n, m) * binomial(n + m, m))
                         for m in range(1, k + 1))


N = 4
Zt = {(n, m): Z(n, m) for n in range(N + 1) for m in range(N + 1)}
V = {(n, m): U(n, m) * z3 - Zt[(n, m)] for n in range(N + 1) for m in range(N + 1)}  # rational part, numerically


def num(q):
    q = Rational(q)
    return mp.mpf(q.p) / q.q


# (a) vdP's a_n = sum_k b_{nk} c_{nk} against v_n
print('(a) v_n == sum_k a_k(n)^2 c_{n,k}:',
      [abs(num(sum(a(n, k) ** 2 * c(n, k) for k in range(n + 1))) - V[(n, n)]) < TOL for n in range(N + 1)])
# (b) is c_{n,k} = V(n,k)/U(n,k)?
print('(b) c_{n,k} == V(n,k)/U(n,k), table over n=0..4 (rows), k=0..n (cols):')
for n in range(N + 1):
    print('   n=%d' % n, [abs(num(c(n, k)) - V[(n, k)] / U(n, k)) < TOL for k in range(n + 1)])
# (c) off-diagonal analogue: V(n,m) == sum_k a_k(n) a_k(m) c_{n,k} (m <= n)?
print('(c) V(n,m) == sum_k a_k(n)a_k(m) c_{n,k}, m<=n:')
for n in range(N + 1):
    print('   n=%d' % n, [abs(num(sum(a(n, k) * a(m, k) * c(n, k) for k in range(m + 1))) - V[(n, m)]) < TOL
                         for m in range(n + 1)])
# (d) column 0 of the table and c_{n,0}
print('(d) c_{n,0} == V(n,0) (= sum_{j<=n} 1/j^3):', [abs(num(c(n, 0)) - V[(n, 0)]) < TOL for n in range(N + 1)])
# values for the record
print('values: c_{n,k} (decimal), V(n,k)/U(n,k), zeta(3)-Z(n,0):')
for n in range(1, N + 1):
    for k in range(n + 1):
        print(f'   n={n} k={k}: c={mp.nstr(num(c(n, k)), 12)}  V/U={mp.nstr(V[(n, k)] / U(n, k), 12)}  '
              f'zeta3-c={mp.nstr(z3 - num(c(n, k)), 6)}  Z(n,k)/U(n,k)={mp.nstr(Zt[(n, k)] / U(n, k), 6)}')
