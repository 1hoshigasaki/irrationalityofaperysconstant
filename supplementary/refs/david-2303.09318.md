# O. David, "The conservative matrix field" (arXiv:2303.09318)

**Citation.** Ofir David (The Ramanujan Machine team, Faculty of Electrical and Computer Engineering,
Technion), *The conservative matrix field*, arXiv:2303.09318 [math.GM]; v1 15 Mar 2023, v2 31 Jul 2023,
v3 4 Dec 2023 (the version read). No journal reference on the arXiv page; a web search found none.
https://arxiv.org/abs/2303.09318. Opened: full text of v3 (31 pp.).

## What the paper contains (quotations from v3)

- **Definition 9 (§4).** "A pair of matrices M_X(x,y), M_Y(x,y) is called a conservative matrix field
  ... if 1. The entries of M_X(x,y), M_Y(x,y) are polynomial in x, y, 2. The matrices satisfy the
  conservativeness relation M_X(x,y) M_Y(x+1,y) = M_Y(x,y) M_X(x,y+1) ∀x,y."
- **Definition 14 / Theorem 17 / Definition 22 / Theorem 23 (§4.1).** The construction from "conjugate"
  polynomials f, f̄ with a(x,y) = f(x,y) − f̄(x+1,y) and f f̄(x,y) = b_X(x) + b_Y(y). In the twisted form
  (Def. 22) M_X(x,y) = [[0, 1], [b(x+1), f(x,y) − f̄(x+1,y)]], M_Y(x,y) = [[f̄(x,y), 1], [b(x), f(x,y)]].
- **Example 16 (the ζ(3) matrix field).** f(x,y) = x³+2x²y+2xy²+y³, f̄(x,y) = f(−x,y),
  f f̄ = y⁶ − x⁶, b(x) = −x⁶, "a(x,y) = x³ + (1+x)³ + 2y(y−1)(2x+1)". "for any fixed integer y = m ≥ 1,
  the continued fraction with b_n = b(n) and a_n = a(n,m) converges to ..." (the formula is garbled in
  the extracted text; by the pattern of Example 6 it reads (Σ_{k≥m} 1/k³)⁻¹ − 1; cf. Corollary 39).
- **Lemma 7 (§3).** For M_n = [[0, b_n], [1, a_n]] the convergents satisfy "p_{n+1} = a_n p_n + b_n p_{n−1},
  q_{n+1} = a_n q_n + b_n q_{n−1}".
- **Definition 26 (§4.2).** (P(n,m), Q(n,m))ᵀ := [∏_{k=1}^{m−1} M_Y(0,k)] [∏_{k=0}^{n−1} M_X(k,m)] e₂; p_n(y), q_n(y)
  the same along one row. Claim 28: "P(n,m+1)/Q(n,m+1)" expressed through p_n(m+1)/q_n(m+1);
  Q(n,m+1) = q̂_m(1) q_n(m+1) = q_n(1) q̂_m(n+1).
- **Fact 35 (§5).** "The matrix field is its own dual"; "f(n,0) = f(0,n) = f̄(0,n) = −f̄(n,0) = n³ ...
  Furthermore, they all divide f(n,n) = f̂(n,n) = 6n³."
- **Lemma 36, Corollary 37 (§5).** (n!)³ | q_n(m), (n!³/lcm[n]³) | p_n(m); factorial reduction.
- **Theorem 38.** P(nᵢ,mᵢ)/Q(nᵢ,mᵢ) → ζ(3) along any path with max(nᵢ,mᵢ) → ∞. **Corollary 39:** row
  y = m: lim p_n(m)/q_n(m) = Σ_{k≥m} 1/k³.
- **Theorem 40 (ζ(3) is irrational), proof, Step 1.** Along the staircase m = n+1, the product
  M_X(k−1,k) M_Y(k,k) has first row (−k⁶, 6k³); after conjugation by U(k) it becomes the continued
  fraction matrix [[0, −k⁶], [1, 6f(k,k+1) − k³ − (1+k)³]], and u_n := Q_n/(n!)³ satisfies
  "u_{n+1} = u_n(6f(n,n+1) − (n+1)³ − n³) − u_{n−1}n⁶", with
  "F(n) = 6f(n,n+1) − (n+1)³ − n³ = 34n³ + 51n² + 27n + 5". Step 2: v_n = Q_n/(n!)⁶ = 1, 5, 73, 1445, 33001.

## Comparison with the text (§5–§6)

Checked by computation (`check/prior/david_check.py`, exact for Q, 20 digits for P,
0 ≤ n,m ≤ 4): **Q(n,m+1) = (n!m!)³·U(n,m)** and **P(n,m+1) = (n!m!)³·(U(n,m)ζ(3) − Z(n,m))**
(e.g. U(1,1) = 5, U(2,1) = 13, U(2,2) = 73; P-values 1, 6, 125/8 at (1,0), (1,1), (2,1)). The paper
gives no binomial formula for Q and no ρₙ, Z or series over t; the identification is ours.

- **Row relation (5.4):** equivalent to Lemma 7 applied to row y = m+1 of Example 16 (b(n) = −n⁶,
  a(n,m+1) = n³+(n+1)³+2m(m+1)(2n+1)), divided by (n!)³: known, in continued-fraction form.
- **Diagonal relation (5.5):** not written as a relation among table entries. It is the second column of
  the step M_Y(k,k) (f(k,k) = 6k³, f̄(k,k) = 0): Q(k,k+1) = 6k³Q(k,k) − k⁶Q(k−1,k). After normalisation that
  is exactly U(k,k) + U(k−1,k−1) = 6U(k,k−1). The same holds for P. Equivalent, implicit in the proof of
  Theorem 40 (Step 1) and Fact 35.3; the constant 6 is f(k,k)/k³.
- **Apéry's recurrence from the staircase, and 34n³+51n²+27n+5 = 6·f(n,n+1) − (n³+(n+1)³):** known
  (proof of Theorem 40, Step 1). Note f(n,n+1) = a(n,n+1) = n³+(n+1)³+2n(n+1)(2n+1), our row coefficient on
  the diagonal. His algebra conjugates a matrix product; ours eliminates f(n+1,n) between (5.4) and (5.5).
- **Not in the paper:** ρₙ, the products ρₙρₘ, Z as −½Σ(ρₙρₘ)′; (ROW) and (SIX) as identities of
  rational functions; the reading at poles/integers (Lemma 3); the uniqueness arguments ("why cubes",
  "c = 6 forced"); the certificate sₙ(t) and its split. No mention of Ramanujan's Entry 32 (the word
  "Ramanujan" appears only in "Ramanujan Machine").
