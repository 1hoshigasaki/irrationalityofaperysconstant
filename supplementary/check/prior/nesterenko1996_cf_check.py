"""Compare the continued fraction of Yu. V. Nesterenko, "A few remarks on zeta(3)", Mat. Zametki 59 (1996)
865-880 (Theorem 2, eq. (4), p. 868; proof pp. 872-875; recurrence after Lemma 6, p. 879) with the
staircase of the text (rho_0^2, rho_1 rho_0, rho_1^2, rho_2 rho_1, ...; u = Pol, z = Val, z = u zeta(3) - v).

Theorem 2 (as printed):  2 zeta(3) = 2 + 1/(b_1 + a_2/(b_2 + a_3/(b_3 + ...))), with
  b_{4k+1} = 2k+2, a_{4k+1} = k(k+1);   b_{4k+2} = 2k+4, a_{4k+2} = (k+1)(k+2);
  b_{4k+3} = 2k+3, a_{4k+3} = (k+1)^2;  b_{4k+4} = 2k+2, a_{4k+4} = (k+2)^2.
(a_1 = 0 by the formula; the printed fraction has first partial numerator 1.)

Checks (exact rational arithmetic):
 1. the convergents P_n/Q_n of (4), n <= N;
 2. Nesterenko's recurrences (13), p. 874, with g_{-1}=0, g_0=1, h_{-1}=1 and h_0 = 1 (as printed) or
    h_0 = 2: which choice gives h_n/g_n = P_n/Q_n;
 3. g_{4k-2} = u_k (Apery) and his four binomial formulas for g_{4k}, g_{4k-1}, g_{4k-2}, g_{4k-3} (p. 877);
 4. the staircase numbers (u, v) of the text, computed from the partial fractions of rho_a rho_b, against
    (g_{2m}, h_{2m}/2): the even-indexed convergents of (4) are the staircase;
 5. the three-term relation between r_{2m-2}, r_{2m}, r_{2m+2} forced by (13) (contraction of the
    continued fraction to its even part) against (SQ) and (MIX), and against the printed recurrence on
    p. 879;
 6. the odd-indexed g_{2m+1}: not staircase numbers (listed).
"""
import sympy as sp
from fractions import Fraction as Fr
from math import comb
import mpmath

N = 40          # number of partial quotients used (convergents P_n/Q_n, n = 0..N)
KMAX = 9        # staircase checked up to rho_KMAX^2, i.e. indices m = 0..2*KMAX
ok = {}
def rec(k, c):
    ok[k] = ok.get(k, True) and bool(c)

# ---- 1. the continued fraction (4) -------------------------------------------------------------
def b(n):
    k, r = divmod(n - 1, 4)
    return [2*k+2, 2*k+4, 2*k+3, 2*k+2][r]
def a(n):
    if n == 1:
        return 1
    k, r = divmod(n - 1, 4)
    return [k*(k+1), (k+1)*(k+2), (k+1)**2, (k+2)**2][r]
P = {-1: 1, 0: 2}; Q = {-1: 0, 0: 1}
for n in range(1, N+1):
    P[n] = b(n)*P[n-1] + a(n)*P[n-2]
    Q[n] = b(n)*Q[n-1] + a(n)*Q[n-2]
printed = [(b(n), a(n)) for n in range(1, 13)]
rec("(4) as printed: 2+1/|2+2/|4+1/|3+4/|2+2/|4+6/|6+4/|5+9/|4+6/|6+12/|8+9/|7+16/|6",
    [x for p in printed for x in p][:24] == [2, 1, 4, 2, 3, 1, 2, 4, 4, 2, 6, 6, 5, 4, 4, 9, 6, 6, 8, 12, 7, 9, 6, 16])
mpmath.mp.dps = 60
z3 = mpmath.zeta(3)
err = abs(mpmath.mpf(P[N])/Q[N] - 2*z3)
rec(f"P_N/Q_N -> 2 zeta(3) (N = {N}, error < 1e-25)", err < mpmath.mpf(10)**-25)

# ---- 2. Nesterenko's recurrences (13) ----------------------------------------------------------
def run13(h0):
    g = {-1: Fr(0), 0: Fr(1)}; h = {-1: Fr(1), 0: Fr(h0)}
    for x in (g, h):
        x[1] = (2*x[0] + x[-1]) / 2                       # 2 r_1 = 2 r_0 + r_{-1}
    n = 1
    while n < N:
        n += 1
        k, r = divmod(n, 4)
        for x in (g, h):
            if r == 1:   x[n] = ((2*k+2)*x[n-1] + k*x[n-2]) / (k+2)          # k >= 1
            elif r == 2: x[n] = ((2*k+4)*x[n-1] + (k+1)*x[n-2]) / (k+1)
            elif r == 3: x[n] = ((2*k+3)*x[n-1] + (k+1)*x[n-2]) / (k+2)
            else:
                kk = k - 1   # n = 4kk+4
                x[n] = ((2*kk+2)*x[n-1] + (kk+2)*x[n-2]) / (kk+2)
    return g, h
gP, hP = run13(1)
g, h = run13(2)
rec("h_0 = 1 (as printed): h_n/g_n = P_n/Q_n for all n <= N", all(hP[n]/gP[n] == Fr(P[n], Q[n]) for n in range(0, N+1)))
rec("h_0 = 2: h_n/g_n = P_n/Q_n for all n <= N", all(h[n]/g[n] == Fr(P[n], Q[n]) for n in range(0, N+1)))
rec("g_n integers (n <= N)", all(g[n].denominator == 1 for n in range(0, N+1)))

# ---- 3. Apery and the binomial formulas of p. 877 ----------------------------------------------
def C(n, k): return comb(n, k) if 0 <= k <= n else 0
def apery_u(k): return sum(C(k, i)**2*C(k+i, i)**2 for i in range(k+1))
def apery_v(k):
    s = Fr(0)
    for i in range(k+1):
        c = Fr(sum(Fr(1, m**3) for m in range(1, k+1))) + sum(Fr((-1)**(m-1), 2*m**3*C(k, m)*C(k+m, m)) for m in range(1, i+1))
        s += C(k, i)**2*C(k+i, i)**2*c
    return s
for k in range(1, N//4 + 1):
    rec("g_{4k-2} = u_k, h_{4k-2} = 2 v_k (Apery)", g[4*k-2] == apery_u(k) and h[4*k-2] == 2*apery_v(k))
    rec("p.877: g_{4k} formula", g[4*k] == sum(C(k+i, i)*C(k+1+i, i)*C(k, i)*C(k+1, i) for i in range(k+1)))
    rec("p.877: g_{4k-1} formula", g[4*k-1] == sum(C(k+i, i)**2*C(k+1, i)*C(k-1, i-1) for i in range(1, k+1)))
    rec("p.877: g_{4k-2} formula", g[4*k-2] == sum(C(k+i, i)**2*C(k, i)**2 for i in range(k+1)))
    rec("p.877: g_{4k-3} formula", g[4*k-3] == sum(C(k+i, i-1)*C(k-1+i, i)*C(k, i)**2 for i in range(k+1)))

# ---- 4. the staircase of the text, from the partial fractions of rho_a rho_b -------------------
s = sp.symbols('s')
def rho(n, x): return sp.prod([(j - x) for j in range(1, n+1)]) / sp.prod([(x + j) for j in range(0, n+1)])
def H(k, p): return sum((Fr(1, j**p) for j in range(1, k+1)), Fr(0))
def Zparts(expr):
    """expr rational in s with poles at 0,-1,-2,...; return (u, v) with
    z = -1/2 sum_{t>=1} expr'(t) = u zeta(3) - v  (u = sum of double-pole coefficients = Pol)."""
    e = sp.apart(sp.together(expr), s); A, B = {}, {}
    for term in sp.Add.make_args(e):
        num, den = sp.fraction(sp.factor(term)); Pd = sp.Poly(den, s); k = int(-sp.solve(den, s)[0])
        c = sp.Rational(num)/Pd.LC(); D = A if Pd.degree() == 2 else B; D[k] = D.get(k, 0) + c
    assert sum(B.values()) == 0
    fr = lambda x: Fr(int(sp.numer(x)), int(sp.denom(x)))
    return (sum((fr(x) for x in A.values()), Fr(0)),
            sum((fr(x)*H(k, 3) for k, x in A.items()), Fr(0)) + sum((fr(c)*H(k, 2) for k, c in B.items()), Fr(0))/2)
stair = []      # index m = 0, 1, 2, ...  <->  rho_0^2, rho_1 rho_0, rho_1^2, ...
for m in range(0, 2*KMAX + 1):
    hi, lo = (m+1)//2, m//2
    stair.append(Zparts(rho(hi, s)*rho(lo, s)))
U = [x[0] for x in stair]; V = [x[1] for x in stair]
rec("staircase u = 1,1,5,13,73,253,1445,5741,33001 (text, Sec. 11.2)", U[:9] == [1, 1, 5, 13, 73, 253, 1445, 5741, 33001])
# Nesterenko's r_{2n} has parameters (alpha_{n+1}, alpha_{n+2}) = ([(n+1)/2], [(n+2)/2]): staircase index n+1
for n in range(0, 2*KMAX):
    m = n + 1
    rec("g_{2n} = u at staircase index (n+1)/2", g[2*n] == U[m])
    rec("h_{2n} = 2 v at staircase index (n+1)/2", h[2*n] == 2*V[m])
rec("index 0 of the staircase (rho_0^2: u=1, v=0) = (g_{-2}, h_{-2}) not in (4): (4) starts at rho_1 rho_0", (U[0], V[0]) == (1, 0))

# ---- 5. the contraction to even terms versus (SQ), (MIX) and the recurrence of p. 879 ----------
def alpha(n): return n // 2
for n in range(1, N//2 - 1):
    # the unique (A, B) with x_{2n+2} = A x_{2n} + B x_{2n-2} for both solutions x = g, h of (13)
    M = sp.Matrix([[g[2*n], g[2*n-2]], [h[2*n], h[2*n-2]]])
    A_, B_ = M.solve(sp.Matrix([g[2*n+2], h[2*n+2]]))
    a3, a2 = alpha(n+3), alpha(n+2)
    rec("even part of (13) = p.879 recurrence", A_ == sp.Rational(a3**3 + 2*a3**2*a2 + 2*a3*a2**2 + a2**3, a3**3)
        and B_ == -sp.Rational(a2**3, a3**3))
    m = n + 1        # r_{2n} is staircase index m/2
    if m % 2 == 0:   # whole step y_j, j = m/2: (SQ) (j+1)^3 y_{j+1/2} + j^3 y_{j-1/2} = (2j+1)(3j^2+3j+1) y_j
        j = m // 2
        rec("even part of (13), at whole steps = (SQ)", A_ == sp.Rational((2*j+1)*(3*j*j+3*j+1), (j+1)**3) and B_ == -sp.Rational(j**3, (j+1)**3))
    else:            # half step: (MIX) y_{j+1} + y_j = 6 y_{j+1/2}, j = (m-1)/2
        rec("even part of (13), at half steps = (MIX)", A_ == 6 and B_ == -1)
for j in range(1, KMAX):   # (SQ), (MIX) directly on the staircase numbers
    for X in (U, V):
        rec("(SQ) on staircase u, v", (j+1)**3*X[2*j+1] + j**3*X[2*j-1] == (2*j+1)*(3*j*j+3*j+1)*X[2*j])
for j in range(0, KMAX):
    for X in (U, V):
        rec("(MIX) on staircase u, v", X[2*j+2] + X[2*j] == 6*X[2*j+1])

print(f"ranges: convergents of (4) n = 0..{N}; recurrences (13) n <= {N}; Apery and p.877 formulas k <= {N//4};")
print(f"        staircase indices 0..{KMAX} (rho_0^2 .. rho_{KMAX}^2) vs g_(2n), h_(2n), n <= {2*KMAX-1}; contraction n <= {N//2-2}")
for k_, v_ in ok.items():
    print(f"{k_:92s} {v_}")
print("ALL PASS" if all(v_ for k_, v_ in ok.items() if not k_.startswith("h_0 = 1")) else "SOME FAIL",
      "(the line 'h_0 = 1 (as printed)' is expected False: printed r_0 = 2zeta(3)-1, h_0 = 1 is a misprint for 2zeta(3)-2, 2)")
print()
print("n   b_n a_n   P_n/Q_n (convergent)        g_n        h_n      staircase?")
for n in range(-1, 17):
    tag = ""
    if n >= 0 and n % 2 == 0:
        m = n//2 + 1     # g_n with n = 2n' is staircase position m = n'+1
        tag = f"staircase {m//2}{' 1/2' if m % 2 else ''} (rho_{(m+1)//2} rho_{m//2}): u={U[m]}, 2v={2*V[m]}"
    elif n >= 0:
        tag = "(odd: not a staircase number)"
    bn = b(n) if n >= 1 else ""; an = a(n) if n >= 1 else ""
    pq = f"{P[n]}/{Q[n]}" if n >= 0 else ""
    print(f"{n:<3} {str(bn):>3} {str(an):>3}   {pq:26s} {str(g[n]):>9} {str(h[n]):>10}   {tag}")
