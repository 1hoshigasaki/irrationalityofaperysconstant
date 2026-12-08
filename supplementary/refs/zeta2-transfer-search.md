# Prior-art search: the ζ(2) (and log 2) passage of §9

> Update, Nov 15: Ball–Rivoal was not opened in this task; its authors' version was read in the third search for §14–§16 (`refs/prior-art-nov15-part2.md`).

Subject: the passage built in working files (not included) (short form `passage.md`). It uses
ρₙ(t) = (1−t)⋯(n−t)/(t(t+1)⋯(t+n)) and σₘ(t) = m!/(t(t+1)⋯(t+m)). The table is
f(n,m) = Σₖ C(n,k)C(n+k,k)C(m,k), V(n,m) = Σ_{t≥1} ρₙσₘ = f ζ(2) − r. The relations are the row relation
(5.4′) (n+1)²F(n+1,m) = (2n+1)(2m+1)F(n,m) + n²F(n−1,m), the diagonal relation (5.5′)
2F(n+1,n+1) − F(n,n) = 5F(n+1,n) and the pointwise identity (T) (ρₙ+ρₙ₊₁)σₙ = 2ρₙσₙ₊₁. Then come Apéry's
recurrence and the log 2 identity.

Scripts (scratch directory working files (not included), run from the repository's `compute/` directory with
two of them are in `check/prior/`: `david_zeta2.py`, `cohen_zeta2.py`):
`david_zeta2.py`, `cohen_zeta2.py`, `sources_check.py`, `ks_conthahn.py`. All checks printed "ok"/True.

Verdict words: FOUND / EQUIVALENT FORM FOUND / NOT FOUND IN THE SOURCES CHECKED. Nothing here says
"new".

---

## 1. The two-index table and its row and diagonal relations

### O. David, *The conservative matrix field*, arXiv:2303.09318 (v3, 4 Dec 2023). OPENED (full text, PDF text layer)

- **§4.1, Example 19, item 2 (table of degree-2 fields, p. 14).** The row "ḡ(x,y) = g(x,−y)" reads
  f(x,y) = x² + 2xy + 2y² + C(2y − x) [as extracted], a(x,y) = (2x+1)(2y−1+C). For C = 0, item 2 also
  says: "the continued fraction will eventually be transformed (after the right Mobius action) to the
  sums Σ1/n² and Σ(−1)ⁿ/n² which are ζ(2) and ½ζ(2) respectively."
- **§4.2, Example 25 (p. 16), verbatim:** "In the one of the ζ(2) matrix field from Example 19, we have
  f(x,y) = 2x² + 2xy + y²; f̄(x,y) = −2x² + 2xy − y² so that f̂(x,y) = x² + 2xy + 2y²;
  f̂̄(x,y) = x² − 2xy + 2y² and therefore â(x,y) = … = (2y − 1)(2x + 1), b̂_X(x) = x⁴."
- **Matrices (Theorem 23, p. 15):** M_X(x,y) = [[0, 1], [b(x+1), f(x,y) − f̄(x+1,y)]],
  M_Y(x,y) = [[f̄(x,y), 1], [b(x), f(x,y)]]. **Definition 26 (p. 16):** (P(n,m), Q(n,m))ᵀ =
  [∏_{k=1}^{m−1} M_Y(0,k)][∏_{k=0}^{n−1} M_X(k,m)] e₂.
- **COMPUTED (`david_zeta2.py`).** Take the dual pair f = x²+2xy+2y², f̄ = x²−2xy+2y² of Example 25. It
  is conjugate, with f f̄ = x⁴ + 4y⁴ and a = (2x+1)(2y−1). Conservativeness was checked for 0 ≤ x,y ≤ 3.
  Then, exactly for 0 ≤ n,m ≤ 4 (the Q-identity also for n ≤ 7, m ≤ 6):
  **Q(n,m+1) = (n!)²(m!)²2ᵐ·f(n,m)** and **P(n,m+1) = (n!)²(m!)²2ᵐ·r(n,m)/2**.
  So P/Q = r/(2f), which tends to ζ(2)/2. The whole ζ(2) table of the passage, integer part and
  rational part, **is** David's ζ(2) matrix field (the dual form of his Example 19/25 field), up to this
  normalisation. The identification is ours: the paper has no binomial formula, no ρₙ, σₘ and no
  series over t.
- **Row relation (5.4′): EQUIVALENT FORM FOUND.** It is Lemma 7 (the continued-fraction recurrence) on
  the horizontal line y = m+1 of that field: q_{n+1} = (2n+1)(2m+1)q_n + n⁴q_{n−1}. Divided by
  (n!)², this is exactly (5.4′). The coefficient (2n+1)(2m+1) is â(n, m+1) of Example 25.
- **Diagonal relation (5.5′) with constant 5: EQUIVALENT FORM FOUND (implicit).** Path independence
  gives the M_Y step vec(n,m+1) = f(n,m)·vec(n,m) + b_X(n)·vec(n−1,m), with f the polynomial
  x²+2xy+2y². In table coordinates this is 2m²F(n,m) = n²F(n−1,m−1) + (n²+2nm+2m²)F(n,m−1), COMPUTED
  for f and r with 1 ≤ n,m ≤ 4. At m = n it is 2F(n,n) = F(n−1,n−1) + 5F(n,n−1), i.e. (5.5′), and
  **5 = f(k,k)/k²**, just as 6 = f(k,k)/k³ for ζ(3) (cf. `david-2303.09318.md`). David does not write
  this ζ(2) diagonal relation, and he does not derive Apéry's ζ(2) recurrence (Theorem 40 treats
  ζ(3) only).
- **(T) (ρₙ+ρₙ₊₁)σₙ = 2ρₙσₙ₊₁, i.e. f(n,n) + f(n+1,n) = 2f(n,n+1): NOT FOUND in this paper.**

### R. Elimelech, O. David, et al., *Algorithm-assisted discovery of an intrinsic order among mathematical constants*, arXiv:2308.11829 (v2, 16 Oct 2023). OPENED (PDF text layer; App. C.2, D.3, and the passage near the end of the main text)

- **App. C.2, Table 3 (p. 26):** the family aₙ = n² + (n+1)² + α(α−1), bₙ = −n⁴, with limits 1/ζ(2),
  1/(2−ζ(2)), 2/(2ζ(2)−3), 18/(31−18ζ(2)), …
- **App. D.3 (p. 28):** "The conservative matrix field of ζ(2)": M_X = [[0, −x²], [(x+1)², x² + (x+1)² +
  y(y−1)]], M_Y = [[−x² + xy − y²/2, −x²], [x², x² + xy + y²/2]]. This is the field of David's table
  row "ḡ = −g(x,−y)" (f = x²+xy+y²/2, half of Example 25's f). Its horizontal lines are the
  **columns** of our table (m varying; see Cohen below).
- **Main text (end of the section on ζ(3)):** "the same method, applied on a conservative matrix field
  for ζ(2) (Appendix D) also provides a way to prove the irrationality of this constant, providing
  δ ≈ 0.09."
- Verdict: the same ζ(2) field in transposed form (EQUIVALENT FORM FOUND for the table). The row
  relation, (5.5′) and (T) are not written as relations among table entries.

### H. Cohen, *Apéry Acceleration of Continued Fractions*, arXiv:2401.17720 (v1, 31 Jan 2024). OPENED (full text, PDF text layer)

- **§3 (pp. 4–5):** the method. There is a two-dimensional array u(n,l) built by iterated Bauer–Muir,
  with u(n+1,l) = a(n+1,l)u(n,l) + b(n,l)u(n−1,l) and u(n,l+1) = r(n+1,l)u(n+1,l) + u(n,l). A
  "staircase walk" p(n,n)/q(n,n), p(n+1,n)/q(n+1,n), … is the "Apéry accelerate", and the vertical
  walk is the "Apéry dual", whose arrays "will simply be the transpose of the initial ones".
- **§4.2 (p. 7), verbatim:** "(a(n,l), b(n,l)) = (2n² − 2n + 1 + l² + l, −n⁴), and (r(n,l), d(n,l)) =
  (−n² + (l+1)n − (l+1)²/2, −(l+1)⁴/4). The Apéry accelerate can be nicely contracted, and leads to
  Apéry's famous CF ζ(2) = ((0, 11n² − 11n + 3), (5, n⁴)) … The Apéry dual is the CF ((0, 2n − 1),
  (2, n⁴)), which corresponds to the alternating series ζ(2) = 2(1 − 1/2² + 1/3² − ⋯)."
- **COMPUTED (`cohen_zeta2.py`):** for 0 ≤ n ≤ 9, 1 ≤ m ≤ 11, (m+1)²f(n,m+1) = a(m+1,n)f(n,m) − m²f(n,m−1)
  with Cohen's a. So for each l = n, the l-th row of Cohen's array obeys the recurrence of our column
  n. His "Apéry dual" ((0,2n−1),(2,n⁴)) is our row m = 0, (n+1)²yₙ₊₁ = (2n+1)yₙ + n²yₙ₋₁, which the
  passage calls "the guide" (the alternating series for ζ(2)). That matches the passage's row-0
  remark exactly. I did not identify Cohen's arrays entry by entry: his Bauer–Muir step needs
  initial-term corrections, which he himself flags in §3, and my direct run of his recursion did not
  reproduce the table without them.
- Verdict: the table, as a two-dimensional array whose staircase gives Apéry's ζ(2) CF and whose
  transpose gives the alternating series, is FOUND in substance (EQUIVALENT FORM). The rational-function
  identities (ROW′), (FIVE) and (T) are not in this paper.

### Apéry's own acceleration for ζ(2)

- **van der Poorten 1979, OPENED (scanned pages read as images).** Claims (2′), (3′), (4′) on p. 195:
  ζ(2) = 3Σ1/(n²C(2n,n)), and the recurrence (4) "n²uₙ − (n−1)²uₙ₋₂ = (11n² − 11n + 3)uₙ₋₁, n ≥ 2",
  with b′₀ = 1, b′₁ = 3, a′₀ = 0, a′₁ = 5. §4 (pp. 197–198) describes Apéry's array transformations for
  ζ(3) only. For ζ(2) there is no two-index table of linear forms with row and diagonal steps.
- Batut–Olivier: NOT OPENED (not found in reach in the time available).

### Askey–Wilson 1984 and Koekoek–Swarttouw (the row relation for the integers)

- Askey–Wilson: existing note `askey-wilson-1984.md` (opened in an earlier cycle). Its abstract says
  their recurrence "includes the recurrence relations of Apéry associated with ζ(3), ζ(2) and log 2 as
  special or limiting cases". It is a recurrence along one line, from contiguous relations of balanced
  ₄F₃. Not re-opened.
- **Koekoek–Swarttouw, arXiv:math/9602214, §1.4 Continuous Hahn, (1.4.1) and (1.4.3), pp. 28–29.
  OPENED (page images).** (1.4.3) reads (a+ix)p̃ₙ(x) = Aₙp̃ₙ₊₁(x) − (Aₙ+Cₙ)p̃ₙ(x) + Cₙp̃ₙ₋₁(x), with
  Aₙ = −(n+a+b+c+d−1)(n+a+c)(n+a+d)/((2n+a+b+c+d−1)(2n+a+b+c+d)) and
  Cₙ = n(n+b+c−1)(n+b+d−1)/((2n+a+b+c+d−2)(2n+a+b+c+d−1)). Here
  p̃ₙ = ₃F₂(−n, n+a+b+c+d−1, a+ix; a+c, a+d; 1). With a = b = c = d = ½ and a+ix = −m, p̃ₙ =
  ₃F₂(−n, n+1, −m; 1, 1; 1) = f(n,m). Multiplying (1.4.3) by −2(2n+1) gives exactly
  (n+1)²f(n+1,m) = (2n+1)(2m+1)f(n,m) + n²f(n−1,m). COMPUTED for 0 ≤ m ≤ 9, 1 ≤ n ≤ 9
  (`ks_conthahn.py`).
- So **(5.4′) for the integers f is the three-term recurrence of the continuous Hahn polynomials**
  (a = b = c = d = ½) at a special argument. This is FOUND, as a recurrence of orthogonal polynomials,
  and it is the ζ(2) counterpart of the Wilson identification in `koekoek-swarttouw-1996.md`. That V
  satisfies the same relation is not in this source.

## 2. Is ρₙσₙ the standard rational function for ζ(2)?

**FOUND, same normalisation.** W. Zudilin, *Well-poised generation of Apéry-like recursions*,
arXiv:math/0307058 (v2, 28 Nov 2003). OPENED (full text). §4 "Other recursions", p. 6, verbatim:
"rₙ = uₙZ₂(α) − vₙ = (−1)ⁿ Σ_{t=1}^∞ n!·(t−1)(t−2)⋯(t−n)/((t−α)(t−α+1)⋯(t−α+n))² =
(−1)ⁿ ∬_{[0,1]²} x^{n−α}(1−x)ⁿ y^{n−α}(1−y)ⁿ/(1−xy)^{n+1} dx dy", with recursion (13), "u₀ = 1,
u₁ = −2α + 3, v₀ = 0, v₁ = (2α² − 6α + 5)/(α − 1)²". At α = 0, (−1)ⁿ(t−1)⋯(t−n) = (1−t)⋯(n−t), so the
summand is exactly ρₙ(t)σₙ(t), with u₁ = 3, v₁ = 5. **COMPUTED (`sources_check.py`):** (13) at α = 0,
divided by 5n²(n+1)², is (n+1)²uₙ₊₁ − (11n²+11n+3)uₙ − n²uₙ₋₁ = 0. The §1 text says recursions are
obtained by "Zeilberger's creative telescoping … computing the certificate"; §4 gives (13) without
saying how it was found.

Second source, same series: L. Jain and P. Tzermias, *Beukers' integrals and Apéry's recurrences*,
J. Integer Sequences 8 (2005), Article 05.1.1. OPENED (full text). §2, pp. 3–4:
Iₙ = ∫₀¹∫₀¹(1−y)ⁿPₙ(x)/(1−xy) dx dy, Pₙ = (1/n!)(dⁿ/dxⁿ)(xⁿ(1−x)ⁿ), "As Beukers shows in [6]" Iₙ =
(−1)ⁿ∬xⁿyⁿ(1−x)ⁿ(1−y)ⁿ/(1−xy)^{n+1}, and then "Iₙ = (−1)ⁿ Σ_{k≥0} (n+k)!³n!/((2n+k+1)!²k!)". With
t = n+k+1 this term is ρₙ(t)σₙ(t), and the terms with t ≤ n vanish, so Iₙ = zₙ. Their values I₀ = ζ(2)
and I₁ = 3ζ(2) − 5 agree with V(0,0) and V(1,1).

- Fischler, Bourbaki exposé 910, arXiv:math/0303066. OPENED (PDF text layer). §1 treats ζ(3) only. The
  ζ(2) mention is **Remarque 2.14 (p. 30)**: "Pour a = 3 et z = −1 les formes linéaires construites au
  paragraphe 2.3 sont [Kr] celles utilisées par Apéry ([Ap1], [Po1]) pour prouver que ζ(2) est
  irrationnel." That is a different, well-poised alternating series for the same forms, not ρₙσₙ.
  (In the proof of Lemme 2.12, H(X) = n!/(X)ₙ₊₁, which is our σₙ, appears as a building block.)
- Ball–Rivoal; Prévost 1996; Zudilin's other ζ(2) papers: NOT OPENED in this task. Dauguet–Zudilin,
  arXiv:1401.5322, OPENED only by text search: hypergeometric forms for ζ(2), recurrences by
  "the Gosper–Zeilberger algorithm of creative telescoping".

## 3. A certificate-free derivation of the ζ(2) recurrence from rational-function identities?

**NOT FOUND IN THE SOURCES CHECKED.** What each source does instead:
- van der Poorten 1979, §9 "The Case of ζ(2)" (p. 201), OPENED: a creative-telescoping certificate,
  verbatim "B_{n,k} = (k² + 3(2n+1)k − 11n² − 9n − 2)C(n,k)²C(n+k,k), A_{n,k} = B_{n,k}c_{n,k} +
  3(−1)^{n+k−1}(n−1)!/(k−1)!" (by §7, p. 200, Zagier first proved the ζ(2) recurrence). COMPUTED: the
  B-telescoping holds exactly for 1 ≤ n ≤ 8, all k (`sources_check.py`).
- Zudilin math/0307058: Zeilberger certificate (see §2). Zudilin math/0202159 (`zudilin-0202159.md`):
  ζ(3) only. It mentions ζ(2) once, about vanishing coefficients in Ball's series, p. 7.
- Jain–Tzermias 2005: an elementary proof that Iₙ satisfies Apéry's ζ(2) recurrence. It uses an
  explicitly guessed closed form T_{m,n} of the partial sums, proved by induction. That is a
  telescoping certificate found by hand ("we have not attempted to use any of these algorithms").
  They remark that the corollary "may also follow from the contiguous relations of Kummer (… Wilson)".
- Cohen 2401.17720 and David 2303.09318: no certificate. The recurrence comes from a two-dimensional
  structure (Bauer–Muir array, or conservative matrix field) and a staircase/diagonal elimination.
  **This is the closest known analogue of the passage's method**, but in continued-fraction/matrix
  form, without rational functions of t and without the Pol/Val double reading.
- Askey–Wilson 1984 (via existing note): contiguous relations of balanced ₄F₃ give recurrences that
  include ζ(2) as a special or limiting case. That is a certificate-free route, but a different one
  (hypergeometric contiguity, along one line).
- Beukers, *Legendre polynomials in irrationality proofs*, Bull. Austral. Math. Soc. 22 (1980),
  431–438. OPENED (text layer): no recurrence. ζ(2) only by reference to [Beukers 1979].
- Koepf's book; Schmidt: NOT OPENED.

So the specific derivation (ROW′) with S = tσₘρₙ(t+1), (FIVE) with G = (t−n)ρₙ(t+1)σₙ(t+1), and (T)
was not found. Its output is not new: the row and diagonal relations are David's ζ(2) field (§1), and
the recurrence is Apéry's.

## 4. log 2

**FOUND.** Zudilin math/0307058 §4, p. 6, eq. (12): "rₙ = uₙZ₁⁻(α) − vₙ = (−1)ⁿΣ_{t≥1}(−1)^{t−1}
(t−1)⋯(t−n)/((t−α)⋯(t−α+n)) = ∫₀¹ x^{n−α}(1−x)ⁿ/(1+x)^{n+1} dx", recursion
"(n+1)(n+1−α)(2n−α)uₙ₊₁ − (2n+1−α)(6n² − 6(α−1)n + α(2α−3))uₙ + n(n−α)(2(n+1)−α)uₙ₋₁ = 0". At α = 0 the
summand is (−1)^{t−1}ρₙ(t) (the passage's Val₂[ρₙ]), and the recursion divided by 2n(n+1) is
(n+1)uₙ₊₁ − 3(2n+1)uₙ + nuₙ₋₁ = 0 (COMPUTED symbolically). The identity (LOG2) itself is NOT FOUND as a
rational-function identity. Alladi–Robinson 1979/80 (cited by Jain–Tzermias as [1], "using properties
of values of Legendre polynomials", in *Number Theory, Carbondale 1979*, LNM 751, 1–9): NOT OPENED.

## 5. Apéry's ζ(2) numerators

**FOUND.** van der Poorten 1979, §6 "Some Trivial Verifications", claim (5′), p. 199 (page image),
verbatim: "b′ₙ = Σ_{k=0}^{n} C(n,k)²C(n+k,k), a′ₙ = Σ_{k=0}^{n} C(n,k)²C(n+k,k)c′_{n,k},
c′_{n,k} = 2Σ_{m=1}^{n}(−1)^{m−1}/m² + Σ_{m=1}^{k}(−1)^{n+m−1}/(m²C(n,m)C(n+m,m)). Then a′₀ = 0, a′₁ = 5;
b′₀ = 1, b′₁ = 3 and each sequence {a′ₙ} and {b′ₙ} satisfies the recurrence (4)." Recurrence (4) is on
p. 195. The formula the passage wrote from memory agrees with it symbol for symbol (j for m).
COMPUTED: a′ₙ = rₙ for n ≤ 8 (`sources_check.py`).

---

## Table

| item | source | opened? | verdict |
|---|---|---|---|
| table f(n,m), V(n,m) as a whole | David 2303.09318, Ex. 19/25 (dual), Def. 26 | OPENED | EQUIVALENT FORM FOUND (Q = (n!)²(m!)²2ᵐf, P = same·r/2, computed n,m ≤ 4) |
| row relation (5.4′) | David, Lemma 7 + Ex. 25 (â = (2x+1)(2y−1), b̂ = x⁴) | OPENED | EQUIVALENT FORM FOUND |
| (5.4′) for the integers | Koekoek–Swarttouw (1.4.3), a=b=c=d=½ | OPENED | FOUND (continuous Hahn recurrence) |
| diagonal (5.5′), constant 5 | David, M_Y step, f(k,k) = 5k² | OPENED | EQUIVALENT FORM FOUND (implicit, not written) |
| (T) | David, Cohen, Elimelech | OPENED | NOT FOUND IN THE SOURCES CHECKED |
| table as array, staircase → Apéry CF, dual = alternating series | Cohen 2401.17720 §4.2 | OPENED | EQUIVALENT FORM FOUND (recurrences agree; entries not matched) |
| ζ(2) field, transposed | Elimelech et al. 2308.11829 App. D.3 | OPENED | EQUIVALENT FORM FOUND |
| ρₙσₙ and Σρₙσₙ = bₙζ(2) − aₙ | Zudilin math/0307058 §4 (13), α = 0 | OPENED | FOUND (same normalisation) |
| same series = Beukers' integral | Jain–Tzermias 2005, §2 | OPENED | FOUND |
| ζ(2) in Fischler | math/0303066 Rem. 2.14 | OPENED | different series for the same forms |
| certificate-free derivation via (ROW′), (FIVE), (T) | vdP §9, Zudilin, Jain–Tzermias, Cohen, David, Beukers 1980 | OPENED | NOT FOUND IN THE SOURCES CHECKED |
| contiguity route | Askey–Wilson 1984 | earlier cycle | related route (₄F₃ contiguity), different |
| log 2 recurrence and series | Zudilin math/0307058 §4 (12), α = 0 | OPENED | FOUND; (LOG2) as an identity not found |
| aₙ formula | van der Poorten 1979, (5′), p. 199; (4), p. 195 | OPENED | FOUND |
| Batut–Olivier; Ball–Rivoal; Prévost; Koepf; Schmidt; Alladi–Robinson | — | NOT OPENED | — |

## Recommendation for the credit line

1. Say that the ζ(2) table is O. David's ζ(2) conservative matrix field (arXiv:2303.09318, Examples 19
   and 25; cf. Cohen arXiv:2401.17720 §4.2, whose staircase gives Apéry's ζ(2) continued fraction).
   Its row step is (5.4′), and its diagonal step has constant 5 = f(k,k)/k²: "identification ours,
   computed n, m ≤ 4".
2. Cite Zudilin arXiv:math/0307058 §4 (α = 0) for Σρₙσₙ (and the double integral) and for the log 2
   series, and van der Poorten 1979 p. 199 (5′) and p. 195 (4) for aₙ, bₙ and the recurrence. Also
   cite Koekoek–Swarttouw (1.4.3) for (5.4′) on the integers.
3. Claim only the route: deriving the relations from the rational-function identities (ROW′), (FIVE),
   (T) read at the poles and at the integers, with no certificate. Say "not found in the sources
   checked", never "new".
