# Result F1: Apéry's theorem from Ball's series, with the denominators proved by a congruence

> Update, Nov 15: the searches recorded below are the first two. In a third search the authors' version of Ball–Rivoal 2001 was read (Lemmes 1, 3, 5; no congruence modulo a prime) and the records and reviews of zbMATH Open and MathOverflow were used (`refs/prior-art-nov15-part2.md`); a fourth search used MathSciNet (`refs/prior-art-nov15-mathscinet.md`). The outcome was unchanged; the report's §18.1 is the current account.

Package files: `section.tex` (the section for the report, complete proof), `section-preview.pdf`
(that section compiled alone with the report's preamble, 10 pages), `check_ball_series.py` and
`check_ball_series.out` (exact rational recomputation, for n ≤ 40, of the coefficients and of the
arithmetic statements, among them the congruence and the saving at the 176 pairs (n, p) with
√(2n) < p ≤ n; Ball's estimate checked in floating point for n ≤ 40; not the wider range of the
Remark on p² > 2n), `BallAssembly.lean`,
`BallTop.lean`, `BallDenominators.lean` with their `.gate.out`, `guide.md` (for the presenter),
`MERGE.md` (what merging changes elsewhere).

## Statement

Notation. For n ≥ 1, Tₙ(t) = n!²(2t+n) ∏ᵣ₌₁ⁿ(t−r)(t+n+r) / ∏ᵣ₌₀ⁿ(t+r)⁴ and Fₙ = Σ_{t≥1} Tₙ(t) (Ball's
series). Tₙ(t) = Σⱼ₌₀ⁿ Σₛ₌₁⁴ A_{s,j}/(t+j)ˢ (partial fractions), Uₙ = Σⱼ A_{3,j},
Vₙ = Σ_{s,j} A_{s,j}Hⱼ^{(s)} with Hⱼ^{(s)} = Σ_{k≤j} k^{−s}; Dₙ = lcm(1,…,n); ϱ = (√2−1)⁴ = 17 − 12√2.
(The report now writes these digits n = n̂p + n₀, j = ĵp + j₀; this note keeps its letters: a = n̂, b = n₀, c = ĵ, d = j₀.) For a prime p write n = ap + b, j = cp + d with 0 ≤ b, d < p; B_{s,c} are the partial-fraction
coefficients of G_a(z) = a!²∏ᵣ₌₁ᵃ(z−r)(z+a+r)/∏ᵣ₌₀ᵃ(z+r)⁴, and
C_d = (−1)ᵇ(b−2d)C(b,d)⁴C(b+d,b)C(2b−d,b) (the coefficient of (t+d)⁻⁴ in T_b for b ≥ 1).
Eₙ = ∏_{p ≤ √(2n)} p^{⌊log_p n⌋}.

**Known.** Ball's series Fₙ = Uₙζ(3) − Vₙ with 0 < Fₙ < 20(n+1)⁴(√2−1)⁴ⁿ, and the
coefficient-by-coefficient bounds DₙUₙ ∈ ℤ, Dₙ⁴Vₙ ∈ ℤ, which are not enough for this argument since,
by the prime number theorem, Dₙ⁴ = e^{4n+o(n)} and e⁴(√2−1)⁴ = 1.607… > 1 (Zudilin, arXiv:math/0202159, eqs. (8)–(10), Lemma 4 and p. 7; opened; the
decomposition and the bounds are credited there to K. Ball). The sharp inclusions Uₙ ∈ ℤ, Dₙ³Vₙ ∈ ℤ
are known by two routes: the identification of Fₙ with Apéry's linear form (Uₙ = 2uₙ, Vₙ = 2vₙ)
through a second creative-telescoping certificate (Zudilin, same paper, Lemma 7; opened; the same
paper also mentions Bailey's identity as an alternative route to the identification), and
Krattenthaler–Rivoal, Mem. Amer. Math. Soc. 186 (2007), no. 875, Théorème 1 (aₙ ∈ ℤ, 2dₙ³bₙ ∈ ℤ for
the series Bₙ = Fₙ/2, i.e. Uₙ ∈ 2ℤ and Dₙ³Vₙ ∈ ℤ, through an identity of Andrews; opened). The question
of obtaining them "by elementary means without going back to Apéry's series" is attributed to
T. Rivoal by Zudilin (p. 7: "An open question of T. Rivoal here is to get the better inclusions
ũₙ, Dₙ³ṽₙ ∈ ℤ by elementary means without going back to Apéry's series (1)"), who adds that a solution
with Ball's Lemma 4 "can bring the 'most elementary' proof of Apéry's theorem". The known p-adic
lemmas that bound each partial-fraction coefficient separately (Zudilin, J. Théor. Nombres Bordeaux
16 (2004), Lemmas 17–19; Krattenthaler–Rivoal §11, Lemme 8; both opened) gain too little for Ball's
series: let Φₙ be the factor they remove (the product of the primes √(2n) < p ≤ n at which they gain);
heuristically (by the prime number theorem; not proved), log Φₙ/n → ψ(1) − ψ(2/3) − 1/2 = 0.241…, and
the prime sum up to 10⁵ gives 0.2409, where 4 + 4 log(√2−1) = 0.4745… would be needed
(`check_ball_series.py`, block 9; the characterisation "gain exactly when 3b ≥ 2p − 1" was
computed for n ≤ 50 in the second literature search).

**Here.** For every prime p with √(2n) < p ≤ n, n = ap + b, j = cp + d,

  p^{4−s} A_{s,cp+d} ≡ C_d · B_{s,c} (mod p) for d ≤ b, and ≡ 0 (mod p) for d > b

(congruence in the ring of rationals with denominator prime to p), and C_{b−d} = −C_d. Hence
Σ_d C_d = 0 and one power of p is saved in Uₙ and Vₙ at each such prime: vₚ(Uₙ) ≥ 0, vₚ(Vₙ) ≥ −3.
This is a cancellation in the sum over j; for n ≤ 40 (computed) it is not visible term by term, since
at these primes some single coefficient already has the valuation the crude bound allows. Consequently
EₙUₙ ∈ ℤ and EₙDₙ³Vₙ ∈ ℤ, with Eₙ ≤ n^{√(2n)}.

**Consequence.** Apéry's theorem follows from Ball's series with partial fractions, one congruence,
Ball's estimate and Dₙ < 3ⁿ. The arithmetic uses no recurrence, no certificate, no hypergeometric
identity and no identification with Apéry's numbers; Ball's estimate, which is imported (cited), is
proved in Zudilin's note by real inequalities. Rivoal's question, which asks for the sharp inclusions
Uₙ ∈ ℤ, Dₙ³Vₙ ∈ ℤ by elementary means, is **not answered**: what is proved is the weaker inclusion
with the factor Eₙ ≤ n^{√(2n)}, which is enough for the irrationality proof.

## Proof

The complete proof is `section.tex` (compiled: `section-preview.pdf`). Its statements, with a faithful
summary of each step:

1. **Imported lemmas.** (Ball's estimate) 0 < Fₙ < 20(n+1)⁴ϱⁿ for n ≥ 1: Zudilin's note, Lemma 4
   (opened), not re-proved. Positivity is shown in the text: Tₙ(t) = 0 for 1 ≤ t ≤ n and > 0 for t > n.
   (Hanson) Dₙ < 3ⁿ: Hanson, Canad. Math. Bull. 15 (1972), Theorem 1 (opened), proved there by
   elementary estimates for n > 1300 and a check of tables below that.
2. **Partial fractions.** Tₙ has degree −2n−3, so no polynomial part; A_{s,j} is the coefficient of
   x^{4−s} in x⁴Tₙ(−j+x). All poles have order 4 except t = −n/2 (n even), where A_{4,n/2} = 0.
3. **Lemma (crude): Dₙ^{4−s}A_{s,j} ∈ ℤ.** Let Rₙ = {Σcᵣxʳ : cᵣ ∈ Dₙ^{−r}ℤ}, a ring. Write
   x⁴Tₙ(−j+x) = (n−2j+2x)·C(−j−1+x, n)·C(−j+2n+x, n)·(xQₙ(−j+x))⁴ with Qₙ(t) = n!/∏ₕ(t+h) =
   Σₕ(−1)ʰC(n,h)/(t+h). Each binomial C(m+x, n) lies in Rₙ (Vandermonde, and the coefficients of
   C(x,k) are reciprocals of products of r integers ≤ n); xQₙ(−j+x) lies in Rₙ (expand x/(h−j+x), with
   1 ≤ |h−j| ≤ n). So x⁴Tₙ(−j+x) ∈ Rₙ.
4. **Symmetry and the linear form.** Tₙ(−n−t) = −Tₙ(t) gives A_{s,n−j} = (−1)^{s+1}A_{s,j}, hence
   Σⱼ A_{2,j} = Σⱼ A_{4,j} = 0; t·Tₙ(t) → 0 gives Σⱼ A_{1,j} = 0. Summing the partial fractions over
   1 ≤ t ≤ M and letting M → ∞ (the s = 1 terms handled by subtracting H_M Σⱼ A_{1,j} = 0, and
   0 ≤ H_{M+j} − H_M ≤ j/(M+1)) gives (UV) Fₙ = Uₙζ(3) − Vₙ. With Hⱼ^{(s)} ∈ Dₙ^{−s}ℤ:
   DₙUₙ ∈ ℤ, Dₙ⁴Vₙ ∈ ℤ (initial). Example n = 1: A_{·,0} = (0, −5, 5, −2), A_{·,1} = (0, 5, 5, 2),
   U₁ = 10, V₁ = 12, F₁ = 10ζ(3) − 12 = 0.020569….
5. **Proposition (local congruence).** Let p ≤ n, p² > 2n (so a < p/2, vₚ(Dₙ) = 1, vₚ(n!) = a,
   p ≥ 3). Then (pX)⁴Tₙ(−j+pX) ≡ C_d X⁴G_a(X−c) (d ≤ b), ≡ 0 (d > b), coefficientwise mod p in
   𝒜[[X]], 𝒜 = rationals with denominator prime to p; comparing the coefficients of X^{4−s} gives the
   congruence of the statement. Proof in five steps. *Step 1:* with t = pz − d (z = X − c), each linear
   factor t + k of the three products either has k ≡ d (mod p), and then equals p(z+h) ("a p is
   extracted"), or has a constant term prime to p, and then is a unit of 𝒜[X] that reduces to the
   constant k − d; 2t + n reduces to b − 2d. So the left side is p^e·K·(2t+n)·W(X)·P(z)·X⁴/∏(z+h)⁴ with
   e = 2a + e₁ + e₂ + 4 − 4e₀, K = (n!/pᵃ)², W a unit series reducing to a constant, and every
   inverted extracted factor other than z + c having unit constant term (|h − c| ≤ a < p). *Step 2:*
   counting multiples of p: e₀ = a + 1, e₁ = a + ε₁, e₂ = a + ε₂ for d ≤ b (ε₁ = [b+d ≥ p],
   ε₂ = [2b−d ≥ p]), so e = ε₁ + ε₂; for d > b, e₀ = a, e₁ ≥ a, e₂ ≥ a, so e ≥ 4. *Step 3:* if d ≤ b and
   ε₁ = ε₂ = 0, the extracted factors are exactly those of G_a, and the left side reduces to
   κX⁴G_a(X−c); Wilson's theorem on the complete residue blocks gives n!/pᵃ ≡ (−1)ᵃa!b! and the
   constant κ ≡ (b−2d)b!²∏ᵣ₌₁ᵇ(−d−r)(b−d+r)/∏_{r≠d}(r−d)⁴, which equals C_d exactly (factorial
   evaluation) and is (t+d)⁴T_b(t) at t = −d. *Step 4:* if ε₁ or ε₂ = 1, the left side is ≡ 0 (e ≥ 1)
   and p divides C(b+d,b) or C(2b−d,b), so C_d ≡ 0. *Step 5:* d > b gives e ≥ 4, so ≡ 0. The expansion
   in 𝒜[[X]] is the Taylor expansion, so the coefficients p^{4−s}A_{s,j} lie in 𝒜 and satisfy the
   congruence. Worked example n = 7, p = 5 in the text and the script.
6. **Antisymmetry.** C_d = (−1)ᵇ(b−2d)b!²(b+d)!(2b−d)!/(d!⁵(b−d)!⁵); d ↦ b − d keeps the fraction and
   negates b − 2d, so C_{b−d} = −C_d and Σ_d C_d = 0.
7. **Saving.** pˢHⱼ^{(s)} ≡ H_c^{(s)} (mod p) (uses j ≤ n < p²). The indices with d ≤ b are exactly
   the pairs 0 ≤ c ≤ a, 0 ≤ d ≤ b, so pUₙ ≡ Σ_c B_{3,c} Σ_d C_d = 0 and
   p⁴Vₙ ≡ Σ_{s,c} B_{s,c}H_c^{(s)} Σ_d C_d = 0 (mod p): vₚ(Uₙ) ≥ 0, vₚ(Vₙ) ≥ −3 for √(2n) < p ≤ n.
8. **Corrected denominators.** Prime by prime (p > n: (initial); p ≤ √(2n): (initial) with
   vₚ(Eₙ) = vₚ(Dₙ); √(2n) < p ≤ n: the saving): EₙUₙ ∈ ℤ, EₙDₙ³Vₙ ∈ ℤ; Eₙ ≤ n^{π(√(2n))} ≤ n^{√(2n)}.
9. **Theorem.** If ζ(3) = m/q, Nₙ = qEₙDₙ³Fₙ = mDₙ³(EₙUₙ) − q(EₙDₙ³Vₙ) is a positive integer with
   Nₙ < 20q(n+1)⁴n^{√(2n)}(27ϱ)ⁿ → 0, since 27ϱ = 459 − 324√2 < 1 (2·162² = 52488 > 52441 = 229²).

Remark in the text (not used): the Proposition, the harmonic congruence and the saving hold for every
prime p with p ≤ n < p² (so Eₙ could be taken over p ≤ √n); the short proof is written in the Remark
(the steps use only a < p, vₚ(n!) = a, vₚ(Dₙ) = 1, b, d < p, and the one use of "p odd" also holds for
p = 2). Confirmed by exact computation in checking scripts outside this package: the congruence for
all p ≤ n < p², n ≤ 34; the coefficient congruence and the saving for all such p, n ≤ 30.

## Level

A lemma with a consequence that we did not find in the sources checked (the research loop's internal level N3, assigned by its lead session; the report, §18.1, states the limits of the search and does not call the statement new). Proof-checks of
earlier versions: two AI readers on disjoint halves of the draft (§§1–2 and §§3–5) and one cold
front-to-back reading of the complete text, all "no error found" (the front-to-back reader: "I found no error in the
mathematics"; its wording and attribution corrections are applied in `section.tex`). The two imported
lemmas (Ball's estimate, Hanson's bound) were not re-proved or re-read by the checkers. This version
was read by a fourth AI reading, which found no
mathematical error and listed wording defects, which have been corrected.

Prior-art verdict: **variation; the congruence and the use of the antisymmetry were not found in the
sources checked** (two independent passes; lists below; then a third search, in which the authors'
version of Ball–Rivoal 2001, zbMATH Open records and MathOverflow were read, and a fourth, in
MathSciNet titles and reviews: the outcome was unchanged; the report's §18.1 and Appendix A are the
current account). Zudilin's 2009 journal version was not read.

## Status: lean-conditional

### In Lean (gate passed: no `sorry`, `autoImplicit false`, axioms only propext, Classical.choice, Quot.sound; rerun by the lead)

| File | Declarations | sha256 of the copy in this package (= original) |
|---|---|---|
| `BallAssembly.lean` (in the project: namespace `Zeta3.BallAsm`, so the names are `Zeta3.BallAsm.ball_assembly`, `Zeta3.BallAsm.ball_zeta3`, …) | `ball_rho_lt`, `ball_assembly`, `rpow_sqrt_subexp`, `ball_assembly_sqrt`, `riemannZeta_three_eq`, `ball_zeta3`, `ball_riemannZeta3` | `d34bd5ddb353602a80fdb035e0a499510d6d510eb5493944eb0c6654f234e8d4` |
| `BallTop.lean` | `Zeta3.ballTop_antisymm`, `ballTop_sum`, `ballTopProd_eq` | `eecc679fc528c832f126dbe8b3c86cc4471f9a30aebf62056bbc46aa65d6b014` |
| `BallDenominators.lean` | `Zeta3.BallDen.ball_corrected`, `ballE_le` (and the small-value checks `lcmUpTo_small`, `ballE_small`) | `296b56aebe8761064eb795a5c234bed1c6322ea154d526b3254b758050a9428b` |

Gate outputs: `BallAssembly.gate.out` (sha256 `b2bde4fa1090a9dbc7c72373c1e5675cbe5f152e46433b4ffae95272d0c44b2a`),
`BallTop.gate.out` (`8a746fa1869a84b87fb8c5ba90d295d8d781ba823d7f38cb9ae1c1f958693782`),
`BallDenominators.gate.out` (`b8b93cf4dde12d21628946886c1dec27b5a2dbeb1215628bdb9f1798241e933a`).
The six files are byte-identical to the loop's originals (checked with sha256sum).

What each says, and every difference from the written statements (from the gate outputs and the
statement audit):

- **`ball_rho_lt : 27 * (√2 - 1)^4 < 1`.** Is the claim 27ϱ < 1.
- **`rpow_sqrt_subexp (c > 1) : ∃ N, ∀ n ≥ N, n ^ √(2n) ≤ c^n`** (real `rpow`). Is the claim
  n^{√(2n)} = e^{o(n)}, in the c^n form.
- **`riemannZeta_three_eq : riemannZeta 3 = ↑(∑' k : ℕ, 1/((k:ℝ)+1)^3)`.** Is the claim
  ζ(3) = Σ_{k≥1} k⁻³ (Mathlib's complex `riemannZeta`).
- **`ball_assembly`, `ball_assembly_sqrt`, `ball_zeta3`, `ball_riemannZeta3`** (the final step):
  for **arbitrary** sequences U, V : ℕ → ℚ, F : ℕ → ℝ, E, D : ℕ → ℕ satisfying, for all n ≥ 1,
  hUV F n = U n · x − V n; hpos 0 < F n; hball F n < 20(n+1)⁴((√2−1)⁴)ⁿ; hEU E n · U n ∈ ℤ;
  hEV E n · D n³ · V n ∈ ℤ; **hE1 1 ≤ E n; hD1 1 ≤ D n** (added, not in the text; true for the text's
  objects); hE (E n ≤ n^{√(2n)} as real `rpow` in `_sqrt`, `ball_zeta3`, `ball_riemannZeta3`; in
  `ball_assembly` the weaker form ∀ c > 1, eventually E n ≤ cⁿ); hD D n < 3ⁿ — conclude
  `Irrational x`. `ball_zeta3` takes x = `∑' k : ℕ, 1/((k:ℝ)+1)^3`; `ball_riemannZeta3` concludes
  `riemannZeta 3 = ↑(riemannZeta 3).re ∧ Irrational (riemannZeta 3).re`. Audit verdict: the claim with
  the listed restrictions (the deduction of the Theorem from (UV), Ball's estimate, (finalarith), (E)
  and Hanson's bound). **Auditor's warning, reproduced:** read as "ζ(3) is irrational",
  `ball_zeta3` and `ball_riemannZeta3` are a *different statement*, because the hypotheses about the
  sequences are not formalised. Never write "ζ(3) irrational, Lean-verified" on their account.
- **`ballTop_antisymm (b d : ℕ) : d ≤ b → ballTop b (b - d) = -ballTop b d`**, **`ballTop_sum (b : ℕ) :
  ∑ d ∈ range (b+1), ballTop b d = 0`**, **`ballTopProd_eq (b d) (h : d ≤ b) : ballTopProd b d =
  ↑(ballTop b d)`**. `ballTop b d : ℤ` is C_d with `2*b-d` in ℕ-subtraction (exact for d ≤ b, the only
  case used); `ballTopProd b d : ℚ` is the product (b−2d)b!²∏ᵣ₌₁ᵇ(−d−r)(b−d+r)/∏_{r≠d}(r−d)⁴ written
  out. Audit verdict: the Lean statement is the claim. Not in Lean: `ballTopProd` is the value written
  out, **not linked in Lean to the rational function T_b**; the sentence "C_d is the coefficient of
  (t+d)⁻⁴ in T_b" is not formalised (computed: `check_ball_series.py` block 4, b ≤ 40).
- **`BallDen.ball_corrected`** (n ≥ 1; U V : ℚ): from Dₙ·U ∈ ℤ, Dₙ⁴·V ∈ ℤ (with
  `lcmUpTo n = lcm of 1..n`) and the saving hypotheses **stated with `padicValRat`**: for every prime p
  with **`2 * n < p * p`** and p ≤ n, `0 ≤ padicValRat p U` and `-3 ≤ padicValRat p V`, conclude
  `ballE n · U ∈ ℤ` and `ballE n · lcmUpTo n ^ 3 · V ∈ ℤ`. Here `ballE n = ∏ p ≤ n prime with
  p * p ≤ 2 * n, p ^ Nat.log p n` (the text's Eₙ, with `Nat.log` for ⌊log_p n⌋ and p·p ≤ 2n for
  p ≤ √(2n)). **`BallDen.ballE_le` (n ≥ 1): `ballE n ≤ n ^ √(2n)`** (real `rpow`). Small values proved
  in the file: lcm(1..n) = 1, 1, 12, 60, 2520 for n = 0, 1, 4, 6, 10; E₁, E₂, E₈, E₁₂ = 1, 2, 24, 72.
  The gate has passed (rerun by the lead of the loop), and the statement audit by an agent that did
  not write the file is done: both theorems are the written claim with the restrictions listed here
  (U, V arbitrary rationals; only the outer inequality Eₙ ≤ n^√(2n)).

### Not in Lean, with the evidence for each

| Step | Evidence |
|---|---|
| (UV) Fₙ = Uₙζ(3) − Vₙ | written proof (`section.tex` §2), proof-checked; numerically n ≤ 8 (checker), F₁ to 30 digits (`check_ball_series.py` block 1) |
| Fₙ > 0 | immediate from the signs of the terms; in the text |
| Ball's estimate Fₙ < 20(n+1)⁴ϱⁿ | cited: Zudilin, arXiv:math/0202159, Lemma 4 (opened); numerically n ≤ 40 (block 8) |
| (crude) Dₙ^{4−s}A_{s,j} ∈ ℤ | written proof, proof-checked; computed n ≤ 40 here (block 2), n ≤ 60 in an earlier script of the loop |
| the congruence and the saving vₚ(Uₙ) ≥ 0, vₚ(Vₙ) ≥ −3 | written proof, proof-checked (one reader of §§3–5 and the front-to-back reader, independently); computed exactly n ≤ 40, 176 pairs (n, p) here (block 5); n ≤ 60, 398 pairs in an earlier script of the loop; independently n ≤ 34 by each of the two checkers' own implementations |
| Dₙ < 3ⁿ | cited: Hanson, Canad. Math. Bull. 15 (1972), Theorem 1 (opened); numerically n ≤ 1000 (block 6) |
| the link between the Lean sequences and Ball's series | none: U, V, F, E, D are abstract in `BallAssembly.lean`; U, V are abstract in `BallDenominators.lean`; the coefficients A_{s,j}, Uₙ and Vₙ are defined in Lean in a separate file of the loop (gate passed, small values U₁, U₂, U₃ = 10, 146, 2890 and V₁, V₂, V₃ = 12, 351/2, 62531/18 proved there), which is not part of this package and is not yet connected to the three files |

## Searched and not found (from the two prior-art reports)

Sources opened: Zudilin arXiv:math/0202159 v1 (p. 7 quoted verbatim) and his ζ(4) preprint of
January 2002 (Remark 2: "An open question of Ball and Rivoal"); Krattenthaler–Rivoal, Mem. AMS 186
(2007), arXiv:math/0311114 v4 (Théorème 1; §5–§6; §11 Lemmes 8–14; §15–§16); Zudilin, JTNB 16 (2004),
arXiv:math/0206176 (Lemmas 17–19, §9); Fischler, Bourbaki seminar, arXiv:math/0303066; Zudilin
arXiv:1611.08806; Rivoal, RIMS Kôkyûroku 1511 (2006); Rivoal's thesis (2001), §5.1; Rivoal, JTNB 15
(2003); Krattenthaler–Rivoal, "An identity of Andrews, multiple integrals, and very-well-poised
hypergeometric series", arXiv:math/0312148; Krattenthaler–Rivoal on Catalan's constant,
arXiv:0810.1927; Zudilin, Electron. J. Combin. 10 (2003) #R14; Nesterenko, JTNB 15 (2003) 535–550;
Cresson–Fischler–Rivoal, arXiv:math/0609744; Lai, arXiv:2407.14236 (Lemma 4.3); Sprang
arXiv:1802.09410; Fischler–Sprang–Zudilin arXiv:1803.08905; Mahboubi–Sibut-Pinote arXiv:1912.06611;
arXiv:2607.17123. Only grepped: Zudilin, JTNB 15 (2003) 593; Brown arXiv:1412.6508.
The Lucas-congruence literature (Gessel 1982; Malik–Straub; Rowland–Yassawi–Krattenthaler; Straub
arXiv:2301.12248; Gorodetsky arXiv:2111.08641; Adamczewski–Bell–Delaygue) concerns the integer
sequences uₙ, not partial-fraction coefficients or vₙ (seen through search results and a parallel
search; most not opened).

Web queries included: Ball series ζ(3) denominators Rivoal question elementary; "denominator
conjecture" very-well-poised Krattenthaler Rivoal p-adic; new proof of the denominators conjecture
(2015–2026); Lucas congruence partial-fraction coefficients Apéry harmonic p > √(2n); Ball ζ(3)
partial fractions mod p antisymmetry; Lucas-type factorization partial fraction coefficients;
Apéry bₙ Lucas congruence rational part; Zudilin "Apéry's theorem. Thirty years after"; Ball Rivoal
Invent. Math.; arXiv API au:Krattenthaler AND au:Rivoal; HAL API for Ball–Rivoal.

Not reachable or not opened in these two passes (for the later searches see the note at the top of this list): MathSciNet, zbMATH, MathOverflow (no hit by web search); Ball–Rivoal,
Invent. Math. 146 (2001) (metadata only); Zudilin, Int. J. Math. Comput. Sci. 4 (2009) 9–19 (the
journal version of the note); Marcovecchio; Dauguet–Zudilin; Fel'dman–Nesterenko, Number Theory IV
(where Zudilin locates the problem of an "elementary" proof); Beukers–Vlasenko; Mellit–Vlasenko.

Closest found: Krattenthaler–Rivoal §15 (a different ζ(3) series, primes n < p ≤ 3n/2, reduction mod
p to a smaller parameter, symmetry j ↦ n − j and a vanishing identity); the termwise lemmas above
(which gain only where every C_d ≡ 0, i.e. too little).

## What remains uncertain

- **Origin of the draft.** The argument was handed to the AI sessions as a draft by a member of the
  team during the event.
  The draft was produced by a member of the team working with ChatGPT (model GPT 6.1 sol).
  AI sessions filled in the omitted steps, checked earlier versions (two proof-checkers on disjoint
  halves and one front-to-back reading) and this version (a fourth reading: no mathematical error;
  its wording defects corrected), searched the literature twice and formalised the parts listed above.
  When this note was written no person had read the final text of this section;
  since then (Nov 15, about 2:00 AM, and again at about 4:35 AM) members of the team have read Part II of the report as it stood then,
  which contains this section as §14.
- The two imported lemmas were not re-proved; Ball–Rivoal 2001 and Zudilin's 2009 journal version
  (which might update the p. 7 remark) were not opened in the first two searches (Ball–Rivoal was read in the third); in those two searches MathSciNet, zbMATH and MathOverflow were not
  reachable, so the strongest verdict is "not found in the sources checked".
- The Remark that p² > n suffices now has a written proof in the text (checked against the main
  proof by the repair session; since then the printed proofs of §14 were re-derived by separate checking sessions, report Appendix E); it is not used, and not in Lean.
- The generalisation of the congruence and the saving to the Ball–Rivoal family of higher weight, which was work in progress when this note was written, is now §16 of the report (Propositions 25 and 26), with the searches recorded in §18.1 and Appendix A of the report.
