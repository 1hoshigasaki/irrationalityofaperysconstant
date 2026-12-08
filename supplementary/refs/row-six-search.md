# Prior-art search: the identities (ROW), (SIX), relations (5.4), (5.5), the table U(n,m), the split of sₙ(t)

Search record. Sources already
recorded in other notes of `refs/` (Apéry 1979, van der Poorten 1979 Intelligencer, Nesterenko 1996,
Zudilin math/0202159, Hanson, David, Askey–Wilson, Koekoek–Swarttouw, Bhatnagar–Rajkumar,
Rosser–Schoenfeld) were not reopened.

Notation of the text: ρₙ(t) = (1−t)⋯(n−t)/(t(t+1)⋯(t+n)); U(n,m) = Σₖ C(n,k)C(n+k,k)C(m,k)C(m+k,k);
Z(n,m) = Val[ρₙρₘ]; Q(n,m) := (n!m!)³U(n,m).

## Queries used (web search and arXiv)

- "Apéry numbers two-index sum binom(n,k) binom(n+k,k) binom(m,k) binom(m+k,k) recurrence"
- "Apéry sum binom(n,k) binom(n+k,k) binom(m,k) binom(m+k,k) symmetric two parameters Wilson polynomial ζ(3) recurrence in n and m"
- "Apéry numbers contiguous OR mixed recurrence a_{n+1}+a_n 6 off-diagonal two-index Apéry table ζ(3) Ramanujan continued fraction rows diagonal proof"
- "Zeilberger Closed Form (pun intended!) pdf Apéry"; "Koornwinder Apéry numbers Wilson polynomials Zeilberger algorithm ζ(3) notes"
- "Prévost A new proof of the irrationality of ζ(2) and ζ(3) using Padé approximants"
- "Batut Olivier Sur l'accélération de la convergence de certaines fractions continues"
- Gutnik 1979/1983 (Russian title); the arXiv author listing of W. Zudilin; Crossref lookup for Prévost.
- Text searches inside each opened file for: Gutnik, Zagier, Cohen, telescop, contigu, certificat, Legendre,
  Wilson, two-index / (n,m) / binom(m, "6".

## Sources OPENED

### 1. S. Fischler, "Irrationalité de valeurs de zêta (d'après Apéry, Rivoal, ...)", Séminaire Bourbaki 2002–2003, exp. 910; Astérisque 294 (2004), 27–62; arXiv:math/0303066.
OPENED: full text of arXiv v1 (45 pp.). Page numbers below are those of the arXiv version.

- p. 1: the details of Apéry's proof "ont été publiés par Van Der Poorten [Po1] (voir aussi [Coh1] et
  [Re1]), grâce à des contributions de Cohen et Zagier."
- p. 7 (§1.2): the certificate Aₙ,ₖ = 4(2n+1)(k(2k+1) − (2n+1)²)λₙ,ₖ, λₙ,ₖ = C(n,k)²C(n+k,k)², with
  "Aₙ,ₖ − Aₙ,ₖ₋₁ = (n+1)³λₙ₊₁,ₖ − (34n³+51n²+27n+5)λₙ,ₖ + n³λₙ₋₁,ₖ" — the same polynomial as van der
  Poorten's B(n,k). Then: "à condition d'être capable d'exhiber les suites doubles Aₙ,ₖ et Bₙ,ₖ, ce qui
  n'a pas été une tâche facile (voir [Po1], §7). Motivés par ce problème, plusieurs auteurs (notamment
  Zeilberger) ont ensuite mis au point des algorithmes permettant d'exhiber de telles suites doubles."
  No splitting of the cubic factor into pieces.
- **p. 8 (§1.2), the two-index sum.** "Prévost a montré [Pr1] comment interpréter les formules explicites
  données dans ce paragraphe en termes d'approximants de Padé. Posons ϕ(x) = Σ_{k≥1} 1/(k+x)³ ...
  considérons les polynômes suivants :
  Pₙ(x) = Σₖ C(n,k)C(n+k,k)C(x,k)C(x+k,k) = ₄F₃(−n, −x, n+1, x+1; 1, 1, 1; 1)
  et Qₙ(x) = Σₖ C(n,k)C(n+k,k)C(x,k)C(x+k,k) Σ_{m=1}^{k} (−1)^{m−1}/(2m³C(x,m)C(x+m,m)).
  Alors Pₙ est de degré 2n, Qₙ de degré 2n−2, et on a Pₙ(x)ϕ(x) − Qₙ(x) = O(x^{−2n−1}) ... Quand x est un
  entier n, on a ϕ(n) = ζ(3) − Σ_{m=1}^n 1/m³ d'où Pₙ(n)ϕ(n) − Qₙ(n) = u_{E,n}ζ(3) − v_{E,n}."
  [Pr1] = M. Prévost, "A new proof of the irrationality of ζ(2) and ζ(3) using Padé approximants",
  J. Comp. Appl. Math. 67 (1996), 219–235.
  Normalisation match: Pₙ(m) = U(n,m) for integers m ≥ 0, by definition. Moreover the whole table of the
  text is Prévost's remainder at the integers: Z(n,m) = Pₙ(m)ϕ(m) − Qₙ(m) (Qₙ evaluated as a polynomial),
  checked exactly for 0 ≤ n, m ≤ 5 by working files (not included) (U from the double-pole
  coefficients of ρₙρₘ, Z = Uζ(3) − V with V rational from the partial fractions). Fischler uses only the
  diagonal x = n; no recurrence in x (or in m) and no relation between neighbouring entries is stated.
- p. 8–9: "une autre méthode [AW] est d'utiliser des relations de contiguïté entre séries
  hypergéométriques balancées ... On peut [AW] déduire de ces relations de contiguïté que la suite u_{E,n}
  vérifie la récurrence (1)." (no explicit contiguous relations written).
- **Gutnik**, p. 10 (§1.4): with Rₙ(X) = (X−1)²⋯(X−n)²/(X²(X+1)²⋯(X+n)²) and I_{Σ,n}(z) = −Σ_{k≥1}Rₙ′(k)z^{−k}
  (eqs. (6), (7)): "En suivant [Be2], [Gu2] et [Ne2] on développe la fraction rationnelle Rₙ en éléments
  simples" (eq. (8)). p. 12 (§1.5): moving the contour of the Barnes-type integral I_{C,n}(z) to the right,
  "le théorème des résidus donne ([Gu1], [Gu2]) ... I_{C,n}(z) = I_{Σ,n}(z) + log(z)Σ_{k≥1}Rₙ(k)z^{−k}"
  (eq. (12)). [Gu1] = L.A. Gutnik, "The irrationality of certain quantities involving ζ(3)", Uspekhi Mat.
  Nauk 34:3 (1979), 190 [Russian Math. Surveys 34:3, 200]; [Gu2] = L.A. Gutnik, Acta Arith. 42:3 (1983),
  255–264 (in Russian; transl. Amer. Math. Soc. Transl. 140 (1988), 45–55).
- p. 10: "On peut démontrer, en utilisant [Zu5] l'algorithme de 'creative telescoping' ([PWZ], Chapitre 6),
  que I_{Σ,n}(1), u_{Σ,n} et v_{Σ,n} satisfont à la relation de récurrence (1)."
- p. 12: "On peut démontrer [Ne2] que I_{C,n}(1) vérifie la récurrence (1) en utilisant les relations de
  contiguïté sur les G-fonctions de Meijer."

### 2. D. Zeilberger, "Closed form (pun intended!)", in: A tribute to Emil Grosswald, Contemp. Math. 143, Amer. Math. Soc., 1993, 579–607/608.
OPENED: the author's plain-TeX version (28 pp.) from his home page; §13 read in full.
- §13: Apéry's c(n,k) and b(n,k) = C(n,k)²C(n+k,k)² (eq. (13.5)); recurrence (13.7).
  "In Alf van der Poorten's delightful account of Apéry's proof ([P]) (with details that were filled in by
  H. Cohen), everything is presented as magic". "First a recurrence operator P(N,n) is pulled out of the
  hat ... The way these claims are proved is to manufacture a B(n,k), again out of the blue, such that
  P(N,n)b(n,k) = B(n,k) − B(n,k−1)". Then: for any WZ potential c(n,k) and closed-form b(n,k) such
  P, B, D exist. One-index only; no sum over a second parameter m, no row or diagonal relation.

### 3. V. Strehl, "Recurrences and Legendre transform", Séminaire Lotharingien de Combinatoire B29b (1992), 22 pp.
OPENED: full text (PDF from the SLC site).
- p. 4: Apéry's recurrence written as "(n+1)³aₙ₊₁ − ((n+1)³ + n³ + 4(2n+1)³)aₙ + n³aₙ₋₁ = 0" (eq. (3)).
- p. 4: "Then v.d. Poorten mentions that D. Zagier was able to provide a solution to this problem with
  irritating speed by virtue of a technique called creative telescoping."
- §5 (pp. 18–21, after A.L. Schmidt's preprint): Legendre transform between Apéry and Franel sequences;
  no two-index sum Σ C(n,k)C(n+k,k)C(m,k)C(m+k,k).
(The later paper V. Strehl, "Binomial identities — combinatorial and algorithmic aspects", Discrete Math.
136 (1994), 309–346 was NOT OPENED.)

### 4. A.J. van der Poorten, "Some wonderful formulae... Footnotes to Apéry's proof of the irrationality of ζ(3)", Sém. Delange-Pisot-Poitou 20 (1978–79), exp. 29, 7 pp.
OPENED: Numdam scan (formulas are images; text OCR only).
- p. 29-04: "Proving that (8) is satisfied is quite non-trivial (see the ingenious argument of ZAGIER
  reported in [5]). However ASKEY has remarked to me that bₙ is a balanced hypergeometric polynomial
  evaluated at 1 ... The recursion (8) now appears as a very degenerate case of a strategic combination of
  these contiguity relations." [5] is the Intelligencer article. No two-index family visible in the text.

### 5. H. Cohen, "Apéry acceleration of continued fractions", arXiv:2401.17720 (v1, 31 Jan 2024), 15 pp.
OPENED: full text. (Found through H. Cohen and W. Zudilin, "Variations on a theme of Apéry",
arXiv:2501.10090, also opened: its §§1–3 cite it as [7] for "Apéry's acceleration".)
- p. 1: "After R. Apéry announced that he had proved the irrationality of ζ(3), the first explicit proof was
  found by D. Zagier using suitable telescoping series, in what was to become the celebrated
  Wilf–Zeilberger method (see [14]). It was only a year later that Apéry explained his method, see for
  instance [2] and [1], which was quite different." ([2] = C. Batut and M. Olivier, Sém. Théorie des
  Nombres de Bordeaux 9 (1979–80), 1–26, NOT OPENED.)
- p. 2 (§2, Bauer–Muir): the modified convergents are "u′(n) = u(n) + r(n)u(n−1)", and
  d(n) := r(n)(a(n+1) + r(n+1)) − b(n).
- p. 4 (§3, "Apéry's method"): two-dimensional arrays u(n,l) (u = p or q), with
  "u(n+1,l) = a(n+1,l)u(n,l) + b(n,l)u(n−1,l)" (a row recurrence), a column step (printed as
  "u(n,l+1) = r(n+1,l)u(n+1,l) + u(n,l)"), R(n,l) = a(n+1,l) + r(n+1,l), and the staircase walk
  "u(n+m+1,n+1) = R(n+1+m,n)u(n+m,n+1) − d(n+m+1,n)u(n+m,n), and
  u(n+m,n+1) = R(n+m,n)u(n+m,n) + b(n+m,n)u(n+m−1,n)."
- p. 7 (§4.3, "ζ(3) and ψ″(z)"): starting from the Euler CF ζ(3) = ((0,(2n−1)(n²−n+1)),(1,−n⁶)),
  "(a(n,l), b(n,l)) = (2n³ − 3n² + (4l²+4l+3)n − (2l²+2l+1), −n⁶), and
  (r(n,l), d(n,l)) = (−n³ + 2(l+1)n² − 2(l+1)²n + (l+1)³, (l+1)⁶)" (superscripts restored from the
  extracted text; the reading is confirmed by the identity d = r·R − b, which holds exactly). "The Apéry
  accelerate can be nicely contracted, and leads to Apéry's famous CF ζ(3) = ((0,(2n−1)(17n²−17n+5)),
  (6,−n⁶))". "Its Apéry dual gives the CF ζ(3, z+1) = −ψ″(z+1)/2 = ((0, n³ + (n−1)³ + 2z(z+1)(2n−1)),
  (1, −n⁶)), ... a formula due to Ramanujan. This is possibly one of the simplest proofs of this formula."
- **Normalisation match (computed, working files (not included), symbolic):**
  a(n+1,l) = n³ + (n+1)³ + 2l(l+1)(2n+1), so Cohen's row recurrence is (5.4) for Q(n,l) = (n!l!)³U(n,l)
  (divide by (n!)³(l!)³: (n+1)³U(n+1,l) = [bracket]U(n,l) − n³U(n−1,l)).
  R(n+1,n) = 6(n+1)³ and d(n+1,n) = (n+1)⁶, so the staircase step at m = 0 reads
  u(n+1,n+1) = 6(n+1)³u(n,n+1) − (n+1)⁶u(n,n), which is (5.5) for Q (divide by ((n+1)!)³(n!)³ and use
  symmetry). Cohen does not write the number 6 or this specialisation; it follows from his formulas.
- **Is Cohen's q-array the table?** (working files (not included), working files (not included).)
  Q satisfies the row recurrence (l ≤ 5, n ≤ 6) and both staircase formulas for shifts m = 0..3,
  n ≤ 6. Q does NOT satisfy the column step in the order printed in §3; it DOES satisfy
  u(n,l+1) = u(n+1,l) + r(n+1,l)u(n,l) for 0 ≤ n, l ≤ 6, which is the order of §2's definition
  u′(n) = u(n) + r(n)u(n−1) and the order from which the staircase formulas follow (with the printed order
  they do not). Since q(n,0) = (n!)³ = Q(n,0) and the column step determines the array from row 0,
  Cohen's q-array is (n!l!)³U(n,l) in that range, under this reading of §3. This is our reading of a
  likely misprint, not a statement of the paper. Cohen gives no binomial formula for u(n,l).

### 6. W. Zudilin, "Arithmetic of linear forms involving odd zeta values", arXiv:math/0206176 (v1, 2002); J. Théor. Nombres Bordeaux 16 (2004).
OPENED: full text, introduction only (pp. 1–3).
- p. 2: "Apéry's phenomenon was interpretated by L. A. Gutnik [Gu] in terms of complex contour integrals,
  i.e., Meijer's G-functions. This approach allowed the author of [Gu] to prove several partial results on
  the irrationality of certain quantities involving ζ(2) and ζ(3). By the way of a study of Gutnik's
  approach, Yu. V. Nesterenko [Ne1] proposed a new proof of Apéry's theorem".

### 7. OEIS A005259 (Apéry numbers).
OPENED: internal format, searched for two-index formulas, Prévost, Gutnik, Zagier, Cohen, Strehl, Schmidt,
Wilson. Found only the references to Strehl 1992 and 1994 and to Schmidt (MathWorld "Schmidt's Problem");
no formula involving C(m,k)C(m+k,k) or a relation with 6.

### 8. Checked and not relevant
- H. Cohen and W. Zudilin, arXiv:2501.10090 (opened; half-shifts of Apéry's recurrences; no two-index sum).
- H. Bachmann, "A q-recurrence for a finite Apéry limit", arXiv:2609.18271 (opened, first pages): a
  two-index family for a different recurrence ((n+1)⁴ coefficients); not the table of the text.

## Sources NOT OPENED

- M. Prévost, J. Comp. Appl. Math. 67 (1996), 219–235, doi:10.1016/0377-0427(95)00019-4: ScienceDirect
  returned a script page, no text. Known only through Fischler p. 8 (quoted above).
- C. Batut and M. Olivier, "Sur l'accélération de la convergence de certaines fractions continues",
  Sém. Théorie des Nombres de Bordeaux 9 (1979–80), 1–26: EuDML page has no full-text link; not reached.
- L.A. Gutnik 1979 (Uspekhi) and 1983 (Acta Arith. 42): the ICM link returned an HTML page; not reached.
- M. Petkovšek, H.S. Wilf, D. Zeilberger, *A = B* (1996): only the front matter was reached.
- D. Zeilberger, "The method of creative telescoping", J. Symbolic Comput. 11 (1991): not tried for lack
  of time.
- T. Koornwinder: no note on Apéry numbers found by the searches above.
- A.L. Schmidt, "Legendre transforms and Apéry's sequences" (J. Austral. Math. Soc. 1995): not reached
  (known only through Strehl 1992, §§4–5).
- V. Strehl, Discrete Math. 136 (1994): not tried.
- F. Beukers, "Padé-approximations in number theory", LNM 888 (1981): not tried.
- W. Zudilin, "An Apéry-like difference equation for Catalan's constant" and "Well-poised hypergeometric
  service ...": not opened.

## Verdicts

1. **(ROW) as an identity of rational functions**: not found in the sources checked. (Cohen 2024 has the
   resulting row recurrence of the table; Fischler, van der Poorten and Askey–Wilson derive one-index
   recurrences from contiguous relations; none has an identity between the rational functions ρₙρₘ.)
2. **(SIX) as an identity of rational functions**: not found in the sources checked.
3. **Relation (5.4) for U**: found in Cohen, arXiv:2401.17720, §3 (row recurrence) with the arrays of
   §4.3: "u(n+1,l) = a(n+1,l)u(n,l) + b(n,l)u(n−1,l)", a(n,l) = 2n³ − 3n² + (4l²+4l+3)n − (2l²+2l+1),
   b = −n⁶; a(n+1,l) = n³ + (n+1)³ + 2l(l+1)(2n+1) (symbolic check), applied to the array that equals
   (n!l!)³U(n,l) (checked 0 ≤ n, l ≤ 6, under the reading of the column step explained above). Also
   in Cohen §4.3 as the recurrence of Ramanujan's CF for ζ(3, z+1) (consistent with the Bhatnagar–Rajkumar
   credit already in the text), and in David (already credited).
4. **Relation (5.5) for U**: found, implicitly, in Cohen, arXiv:2401.17720, §3 (staircase walk, m = 0)
   with the arrays of §4.3: u(n+1,n+1) = R(n+1,n)u(n,n+1) − d(n+1,n)u(n,n) with R(n+1,n) = 6(n+1)³ and
   d(n+1,n) = (n+1)⁶ (our computation; Cohen does not display the 6). In Q = (n!m!)³U this is
   Q(n+1,n+1) = 6(n+1)³Q(n+1,n) − (n+1)⁶Q(n,n), i.e. (5.5). Also implicit in David (already credited).
5. **The two-index sum U(n,m)**: found in Fischler, arXiv:math/0303066, §1.2, p. 8, as Prévost's Padé
   polynomial Pₙ(x) = Σₖ C(n,k)C(n+k,k)C(x,k)C(x+k,k) = ₄F₃(−n,−x,n+1,x+1;1,1,1;1) at x = m (attributed to
   Prévost 1996, not opened); the full table matches: Z(n,m) = Pₙ(m)ϕ(m) − Qₙ(m), exact for
   0 ≤ n, m ≤ 5. As a two-dimensional array of integers with row and staircase recurrences: Cohen
   2024, §§3, 4.3 (no binomial formula there).
6. **The split of sₙ(t)** into 4(n+1)(n+1−t)² + 4n(n+t)² + 12(2n+1)(n+1−t)(n+t): not found in the sources
   checked (Fischler p. 7 and Zeilberger §13 state the certificate only as a whole).

## Who found the certificate; Gutnik

- Certificate: opened sources say (i) van der Poorten 1979 (DPP), p. 29-04: "the ingenious argument of
  ZAGIER reported in [5]"; (ii) Strehl 1992, p. 4: "v.d. Poorten mentions that D. Zagier was able to
  provide a solution to this problem with irritating speed by virtue of a technique called creative
  telescoping"; (iii) Cohen 2024, p. 1: "the first explicit proof was found by D. Zagier using suitable
  telescoping series"; (iv) Fischler p. 1: "grâce à des contributions de Cohen et Zagier"; (v) Zeilberger
  1993, §13: "(with details that were filled in by H. Cohen)".
- Gutnik: Fischler pp. 10 and 12 (partial fractions of Rₙ "en suivant [Be2], [Gu2] et [Ne2]"; the residue
  formula (12) from [Gu1], [Gu2]); Zudilin math/0206176, p. 2 (contour integrals, Meijer G-functions,
  partial results on quantities involving ζ(2) and ζ(3)). Gutnik's own papers were not opened.
