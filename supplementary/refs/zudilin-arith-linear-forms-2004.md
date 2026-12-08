# Zudilin, "Arithmetic of linear forms involving odd zeta values"

**Citation.** W. Zudilin, "Arithmetic of linear forms involving odd zeta values", J. Théor. Nombres
Bordeaux 16 (2004), no. 1, 251–291; e-print arXiv:math/0206176 (v1, 18 Jun 2002; "E-print
math.NT/0206176, August 2001" on its title page). The JTNB first page (p. 251) was seen in a
10-page PDF from jtnb.centre-mersenne.org (10.5802/jtnb.447); the full text read is arXiv v1.

**Status: OPENED** (https://arxiv.org/pdf/math/0206176v1, 42 pp., text layer). Page numbers are the
arXiv v1 printed pages.

## On Ball's series (§4, pp. 11–12), verbatim

> Ball's sequence of rational approximations to ζ(3) mentioned in Introduction corresponds to the
> choice h0 = 3n + 2, h1 = h2 = h3 = h4 = h5 = n + 1: [(4.3)] (see [Ri3], Section 1.2). Using
> arguments of Section 2 (see also Section 7 below) one can show that Dn · A′n ∈ ℤ and Dn⁴ · B′n ∈ ℤ,
> which is far from proving the irrationality of ζ(3) since multiplication of (4.3) by Dn⁴ leads us
> to linear forms with integral coefficients that do not tend to 0 as n → ∞. Rivoal [Ri3], Section
> 5.1, has discovered the coincidence of Ball's (4.3) and Apéry's (2.17) sequences with the use of
> Zeilberger's Ekhad program; the same result immediately follows from Bailey's identity. Therefore,
> one can multiply (4.3) by Dn³ only to obtain linear forms with integral coefficients!

## Large-prime p-adic bounds for partial-fraction coefficients (§7–§8, pp. 27–33)

- Lemmas 15–16: Dⱼ-denominators of derivatives of "elementary bricks" R(a,b;t) (7.3) (credited to
  Nesterenko). P. 27: "Lemmas 15 and 16 give a particular (but quite important) information on the
  p-adic valuation [...] with a help of the formula ordₚ D_N = 1 for any integer N and any prime p
  in the interval √N < p ≤ N."
- **Lemma 17 (7.4) and Lemma 18 (7.7)**, for primes p > √(a₀−b₀−1): lower bounds
  ordₚ R^{(j)}(−k) ≥ −j + ⌊(k−b)/p⌋ − ⌊(k−a)/p⌋ − ⌊(a−b)/p⌋ (and the analogue for (R(t)(t+k))^{(j)}),
  i.e. the valuation of each Taylor coefficient at −k is controlled by the base-p digits of k.
- **Lemma 19 (p. 31)**: for the (well-poised, not very-well-poised) series F(h) of (8.6), with
  Φ = ∏_{√h₀ < p ≤ m_{q−r}} p^{νₚ}, νₚ = min_k ν_{k,p} (8.8)–(8.9) (sums of floor functions),
  D^r_{m1}D_{m2}⋯D_{m_{q−r}} Φ^{−1} F(h) ∈ ℤζ(q−2)+⋯+ℤζ(r+2)+ℤ. Proof, p. 32: (8.11)
  "ordₚ B_{jk} ≥ −(q − j) + ν_{k,p} [...] for any prime p > √h₀", hence "ordₚ Aⱼ ≥ −(q − j − 1) + νₚ".
  The odd/even vanishing comes from "B_{jk} = (−1)^j B_{j,h₀−k}" (p. 33).
  This is a **termwise** bound: it gains at p only when **every** coefficient is divisible by p.
- §9 (p. 37), (9.2)–(9.3): the very-well-poised version with the factor (h₀+2t), denominators
  D^r_{m1}D_{m2}⋯D_{m_{q−r}}; "Lemmas 17, 18 allow us to exclude extra primes appearing in
  coefficients of linear forms (9.3)." Then, verbatim: "In spite of the natural arithmetic (9.3) of
  the linear forms (9.2), Ball's example (4.3) supplemented with direct calculations for small values
  of h0, h1, ..., hq and Rivoal's conjecture [Ri3], Section 5.1, enables us to suggest the following.
  Conjecture. There holds the inclusion D^r_{m1} D_{m2} ⋯ D_{m_{q−r−1}} · F(h) ∈ ℤζ(q−2) + ⋯ + ℤ".
  And: "If this conjecture is true, cancellation of extra primes with the help of Lemmas 17, 18
  becomes almost useless".
- §5 (pp. 16–18), Lemma 10: the Φₙ factor (5.6) from the permutation group (Rhin–Viola), primes
  √(m₀n) < p ≤ m₃n, valuation ordₚ N! = ⌊N/p⌋ for p > √N; asymptotics by the
  "Chudnovsky–Rukhadze–Hata" scheme (Lemma 11).

## What this means for the thread (my computation, not in the paper)

For Ball's parameters (r = 1, q = 5, h₀ = 3n+2, hⱼ = n+1) I evaluated νₚ of (8.9) (script
/tmp/pa-ball-scripts/nu.py, n ≤ 199, 3690 pairs): νₚ > 0 exactly when 3b ≥ 2p − 1 (b = n mod p),
i.e. roughly {n/p} ≥ 2/3; in the thread's notation ν_{k,p} is vₚ of C(b+d,b)C(2b−d,b), the binomial
part of C_d. A termwise bound à la Lemmas 17–19, carried over to Ball's very-well-poised function as
§9 indicates, would give Dₙ⁴Φₙ^{−1} as a denominator with log Φₙ/n → ψ(1) − ψ(2/3) ≈ 0.741, and
e^{4−0.741}(√2−1)⁴ ≈ 0.766 < 1. **So a weaker large-prime saving, enough for irrationality from Ball's
series, appears to be routine from Zudilin's Lemmas 17–18 plus the CRH scheme; I did not find it
stated anywhere.** The thread's congruence goes further: it identifies the residue C_d·B_{s,c} and
uses Σ_d C_d = 0, which saves one power at every prime in (√(2n), n], not only where all C_d ≡ 0.
This calculation is mine and unchecked; a proof-checker should confirm it before it is used.

## Second pass (prior-art cycle 1, ball-series pass 2), Nov 14 2026, about 22:55 PST

Re-opened https://arxiv.org/pdf/math/0206176v1 (text layer). Exact statements:

- **Lemma 17** (p. 27): "Let a, b, a0, b0 be integers, b0 ≤ b < a ≤ a0, and let R(t) = R(a, b; t) be
  defined by (7.3). Then for any integer k, b0 ≤ k < a0, any prime p > √(a0 − b0 − 1), and any
  non-negative integer j there hold the estimates ordₚ R^{(j)}(−k) ≥ −j + ⌊(a−1−k)/p⌋ − ⌊(b−1−k)/p⌋
  − ⌊(a−b)/p⌋ = −j + ⌊(k−b)/p⌋ − ⌊(k−a)/p⌋ − ⌊(a−b)/p⌋. (7.4)"
- **Lemma 18** (p. 28): same for a0 ≤ a < b ≤ b0, p > √(b0 − a0 − 1):
  "ordₚ (R(t)(t + k))^{(j)}|_{t=−k} ≥ −j + ⌊(b−a−1)/p⌋ − ⌊(k−a)/p⌋ − ⌊(b−1−k)/p⌋. (7.7)"
- **(8.8)–(8.9)** (p. 31): Φ = Φ(h) := ∏_{√h0 < p ≤ m_{q−r}} p^{νₚ}, νₚ := min_{h_{r+1} ≤ k ≤ h0−h_{r+1}} ν_{k,p},
  ν_{k,p} a sum of floor functions. For Ball's parameters (h0 = 3n+2, h1 = … = h5 = n+1, r = 1, q = 5)
  m0 = m_{q−r} = n, so Φ runs over **√(3n+2) < p ≤ n only**.
- **Lemma 19** (p. 31): "The quantity (8.6) is a linear form in 1, ζ(r+2), …, ζ(q−2) with rational
  coefficients; moreover, D^r_{m1} D_{m2} ⋯ D_{m_{q−r}} · Φ^{−1} · F(h) ∈ ℤζ(q−2) + ⋯ + ℤζ(r+2) + ℤ."
  Proof (pp. 31–32): Leibniz rule + Lemmas 15–18 for each B_{jk}, then (8.11) "ordₚ Aⱼ ≥ −(q−j−1) +
  νₚ". Purely coefficient-by-coefficient.

### Correction of the first pass's computation (job 1)

Script `zeta3/research/work/ball-series/prior2/zudilin_gain.py` (+ `.out`), n = 2..50, 278 pairs
(n, p), √(2n) < p ≤ n; and `termwise2.py` (+ `.out`), n = 2..40, 176 pairs:

1. νₚ > 0 exactly when 3b ≥ 2p − 1 (b = n mod p): 0 mismatches in 251 pairs with p > √(3n+2). This
   confirms the first pass's characterisation.
2. The **exact** minimum over all (s, j) of vₚ(Dₙ^{4−s}A_{s,j}) is positive in the same cases plus the
   density-zero boundary cases b = 0 and (3b = 2p − 2, b even) (where the only surviving C_d has
   b − 2d = 0); it never exceeds 1. The best gain from **any** summand-by-summand bound on
   U = Σ A_{3,j}, V = Σ A_{s,j}H_j^{(s)} (harmonic valuations included) is positive in 63 of 176 pairs;
   the true gain min(vₚ(Uₙ)+1, vₚ(Vₙ)+4) is ≥ 1 in **176 of 176**.
3. **The constant was wrong.** The first pass wrote log Φₙ/n → ψ(1) − ψ(2/3) ≈ 0.741. That sum
   Σ_{k≥0}(1/(k+2/3) − 1/(k+1)) includes the k = 0 term 1/(2/3) − 1 = 1/2, which counts the primes in
   (n, 3n/2]; these do not divide Dₙ and are not in Φ (p ≤ m_{q−r} = n). Correct value:
   log Φₙ/n → ψ(1) − ψ(2/3) − 1/2 = 0.24102. Numerical check: (1/N)Σ_{√N<p≤N, {N/p}≥2/3} log p =
   0.2409 (N = 10⁵), 0.2403 (N = 10⁶). Then e^{4−0.2410}(√2−1)⁴ = **1.263 > 1**: the termwise gain does
   **not** give irrationality from Ball's series. (Needed: log Φₙ/n > 4 + 4 log(√2−1) = 0.4745.)
   With the thread's saving (one power at every p in (√(2n), n]): e³(√2−1)⁴ = 0.591 < 1.

Consequence: the first pass's sentence "a weaker large-prime saving that is already enough for
irrationality from Ball's series looks routine from Zudilin 2004" is false. Zudilin's own words agree:
p. 11 "far from proving the irrationality of ζ(3)"; §9 "If this conjecture is true, cancellation of
extra primes with the help of Lemmas 17, 18 becomes almost useless".
- Also verbatim, pp. 2–3: "In [FN], p. 126, a problem of finding an 'elementary' proof of the
  irrationality of ζ(3) is stated [...] Trying to solve this problem, K. Ball puts forward a well-poised
  hypergeometric series, which produces linear forms in 1 and ζ(3) only and can be evaluated by
  elementary means; however, its 'obvious' arithmetic does not allow one to prove the irrationality
  of ζ(3)." ([FN] = Fel'dman–Nesterenko, Number Theory IV, Encyclopaedia Math. Sci. 44 — per
  Zudilin's bibliography, not opened.) And p. 11: the coincidence with Apéry "immediately follows from
  Bailey's identity" (§4, Proposition 2): the known non-elementary route to Dₙ³ via the group/Bailey.
