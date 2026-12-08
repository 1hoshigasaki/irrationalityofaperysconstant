"""Check the counting remark ("why a recurrence of order two had to exist") symbolically, n = 1..5.

rho_n(t) = (1-t)...(n-t) / (t(t+1)...(t+n)).  Convention: F(t-1) = p(t) rho_n(t)^2, so
[F(t) - F(t-1)] / rho_n(t)^2 = p(t+1) * rho_n(t+1)^2/rho_n(t)^2 - p(t).
Parts (a)-(e) as in the task; prints the range checked.
"""
import sympy as sp

t = sp.symbols('t')


def rho(n):
    num = sp.prod([(k - t) for k in range(1, n + 1)])
    den = sp.prod([(t + k) for k in range(0, n + 1)])
    return num / den


def check(n):
    print(f"===== n = {n}")
    r = rho(n)
    # ratio rho_n(t+1)^2/rho_n(t)^2 against the closed form in the remark
    ratio = sp.cancel((r.subs(t, t + 1) / r) ** 2)
    closed = t**4 / ((n - t) ** 2 * (n + 1 + t) ** 2)
    assert sp.simplify(ratio - closed) == 0
    print("ratio rho(t+1)^2/rho(t)^2 = t^4/((n-t)^2 (n+1+t)^2): TRUE")

    def D(p):
        return sp.cancel(p.subs(t, t + 1) * closed - p)

    # (a) poles and boundedness for p in {1, t, t^2}
    a_ok = True
    for p in [sp.Integer(1), t, t**2]:
        f = D(p)
        num, den = sp.fraction(sp.together(f))
        den_f = sp.factor_list(den)
        poles = {}
        for fac, mult in den_f[1]:
            root = sp.solve(fac, t)[0]
            poles[root] = mult
        bounded = sp.degree(num, t) <= sp.degree(den, t)
        lim = sp.limit(f, t, sp.oo)
        ok = set(poles) <= {n, -n - 1} and all(m <= 2 for m in poles.values()) and bounded
        a_ok &= ok
        print(f"(a) p = {p}: poles {poles}, limit at infinity {lim}, ok = {ok}")

    # (b) the space V: constants + 1/(t-n)^j, 1/(t+n+1)^j, j = 1, 2; dimension = rank
    basisV = [sp.Integer(1), 1 / (t - n), 1 / (t - n) ** 2, 1 / (t + n + 1), 1 / (t + n + 1) ** 2]
    common = (t - n) ** 2 * (t + n + 1) ** 2

    def coords_poly(f):
        # f in V iff f*common is a polynomial of degree <= 4; coordinates = its 5 coefficients
        g = sp.cancel(f * common)
        P = sp.Poly(g, t)
        assert P.degree() <= 4, f"not in V: {f}"
        c = P.all_coeffs()[::-1]
        return [c[i] if i < len(c) else 0 for i in range(5)]

    MV = sp.Matrix([coords_poly(f) for f in basisV])
    print(f"(b) rank of the 5 partial-fraction generators inside polys of deg <= 4: {MV.rank()} "
          f"(V = {{q/((t-n)^2(t+n+1)^2): deg q <= 4}}, dimension 5)")

    # (c) the five multipliers
    mults = [(n + t) ** 2 / (n - t) ** 2, (n + t) / (n - t), sp.Integer(1),
             (n + 1 - t) / (n + 1 + t), (n + 1 - t) ** 2 / (n + 1 + t) ** 2]
    # check they equal rho_{n-1}^2/rho_n^2, rho_n rho_{n-1}/rho_n^2, 1, rho_{n+1}rho_n/rho_n^2, rho_{n+1}^2/rho_n^2
    rm, rp = rho(n - 1), rho(n + 1)
    for m, e in zip(mults, [rm**2 / r**2, rm / r, sp.Integer(1), rp / r, rp**2 / r**2]):
        assert sp.simplify(m - e) == 0
    M = sp.Matrix([coords_poly(m) for m in mults])
    print(f"(c) multipliers = staircase ratios: TRUE; rank of the five multipliers = {M.rank()}")

    # (d) coefficients of D(p) in the multiplier basis, p = c0 + c1 t + c2 t^2
    c0, c1, c2 = sp.symbols('c0 c1 c2')
    p = c0 + c1 * t + c2 * t**2
    target = sp.Matrix([coords_poly(D(p))])
    lam = sp.Matrix(sp.symbols('l0:5'))
    sol = sp.solve(list(M.T * lam - target.T), list(lam), dict=True)[0]
    lam_s = [sp.expand(sol[l]) for l in lam]
    # kernel: mixed coefficients lam1 = lam3 = 0
    ker = sp.solve([lam_s[1], lam_s[3]], [c0, c1, c2], dict=True)
    print(f"(d) mixed-coefficient conditions solved: {ker}")
    # dimension of solution space in (c0,c1,c2)
    A = sp.Matrix([[sp.diff(lam_s[i], c) for c in (c0, c1, c2)] for i in (1, 3)])
    print(f"    rank of the 2x3 system = {A.rank()} -> solution space dimension {3 - A.rank()}")
    zud = 4 * (2 * n + 1) * (-2 * t**2 + t + (2 * n + 1) ** 2)
    zc = sp.Poly(zud, t).all_coeffs()[::-1]
    subs = {c0: zc[0], c1: zc[1], c2: zc[2]}
    vals = [sp.simplify(l.subs(subs)) for l in lam_s]
    print(f"    with p = 4(2n+1)(-2t^2+t+(2n+1)^2): coefficients (on rho_(n-1)^2, rho_n rho_(n-1), rho_n^2, "
          f"rho_(n+1) rho_n, rho_(n+1)^2) = {vals}")
    apery = [n**3, -(34 * n**3 + 51 * n**2 + 27 * n + 5), (n + 1) ** 3]
    print(f"    Apery (n^3, -(34n^3+51n^2+27n+5), (n+1)^3) = {apery}; "
          f"equal to (l0,l2,l4): {[vals[0], vals[2], vals[4]] == apery}")
    # direct identity check, Zudilin (6) form
    lhs = (n + 1) ** 3 * rp**2 - (34 * n**3 + 51 * n**2 + 27 * n + 5) * r**2 + n**3 * rm**2
    S = zud * r**2
    rhs = S.subs(t, t + 1) - S
    print(f"    identity (n+1)^3 rho_(n+1)^2 - (...)rho_n^2 + n^3 rho_(n-1)^2 = S(t+1)-S(t), S = s_n rho_n^2: "
          f"{sp.simplify(lhs - rhs) == 0}")
    # other shift convention: F(t) = p(t) rho_n(t)^2  (i.e. p shifted by one)
    zud_shift = sp.expand(zud.subs(t, t + 1))
    print(f"    in the convention F(t) = q(t) rho_n(t)^2 the same certificate reads q(t) = s_n(t-1)... "
          f"F(t) = s_n(t+1) rho_n(t+1)^2, so q is not a polynomial multiple of rho_n(t)^2 at t; "
          f"(p(t+1) = {sp.factor(zud_shift)})")

    # (e) cubic p
    c3 = sp.symbols('c3')
    p3 = p + c3 * t**3
    f3 = D(p3)
    lead = sp.limit(f3 / t**2, t, sp.oo)
    print(f"(e) cubic p: lim D(p)/t^2 at infinity = {sp.simplify(lead)} (so D(p) bounded only if c3 = 0)")
    return a_ok


if __name__ == "__main__":
    print("Range checked: n = 1..5, exact symbolic computation in t (sympy).")
    for n in range(1, 6):
        check(n)
    # n = 0 remark
    r0 = t**4 / ((0 - t) ** 2 * (1 + t) ** 2)
    print("n = 0: ratio =", sp.cancel(r0), "(pole at t = n = 0 disappears; rho_{-1} undefined) -> need n >= 1")
