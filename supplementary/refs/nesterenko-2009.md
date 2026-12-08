# Yu. V. Nesterenko, "An elementary proof of the irrationality of ζ(3)" (2009)

**Citation.** Ю. В. Нестеренко, «Элементарное доказательство иррациональности ζ(3)», Вестник Московского
университета, Сер. 1, Математика. Механика, 2009, № 4, 28–35 (received 1 Dec 2008). English translation
(bibliographic data as commonly cited, not checked against the journal: Moscow Univ. Math. Bull. 64 (2009),
165–171). Math-Net.Ru record vmumm886 (English title and abstract shown there). **Opened: the Russian original, pp. 28–35, complete (PDF from
Math-Net.Ru).** The English translation was not opened. Quotations below are translated from the Russian
by us; formulas are copied.

## Content

**Abstract (English, as printed):** "The proof is based on a two times more dense sequence of
diophantine approximations to this number than the sequence in the original proof of Apery."
p. 29: «Мы выбираем вдвое более плотную последовательность рациональных приближений к ζ(3), чем Апери.
Это существенно упрощает рассуждения.» ("We choose a sequence of rational approximations to ζ(3) twice as
dense as Apéry's. This simplifies the arguments considerably.")

**§1, (1), p. 29:** R(s) = s⁻² Π_{k=1}^{[(n−1)/2]} (s−k)/(s+k) · Π_{k=1}^{[n/2]} (s−k)/(s+k);
G(z) = −Σ_{ν≥1} R′(ν)z^{−ν}. **Lemma 1** (2): G(z) = 2A(z)Li₃(z⁻¹) + B(z)Li₂(z⁻¹) + D(z), B(1) = 0, proved
from the partial fractions (3) R(s) = Σ a_k/(s+k)² + b_k/(s+k), with "b₀ + … + b_{[n/2]} = 0" because
R(s) = O(s⁻²). **Corollary 1** (p. 30): a_k ∈ Z, d_n b_k ∈ Z, with explicit binomial formula for a_k;
here d_n = Π_{p≤n/2} p^{[log n/log p]}. **Corollary 2:** d_n³G(1) = q_nζ(3) − p_n with integers q_n, p_n.

**§2, (6), p. 30:** r_n = (−1)ⁿ Σ_{ν≥1} R′(ν). (7)–(8): for a rational Q without poles at 1, 2, …,
W(z) = Σ_ν ∂/∂s(Q(s)z^{−s})|_{s=ν}, δ = z∂/∂z, P(δ)z^{−s} = P(−s)z^{−s}.
p. 31: G_{u,v}(z) built from **R_{u,v}(s) = s⁻² Π_{k=1}^{u} (s−k)/(s+k) · Π_{k=1}^{v} (s−k)/(s+k)** for
positive integers u, v.
**Lemma 2, p. 31.** With Q(s) = s⁻² Π_{k=1}^{u}(s−k)/Π_{k=1}^{u−1}(s+k) · Π_{k=1}^{v}(s−k)/Π_{k=1}^{v−1}(s+k),
  **(9)** u³G_{u−1,v−1}(z) + (u³ + 2u²v + 2uv² + v³)G_{u,v−1}(z) + v³G_{u,v}(z) = 2(u+v)(z−1)W(z).
Proof: T(s) = Q(s)/((s−u)(s−v)(s+u)(s+v)); "As is easy to check, the identity holds"
  **(11)** u³(δ−u)(δ−v) + (u³+2u²v+2uv²+v³)(δ+u)(δ−v) + v³(δ+u)(δ+v) = 2(u+v)(δ⁴ − (δ−u)(δ−v)(δ+u)(δ+v));
then "using s⁴T(s) = Q(s+1)" the right side becomes 2(u+v)Σ ∂/∂s((Q(s+1) − Q(s))z^{−s}), and "Here we used
that the function Q(s) has a zero of second order at the point s = 1." Taking the terms free of log z:
u³Σ R′_{u−1,v−1}(ν)z^{−ν} + … = 2(u+v)(z−1)Σ Q′(ν)z^{−ν}; "This identity can also be proved by comparing
the coefficients of equal powers of z."
**Corollary 3, (12), p. 32:** u³Σ_ν R′_{u−1,v−1}(ν) + (u³+2u²v+2uv²+v³)Σ_ν R′_{u,v−1}(ν) + v³Σ_ν R′_{u,v}(ν) = 0
for all positive integers u, v (put z = 1, Q′(ν) = O(ν⁻²)).
**Corollary 4, (13):** r_{n+2} − (1 + 2αₙ + 2αₙ² + αₙ³)r_{n+1} + αₙ³rₙ = 0, n ≥ 1, αₙ = [(n+1)/2]/[(n+2)/2];
r₁ = 2ζ(3), r₂ = 2ζ(3) − 2; "it suffices to put u = [(n+1)/2] and v = [(n+2)/2] in (12)".
**§3 (pp. 32–34):** Lemma 3 (a case of Poincaré's theorem, proved in full): r_{n+1}/r_n → (√2 − 1)²,
using |R(ν)| ≤ ν⁻² and |R′(ν)| ≤ 2 ln(2ν+1)/ν² to get r_n → 0 and the limiting equation x_{n+2} − 6x_{n+1}
+ x_n = 0; Corollary 5: |r_n|^{1/n} → (√2 − 1)². End of proof (p. 34): e³(√2 − 1)⁴ = 0.59… < 16/25 and
"by the asymptotic law of distribution of primes, d_n < n^{π(n/2)} < e^{(1+ε)n/2}" (prime number theorem;
note his d_n runs over p ≤ n/2). **Apéry's recurrence (A) is not derived or used.**
References: Gelfond (1934, and *Calculus of finite differences*), Apéry 1979, van der Poorten 1979, Beukers
1979, Sorokin 1998, Nesterenko 1996. No attribution is given for Lemma 2 or the identity (11).

## Comparison with the text (recomputed exactly; identity symbolic in s for 1 ≤ u, v ≤ 6)

- R_{u,v} = (−1)^{u+v}ρ_uρ_v, so Σ_ν R′_{u,v}(ν) = (−1)^{u+v+1}·2Z(u,v). His **r_n = 2Z([n/2], [(n−1)/2])**
  (n ≤ 9): the sequence Z(0,0), Z(1,0), Z(1,1), Z(2,1), Z(2,2), … of diagonal and half-step forms of the
  text, times 2. The reviewer's suspicion is confirmed.
- The identity behind (9)/(11) is the rational-function identity
  u³R_{u−1,v−1} + (u³+2u²v+2uv²+v³)R_{u,v−1} + v³R_{u,v} = 2(u+v)[Q(s+1) − Q(s)].
  * **At u = v = n+1 it is (SIX) of the text**, with the same telescoping function: Q(t+1) = G(t) =
    (n−t)²ρₙ(t+1)², and the coefficients (n+1)³, 6(n+1)³, (n+1)³ (f(n,n) = 6n³). "Q has a zero of second
    order at s = 1" is the text's G′(0) = 0 (with G(0) = 0).
  * **At (u, v) = (n, n+1) it is (ROW) of the text at m = n**, again with the same function: the S(t) =
    t²ρₙ(t)ρₙ(t+1) of (ROW) at m = n equals Q(t+1), and the left sides agree up to the factor −1
    (checked n ≤ 5). Coefficient f(n,n+1) = 6n³+9n²+5n+1 = the bracket of (5.4) at m = n.
  * For general u, v, Q(t+1) = ±(t−n)(t−l)ρₙ(t+1)ρ_l(t+1) with n = u−1, l = v−1: the function G of the
    text's (COL); but his three-term combination ((u−1,v−1), (u,v−1), (u,v)) is not (COL)'s
    ((n,l+1), (n+1,l), (n,l)). It is the top row of Rajkumar's (6); (COL) is its bottom row.
  * **(ROW) for m ≠ n (one factor shifted, m free) does not occur.**
- Reading: only at the integers (Σ R′(ν), the text's Val up to −½·(±1)), through the generating function in
  z and z = 1. The relations are **not** read at the poles; integrality comes from the explicit partial
  fractions (Corollary 1), as in his 1996 paper.
- The relations used: (12) at v = u and at v = u+1, i.e. (5.5) and (5.4) at m = n for the numbers Z,
  interleaved into the one recurrence (13). He does not eliminate the half-step forms, so the cubic
  34n³ + 51n² + 27n + 5 and its split 6 × bracket − (n³ + (n+1)³) do not appear; there is no certificate.
- Smallness: Poincaré-type argument on (13) (proved), not the Wronskian; lcm via the prime number theorem.

**Verdict.** (SIX): FOUND (case u = v of Lemma 2, eqs. (9), (11), p. 31, read at the integers).
(ROW) at m = n: FOUND (case v = u+1, same place). (ROW) for general m: NOT FOUND. (COL): EQUIVALENT FORM
FOUND (same telescoping function, companion three-term combination). (5.5) and (5.4) at m = n for the
linear forms Z: FOUND (Corollary 3, (12)). Products ρ_uρ_v for all u, v used to relate neighbouring
entries: FOUND. Derivation of (A) from the two relations: NOT FOUND (not done there).
