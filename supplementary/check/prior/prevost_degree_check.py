"""Degree of Prevost's polynomial Q_n (Appendix A, "The two-index sum"; Section 11.5, (PADE)).

    Q_n(x) = sum_k C(n,k)C(n+k,k) sum_{j=1}^k (-1)^(j-1)/(2 j^3) R_{k,j}(x),
    R_{k,j}(x) = C(x,k)C(x+k,k) / (C(x,j)C(x+j,j)) = prod_{i=j+1}^k (x^2+x-i(i-1))/i^2.

Checks, exactly (sympy, rational arithmetic):
  1. the identity C(x,k)C(x+k,k) = prod_{i=1}^k (x^2+x-i(i-1))/i^2 for 0 <= k <= KMAX;
  2. that R_{k,j}, computed as the quotient of the two binomial products, is a polynomial
     equal to the product above, of degree 2(k-j), for 1 <= j <= k <= KMAX;
  3. Q_0 = 0, and for 1 <= n <= NMAX: Q_n has degree exactly 2n-2 (leading coefficient
     printed, nonzero), with Q_n computed from the quotient form of R_{k,j}.
Writes nothing.  Ranges are printed."""
import sympy as sp

x = sp.symbols('x')
NMAX = 8
KMAX = 8


def binprod(k):
    """C(x,k)C(x+k,k) as a polynomial in x: x(x-1)...(x-k+1) * (x+1)...(x+k) / (k!)^2."""
    num = sp.prod([(x - i) for i in range(k)]) * sp.prod([(x + i) for i in range(1, k + 1)])
    return sp.expand(num / sp.factorial(k) ** 2)


def prodform(lo, hi):
    return sp.expand(sp.prod([(x**2 + x - i * (i - 1)) / sp.Integer(i) ** 2 for i in range(lo, hi + 1)]))


ok = True

# 1. the identity
for k in range(KMAX + 1):
    good = sp.expand(binprod(k) - prodform(1, k)) == 0
    ok &= good
print(f"1. C(x,k)C(x+k,k) = prod_(i=1..k) (x^2+x-i(i-1))/i^2 for 0 <= k <= {KMAX}:",
      "OK" if ok else "FAIL")

# 2. R_{k,j} is a polynomial of degree 2(k-j)
ok2 = True
for k in range(1, KMAX + 1):
    for j in range(1, k + 1):
        q, r = sp.div(sp.Poly(binprod(k), x), sp.Poly(binprod(j), x))
        good = r.is_zero and sp.expand(q.as_expr() - prodform(j + 1, k)) == 0 and q.degree() == 2 * (k - j)
        ok2 &= good
ok &= ok2
print(f"2. R_(k,j) polynomial, = prod_(i=j+1..k), degree 2(k-j), for 1 <= j <= k <= {KMAX}:",
      "OK" if ok2 else "FAIL")


# 3. degree of Q_n
def Q(n):
    s = sp.Integer(0)
    for k in range(n + 1):
        a = sp.binomial(n, k) * sp.binomial(n + k, k)
        inner = sp.Integer(0)
        for j in range(1, k + 1):
            R = sp.cancel(binprod(k) / binprod(j))
            inner += sp.Rational((-1) ** (j - 1), 2 * j**3) * R
        s += a * inner
    return sp.Poly(sp.expand(s), x)


print("3. degree of Q_n:")
q0 = Q(0)
good0 = q0.is_zero
ok &= good0
print(f"   n = 0: Q_0 = {q0.as_expr()}  ->", "OK (Q_0 = 0)" if good0 else "FAIL")
for n in range(1, NMAX + 1):
    p = Q(n)
    lc = p.LC()
    good = p.degree() == 2 * n - 2 and lc != 0
    ok &= good
    print(f"   n = {n}: degree {p.degree()} (2n-2 = {2*n-2}), leading coefficient {lc}  ->",
          "OK" if good else "FAIL")

print(f"Range: identity and R_(k,j) for k <= {KMAX}; degree of Q_n for 0 <= n <= {NMAX}.")
print("ALL OK" if ok else "SOME CHECK FAILED")
