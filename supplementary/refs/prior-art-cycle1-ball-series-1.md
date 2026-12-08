# Prior art, cycle 1, thread ball-series, pass 1

> Update, Nov 15: this note predates the third search of Nov 15; Ball–Rivoal 2001 was not opened in it. The authors' version (Rivoal's home page, 17 pp.) was read in the third search, Lemmes 1, 3 and 5 (denominators bounded coefficient by coefficient; no congruence modulo a prime); see `refs/prior-art-nov15-part2.md`.

Searcher: prior-art agent, Nov 14 2026, about 22:39–22:55 PST. Question: is a direct proof of the
denominators of Ball's series (sharp, or at large primes up to e^{o(n)}), the Lucas-type congruence
p^{4−s}A_{s,cp+d} ≡ C_d B_{s,c} (mod p), or the mechanism "antisymmetry C_{b−d} = −C_d kills one power of
p at primes above √(2n)" in print?

## Verdict: variation (of known results), with the core mechanism not found

- **(a) The sharp statement by another route is in print, and that route does not go through
  Apéry's series.** Krattenthaler–Rivoal, Mem. AMS 186 (2007), no. 875 (arXiv:math/0311114 v4),
  Théorème 1 (p. 12) with A = 4, B = 1, C = 0, r = 1 (Ball's Bₙ, identified on p. 15): aₙ ∈ ℤ and
  2dₙ³bₙ ∈ ℤ. The proof writes the coefficients as multiple sums of integers via Andrews' identity
  (§5–§6; example p. 16), so it is an identity route, not a congruence or local argument. This
  answers Rivoal's question for Ball's series, up to the factor 2 in bₙ. Whether it counts as
  "elementary" is a matter of taste. **The report must cite it.** The text `paper.tex` presents the
  question as still open ("proposed in [Zudilin, p. 7]").
- **(b) A local argument for a different series:** Krattenthaler–Rivoal §15 (pp. 57–63) prove
  vₚ(vₙ) ≥ 1 for primes n < p ≤ 3n/2 for the series A = 4, B = 2, C = 1 (and C = 3, Théorème 6). They
  reduce mod p to a smaller parameter q, use the symmetry j → n − j, and finish with a vanishing
  identity at level q (Lemme 16). This is the same spirit as the thread's argument but differs in
  the series, the range of primes (p > n, not √(2n) < p ≤ n), and the tools (explicit formulas, no
  Lucas factorisation of the partial-fraction coefficients).
- **(b) Termwise large-prime bounds:** Zudilin, JTNB 16 (2004) (arXiv:math/0206176), Lemmas 17–19
  (pp. 27–33) bound ordₚ of the partial-fraction coefficients for p > √h₀ by floor functions of the
  base-p digits. §9 says these lemmas "exclude extra primes" for the very-well-poised series.
  **My own computation, unchecked:** for Ball's parameters this gives a gain exactly when 3b ≥ 2p − 1.
  In the thread's notation that is "every C_d ≡ 0 (mod p)", since νₚ = vₚ of C(b+d,b)C(2b−d,b). The
  gain is a factor Φₙ with log Φₙ/n → ψ(1) − ψ(2/3) ≈ 0.741, and e^{4−0.741}(√2−1)⁴ ≈ 0.766 < 1. **So a
  weaker large-prime saving that is already enough for irrationality from Ball's series looks
  routine from Zudilin 2004 plus the Chudnovsky–Rukhadze–Hata scheme.** I did not find this stated
  anywhere: Zudilin 2004 p. 11 says only "Dₙ·A′ₙ ∈ ℤ and Dₙ⁴·B′ₙ ∈ ℤ, which is far from proving the
  irrationality". A proof-checker or explorer must verify this before anyone relies on it.
- **(c) The thread's exact statement was not found:** the exact residue C_d·B_{s,c} (a Lucas-type
  factorisation through levels a and b), the use of Σ_d C_d = 0 from the very-well-poised
  antisymmetry, and the saving of one power of p at **every** prime in (√(2n), n]. No source has
  "Lucas" or "Dwork" together with partial-fraction coefficients of a well-poised function. The
  Lucas literature (Gessel 1982; Malik–Straub; Rowland–Yassawi–Krattenthaler arXiv:2005.04801;
  Straub arXiv:2301.12248; Gorodetsky arXiv:2111.08641) is about the integer sequences uₙ, not about
  the partial-fraction coefficients or vₙ. I know these only from search snippets and did not open
  them.

## Zudilin's p. 7 (arXiv:math/0202159 v1, the only arXiv version), verbatim

> The fact that F̃ₙ = ũₙζ(3) − ṽₙ with Dₙũₙ, Dₙ⁴ṽₙ ∈ ℤ was first discovered by K. Ball; the proof
> follows lines of the proof of Lemma 1 and vanishing the coefficients for ζ(4) and ζ(2) is due to a
> well-poised origin of the series (9). An open question of T. Rivoal here is to get the better
> inclusions ũₙ, Dₙ³ṽₙ ∈ ℤ by elementary means without going back to Apéry's series (1). A solution
> of this question accompanied with Ball's Lemma 4 can bring the 'most elementary' proof of Apéry's
> theorem.

The preprint "Difference equation and permutation group for ζ(4)" (18 Jan 2002, Remark 2) credits
the question to "Ball and Rivoal". Rivoal's thesis §5.1 (p. 47) frames it as Nesterenko's problem.
**Corrections needed in paper.tex:** the question is Rivoal's, not Zudilin's proposal. It asks for
the sharp inclusions, which the text does not prove (the text says so). It was answered in 2007 by
Krattenthaler–Rivoal. The arXiv journal reference for math/0202159 is "Apéry's theorem. Thirty years
after", Int. J. Math. Comput. Sci. 4 (2009) 9–19 (not opened), not JTNB.

## Sources (notes in refs/)

Opened: Zudilin math/0202159 v1 (`zudilin-0202159-p7.md`); Zudilin ζ(4) preprint (Rutgers copy,
same note); Krattenthaler–Rivoal memoir v4 (`krattenthaler-rivoal-memoir.md`); Zudilin
math/0206176 v1 = JTNB 2004 (`zudilin-arith-linear-forms-2004.md`); Fischler, Bourbaki,
math/0303066 v1 (`fischler-bourbaki-2003.md`); Zudilin arXiv:1611.08806 and Rivoal RIMS Kôkyûroku
1511 (2006) (`zudilin-bailey-heritage.md`); Rivoal thesis tel-00004519 and Rivoal JTNB 15 (2003)
(`rivoal-thesis-2001.md`); Zudilin, "Well-poised hypergeometric service", JTNB 15 (2003) 593 (only
grepped: it has a denominator conjecture for ζ(4) and nothing direct for Ball's series);
Fischler–Sprang–Zudilin arXiv:1803.08905 and Sprang arXiv:1802.09410 (only grepped: they have a Φₙ
over primes and elementary valuation arguments for other series, nothing on Ball's coefficients);
Brown arXiv:1412.6508 (only grepped, not relevant).

Not opened: Ball–Rivoal, Invent. Math. 2001; Krattenthaler–Rivoal, "An identity of Andrews, multiple
integrals, and very-well-poised hypergeometric series"; Krattenthaler–Rivoal on Catalan's constant
(math/0312148); Nesterenko 2003, "Integral identities…"; Marcovecchio; Dauguet–Zudilin; Gessel
1982; the Lucas-congruence papers above; Zudilin IJMCS 2009; arXiv:2607.17123; MathOverflow (no hit).

Queries (web search): Ball series ζ(3) denominators Rivoal question elementary; "denominator
conjecture" very-well-poised Krattenthaler Rivoal p-adic; new proof denominators conjecture;
Lucas congruence partial-fraction coefficients Apéry harmonic p > √(2n); Ball ζ(3) partial
fractions mod p antisymmetry; Ball sequence Rivoal question without identity (extended);
mathoverflow Ball series; Lucas-type congruence for bₙ; Rivoal thesis HAL; Zudilin "Thirty years
after".

## For a second, independent pass

1. Check my Φₙ calculation, the claim that Zudilin's Lemmas 17–18 applied to Ball's function give
   Dₙ⁴Φₙ⁻¹. If it holds, the novelty claim narrows to "saving at every large prime, by an exact
   Lucas residue and antisymmetry".
2. Open Ball–Rivoal 2001, KR's Andrews-identity paper, the KR Catalan paper (a "simpler proof"),
   Nesterenko 2003, and Zudilin IJMCS 2009 (it may update the p. 7 remark and cite KR).
3. Search for later simplifications of the denominators conjecture (2008–2026), and for Lucas or
   Dwork congruences for "rational parts", "Apéry b_n", or partial fractions (Beukers, Straub, Osburn,
   Delaygue, Mellit–Vlasenko).
4. Check whether KR's §11 (Lemma 8 and the following lemmas) already contain the thread's local
   mechanism in another form.
