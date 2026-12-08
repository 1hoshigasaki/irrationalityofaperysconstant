# Checks used by the prior-art notes (refs/zudilin-0202159.md, refs/known-proofs.md).
# 1. Zudilin (6) with s_n(t) = 4(2n+1)(-2t^2+t+(2n+1)^2), R_n = rho_n^2, n = 1..5 (exact, symbolic in t).
# 2. (2n+1)(17n^2+17n+5) == 34n^3+51n^2+27n+5 (symbolic in n).
# 3. van der Poorten p.201: B_{n,k} = 4(2n+1)(k(2k+1)-(2n+1)^2) b_{nk} telescopes the recurrence, n = 1..6.
# 4. s_n(-k) == -B_{n,k}/b_{nk} (symbolic).
# 5. Zudilin's u_n = 2*sum A2k = 2*(Apery u_n); F_0 = 2 zeta3, F_1 = 10 zeta3 - 12 => F_n = 2 z_n.
import sympy as sp
t, n, k = sp.symbols('t n k')

def rho(N, x):
    num = sp.prod([(j - x) for j in range(1, N + 1)]) if N > 0 else 1
    den = sp.prod([(x + j) for j in range(0, N + 1)])
    return num / den

def s(N, x):
    return 4 * (2 * N + 1) * (-2 * x**2 + x + (2 * N + 1)**2)

for N in range(1, 6):
    R = lambda M, x: rho(M, x)**2
    lhs = (N + 1)**3 * R(N + 1, t) - (34 * N**3 + 51 * N**2 + 27 * N + 5) * R(N, t) + N**3 * R(N - 1, t)
    rhs = s(N, t + 1) * R(N, t + 1) - s(N, t) * R(N, t)
    print('Zudilin (6), n =', N, ':', sp.simplify(lhs - rhs) == 0)

print('(2n+1)(17n^2+17n+5) - (34n^3+51n^2+27n+5) =', sp.expand((2*n+1)*(17*n**2+17*n+5) - (34*n**3+51*n**2+27*n+5)))

def b(N, K):
    if K < 0 or K > N or N < 0:
        return 0
    return sp.binomial(N, K)**2 * sp.binomial(N + K, K)**2

def B(N, K):
    if K < 0 or K > N:
        return 0
    return 4 * (2 * N + 1) * (K * (2 * K + 1) - (2 * N + 1)**2) * b(N, K)

ok = True
for N in range(1, 7):
    for K in range(0, N + 3):
        lhs = B(N, K) - B(N, K - 1)
        rhs = (N + 1)**3 * b(N + 1, K) - (34 * N**3 + 51 * N**2 + 27 * N + 5) * b(N, K) + N**3 * b(N - 1, K)
        if lhs != rhs:
            ok = False
            print('vdP telescoping FAILS at n, k =', N, K, lhs, rhs)
print('vdP B_{n,k} telescoping, n = 1..6, k = 0..n+2:', ok)

print('s_n(-k) + 4(2n+1)(k(2k+1)-(2n+1)^2) =', sp.expand(s(n, -k) + 4 * (2 * n + 1) * (k * (2 * k + 1) - (2 * n + 1)**2)))

for N in range(0, 3):
    u = sum(b(N, K) for K in range(N + 1))
    print('n =', N, ' Apery u_n =', u, ' Zudilin u_n = 2*sum A2k =', 2 * u)
