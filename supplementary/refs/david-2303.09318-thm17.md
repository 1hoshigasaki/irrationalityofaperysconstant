# O. David, "The conservative matrix field", arXiv:2303.09318 (v3, 4 Dec 2023) — Theorem 17, Theorem 23, Example 25, Theorem 40 Step 1

Opened: full text of v3 (pdftotext of https://arxiv.org/pdf/2303.09318v3), Nov 14 2026. The general note
is `zeta3/refs/david-2303.09318.md`; this note records the passages relevant to (COL₂), (MIX) from (R)+(COL),
and the diagonal step as a product.

## Passages (quoted from the extracted text)

- **Theorem 17** (p. 12). M_X^cf(x,y) = [[0, b(x)],[1, a(x,y)]], M_Y^cf(x,y) = [[f̄(x,y), b(x)],[1, f(x,y)]].
  "The polynomials f, f̄, a, b are as in Definition 14 if and only if the conservativeness condition holds
  M_X^cf(x,y) M_Y^cf(x+1,y) = M_Y^cf(x,y) M_X^cf(x,y+1)". Proof: "The equality at the bottom left and top
  right corners are equivalent to a(x,y) = f(x,y) − f̄(x+1,y), a(x,y+1) = f(x+1,y) − f̄(x,y), which is the
  linear condition. Given this condition, the bottom right corner equality is equivalent to
  b(x+1) − b(x) = … = (ff̄)(x+1,y) − (ff̄)(x,y)" (the quadratic condition ff̄ = b_X(x) + b_Y(y)).
- **Theorem 23** (p. 15), twisted form: M_X(x,y) = [[0, 1],[b(x+1), f(x,y) − f̄(x+1,y)]],
  M_Y(x,y) = [[f̄(x,y), 1],[b(x), f(x,y)]]; conservative; det M_Y = b_Y(y).
- **Example 25** (p. 16): for the ζ(2) field of Example 19, f(x,y) = 2x² + 2xy + y², f̄ = −2x² + 2xy − y²,
  dual f̂(x,y) = x² + 2xy + 2y², f̂̄(x,y) = x² − 2xy + 2y², "â(x,y) = x² + 2xy + 2y² − (x+1)² − 2(x+1)y + 2y²
  = (2y−1)(2x+1)", b̂_X(x) = x⁴.
- **Theorem 40, Step 1** (p. 28): "Using the conservativeness condition on the matrix field, we get"
  P_n/Q_n = [∏_{k=1}^{n} M_Y(0,k)][∏_{k=0}^{n−1} M_X(k,n+1)]e₂ = [∏_{k=1}^{n} M_X(k−1,k)M_Y(k,k)]e₂, with
  M_X(k−1,k)M_Y(k,k) = [[−k⁶, 6k³], [−f(k−1,k)k⁶, 6k³f(k−1,k) − k⁶]] (entries as extracted), then conjugated
  to continued-fraction form with partial denominator 6f(k,k+1) − k³ − (1+k)³.

## Overlap with row2-commute (proof.md P1–P4)

- **P1 (COL₂):** contained. In the twisted field of Theorem 23 with f = x² + 2xy + 2y², f̄ = x² − 2xy + 2y²,
  b = x⁴ (the field the text of record identifies in §11.6 (DAVID-2)), the step W(n,y)M_Y(n,y) = W(n,y+1)
  of the product of Definition 26 gives, in its first column, Q(n−1,y+1) = f̄(n,y)Q(n−1,y) + Q(n,y); with
  Q(n,m+1) = (n!)²(m!)²2ᵐU₂(n,m) this is exactly (COL₂), 2b²T(n,m+1) = a²T(n+1,m) + (a² − 2ab + 2b²)T(n,m).
  Recomputed exactly: `zeta3/research/refs/col2_david_check.py` (0 ≤ n ≤ 6, 1 ≤ y ≤ 6; prints True).
  David does not write it as a relation among table entries.
- **P2/P3 (diagonal from row + column):** the identity used, c(n+1,l) + r(n+2,l+1) = f̃(a,b) (ζ(3)) and
  (2n+3)(2m+1) + [2b² − 2(a+1)b + (a+1)²] = 2b² + 2ab + a² (ζ(2)), is David's linear condition
  a(x,y) = f(x,y) − f̄(x+1,y), which his proof of Theorem 17 obtains as the bottom-left entry of the
  conservativeness relation (row step then column step at x+1 = column step then row step). On the diagonal
  f(k,k) = 6k³ (ζ(3)) and 5k² (ζ(2), dual normalisation); the decomposition 5(n+1)² = (2n+3)(2n+1) + [(n+1)² + 1]
  is that linear condition evaluated at x = y = n+1 (â(n+1,n+1) + f̂̄(n+2,n+1)); David does not write
  this evaluation.
- **Diagonal step as a product of an X step and a Y step:** stated (Theorem 40, Step 1).
- **P4e (commutation lemma)/limits:** not in the paper (no limits of M_X, M_Y, no companion-centraliser
  argument; the word "commutative" occurs only for the "commutative construction" and a diagram).
