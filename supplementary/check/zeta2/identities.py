"""Identities of rational functions for the zeta(2) and log 2 analogues of (ROW) and (SIX).

Run: cd compute && uv run python ../zeta3/work/transfer-zeta2/identities.py
Checks: (1) the reduced identities (after dividing by rho_n*sigma_m via the one-step rules) as
polynomial identities in t, n, m with n, m symbolic; (2) the full identities for explicit
n = 0..8, m = 0..8 (rational functions of t). Prints the ranges.
"""
import sys
from sympy import symbols, prod, Integer, factorial, simplify, cancel, expand, together, factor

t, n, m = symbols('t n m')
FAILED = []


def check(label, cond):
    print(('ok    ' if cond else 'FAIL  ') + label)
    if not cond:
        FAILED.append(label)


def rho(k, tt=t):
    num = prod([(j - tt) for j in range(1, k + 1)]) if k > 0 else Integer(1)
    return num / prod([(tt + j) for j in range(0, k + 1)])


def sig(k, tt=t):
    return factorial(k) / prod([(tt + j) for j in range(0, k + 1)])


def zero(e):
    return cancel(together(e)) == 0


# ---------- one-step rules, explicit ----------
ok = True
for k in range(0, 9):
    ok &= zero(rho(k + 1) - rho(k) * (k + 1 - t) / (k + 1 + t))            # (a)
    ok &= zero(t**2 * rho(k) - (t - k) * (t + k + 1) * rho(k, t + 1))       # (b)
    ok &= zero(sig(k + 1) - sig(k) * (k + 1) / (t + k + 1))                 # (a')
    ok &= zero(t * sig(k) - (t + k + 1) * sig(k, t + 1))                    # (b')
check("rules (a),(b),(a'),(b') for k = 0..8", ok)

# ---------- symbolic reduced identities (n, m symbolic) ----------
N, M = n * (n + 1), m * (m + 1)
# ROW2: divide by rho_n sigma_m.  rho_{n+1}/rho_n = (n+1-t)/(n+1+t); rho_{n-1}/rho_n = (n+t)/(n-t)
lhs = ((n + 1)**2 * (n + 1 - t) / (n + 1 + t) - (2 * n + 1) * (2 * m + 1) - n**2 * (n + t) / (n - t))
# S(t) = t sigma_m(t) rho_n(t+1) = t * sigma_m * t^2 rho_n /(t^2+t-N)
# S(t-1) = (t-1) sigma_m(t-1) rho_n(t) = (t+m) sigma_m rho_n            [rule (b') at t-1]
S_t, S_tm1 = t**3 / (t**2 + t - N), (t + m)
check("ROW2 reduced, n,m symbolic:  lhs == 2(2n+1)[S(t)-S(t-1)]/(rho_n sigma_m)",
      zero(lhs - 2 * (2 * n + 1) * (S_t - S_tm1)))
check("S(t)-S(t-1) = [ ((N+1)t-N)/(t^2+t-N) - (m+1) ] rho_n sigma_m",
      zero(S_t - S_tm1 - (((N + 1) * t - N) / (t**2 + t - N) - (m + 1))))

# Diagonal: divide by rho_n sigma_n; n1 = n+1, alpha = n1 - t, beta = n1 + t
n1 = n + 1
al, be = n1 - t, n1 + t
r11 = n1 * al / be**2          # rho_{n+1} sigma_{n+1} / (rho_n sigma_n)
r10 = al / be                  # rho_{n+1} sigma_n
r01 = n1 / be                  # rho_n sigma_{n+1}
# G(t) = (t-n) rho_n(t+1) sigma_n(t+1) = t^3 rho_n sigma_n / beta^2 ;  G(t-1) = (t-1-n) rho_n sigma_n
G_t, G_tm1 = t**3 / be**2, (t - 1 - n)
check("(T) pointwise: rho_n sigma_n + rho_{n+1} sigma_n - 2 rho_n sigma_{n+1} = 0, n symbolic",
      zero(1 + r10 - 2 * r01))
five = 2 * r11 - 1 - 5 * r10
gam = cancel(together(five / (G_t - G_tm1)))
print("      (2 r11 - 1 - 5 r10)/(G(t)-G(t-1)) simplifies to:", factor(gam))
check("(FIVE) reduced, n symbolic: ratio equals -4/(n+1)", zero(gam + 4 / n1))
check("G(t)-G(t-1) = (n+1)[(n+1)^2+(n+1)t-t^2] rho_n s_n / beta^2",
      zero(G_t - G_tm1 - n1 * (n1**2 + n1 * t - t**2) / be**2))

# log 2: twisted difference. F(t) = rho_n(t+1) = t^2 rho_n/(t^2+t-N)
lhs2 = ((n + 1) * (n + 1 - t) / (n + 1 + t) - 3 * (2 * n + 1) + n * (n + t) / (n - t))
F_t, F_tm1 = t**2 / (t**2 + t - N), Integer(1)
check("LOG2 reduced: (n+1)rho_{n+1} - 3(2n+1)rho_n + n rho_{n-1} = -2(2n+1)[rho_n(t+1)+rho_n(t)]",
      zero(lhs2 + 2 * (2 * n + 1) * (F_t + F_tm1)))

# ---------- explicit full identities ----------
okrow, okT, okfive, oklog = True, True, True, True
for nn in range(1, 9):
    for mm in range(0, 9):
        L = ((nn + 1)**2 * rho(nn + 1) - (2 * nn + 1) * (2 * mm + 1) * rho(nn) - nn**2 * rho(nn - 1)) * sig(mm)
        S = lambda x: x * sig(mm, x) * rho(nn, x + 1)
        okrow &= zero(L - 2 * (2 * nn + 1) * (S(t) - S(t - 1)))
    oklog &= zero((nn + 1) * rho(nn + 1) - 3 * (2 * nn + 1) * rho(nn) + nn * rho(nn - 1)
                  + 2 * (2 * nn + 1) * (rho(nn, t + 1) + rho(nn)))
for nn in range(0, 9):
    okT &= zero(rho(nn) * sig(nn) + rho(nn + 1) * sig(nn) - 2 * rho(nn) * sig(nn + 1))
    G = lambda x: (x - nn) * rho(nn, x + 1) * sig(nn, x + 1)
    okfive &= zero(2 * rho(nn + 1) * sig(nn + 1) - rho(nn) * sig(nn) - 5 * rho(nn + 1) * sig(nn)
                   + Integer(4) / (nn + 1) * (G(t) - G(t - 1)))
check("ROW2 explicit, n = 1..8, m = 0..8", okrow)
check("LOG2 explicit, n = 1..8", oklog)
check("(T) explicit, n = 0..8", okT)
check("(FIVE) explicit with constant -4/(n+1), n = 0..8", okfive)

# n = 0 cases of ROW2 (without the n^2 term) and LOG2
okrow0 = True
for mm in range(0, 9):
    L = (rho(1) - (2 * mm + 1) * rho(0)) * sig(mm)
    S = lambda x: x * sig(mm, x) * rho(0, x + 1)
    okrow0 &= zero(L - 2 * (S(t) - S(t - 1)))
check("ROW2 at n = 0 (no n^2 term), m = 0..8", okrow0)
check("LOG2 at n = 0 (no n term)", zero(rho(1) - 3 * rho(0) + 2 * (rho(0, t + 1) + rho(0))))

print("FAILED:", FAILED if FAILED else "none")
sys.exit(1 if FAILED else 0)
