"""Is the ansatz forced?  Linear algebra over Q for small n, m.

Run: cd compute && uv run python ../zeta3/work/transfer-zeta2/uniqueness.py
(i)   ROW2:  c1*rho_{n+1}sigma_m + c0*rho_n sigma_m + cm*rho_{n-1}sigma_m = S(t) - S(t-1),
      S(t) = p(t) sigma_m(t) rho_n(t+1), p a polynomial of degree <= D (D = 5), unknown coefficients.
      Also require S(0) = 0 (no boundary term) and S -> 0 at infinity.  n = 1..4, m = 0..3.
(ii)  diagonal: a rho_{n+1}s_{n+1} + b rho_n s_n + c rho_{n+1} s_n + d rho_n s_{n+1} = G(t) - G(t-1),
      G(t) = p(t) rho_n(t+1) sigma_n(t+1), deg p <= n+4.  n = 0..4.
(iii) log 2: c1 rho_{n+1} + c0 rho_n + cm rho_{n-1} = F(t) + F(t-1), F = p(t) rho_n(t+1), deg p <= 4.
Prints the dimension of the solution space and a basis.
"""
from sympy import symbols, prod, Integer, factorial, cancel, together, Poly, linsolve, fraction, limit, oo

t = symbols('t')


def rho(k, tt=t):
    num = prod([(j - tt) for j in range(1, k + 1)]) if k > 0 else Integer(1)
    return num / prod([(tt + j) for j in range(0, k + 1)])


def sig(k, tt=t):
    return factorial(k) / prod([(tt + j) for j in range(0, k + 1)])


def solve(expr, unknowns):
    num, _ = fraction(cancel(together(expr)))
    eqs = Poly(num, t).all_coeffs()
    sol = linsolve(eqs, unknowns)
    return sol


D = 5
print("(i) ROW2, deg p <= %d" % D)
for n in range(1, 5):
    for m in range(0, 4):
        P = symbols('p0:%d' % (D + 1))
        c1, c0, cm = symbols('c1 c0 cm')
        p = lambda x: sum(P[i] * x**i for i in range(D + 1))
        S = lambda x: p(x) * sig(m, x) * rho(n, x + 1)
        e = c1 * rho(n + 1) * sig(m) + c0 * rho(n) * sig(m) + cm * rho(n - 1) * sig(m) - (S(t) - S(t - 1))
        unk = [c1, c0, cm] + list(P)
        sol = list(solve(e, unk))[0]
        # impose S(0) = 0 and S(inf) = 0
        sub = dict(zip(unk, sol))
        Ssub = cancel(S(t).subs(sub))
        extra = [cancel(Ssub.subs(t, 0)), limit(Ssub, t, oo)]
        free = sorted(set().union(*[s.free_symbols for s in sol]) - {t}, key=str)
        sol2 = linsolve(extra, free) if free else None
        print("   n=%d m=%d: general solution (c1,c0,cm,p...) =" % (n, m), sol, " ; S(0)=0,S(oo)=0 ->", sol2)

print("(ii) diagonal")
for n in range(0, 5):
    Dg = n + 4
    P = symbols('p0:%d' % (Dg + 1))
    a, b, c, d = symbols('a b c d')
    p = lambda x: sum(P[i] * x**i for i in range(Dg + 1))
    G = lambda x: p(x) * rho(n, x + 1) * sig(n, x + 1)
    e = (a * rho(n + 1) * sig(n + 1) + b * rho(n) * sig(n) + c * rho(n + 1) * sig(n) + d * rho(n) * sig(n + 1)
         - (G(t) - G(t - 1)))
    sol = solve(e, [a, b, c, d] + list(P))
    print("   n=%d:" % n, sol)

print("(iii) log 2")
for n in range(1, 5):
    P = symbols('p0:5')
    c1, c0, cm = symbols('c1 c0 cm')
    p = lambda x: sum(P[i] * x**i for i in range(5))
    F = lambda x: p(x) * rho(n, x + 1)
    e = c1 * rho(n + 1) + c0 * rho(n) + cm * rho(n - 1) - (F(t) + F(t - 1))
    print("   n=%d:" % n, solve(e, [c1, c0, cm] + list(P)))
