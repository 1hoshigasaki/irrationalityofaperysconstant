# Known proofs: bibliographic facts and how each handles the recurrence

The status of each source is given separately. Checks of formulas: `check/prior/check_certs.py` and
its `.out` (COMPUTED).

---

## 1. Apéry 1979

**Citation.** Roger Apéry, "Irrationalité de ζ2 et ζ3", in *Journées Arithmétiques de Luminy*,
Astérisque 61 (1979), 11–13, Société Mathématique de France.

**Status: OPENED (full text).**
- Numdam record: http://www.numdam.org/item/AST_1979__61__11_0/
- PDF: http://www.numdam.org/item/AST_1979__61__11_0.pdf. I read p. 13 as an image; the OCR of
  pp. 11–12 is poor, and I only skimmed it.
- The same data appear in Zudilin's reference [Ap] (opened) and in the Wikipedia reference list (opened).

**What it does.**
- pp. 11–12: a six-step scheme. Step 1 replaces the partial sums by a two-index array of rationals.
  Step 3 bounds the denominators using "un résultat classique sur le p.p.c.m. des n premiers entiers".
  Step 4 takes the same linear combination of the columns of the two arrays.
- p. 13, ζ(3): the diagonal series ζ(3) = (5/2)Σ(−1)^{n−1}/(n³C(2n,n)), μ = e³,
  uₙ = (1, 5, 73, 1445, 33001, ...) and vₙ = (0, 6, 351/4, 62531/36, ...).
- Verbatim: "Les deux suites vérifient la relation de récurrence
  (n+1)³u_{n+1} − (34n³+51n²+27n+5)uₙ + n³u_{n−1} = 0", with λ = 17+12√2.
- **The recurrence is stated without proof** (p. 13).

---

## 2. van der Poorten 1979

**Citation.** Alfred van der Poorten, "A proof that Euler missed ... Apéry's proof of the irrationality of
ζ(3). An informal report", *Mathematical Intelligencer* 1 (4) (1979), 195–203, DOI 10.1007/BF03028234.
Zudilin's [Po] dates the volume "1978/79".

**Status: OPENED (full text, scanned, all 9 pages read as images)** from the PDF linked in the Wikipedia
reference list: https://mwolf.pracownicy.uksw.edu.pl/Poorten_MI_195_0.pdf (redirected from
pracownicy.uksw.edu.pl/mwolf/...). The volume, issue and pages match the printed page headers 195–203.

**Recurrence, auxiliary array, and who found it.**
- §7 (p. 200): Neither Cohen nor van der Poorten could prove the recurrence for two months. Don Zagier
  then quickly showed that the ζ(2) sequence {b′ₙ} satisfies its recurrence (4). After that the ζ(3)
  claims fell; "Henri Cohen addressed a very well-attended meeting at 17.00 on Friday, August 18 ...
  proving (5)".
- §8 "Some Rather Complicated but Ingenious Explanations" (pp. 200–201). Verbatim: "The following is
  principally due to Zagier and Cohen." With b_{nk} = C(n,k)²C(n+k,k)² and a_{nk} = b_{nk}c_{nk}:
  "Then we wish to show that Σₖ{(n+1)³b_{n+1,k} − (34n³+51n²+27n+5)b_{n,k} + n³b_{n−1,k}} = 0.
  We cleverly construct B_{n,k} = 4(2n+1)(k(2k+1) − (2n+1)²)C(n,k)²C(n+k,k)², with the motive that
  B_{n,k} − B_{n,k−1} = (n+1)³C(n+1,k)²C(n+1+k,k)² − (34n³+51n²+27n+5)C(n,k)²C(n+k,k)²
  + n³C(n−1,k)²C(n−1+k,k)², and, *0 mirabile dictu*, the sequence {bₙ} does indeed satisfy the
  recurrence (2) by virtue of the method of *creative telescoping*."
  - For aₙ = Σ b_{nk}c_{nk}, eq. (9) and a second telescoper A_{n,k} = B_{n,k}c_{n,k} + 5(2n+1)(−1)^{k−1}k
    C(n,k)C(n+k,k)/(n(n+1)) are used (p. 201).
  - COMPUTED: the B_{n,k} telescoping holds exactly for n = 1..6, k = 0..n+2.
- **Same polynomial as Zudilin's certificate.** Zudilin's sₙ(−k) = 4(2n+1)(−2k² − k + (2n+1)²)
  = −4(2n+1)(k(2k+1) − (2n+1)²). So B_{n,k}/b_{nk} = −sₙ(−k). COMPUTED symbolically.
  Zudilin's sₙ(t) is therefore, up to sign and t ↦ −k, the 1979 Cohen–Zagier certificate written as a
  function of the pole position.

**Smallness: the Casoratian is here.**
- §5 (p. 199): from the recurrence for aₙ and bₙ he derives n³(aₙb_{n−1} − a_{n−1}bₙ) =
  (n−1)³(a_{n−1}b_{n−2} − a_{n−2}b_{n−1}). With a₁b₀ − a₀b₁ = 6 this gives
  aₙb_{n−1} − a_{n−1}bₙ = 6/n³ (7). Hence |ζ(3) − aₙ/bₙ| = Σ_{k≥n+1} 6/(k³bₖbₖ₋₁) and ζ(3) − aₙ/bₙ =
  O(bₙ⁻²).
- With n = 0 this is the series ζ(3) = 6Σ1/(k³bₖbₖ₋₁) of the text's Proposition 7.
- The lcm bound is in footnote 5 (p. 198): [1,...,n] ≤ e^{n(1+ε)}, ψ(n)/n ≤ 1.03883 (maximum at
  n = 113), citing Rosser–Schoenfeld, Math. Comp. 29 (1975), 243–269. The denominator lemma on p. 198:
  2[1,...,n]³c_{n,k}C(n+k,k) ∈ ℤ.

---

## 3. Beukers 1979

**Citation.** F. Beukers, "A note on the irrationality of ζ(2) and ζ(3)", *Bulletin of the London
Mathematical Society* 11 (3) (1979), 268–272, DOI 10.1112/blms/11.3.268.

**Status: NOT OPENED.** Wiley returned 403 and zbMATH returned 403. The bibliographic data are verified
against two opened pages that agree: Zudilin's reference [Be] and the Wikipedia "Apéry's theorem"
reference list (https://en.wikipedia.org/wiki/Ap%C3%A9ry%27s_theorem).

**How it works (secondary sources only).**
- Nesterenko 1996, pp. 866–867 (opened): Beukers gave another interpretation of Apéry's approximations,
  J = ∫₀¹∫₀¹ −ln(xy)/(1−xy) Qₙ(x)Qₙ(y) dx dy = 2(uₙζ(3) − vₙ), with Legendre polynomials
  Qₙ(x) = (1/n!)(d/dx)ⁿ(xⁿ(1−x)ⁿ).
- Zudilin (opened), p. 6: "(almost elementary) Beukers's proof [Be] by means of Legendre polynomials and
  multiple integrals".
- Wikipedia (opened, paraphrase): the integral equals (Aₙ + Bₙζ(3))/lcm(1..n)³, and partial integration
  gives 0 < |Aₙ + Bₙζ(3)| ≤ 4(4/5)ⁿ (normalisation as on that page).
- "No recurrence is needed in Beukers' proof" is consistent with these accounts, but **I did not verify
  it in Beukers' paper.**

---

## Summary for the text's §11

- Apéry: the recurrence is stated without proof (opened, p. 13).
- van der Poorten §8, credited to Zagier and Cohen: the creative-telescoping certificate B_{n,k}. It is
  the same polynomial as Zudilin's (5), evaluated at t = −k with the sign changed.
- van der Poorten §5, eq. (7): the Casoratian 6/n³ and the tail series. This is an opened, citable source
  for the text's Proposition 7; the text currently cites only "classical; see Mingarelli".
- Nesterenko §1 Lemma 1: ρₙ², the series of derivatives, Dₙ³Bₙ ∈ ℤ.
- Zudilin (5)–(6) and footnote ‡: the certificate in t, and the reading of one certificate at the poles
  and at the integers.
