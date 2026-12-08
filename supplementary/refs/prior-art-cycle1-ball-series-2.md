# Prior art, cycle 1, thread ball-series, pass 2 (independent)

> Update, Nov 15: this note predates the third search of Nov 15; Ball–Rivoal 2001 was not opened in it. The authors' version (Rivoal's home page, 17 pp.) was read in the third search, Lemmes 1, 3 and 5 (denominators bounded coefficient by coefficient; no congruence modulo a prime); see `refs/prior-art-nov15-part2.md`.

Searcher: prior-art agent, Nov 14 2026, 22:50–23:05 PST. Claim under test: finding F1 (Lucas-type
congruence p^{4−s}A_{s,cp+d} ≡ C_d·B_{s,c} (mod p) for √(2n) < p ≤ n, antisymmetry C_{b−d} = −C_d,
hence vₚ(Uₙ) ≥ 0, vₚ(Vₙ) ≥ −3, EₙUₙ, EₙDₙ³Vₙ ∈ ℤ, and ζ(3) ∉ ℚ from Ball's series).

## Verdict: variation; the mechanism (exact residue + cancellation across j) not found in the sources checked

Not proof of novelty (MathSciNet, zbMATH, MathOverflow not reachable; Gessel 1982 and Ball–Rivoal
2001 not opened).

## Job 1: is a sufficient saving routine from Zudilin 2004, Lemmas 17–19? **No.** The first pass's constant was wrong

Source opened: Zudilin, J. Théor. Nombres Bordeaux 16 (2004) 251–291, arXiv:math/0206176 v1,
Lemma 17 (7.4) p. 27, Lemma 18 (7.7) p. 28, (8.8)–(8.9) and Lemma 19 p. 31, proof pp. 31–32 (quoted in
`zudilin-arith-linear-forms-2004.md`, section "Second pass"). For Ball's parameters (h0 = 3n+2,
h1..h5 = n+1) the product Φ runs over √(3n+2) < p ≤ m_{q−r} = n.

COMPUTED (`work/ball-series/prior2/zudilin_gain.py`, n = 2..50, 278 pairs; `termwise2.py`, n = 2..40,
176 pairs; outputs `.out` beside them):
- νₚ > 0 iff 3b ≥ 2p − 1 (0 mismatches in 251 pairs): the first pass's characterisation is right.
- The exact minimum over (s, j) of vₚ(Dₙ^{4−s}A_{s,j}) is positive in the same cases and in the
  density-zero boundary cases b = 0 and 3b = 2p − 2 with b even; it is never > 1. The best gain from
  any summand-by-summand bound on U = ΣA_{3,j} and V = ΣA_{s,j}H_j^{(s)} (harmonic valuations included)
  is positive in 63 of 176 pairs; the true gain is ≥ 1 in 176 of 176.
- **Constant.** The first pass used log Φₙ/n → ψ(1) − ψ(2/3) ≈ 0.741. That series includes the term
  1/(2/3) − 1 = 1/2 from primes in (n, 3n/2], which do not divide Dₙ and are not in Φ. Correct:
  ψ(1) − ψ(2/3) − 1/2 = 0.24102; check (1/N)Σ_{√N<p≤N, {N/p}≥2/3} log p = 0.2409 (N = 10⁵), 0.2403 (10⁶).
  Then e^{4−0.2410}(√2−1)⁴ = **1.263 > 1**: Dₙ⁴Φₙ⁻¹Fₙ does not tend to 0. Needed: log Φₙ/n > 0.4745.
  With F1's saving at every prime in (√(2n), n]: e³(√2−1)⁴ = 0.591 < 1.
- So F1 is **(b) a refinement** of those lemmas: the per-coefficient bound is sharp (no gain at about
  two thirds of the large primes), and the saving there comes only from cancellation in the sum over
  j (Σ_d C_d = 0), which no termwise lemma can see. That extra saving is exactly what makes the
  irrationality argument close. Zudilin agrees that the termwise arithmetic is insufficient: p. 11
  "far from proving the irrationality of ζ(3)"; §9 "If this conjecture is true, cancellation of extra
  primes with the help of Lemmas 17, 18 becomes almost useless". No source found stating
  irrationality from Ball's series with Dₙ⁴/Φₙ (it is false, see above).

## Job 2: Krattenthaler–Rivoal memoir (arXiv:math/0311114 v4), §11 and §15

Quotes in `krattenthaler-rivoal-memoir.md`, section "Second pass". §11: Lemme 8 (Φₙ = ∏_{{n/p}∈[2/3,1[} p
divides C(n+j,n)C(2n−j,n)), floor-function proof; Lemmes 9–14 integrality of derivatives of
elementary bricks and of the summands of the Andrews multiple sums: all termwise. Lemme 8 is the
"every C_d ≡ 0" case. §15 (series A = 4, B = 2, C = 1 and C = 3): "il nous reste à démontrer que tout
nombre premier p, n < p ≤ 3n/2, divise 2dₙ⁴vₙ"; "Écrivons p = n + q. On vérifie facilement que
C(n,j) ≡ (−1)^j C(q+j−1,j) (mod p) (15.9) ..."; symmetry j → n − j; "qui, selon le Lemme 16, vaut 0".
Same family (reduce mod p to a smaller parameter, then vanishing at the small level) but: primes
p > n not dividing dₙ, reflection n ≡ −q rather than base-p digits, explicit formula for vₙ, B = 2.
F1 is not a special case, and §15 does not transplant to A = 4, B = 1 (there primes > n play no
role). Introduction: no sentence found calling the large-prime part easy or known.

## Job 3: newly opened sources (notes in refs/)

- KR, "An identity of Andrews, multiple integrals, and very-well-poised hypergeometric series",
  arXiv:math/0312148 v2 (`kr-andrews-identity-2003.md`): Vasilyev's conjecture; nothing on F1.
- KR, "On a linear form for Catalan's constant", arXiv:0810.1927 (`kr-catalan-2008.md`): Andrews'
  identity + termwise floor functions; mentions Zudilin's earlier "partial, 'asymptotic,' proof".
- Zudilin, EJC 10 (2003) #R14 (`zudilin-catalan-ejc-2003.md`): Catalan; nothing on Ball.
- Nesterenko, JTNB 15 (2003) 535–550 (`nesterenko-2003-jtnb.md`): no arithmetic of Ball's series.
- Cresson–Fischler–Rivoal, arXiv:math/0609744 (`cresson-fischler-rivoal-symetrie.md`): Ball = Apéry
  "est la première application de la conjecture des dénominateurs prouvée dans [13]" (= KR memoir).
- Lai, arXiv:2407.14236 (`lai-2407.14236.md`): Lemma 4.3, the 2024 standard large-prime lemma
  (Φₙ^{−s/J}D^{s−i}a_{n,i,k} ∈ ℤ), "essentially the same as [...] [19, Lemma 19]": termwise.
- arXiv:2607.17123 (`thang-2607.17123.md`): Pang Ern Thang, "A Modular Form Proof of the
  Irrationality of ζ(3)" (19 Jul 2026), Beukers' modular route; unrelated.
- Sprang arXiv:1802.09410, Lemma 1.3; Fischler–Sprang–Zudilin arXiv:1803.08905, Lemma 1–2: crude
  dₙ^{s−i} integrality plus the symmetry a_{i,n−k} = ±a_{i,k} used only for vanishing of even zeta
  values. Mahboubi–Sibut-Pinote arXiv:1912.06611 (formal proof): Apéry's own route.
- Not opened: Zudilin, IJMCS 4 (2009) 9–19 (journal text not found online; arXiv math/0202159 has
  only v1, 2002, still stating the question as open); Ball–Rivoal, Invent. Math. 146 (2001) 193–207
  (HAL hal-02118313 has metadata only); Marcovecchio; Dauguet–Zudilin; Lai–Yu; Waldschmidt RIMS 2009
  survey (download gave no text).

## Job 4: Lucas/Dwork at the level of rational functions

A parallel prior-art pass (`prior-art-cycle1-lucas-v-1.md`, with notes `ryk-2020-lucas-p2.md`,
`straub-2023-gessel-lucas.md`, `beukers-2008-padic-L.md`) covers Gessel, Rowland–Yassawi–
Krattenthaler, Straub, Adamczewski–Bell–Delaygue: all about uₙ or p-integral series, none about
partial-fraction coefficients or vₙ. My searches ("Lucas" with "partial fraction", "rational part",
"Apéry b_n", "n = ap + b") found only those and "Partial Lucas-type congruences" arXiv:2511.01174
(constant terms ct[P(x)ⁿ], seen as a search snippet only, not opened). Beukers–Vlasenko and
Mellit–Vlasenko not opened.

## Job 5: attribution (quotes in `zudilin-0202159-p7.md`, `rivoal-thesis-2001.md`)

Rivoal's thesis (2001) §5.1, p. 47: "S'il était possible de montrer cela élémentairement et sans
supposer l'irrationalité de ζ(3), le problème de Nesterenko, rappelé dans l'introduction, serait
résolu." Zudilin math/0202159 p. 7: "An open question of T. Rivoal"; Zudilin's ζ(4) preprint Remark 2:
"An open question of Ball and Rivoal". Answered for the sharp inclusions by KR (Mem. AMS 2007,
Théorème 1) via Andrews' identity.

## Queries

Web: Zudilin "Apéry's theorem. Thirty years after" IJMCS pdf; Ball's series ζ(3) denominators
elementary Rivoal question partial fractions p-adic very-well-poised Lucas; Lucas congruence partial
fraction coefficients zeta denominators n = ap + b; Nesterenko integral identities JTNB 2003; Ball
Rivoal Invent. Math. pdf; "denominator conjecture" very-well-poised new proof 2015–2026; Ball Rivoal
integrality uₙ Dₙ³vₙ without Apéry congruence mod p 2020–2026; ijmcs Zudilin 2009; Lucas-type
factorization partial fraction coefficients Apéry harmonic; Apéry bₙ Lucas congruence rational part.
arXiv API: au:Krattenthaler AND au:Rivoal. HAL API: Ball–Rivoal title.

## Addendum (23:02)

Zudilin 2004 pp. 2–3, verbatim: "In [FN], p. 126, a problem of finding an 'elementary' proof of the
irrationality of ζ(3) is stated [...] Trying to solve this problem, K. Ball puts forward a well-poised
hypergeometric series [...]; however, its 'obvious' arithmetic does not allow one to prove the
irrationality of ζ(3)." [FN] = Fel'dman–Nesterenko, Number Theory IV (not opened): the earliest
written form of "Nesterenko's problem" that Rivoal's thesis refers to. Zudilin p. 11: the Dₙ³
arithmetic "immediately follows from Bailey's identity" (§4, Proposition 2) — the second known
identity route besides KR's Andrews identity; both are identity routes, F1 is a congruence route.
