"""Uniqueness of the numerator p(t) = t in S_2(t) = p(t) sigma_m(t) rho_n(t+1)  (report section 11.6).

Run: cd compute && uv run python ../zeta3/check/zeta2/uniqueness_s2.py [NMAX] [MMAX] [EXTRA]

For each n = 1..NMAX, m = 0..MMAX, with p of degree <= D = m + 1 + EXTRA (default EXTRA = 3, so
two degrees beyond the degree m+2 at which an extra solution appears), unknowns
    c1, c0, cm, p_0, ..., p_D
and the identity
    c1*rho_{n+1}sigma_m + c0*rho_n sigma_m + cm*rho_{n-1}sigma_m = S_2(t) - S_2(t-1)          (*)
is cleared of denominators by a fixed polynomial Q, and the coefficients of t give a linear
system over Q.  Its solution space is computed exactly (sympy Matrix.nullspace).  Then the two
side conditions of the report are imposed, also as linear conditions:
    S_2(0) = 0                 (value at 0 of the rational function S_2; no boundary term),
    S_2 -> 0 at infinity       (numerator of S_2 over its fixed denominator has lower degree).
Checks, for every (n, m):
  A. with both side conditions the solution space has dimension 1 and is spanned by
     p = t, (c1, c0, cm) = ((n+1)^2, -(2n+1)(2m+1), -n^2) / (2(2n+1));
  B. (information) without side conditions: dimension and the degrees of p in a basis;
     whether p(0) = 0 is forced by (*) alone (expected for n >= 2).
"""
import sys
from sympy import symbols, prod, Integer, factorial, cancel, fraction, Poly, Matrix, Rational, degree

t = symbols('t')


def rho(k, x):
    num = prod([(j - x) for j in range(1, k + 1)]) if k > 0 else Integer(1)
    return num / prod([(x + j) for j in range(0, k + 1)])


def sig(k, x):
    return factorial(k) / prod([(x + j) for j in range(0, k + 1)])


def as_poly(expr):
    num, den = fraction(cancel(expr))
    assert Poly(den, t).degree() == 0, "not a polynomial"
    return Poly(cancel(num / den), t)


def coeff_vec(P, L):
    c = P.all_coeffs()[::-1]
    return [c[i] if i < len(c) else Integer(0) for i in range(L)]


def run(n, m, extra):
    D = m + 1 + extra
    # common denominator of every term of (*)
    Q = (t - 1) * prod([(t + j) for j in range(0, n + 2)]) * prod([(t + j) for j in range(0, m + 1)])
    cols = []
    cols.append(as_poly(rho(n + 1, t) * sig(m, t) * Q))
    cols.append(as_poly(rho(n, t) * sig(m, t) * Q))
    cols.append(as_poly(rho(n - 1, t) * sig(m, t) * Q))
    for i in range(D + 1):
        Si = lambda x: x**i * sig(m, x) * rho(n, x + 1)
        cols.append(as_poly(-(Si(t) - Si(t - 1)) * Q))
    L = max(P.degree() for P in cols) + 1
    A = Matrix([coeff_vec(P, L) for P in cols]).T          # rows: powers of t; cols: unknowns
    ns = A.nullspace()
    # side conditions, linear in p_0..p_D (the c's do not enter)
    QS = prod([(t + j) for j in range(0, m + 1)]) * prod([(t + j) for j in range(1, n + 2)])
    dQS = n + m + 2
    S0 = []
    numS = []
    for i in range(D + 1):
        Si = t**i * sig(m, t) * rho(n, t + 1)
        S0.append(cancel(Si).subs(t, 0))                    # S_i is regular at 0 (n >= 1)
        numS.append(as_poly(Si * QS))
    Ln = max(P.degree() for P in numS) + 1
    side = [[0, 0, 0] + S0]
    for k in range(dQS, Ln):                                  # coefficients of t^k, k >= deg QS, vanish
        side.append([0, 0, 0] + [coeff_vec(P, Ln)[k] for P in numS])
    B = Matrix(side)
    # restrict to nullspace: x = N y ; conditions B N y = 0
    N = Matrix.hstack(*ns) if ns else Matrix.zeros(D + 4, 0)
    if N.shape[1] == 0:
        return D, 0, [], None, None
    K = (B * N).nullspace()
    sols = [N * k for k in K]
    # info without side conditions
    degs = []
    for v in ns:
        pc = list(v[3:])
        dg = max([i for i, c in enumerate(pc) if c != 0], default=-1)
        degs.append(dg)
    p0_forced = all(v[3] == 0 for v in ns)
    return D, len(ns), degs, p0_forced, sols


def main():
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    MMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    EXTRA = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    allok = True
    print("S_2 uniqueness: n = 1..%d, m = 0..%d, deg p <= m+1+%d" % (NMAX, MMAX, EXTRA))
    for n in range(1, NMAX + 1):
        for m in range(0, MMAX + 1):
            D, dim0, degs, p0f, sols = run(n, m, EXTRA)
            ok = sols is not None and len(sols) == 1
            if ok:
                v = sols[0]
                pc = list(v[3:])
                ok = all(pc[i] == 0 for i in range(len(pc)) if i != 1) and pc[1] != 0
                if ok:
                    v = v / pc[1]
                    target = [Rational((n + 1)**2, 2 * (2 * n + 1)), Rational(-(2 * n + 1) * (2 * m + 1), 2 * (2 * n + 1)),
                              Rational(-n * n, 2 * (2 * n + 1))]
                    ok = list(v[:3]) == target
            allok = allok and ok
            print("  n=%d m=%d  degp<=%2d  no side cond: dim %d, deg p in basis %s, p(0)=0 forced: %s ; "
                  "with S(0)=0, S->oo 0: dim %d, p=t with weights ((n+1)^2,-(2n+1)(2m+1),-n^2)/(2(2n+1)): %s"
                  % (n, m, D, dim0, sorted(degs), p0f, len(sols) if sols else 0, ok))
    print("ALL OK" if allok else "FAILURE")


if __name__ == "__main__":
    main()
