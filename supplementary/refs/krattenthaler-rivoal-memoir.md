# Krattenthaler–Rivoal, "Hypergéométrie et fonction zêta de Riemann"

**Citation.** C. Krattenthaler and T. Rivoal, "Hypergéométrie et fonction zêta de Riemann", Mem.
Amer. Math. Soc. 186 (2007), no. 875; e-print arXiv:math/0311114. Journal data as given by the
search result for the arXiv abstract page (not opened on the AMS site).

**Status: OPENED.** https://arxiv.org/pdf/math/0311114 = v4 (20 Dec 2004), 73 pp., full text layer.
Page numbers below are the printed page numbers of v4.

## Ball's series in their notation

- (2.5), p. 5: Bₙ = n!² Σ_{k≥1} (k + n/2)(k−n)ₙ(k+n+1)ₙ/(k)⁴ₙ₊₁ (this is ½ of the thread's Fₙ: the
  thread's factor is (2t+n)). P. 6, verbatim: "et on montre que dₙaₙ et dₙ⁴bₙ sont entiers. Un deuxième
  point remarquable de cette série réside dans la propriété, initialement conjecturale, que aₙ et
  dₙ³bₙ sont en fait des entiers, et aₙ et bₙ coïncident avec les nombres d'Apéry aₙ et bₙ/2 pour
  ζ(3). L'égalité de la série (2.5) et de la moitié de la série (2.1) a ensuite été prouvée par
  Zudilin [54] et le deuxième auteur indépendamment, alors que l'égalité aₙ = aₙ a été prouvée par le
  premier auteur, dans les deux cas par une utilisation subtile de l'algorithme [...] de
  Gosper–Zeilberger [...]. Voir le paragraphe 16 pour une démonstration indépendante, utilisant des
  identités hypergéométriques classiques."
- Bₙ = S_{n,4,1,0,1}(1) in the family (2.10) S_{n,A,B,C,r}(z) (p. 9); stated explicitly on p. 15:
  "pour r = 1, A = 4, B = 1, C = 0 (ce choix correspond à la série Bₙ dans (2.5)), le coefficient
  p₃,ₙ(1) est égal à" (5.2), an explicit sum with harmonic numbers.

## The denominators conjecture and its proof

- Conjecture 1 (p. 10): "pour tout A ≥ 2 et pour tout l ∈ {1, …, A}, les nombres d_n^{A+C−1}
  p_{0,C,n}((−1)^A) et d_n^{A−l−1} p_{l,n}((−1)^A) sont entiers." (A priori bound (2.11): d_n^{A+C},
  d_n^{A−l}.) For Ball's series (A = 4, C = 0, l = 3) this is exactly aₙ ∈ ℤ, dₙ³bₙ ∈ ℤ.
- **Théorème 1 (p. 12)**, verbatim: "i) La Conjecture 1 est vraie quels que soient A ≥ 2, B ≥ 1,
  C ≥ 0 et r ≥ 0 pour tous les coefficients p_{l,n}((−1)^A), l ∈ {1, …, A}, c'est-à-dire que
  d_n^{A−l−1} p_{l,n}((−1)^A) est un nombre entier. ii) De plus, dans les mêmes conditions, les
  coefficients 2d_n^{A+C−1} p_{0,C,n}((−1)^A) sont des nombres entiers." P. 11: the analytic condition
  0 ≤ 2Br < A is not needed.
  **Consequence for Ball's series:** aₙ ∈ ℤ and 2dₙ³bₙ ∈ ℤ, i.e. Rivoal's question answered up to the
  factor 2 in bₙ, **without going through Apéry's series**.
- **Method** (§5, pp. 14–16): "L'idée des démonstrations [...] consiste à ne pas étudier les
  expressions des coefficients [...] directement, mais à chercher des expressions équivalentes [...]
  La clé de nos démonstrations est de chercher des expressions sous forme d'une somme multiple."
  Example (p. 16): the harmonic sum (5.2) for Ball's p₃,ₙ(1) equals
  −Σ_{0≤i≤j≤n} (−1)^j C(n,j)² C(n,i) C(n+j,n) C(n+j−i,n) — a multiple sum of integers. The identity
  comes from Andrews' identity between a single and a multiple sum (Théorèmes 8, 9, §6). §11
  "Lemmes arithmétiques" (pp. 37–49): p-adic valuations of factorial ratios, Lemma 8 (Φₙ =
  ∏_{{n/p}∈[2/3,1)} p divides C(n+j,n)C(2n−j,n)).
  So the sharp statement for Ball's series is proved by an **identity route** (kind (a) of the lead's
  classification), not by a congruence for the partial-fraction coefficients.
- **A large-prime vanishing argument (closest in mechanism), §15 (pp. 57–64):** for Théorème 3 ii)
  (the series with r = 1, A = 4, B = 2, C = 1, i.e. a different ζ(3) series, Rhin–Viola type),
  verbatim p. 58: "il nous reste à démontrer que tout nombre premier p, n < p ≤ 3n/2, divise 2dₙ⁴vₙ.
  [...] il suffit de démontrer que la valuation p-adique vₚ(vₙ) est au moins 1. Pour cela, nous
  aurons besoin du lemme hypergéométrique suivant. Lemme 16. [an explicit harmonic-number sum at
  level q equals 0] (15.1)". The proof reduces vₙ mod p to a sum at the smaller parameter q, uses
  "les sommandes pour p − n ≤ j ≤ 2n − p sont divisibles par p" (Lemma 8) and the symmetry j → n − j
  ("les sommes partielles Σ_{j=0}^{p−n−1} et Σ_{j=2n−p}^{n} sont égales, ce que l'on peut vérifier
  en faisant la substitution j → n − j"), and concludes p. 63 "qui, selon le Lemme 16, vaut 0. La
  valuation p-adique de vₙ est donc au moins 1." Same for Théorème 6 (A = 4, B = 2, C = 3), primes
  n < p ≤ 3n/2.
  Differences from the thread: different series (B = 2), primes **above n** (not √(2n) < p ≤ n),
  explicit coefficient formulas and a level-q vanishing identity instead of a Lucas factorisation of
  the partial-fraction coefficients through levels a and b and the antisymmetry C_{b−d} = −C_d.
- §16 (p. 64): equality of Ball's series and the Beukers–Gutnik–Nesterenko series "directement, à
  l'aide des identités classiques pour les séries hypergéométriques".
- No occurrence of "Lucas" or "Dwork" in the text layer.

## Second pass (prior-art cycle 1, ball-series pass 2), Nov 14 2026, about 22:55 PST

Re-opened arXiv:math/0311114v4 (pdftotext). Page numbers are the printed ones.

- **§11 "Lemmes arithmétiques" (p. 37–)**, opening, verbatim: "nous compilons plusieurs lemmes
  arithméthiques dont nous avons besoin au cours des démonstrations des Théorèmes 1 à 6 [...] Les
  démonstrations de ces lemmes sont très similaires" with footnote 16 "Il serait possible d'énoncer
  un théorème général dont ces lemmes seraient alors des corollaires, mais cela n'ajouterait rien à la
  transparence des démonstrations."
  **Lemme 8** (p. 37–38): "Pour tout entier n > 0 et tout entier j, 0 ≤ j ≤ n, le nombre Φₙ divise
  C(n+j, n)·C(2n−j, n)", Φₙ = ∏_{p premier, {n/p} ∈ [2/3,1[} p. Proof: floor functions, N = {n/p}, J =
  {j/p}, U = [N+J] + [2N−J] − [N−J] ≥ 1 if N ≥ 2/3. (This is exactly the "all C_d ≡ 0" condition of
  the thread: C_d contains C(b+d,b)C(2b−d,b).) Lemmes 9–14: integrality of derivatives of elementary
  bricks ("introduites par Zudilin dans [56] (et attribuées à Nesterenko)") and of the summands of the
  multiple sums produced by Andrews' identity. All termwise; no cancellation between summands.
- **§15 (p. 57–)**, verbatim p. 57–58: "Le cas spécial r = 1, A = 4, B = 2, C = 1 du Théorème 5 montre
  déjà que 2Φ̃ₙ^{−1}dₙ⁴vₙ est un nombre entier. Pour achever la démonstration de la partie ii) du
  Théorème 3, il nous reste à démontrer que tout nombre premier p, n < p ≤ 3n/2, divise 2dₙ⁴vₙ. Comme
  un tel nombre premier p est premier avec 2dₙ, il suffit de démontrer que la valuation p-adique
  vₚ(vₙ) est au moins 1." Remarks (R1) (multiply by units) and (R2) (replace x by y if vₚ(x−y) ≥ 1;
  "aucun dénominateur dans (15.4) n'est divisible par p"). p. 60: Lemme 8 "est en fait complètement
  évident pour un nombre premier p entre n+1 et 3n/2". The reduction (p. 61), verbatim: "Écrivons
  p = n + q. On vérifie facilement que C(n,j) ≡ (−1)^j C(q+j−1, j) (mod p), (15.9) C(n+j,n) ≡
  (−1)^j C(q−1, j) (mod p), (15.10)" and (15.11) n!C(2n−j,n)/p ≡ (−1)^{q+1}(q+j−1)!(2q+j−1)!^{−1};
  then the symmetry j → n − j pairs the partial sums, and p. 62–63: "qui, selon le Lemme 16, vaut 0.
  La valuation p-adique de vₙ est donc au moins 1." Lemme 16 is a closed hypergeometric vanishing
  identity at level q.
  **Comparison with F1.** KR's mechanism: primes p > n (not dividing dₙ), reduction n ≡ −q (mod p)
  (a reflection, not a base-p digit expansion), explicit binomial formula for vₙ at B = 2, and an
  identity at level q. F1: primes √(2n) < p ≤ n (dividing Dₙ exactly once), Lucas reduction
  n = ap + b to levels a and b at the level of the partial-fraction coefficients, the residue C_d·B_{s,c},
  and cancellation of Σ_d C_d by C_{b−d} = −C_d. Not a special case either way; same family of ideas
  (reduce mod p to a smaller parameter, then a symmetry/vanishing at the small level). Transplanting
  §15 to A = 4, B = 1 is not possible as is: for B = 1 primes p > n do not occur in dₙ³ at all, and
  the primes that matter (≤ n) are exactly those KR handle by the Andrews-identity route.
- **Introduction**: no sentence found saying the large-prime part of the denominators conjecture is
  easy or known (grepped "facile", "élémentaire", "grands"); the only "très facile" (p. ~53) concerns
  an identity check.
- Conjecture 2 (p. 11) is Zudilin's refinement with Φₙ (2.17) for the ζ(4) series (recurrence
  (n+1)⁵Y_{n+1} = 3(2n+1)(3n²+3n+1)(15n²+15n+4)Yₙ + 3n²(3n−1)(3n+1)Y_{n−1}), not Ball's.

## Third look (prior-art cycle 1, lucas-v pass 2), Nov 14 2026, 23:06 PST: normalisation of bₙ

Re-opened arXiv:math/0311114 pp. 4–7 to settle the factor 2. §2.1, verbatim: "il existe deux suites
(aₙ) et (bₙ) telles que aₙ ∈ ℤ, dₙ³bₙ ∈ ℤ et lim |2aₙζ(3) − bₙ|^{1/n} = (√2−1)⁴", and the BGN series
(2.1) "= 2aₙζ(3) − bₙ". So KR's Apéry bₙ is **2vₙ** (vₙ = the loop's / Apéry's b_n with v₁ = 6), and
Ball's bₙ = (KR's bₙ)/2 = vₙ. Hence the "initially conjectural" property "dₙ³bₙ ∈ ℤ" for Ball's series
(p. 6) is dₙ³vₙ ∈ ℤ, **not** the evenness dₙ³vₙ ∈ 2ℤ. Rivoal's RIMS survey ("aₙ and bₙ/2", see
`zudilin-bailey-heritage.md`) uses the same normalisation.
