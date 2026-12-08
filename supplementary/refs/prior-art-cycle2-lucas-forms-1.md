# Prior-art search, cycle 2: "lucas-forms" (idea #11), pass 1

> Update, Nov 15: this note predates the third search of Nov 15; Ball–Rivoal 2001 was not opened in it. The authors' version (Rivoal's home page, 17 pp.) was read in the third search, Lemmes 1, 3 and 5 (denominators bounded coefficient by coefficient; no congruence modulo a prime); see `refs/prior-art-nov15-part2.md`.

Searcher: prior-art subagent, 2026-11-14, 23:30–23:52 PST (budget 25 min). Earlier passes not repeated:
`prior-art-cycle1-lucas-v-1.md`, `-lucas-v-2.md`, `prior-art-cycle1-ball-rivoal-1.md` (they cover Gessel 1982
[not opened], Straub 2023, RYK 2021, Kimoto–Wakayama, Fischler–Rivoal 2017, KR memoir and arXiv v1,
Zudilin 2002/2004, Rivoal RIMS 2006, Rivoal thesis, Fischler Bourbaki, Lai 2024, Beukers p-adic L, Calegari,
OEIS A059415/6, Malik–Straub, Gorodetsky, ABD 2016, Beukers–Vlasenko 2302.09603, Beukers 1985).

## Statement searched
General Lucas (one-digit) congruence for the partial-fraction coefficients, the ζ(i)-coefficients and
the rational part of linear forms built from R_n(t) with poles at 0, −1, …, −n: for n = ap+b (a, b < p),
p-scaled quantity at level n ≡ (top-order partial-fraction coefficient sum at level b) × (same quantity at
level a) (mod p). Special cases: p³v_{ap+b} ≡ u_b v_a (mod p) (Apéry); for very-well-poised R_n the top sum
vanishes by t ↦ −n−t, giving a saving of one power of p at √(2n) < p ≤ n. Sub-statement: the first-order
defect (1/2p)Σ_{d≤b} C^{(p+b)}_{p+d} ≡ u_b (mod p).

## Verdict
**Not found in the sources checked.** No opened source states a Lucas/digit congruence modulo p for
partial-fraction coefficients, zeta-coefficients or rational parts of such linear forms, nor obtains a
denominator saving from the vanishing of a level-b top coefficient sum, nor the defect identity with u_b.
This is not proof of novelty (MathSciNet/zbMATH unreachable; Gessel 1982, Ball–Rivoal 2001 not opened).
The ingredients are known and must be cited: Lucas' theorem; p·H_{ap+b} ≡ H_a type harmonic reductions
(Eswarathasan–Levine; also used in Krattenthaler–Rivoal's mirror-map papers); Gessel's Lucas congruence for
u_n. The denominator consequence is a weak form of Krattenthaler–Rivoal's Théorème 1 (see the ball-rivoal note).

## Sources opened this pass (new)
1. **Lai, Lupu, Sprang, "On the irrationality of certain p-adic zeta values", arXiv:2505.23088 v1 (29 May
   2025), §6.** Closest new find for the *technique* "reduce the auxiliary rational function mod p":
   (6.11) "P(t) ≡ (t^{p−1} − 1)^n (mod pZ_p[t])", then (6.13)–(6.14) "h_k ≡ 0 (mod p) for … k ≢ 1 mod (p−1),
   h_{p^N(p−1)+1} ≡ 1 (mod p)", giving Lemma 6.2/6.3 an *exact* p-adic valuation of the p-adic linear form
   ("v_p(S_n) = (p+s)(n+1) − M_0 − 2 + s·v_p(n!) − N"). Differs: expansion at infinity of R_n(t/p) for one
   special family n = n(N), aim is non-vanishing of a p-adic form; no partial-fraction coefficients at levels
   a, b, no Lucas product, no denominators of real linear forms.
2. **Zudilin, thesis (Russian), arXiv:1312.6919, §1.1 "Арифметика простейших рациональных функций",
   Lemmas 1.1–1.4, pp. 24–27.** Lemma 1.3 (1.19): "ord_p R^{(j)}(−k) ⩾ −j + ⌊(k−b)/p⌋ − ⌊(k−a)/p⌋ − ⌊(a−b)/p⌋"
   for bricks R(a,b;t), primes p > √(a₀−b₀−1). Valuation lower bounds (arithmetic method), no congruence,
   no cancellation across k. Differs as Zudilin 2004/Lai 2024 do (see existing notes).
3. **Au, "Holonomic sequences arising from meromorphic modular forms", arXiv:2610.17240 (Oct 2026), §1.4,
   Cor. 2.6–2.7, pp. ~3, 17.** Congruences only for the coefficient of ζ(3) (integer sequence): "(1 − p³)a_{p^l}
   (t^n g) ≡ A_n (mod p^{3l})" for p > n, "A_{p−1} ≡ 256^{p−1} (mod p³)"; for B_n only the denominator type
   [1,…,n]³. No congruence for the rational part. Says such congruences are "not pursued".
4. **Krattenthaler–Rivoal, "On the integrality of the Taylor coefficients of mirror maps", arXiv:0709.1432**
   (grepped): Dwork-type congruences for B_N·(harmonic-number) sums (log second solution of a homogeneous
   equation, p-integral). Same harmonic-reduction ingredient; different object.
5. **Delaygue–Rivoal–Roques, arXiv:1309.5902** (grepped): Dwork formal congruences for hypergeometric Taylor
   coefficients; nothing on ζ(3), partial fractions or rational parts.
6. **Beukers–Vlasenko, Dwork crystals I (1903.11155), II (1907.10390); Mellit–Vlasenko 1306.5811** (grepped):
   Laurent-polynomial constant terms / expansion coefficients; no partial fractions, ζ(3), inhomogeneous or
   second-solution congruence.
7. **Lai–Sprang 2306.10393, Lai–Yu 1911.08458, Zudilin 1801.09895** (grepped for Lucas/congruence: none
   relevant; denominators via Zudilin's brick lemmas).
8. **Brown, "Irrationality proofs for zeta values, moduli spaces and dinner parties", arXiv:1412.6508**
   (grepped): denominators by bounds only, no congruences.
9. **KRZ, "Séries hypergéométriques basiques, q-analogues…", arXiv:math/0311033** (grepped): cyclotomic
   d_n(q) bound only; no q-Lucas argument found in the text layer.
10. Delaygue, "Arithmetic properties of Apéry-like numbers", Compositio 154 (2018), arXiv:1310.4131 — abstract
    (p-adic valuations and p-Lucas for factorial-ratio multisums; integer sequences only). Body not reread here
    (pass 2 grepped it).

## Not opened
Ball–Rivoal, Invent. Math. 146 (2001) (as before: HAL no file, homepage PDF unreadable); Gessel 1982;
Beukers JNT 25 (1987) "Another congruence…" (ScienceDirect); Beukers–Vlasenko Dwork crystals III (id not
found in time); Fischler–Sprang–Zudilin beyond existing note; Dupont; Osburn–Sahu–Straub; Chan–Cooper–Sica;
Zagier "Integral solutions of Apéry-like recurrence equations"; Russian-journal items on mathnet.ru (search
engine returned no mathnet hits for the Russian queries; mathnet not queried directly).

## Queries
Web: congruence mod p coefficients linear forms zeta values Lucas denominators very-well-poised √n<p≤n;
Lai Yu denominators Compositio; Russian «сравнения по модулю p коэффициенты линейных форм … простейшие
дроби»; «сравнения типа Люка числа Апери знаменатели»; Apéry b_n second sequence congruence p³ Lucas digit;
Apéry limit p-adic second sequence Beukers Vlasenko; Lucas-type congruence partial fraction coefficients
n = ap+b pH_{ap+b}; well-poised denominators p-adic one power of p symmetry t→−n−t; "coefficients of linear
forms" congruences Apéry numerators modulo p. arXiv API: abs:Apéry AND abs:Lucas / denominators / p-adic;
abs:"denominator conjecture"; abs:"well-poised" AND abs:congruence; abs:"linear forms" AND abs:"zeta values"
AND abs:"p-adic"; au:Krattenthaler AND au:Rivoal; au:Delaygue AND au:Rivoal.
