# Heuristic remark of section 11.3 ("Why the two 6's agree"): the two half-step ratios
#   r1(n) = U(n+1,n)/U(n,n),  r2(n) = U(n+1,n+1)/U(n+1,n),   U(n,m) = sum_k a_k(n) a_k(m),
# for n = 10, 50, 200, 400, against 3 + 2*sqrt(2); and the exact identity r2 + 1/r1 = 6 (MIX).
# Run: cd compute && uv run python ../zeta3/check/two_sixes.py     Range checked: n in {10, 50, 200, 400}.
from math import comb, sqrt
from fractions import Fraction as F
def U(n, m):
    return sum(comb(n, k) * comb(n + k, k) * comb(m, k) * comb(m + k, k) for k in range(min(n, m) + 1))
print("limit 3 + 2*sqrt(2) =", 3 + 2 * sqrt(2))
for n in (10, 50, 200, 400):
    r1 = F(U(n + 1, n), U(n, n)); r2 = F(U(n + 1, n + 1), U(n + 1, n))
    assert r2 + 1 / r1 == 6
    print(f"n = {n}: r1 = {float(r1):.4f}, r2 = {float(r2):.4f}, r2 + 1/r1 == 6 exactly")
print("range checked: n in {10, 50, 200, 400}; all assertions passed")
