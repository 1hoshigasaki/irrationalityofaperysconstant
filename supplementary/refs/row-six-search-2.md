# Prior-art search, second round: (ROW), (SIX), the table U(n,m) / Z(n,m), and two citation repairs

Search record. It was made after a strict reviewer
called the first round (`refs/row-six-search.md`) shallow. Sources opened there are not repeated except
where the judge asked for a recheck (Cohen). Scratch files, downloaded texts and scripts:
working files (not included).

Notation of the text: ρₙ(t) = (1−t)⋯(n−t)/(t(t+1)⋯(t+n)); U(n,m) = Σₖ C(n,k)C(n+k,k)C(m,k)C(m+k,k);
Z(n,m) = −½Σ_{t≥1}(ρₙρₘ)′(t); uₙ = U(n,n).

Verdict vocabulary: FOUND (quoted), EQUIVALENT FORM FOUND (with the difference), NOT FOUND IN THE
SOURCES CHECKED. Nothing here says "new".

---

## 1. Conservative-matrix-field papers

### 1a. arXiv:2308.11829 — OPENED (full text of v2, 33 pp., read by text search and around every hit)
R. Elimelech, O. David, C. De la Cruz Mengual, R. Kalisch, W. Berndt, M. Shalyt, M. Silberstein,
Y. Hadad, I. Kaminer, *Algorithm-assisted discovery of an intrinsic order among mathematical
constants*, arXiv:2308.11829 [cs.AI]; v1 22 Aug 2023, v2 16 Oct 2023 (version read).

- §3.1, p. 10: a family of continued fractions indexed by α; "We construct a new sequence of rational
  numbers that converge to ζ(3) by selecting the n-th element from the n-th sequence ... This sequence is
  exactly the one used by Apéry to prove the irrationality of ζ(3)."
- §3.2, eq. (11): M_X(x,y) = [[0, −x⁶], [1, x³ + (x+1)³ + 2y(y−1)(2x+1)]] (row recurrence, = (5.4) at
  y = m+1); eq. (12) the conservativeness relation M_X(x,y)M_Y(x+1,y) = M_Y(x,y)M_X(x,y+1); eq. (13):
  M_Y(x,y) = [[−(x−y)(x²−xy+y²), −x⁶], [1, (x+y)(x²+xy+y²)]]. "The existence of polynomial matrices
  M_Y(x,y) satisfying this equation in this example is quite remarkable." (At x = y the entries are 0 and
  6y³: the diagonal step of (5.5); our reading, not stated in the paper.)
- §3.5, Fig. 6 caption, p. 13: "The optimal δ is along the x = y trajectory, which is equivalent to
  Apery's continued fraction [4, 5, 31]." Eq. (17): M_traj(n) = M_X(n,n)·M_Y(n+1,n) = n³·[[−(n+1)³,
  −6n³−9n²−5n−1], [6(n+1)³, 35n³+54n²+30n+6]] "after balancing the degree"; "In Appendix F.2, we show
  the equivalence between this matrix representation and Apéry's continued fraction."
- **Appendix F.2, p. 29 (answer to the judge's point).** Headed "Equivalence between continued
  fractions and conservative matrix fields". It defines M_n(n) = M_x(n,n)M_y(n+1,n), says "This matrix
  does not generally have a continued fraction form ... However, it is always possible to transform this
  matrix to take the form of a continued fraction ... [31] [45]", and then gives **only a π example**
  (eq. (23), a continued fraction for 10/(π−4) from the π field). **It does not carry out the ζ(3) case**:
  no computation turning eq. (17) into Apéry's continued fraction is written in F.2. So the judge's
  description is accurate for the main text (§3.5, Fig. 6) and for F.2's heading, but the ζ(3) equivalence
  itself is asserted, with a reference to [31] (= David, arXiv:2303.09318, already credited), not shown in
  F.2.
- Text search for telescop, binom, hypergeometric 4F3, Wilson, Prévost, Rhin, Nesterenko, Padé, Legendre,
  "rational function": no rational-function identity in t, no ρₙ, no binomial formula for the table
  entries, no series over t.

### 1b. arXiv:2502.17533 — OPENED (full text of v4, 82 pp., text search)
T. Raz, M. Shalyt, E. Leibtag, R. Kalisch, S. Weinbaum, Y. Hadad, I. Kaminer, *From Euler to AI:
Unifying Formulas for Mathematical Constants*, arXiv:2502.17533; v1 24 Feb 2025, v4 17 Mar 2026 (read);
comment "Final version for NeurIPS2025".
- App. B.2, eq. (13), "Unification by the ζ(3) Conservative Matrix Field (CMF)": a normalised form of the
  same field, M_x = [[0, −x³], [(x+1)³, x³ + 2y(2x+1)(y−1) + (x+1)³]], M_y = [[−x³+2x²y−2xy²+y³, −x³],
  [x³, x³+2x²y+2xy²+y³]]; the two formulas Σ1/n³ and 5/4 − ζ(3) = Σ_{n≥2} 1/(n³(n²−1)) are shown to lie in
  the (1,0) direction. Nothing on the diagonal relation, no binomial sums, no telescoping identity in a
  continuous variable ("telescoping" occurs only for matrix coboundaries, in an appendix: "A(n) = U(n)·B(n)·
  U⁻¹(n+1) thus exhibiting a 'telescoping'").

### 1c. arXiv:2507.08138 — OPENED (full text of v2, 28 pp., text search)
S. Weinbaum, E. Leibtag, R. Kalisch, M. Shalyt, I. Kaminer, *On Conservative Matrix Fields: Continuous
Asymptotics and Arithmetic*, arXiv:2507.08138 [math.NT]; v1 10 Jul 2025, v2 15 Jul 2026 (read).
- Example 2.4: the ζ(3) CMF as matrices in GL₂(ℚ(x)). Example 2.12: after a coboundary, the (1,1)
  trajectory matrix is the companion matrix of "(n+2)³u(n+2) − (2n+3)(17n²+51n+39)u(n+1) + (n+1)³u(n) = 0
  ... This is the recurrence used in Apéry's proof". App. C: conjectural irrationality measure δ(v) by
  direction, mentioning Rhin–Viola. Rhin–Viola, Fischler and Beukers are cited; no binomial formula for
  the table, no ρₙ, no telescoping identity of rational functions in t.

**Verdict, item 1:** (ROW) and (SIX) as rational-function identities: NOT FOUND IN THE SOURCES CHECKED.
U(n,m) as a binomial sum: NOT FOUND in these three papers. The x = y statement: FOUND as an assertion
(2308.11829, Fig. 6 and §3.5, eq. (17)), with the ζ(3) proof deferred to David's paper. F.2 does not
contain the ζ(3) computation.

---

## 2. Krattenthaler and Rivoal, *Hypergéométrie et fonction zêta de Riemann* — OPENED
C. Krattenthaler, T. Rivoal, arXiv:math/0311114v4 (20 Dec 2004), 73 pp.; Mem. Amer. Math. Soc. 186
(2007), no. 875 (journal reference as given on the arXiv abstract page, opened).
- §2.1 (pp. 4–6): the one-index series "−Σ_{k≥1} ∂/∂k [(k−n)ₙ²/(k)²ₙ₊₁] = 2aₙζ(3) − bₙ" (2.1), credited to
  Beukers, Gutnik and Nesterenko; aₙ = ₄F₃(−n,−n,n+1,n+1;1,1,1;1) (2.3); Ball's very-well-poised series
  (2.5); "l'égalité aₙ = âₙ a été prouvée par le premier auteur ... par une utilisation subtile de
  l'algorithme ... de Gosper–Zeilberger".
- §7 (p. ~20): Sorokin's triple integral and the double series of sₙ; again one index n.
- The general series S̄_{n,A,r} (§2.2) has several parameters, all tied to n (rn, n+1, …).
- Text search for "contigu", "deux paramètres", "(k − m)", Wilson, télescop: no two-index family of ζ(3)
  forms of the shape ρₙρₘ, no contiguity in two indices.

**Verdict, item 2:** NOT FOUND IN THE SOURCES CHECKED.

---

## 3. Rhin and Viola, *The group structure for ζ(3)* — OPENED (full text, 25 pp., publisher PDF from IMPAN)
G. Rhin, C. Viola, Acta Arith. 97 (2001), no. 3, 269–293, DOI 10.4064/aa97-3-6.
- §2, eq. (2.1): I(h,j,k,l,m,q,r,s) = ∫∫∫ xʰ(1−x)ˡyᵏ(1−y)ˢzʲ(1−z)^q / (1−(1−xy)z)^{q+h−r} ·
  dx dy dz/(1−(1−xy)z), with (2.2) h + m = k + r and (2.3) j + q = l + s. "In the special case where
  h = j = k = l = q = r = s > 0, the integral (2.1) was introduced by Beukers in [2]." Theorem 2.1:
  I = a + 2bζ(3) with d_M d_N d_Q a ∈ ℤ, b ∈ ℤ.
- p. 270: "a characteristic feature in our treatment of triple integrals consists in getting rid of the
  Legendre or Legendre-type polynomials and of the related partial integration method".
- Text search for recurr, contigu, difference equation, Apéry, series: **no recurrence and no
  contiguity relation between neighbouring parameter sets is stated**; the paper is about the group
  action and denominators.

**Is Z(n,m) a specialisation?** Yes, through Zudilin's dictionary (W. Zudilin, *Arithmetic of linear
forms involving odd zeta values*, arXiv:math/0206176, J. Théor. Nombres Bordeaux 16 (2004); OPENED,
§§2–3): his rational function (2.4) R(a,b;t) = [(b₃−a₃−1)!(b₄−a₄−1)!/((a₁−b₁)!(a₂−b₂)!)]·
Γ(t+a₁)⋯Γ(t+a₄)/(Γ(t+b₁)⋯Γ(t+b₄)), his linear form (2.7) G(a,b) = −(−1)^{b₁+b₂}Σ_{t≥t₀}R′(t), and
Lemma 6, eq. (3.7)–(3.8): G(a,b) = I(h,j,k,l,m,q,r,s) with h = a₃−b₁, j = a₂−b₁, k = a₄−b₁, l = b₃−a₃−1,
m = a₄−b₂, q = a₁−b₂, r = a₃−b₂, s = b₄−a₄−1, valid when a₁+a₂+a₃+a₄ = b₁+b₂+b₃+b₄−2 (3.9).
Take a = (n+1,n+1,n+1,n+1), b = (1, n−m+1, 2n+2, n+m+2) (n ≥ m). Then (3.9) holds, and
(−1)^{n+m}R(a,b;t−n−1) = ρₙ(t)ρₘ(t) (exact, sympy, 0 ≤ m ≤ n ≤ 4), so G(a,b) = −Σ(ρₙρₘ)′ = 2Z(n,m), and

  **2Z(n,m) = I(n,n,n,n,m,m,m,m)** (Rhin–Viola's octagon h,j,k,l,m,q,r,s with the first four vertices n
  and the last four m), i.e. ∫∫∫ xⁿ(1−x)ⁿyⁿ(1−y)ᵐzⁿ(1−z)ᵐ/(1−(1−xy)z)^{n+1} dx dy dz.

COMPUTED (working files (not included), output `rv_check.out`): numerically for (n,m) ∈ {(1,0),(2,0),
(1,1),(2,1),(2,2)} (agreement to 1e-17, and 1e-11 where the integrand corner was cut off), plus the exact
parameter map. This identification is ours; neither Rhin–Viola nor Zudilin writes it. Zudilin's (2.4),
(2.7) do contain −Σ(ρₙρₘ)′ as a special case of a 2002 family.

**Verdict, item 3:** Z(n,m) as a specialisation: EQUIVALENT FORM FOUND (our identification, via
Zudilin's Lemma 6; Rhin–Viola do not single out these parameters). A contiguity relation between
neighbours: NOT FOUND IN THE SOURCES CHECKED (neither in Rhin–Viola nor in Zudilin math/0206176, whose
only "contiguous" is a set of factorial normalisations in §9).

---

## 4. Wilson polynomials, duality — OPENED: Groenevelt; (Askey–Wilson 1985 memoir and Koornwinder: NOT OPENED)
W. Groenevelt, *The Wilson function transform*, arXiv:math/0306424 (2003), IMRN 2003; OPENED §§2–3.
- §2, p. 3: "The Wilson polynomial satisfies a second order difference equation in its degree (the
  three-term recurrence relation), and also a second order difference equation in its argument. The goal
  of this section is to point out that the two difference equations are the same after a change of the
  parameters." Eq. (2.1) the recurrence, (2.2) Rₙ(x) = ₄F₃(−n, n+a+b+c+d−1, a+ix, a−ix; a+b,a+c,a+d; 1),
  (2.4) the difference equation in x, (2.6) the dual parameters ã = ½(a+b+c+d−1), b̃ = ½(a+b−c−d+1), ….
  Then "P_λ(x) = P̃_x(λ)" and "for λ ∈ i(ã + ℤ≥0), the Wilson polynomial P_λ(x) is an eigenfunction of
  both Λ and Λ̃." §3: non-polynomial solutions (Wilson functions) are very-well-poised ₇F₆.
- For a = b = c = d = ½ the involution (2.6) fixes the parameters (ã = b̃ = c̃ = d̃ = ½): the self-dual
  case. With a + ix = m+1, a − ix = −m this gives U(n,m) = U(m,n) and that the recurrence in m is (5.4)
  with n and m exchanged. The "self-dual" point is mentioned in the abstract only for the transform
  ("made completely self-dual by choosing a fixed point of the involution"); a = b = c = d = ½ is not
  written out.
- No summation-by-parts identity between rational functions with poles (our ρₙ); the operators act on
  polynomials in x², and the duality is proved by matching coefficients.
- Askey–Wilson, Mem. AMS 319 (1985), and Koornwinder's notes: NOT OPENED (not reached in the time).
- Note (heuristic, not checked): Z(n,m) as a function of m is a second, non-polynomial solution of the
  same recurrence; by item 3 it is a well-poised ₇F₆ value (Zudilin §4), consistent with Groenevelt §3.

**Verdict, item 4:** (5.4) as the self-dual (a = b = c = d = ½) case of Wilson bispectrality:
EQUIVALENT FORM FOUND (Groenevelt §2 states the general duality; the specialisation is ours, and
`refs/koekoek-swarttouw-1996.md` already has (5.4) as the Wilson recurrence). The summation-by-parts
identity (ROW): NOT FOUND IN THE SOURCES CHECKED.

---

## 5. Cohen, arXiv:2401.17720 — REOPENED for one question
H. Cohen, *Apéry acceleration of continued fractions*, arXiv:2401.17720 (latest version served by
arXiv, 15 pp.). Text search for telescop, "rational function", "summation by parts", Γ(, Pochhammer,
creative, Zeilberger, Gosper, WZ. Hits: p. 1 "the first explicit proof was found by D. Zagier using
suitable telescoping series, in what was to become the celebrated Wilf–Zeilberger method"; §5.1 "Case
when r(n,l) is a rational function in l" (rational in the index l, not an identity in a continuous
variable); the bibliography item [14] A = B.

**Verdict, item 5:** NOT FOUND (no telescoping identity of rational functions equivalent to (ROW) or
(SIX) is written).

---

## 6. Prévost, J. Comput. Appl. Math. 67 (1996), 219–235 — NOT OPENED
Crossref (opened) confirms: M. Prévost, *A new proof of the irrationality of ζ(2) and ζ(3) using Padé
approximants*, J. Comput. Appl. Math. 67 (1996), 219–235, DOI 10.1016/0377-0427(95)00019-4; Elsevier
open-archive licence from 17 Jul 2013. Tried: ScienceDirect PDF URL (script page), Elsevier API text/plain
(needs an API key). Not reached.
Secondary source OPENED: M. Prévost, *Remainder Padé approximants for the Hurwitz zeta function*,
arXiv:1709.05389 (15 Sep 2017). Introduction: "In [8], we gave a new proof of the irrationality of ζ(2)
... based on an explicit construction of some Padé approximants of the remainder term R₂(1/n) ... The
surprise was to find that it is exactly the sequences used by Apéry ... The same method applied to the
series ζ(3) ... provides also the Apéry numbers". §5.2 (s = 3): the Padé denominators are orthogonal
polynomials for the weight w₃ "investigated by Wilson [13]", written as a ₄F₃ (5.14), with a three-term
recurrence in the degree (5.18). (That ₄F₃ has other parameters than U; we did not match normalisations.)
So, at second hand: the 1996 recurrence most likely comes from orthogonal-polynomial theory (Wilson-type
polynomials), not from a telescoping identity. What the 1996 paper proves about Pₙ(x) could not be checked.

**Verdict, item 6:** NOT OPENED; secondary information only.

---

## 7. Citation repairs

**(a) van der Poorten, footnote 5, p. 198. OPENED** (page image of p. 198 of A. van der Poorten,
"A proof that Euler missed ... Apéry's proof of the irrationality of ζ(3)", Math. Intelligencer 1 (1979),
195–203; scan of 9 pages found online, page 4 = printed p. 198 rendered and read). Footnote 5, verbatim:
"Those who know it really well write log[1, …, n] = Σ_{m=1}^∞ θ(n^{1/m}) = ψ(n) where θ(n) = Σ_{p≤n} log p.
Then it is known that ψ(n)/n ≤ 1.03883 … (with maximum at n = 113) and indeed ψ(n) − n < (0.0242334 …)n/log n
for n ≥ 525 752; See J. Barkley Rosser and Lowell Schoenfeld: *Math. Comp.* 29 (1975), 243–269."
So he cites the **1975** paper (J. B. Rosser, L. Schoenfeld, "Sharper bounds for the Chebyshev functions
θ(x) and ψ(x)", Math. Comp. 29 (1975), 243–269, DOI 10.1090/S0025-5718-1975-0457373-7). This confirms
`refs/hanson-1972.md` from the source.
Where the bound is stated: in the **1962** paper, Theorem 12, p. 71, "(3.35) ψ(x) < 1.03883 x for 0 < x"
with "maximum at x = 113" (OPENED earlier, `refs/rosser-schoenfeld-1962.md`). Whether the 1975 paper
also states ψ(x) < 1.03883x, and under which number: **NOT VERIFIED** (the AMS site answered with a
bot check / HTTP 403; no other copy reached). OEIS A206431 (opened) attributes the maximum 1.03882… at
n = 113 to Rosser and Schoenfeld, linking the 1962 paper.
Consequence for the text: cite the 1962 paper, Theorem 12, for the bound (seen), and if van der Poorten
is mentioned, say he cites the 1975 paper for it.

**(b) arXiv:2609.07092. OPENED** (arXiv abstract page): Gaurav Bhatnagar and Krishnan Rajkumar,
*The method of telescoping continued fractions*, arXiv:2609.07092 [math.NT], v1 submitted Mon, 7 Sep
2026, 06:31:41 UTC (only version); comment "20 pages, comments solicited". Agrees with
`refs/bhatnagar-rajkumar-2609.07092.md`.

---

## 8. Searches with distinctive strings, and what they turned up

Queries (web search unless stated):
- "Apéry" "(n-t)^2" OR "(n−t)^2" telescoping rational function R_n(t) diagonal "6" identity ζ(3) contiguous
- Apéry numbers "two-variable" OR "off-diagonal" binomial sum C(n,k)C(n+k,k)C(m,k)C(m+k,k) recurrence "6"
  diagonal telescoping rational function
- Zudilin "Apéry's theorem. Thirty years after" arXiv
- Chan Zudilin "New representations for Apéry-like sequences" Mathematika 2010
- contiguous relations "4F3" "-n, n+1" "-m, m+1" "1,1,1" Apéry recurrence Zeilberger Koepf two parameters
- Rosser Schoenfeld 1975 "Sharper bounds for the Chebyshev functions" "1.03883"
- arXiv API title search "Wilson function transform"
- **OEIS search by terms** (opened): U(n+1,n) = 1, 13, 253, 5741, 142001, … → A352653; the table read by
  antidiagonals 1,1,1,1,5,1,1,13,13,1,1,25,73,… → A143007; then A143003 (opened).

Results:
- "Apéry's theorem. Thirty years after" is the journal version of Zudilin math/0202159 (Int. J. Math.
  Comput. Sci. 4 (2009), 9–19, per the arXiv record): already credited.
- Chan–Zudilin, Mathematika 56 (2010), 107–117: binomial representations of Apéry-like sequences
  (one index); NOT OPENED, abstract-level information only.
- Paule, "Contiguous relations and creative telescoping" (2021) and Zudilin math/0307058: one-index
  creative telescoping; NOT OPENED.
- Askey–Wilson 1984 surfaced again (already in `refs/askey-wilson-1984.md`).
- **OEIS A143007** (opened; entry by P. Bala, 22 Jul 2008, later additions by others): "Square array ...
  T(n,k) = hypergeom([n+1, −n, k+1, −k], [1, 1, 1], 1)" (so T = U), "The array is symmetric T(n,k) =
  T(k,n)", "The main diagonal [1,5,73,1445,...] is the sequence of Apery numbers A005259", "The entries in
  the k-th column satisfy the Apery-like recursion n³T(n,k) + (n−1)³T(n−2,k) = (2n−1)(n²−n+1+2k²+2k)
  T(n−1,k)" (this is (5.4) for U, after n → n+1 and (n+1)³+n³ = (2n+1)(n²+n+1)), and the series
  "Row n: zeta(3) = (1 + 1/2³ + ... + 1/n³) + Sum_{k≥1} 1/(k³T(n,k−1)T(n,k))" and "Main diagonal:
  zeta(3) = 6 * Sum_{n≥1} 1/(n³T(n−1,n−1)T(n,n))". No proofs; no Z table, no rational functions in t.
- **OEIS A143003** (opened; P. Bala, 19 Jul 2008): pₘ(x) "is the unique polynomial solution of the
  difference equation (x+1)³f(x+1) + x³f(x−1) = (2x+1)(x²+x+2m²+2m+1)f(x) ... The reciprocity law now yields
  the Apery-like recursion"; and the link of the row recurrence with "a result of Ramanujan; see [Berndt,
  Chapter 12, Entry 32(iii)]".
- **OEIS A352653** (opened; entry by P. Bala, 6 Apr 2022): "a(n) = Sum_{k=0..n−1} binomial(n,k)
  binomial(n−1,k) binomial(n+k,k) binomial(n−1+k,k)" = U(n,n−1), "Main superdiagonal ... of the symmetric
  square array A143007", and, in a block signed "From _Peter Bala_, Mar 18 2023", **"a(n) = 1/6*(A005259(n)
  + A005259(n−1))"**, i.e. **6U(n,n−1) = uₙ + uₙ₋₁: relation (5.5) for U, stated explicitly**, without proof.
  The same entry cites A. Straub, *Multivariate Apéry numbers and supercongruences of rational functions*,
  Algebra Number Theory 8 (2014), 1985–2008 (arXiv:1401.0854, opened for a text search only: the
  two-index numbers appear as A(n,k,n,k), the diagonal-coefficient viewpoint; no row or diagonal
  relation found by the search).

**Verdict, item 8:** (5.4) for U: FOUND (OEIS A143007, A143003, 2008, as a stated recursion with the
symmetry and the Ramanujan link). (5.5) for U: FOUND, explicitly (OEIS A352653, 2023). (ROW) and (SIX)
as rational-function identities, the "(n−t)²" function G, the split of sₙ(t): NOT FOUND IN THE SOURCES
CHECKED.

---

## What must change in the candidate's §11

1. In the "Not found" paragraph, the sentence "the products ρₙ(t)ρₘ(t) as the source of the table (David
   and Cohen build it from recurrences, without ρₙ and without a series over t; in Fischler's account of
   Prévost it comes from Padé approximation)" must be qualified: the series −Σ_t(ρₙρₘ)′(t) is the special
   case a = (n+1,n+1,n+1,n+1), b = (1, n−m+1, 2n+2, n+m+2) of Zudilin's linear forms (math/0206176, (2.4),
   (2.7)), and by his Lemma 6 it equals the Rhin–Viola integral I(n,n,n,n,m,m,m,m) (Acta Arith. 97
   (2001), (2.1)); the identification is ours (checked, working files (not included)). What is still not
   found is singling out this two-index table and relating neighbouring entries through ρₙρₘ.
2. "The relations (5.4) and (5.5) and the table itself are known (items above)" stays true but the items
   should add OEIS A143007/A143003 (Bala 2008: the table U as a symmetric square array with the
   recursion (5.4), the row and diagonal series for ζ(3), the Ramanujan link) and OEIS A352653 (2023:
   6U(n,n−1) = uₙ + uₙ₋₁ written explicitly). The David/Cohen item's phrase "contains (5.5) implicitly"
   and "So (5.4) and (5.5) are known in two presentations, David's and Cohen's" must then become "in
   three", with OEIS as the place where (5.5) for U is displayed (for U only; not for Z).
3. The lcm item: add that van der Poorten's footnote 5 cites Rosser–Schoenfeld, Math. Comp. 29 (1975),
   for the bound; the bound itself was seen in the 1962 paper, Theorem 12.
4. The (ROW)/(SIX)/Lemma 3/split-of-sₙ part of the "Not found" sentence can stay, with the new sources
   added to its list (the three CMF papers, Krattenthaler–Rivoal, Rhin–Viola, Zudilin math/0206176,
   Groenevelt, Cohen rechecked, OEIS A143007/A143003/A352653).

## Summary table

| item | source | opened? | verdict |
|---|---|---|---|
| 1 | Elimelech et al., arXiv:2308.11829 (incl. App. F.2) | yes | x = y ↔ Apéry asserted (§3.5, eq. (17)); F.2 shows only a π example; (ROW)/(SIX)/U: NOT FOUND |
| 1 | Raz et al., arXiv:2502.17533 | yes | NOT FOUND |
| 1 | Weinbaum et al., arXiv:2507.08138 | yes | NOT FOUND (recurrence (A) as a trajectory only) |
| 2 | Krattenthaler–Rivoal, math/0311114 | yes | NOT FOUND |
| 3 | Rhin–Viola, Acta Arith. 97 (2001) (+ Zudilin math/0206176) | yes | Z(n,m) = ½I(n,n,n,n,m,m,m,m): EQUIVALENT FORM FOUND (our identification); contiguity: NOT FOUND |
| 4 | Groenevelt, math/0306424 | yes | duality: EQUIVALENT FORM FOUND (general case); (ROW): NOT FOUND |
| 4 | Askey–Wilson 1985 memoir; Koornwinder | no | — |
| 5 | Cohen, arXiv:2401.17720 | yes (recheck) | NOT FOUND |
| 6 | Prévost, JCAM 67 (1996) | no (secondary: Prévost arXiv:1709.05389, opened) | not settled |
| 7a | van der Poorten 1979, p. 198, fn. 5 | yes | cites Math. Comp. 29 (1975); bound seen in 1962 Thm 12; 1975 not opened |
| 7b | arXiv:2609.07092 abs page | yes | title, authors, 7 Sep 2026 confirmed |
| 8 | OEIS A143007, A143003, A352653 | yes | (5.4) for U FOUND (2008); (5.5) for U FOUND explicitly (2023) |
| 8 | web searches (listed) | — | (ROW), (SIX), split of sₙ: NOT FOUND |
