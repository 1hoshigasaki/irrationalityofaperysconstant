# Nesterenko 1996: a few remarks on ζ(3)

**Citation.** Ю. В. Нестеренко, «Некоторые замечания о ζ(3)», *Математические заметки* 59 (6) (1996),
865–880, DOI 10.4213/mzm1785. English translation: Yu. V. Nesterenko, "A few remarks on ζ(3)",
*Math. Notes* 59 (6) (1996), 625–636, DOI 10.1007/BF02307212. Received 29.11.1995.
Bibliographic data checked on the Math-Net.Ru page https://www.mathnet.ru/eng/mzm1785 (opened). The
Wikipedia "Apéry's theorem" reference list gives the same data.

**Status: CITED, OPENED (Russian original, pp. 865–871 only)** from the Math-Net.Ru full-text PDF
https://www.mathnet.ru/php/getFT.phtml?jrnid=mzm&paperid=1785&what=fullt&option_lang=eng.
I read pp. 865–871 as rendered images. I did not read §§2–3 (pp. 872–880) or the English translation,
which I did not open.

## What §1 contains (pp. 869–871), as printed

- p. 869, §1 "Доказательство теоремы Апери": R(z) = (z−1)²⋯(z−n)² / (z²(z+1)²⋯(z+n)²).
  This is **the same function as Zudilin's Rₙ and our ρₙ²**.
- **Lemma 1, eq. (5):** I = Σ_{ν≥1} R′(ν) = Aₙζ(3) + Bₙ with Aₙ ∈ ℤ, Bₙ ∈ ℚ. If
  Dₙ = ∏_{p≤n} p^{[log 2n/log p]}, then Dₙ³Bₙ ∈ ℤ. The exponent is printed as log 2n, so Dₙ is slightly
  larger than lcm(1..n).
  - The proof uses partial fractions with B_{k2} = C(n+k,k)²C(n,k)² and
    B_{k1} = −2B_{k2}(Σ_{j=1}^{n} 1/(k+j) − Σ_{j≠k} 1/(k−j)), and eq. (6): ΣB_{k1} = −Res_∞R = 0.
  - It gives Aₙ = −2ΣB_{k2} = −2uₙ.
  - **Normalisation: I = +ΣR′, so I = −2zₙ.** Zudilin's Fₙ = −ΣR′ = 2zₙ, and ours is zₙ = −½ΣR′.
- **Lemma 2, eq. (7):** I = (1/2πi)∫_L (π/sin πz)² R(z) dz, with L a vertical line Re z = C,
  0 < C < n+1. This is a Mellin–Barnes-type integral.
- **Lemma 3:** I = −(π^{3/2}2^{3/4}/n^{3/2})(√2−1)^{4n+2}(1+o(1)), proved by the Laplace (saddle-point)
  method at t = 1/√2.
- **Conclusion (p. 871):** irrationality "легко следует из лемм 1 и 3" (easily follows from Lemmas 1 and
  3), using Dₙ < e^{(1+ε)n} for large n (the prime number theorem) and e³(√2−1)⁴ < 1.
  **No recurrence is used in §1.**
- **Closing remark (p. 871), paraphrased:** it would be interesting to find an elementary proof in the
  spirit of Fourier's proof for e, based on equality (5). For that one would need an elementary "good"
  estimate of its left side and a proof that the sum is non-zero.

## Context in the introduction (pp. 865–868)

- p. 866: Apéry's continued fraction (1), the recurrence (2) (34n³+51n²+27n+5), the explicit sums (3).
  Verbatim (translated): "The greatest difficulty in the proof is caused by checking that the sequences
  (3) satisfy the recurrence (2)."
- **Beukers.** p. 866: Beukers' integral J = ∫₀¹∫₀¹ −ln(xy)/(1−xy) Qₙ(x)Qₙ(y) dx dy = 2(uₙζ(3) − vₙ),
  with Qₙ(x) = (1/n!)(d/dx)ⁿ(xⁿ(1−x)ⁿ) (p. 867). This supports the remark in the text's §3 that zₙ is
  half of Beukers' integral.
- **Credits** (p. 867): Hata (1990), Gutnik (1979, polylogarithms and Meijer G-functions), Beukers
  (1981, uniqueness), Sorokin. **§1 is described as "инициированное работой Л. А. Гутника [7]"**
  (initiated by Gutnik's work [7]).
- **Theorem 2, eq. (4)** (p. 868): a new continued fraction for 2ζ(3). This is not relevant to the text.

## Relation to our text, and Zudilin's description (secondary)

- Zudilin (opened) says: "Our starting point is repetition of [Ne, Section 1]". His Lemma 1 is "cf.
  [Ne, Lemma 1]". He credits Rivoal with mixing the approaches of Nesterenko and Ball.
- So the text's §3–§4 (ρₙ², partial fractions, the series of derivatives, Dₙ³vₙ ∈ ℤ) follow
  **Nesterenko §1, Lemma 1** first and Zudilin second. Nesterenko proves smallness by a contour integral
  and the saddle point, not by a recurrence.
