# Kimoto, "Higher Apéry-like numbers arising from special values of the spectral zeta function for the non-commutative harmonic oscillator" — and Kimoto–Wakayama 2006

Citation (opened): Kazufumi Kimoto, *Higher Apéry-like numbers arising from special values of the
spectral zeta function for the non-commutative harmonic oscillator*, arXiv:0901.0658v2 (20 Jan 2009)
(running head "K. Kimoto"; journal version not checked). Full text extracted and read in §§2.3, 3, 7.3, 8.

Also opened: K. Kimoto and M. Wakayama, *Apéry-like numbers arising from special values
of spectral zeta functions for non-commutative harmonic oscillators*, Kyushu J. Math. 60 (2006)
383–404; arXiv:math/0603700 (30 Mar 2006). §6 read. Convention (p. 11): x ≡ y (mod r) for rationals
means x − y = r·n/d with gcd(d, r) = 1. Prop. 6.1 / eq. (6.1), p. 11: Lucas congruence
J̃_2(n) ≡ ∏ J̃_2(n_j) (mod p), proved from C(ap+b, cp+d) ≡ C(a,c)C(b,d) and 2^{-p} ≡ 2^{-1}.
**Theorem 6.2, p. 12, eq. (6.6): "J̃_3(p^r)p^{3r} ≡ J̃_3(p^{r−1})p^{3(r−1)} (mod p^r)"** for odd p, r ∈ N,
presented as an analogue of A_{mp^n−1} ≡ A_{mp^{n−1}−1} (mod p^n); proof via binomial congruences
(6.7)–(6.12) applied to the explicit double sum J̃_3(p^r)p^{3r} = −2 Σ_k (−1)^k C(−1/2,k)^2 C(p^r,k) Σ_{j<k}
p^{3r}/((2j+1)^3 C(−1/2,j)^2) (as extracted; check against the PDF). No Lucas congruence for J̃_3 with
general digits; nothing on Apéry's own B_3/v_n (grep for "B3", "B_3": no hit). Follow-ups cited in the
2009 paper: Conjectures 8.6, 8.8 (Kimoto–Osburn), 8.10 — all for J̃_2.

Relevant passages:
- §2.2, p. 3: Apéry's ζ(3) pair A_3(n), B_3(n) (B_3(0)=0, B_3(1)=6) with L_3A_3 = 0, "L_3 B_3(t) = 5",
  L_3R_3 = −5, R_3 = A_3ζ(3) − B_3 — i.e. our u_n, v_n and the inhomogeneous equation.
- §2.3, p. 3, Prop. 2.1: Lucas congruences mod p for A_2(n) and A_3(n) (integer sequences only). No
  congruence for B_3(n) is stated.
- §3.1, p. 4: J_2, J_3 satisfy 4n^2J(n) − (8n^2−8n+3)J(n−1) + 4(n−1)^2J(n−2) = 0, resp. = 2^n(n−1)!/(2n−1)!!
  (inhomogeneous), J_3(0) = 7ζ(3), J_3(1) = (21/4)ζ(3) + 1/2.
- §7.3, Prop. 7.5, p. 19: J_k(n) = Σ_m ζ(k−2m, 1/2) J̃_{2m+2}(n) + ((1−(−1)^k)/2) J̃_k(n): J̃_3(n) is the
  **rational part** of a linear form in ζ(3) (the ζ(3,1/2)-coefficient is the integer-like J̃_2(n)).
- §8.1, p. 21–22, **Proposition 8.2 ([11, Theorem 6.2])**: "For any odd prime p and positive integers
  m, r, the congruence relation J̃_2(mp^r) ≡ J̃_2(mp^{r−1}) (mod p^r), J̃_3(p^r)p^{3r} ≡ J̃_3(p^{r−1})p^{3(r−1)}
  (mod p^r) holds." Prop. 8.1: Lucas congruence mod p for J̃_2. §8 end (line ~1659): conjectural
  congruences for normalized higher Apéry-like numbers (not read in detail).

Overlap with p^3 v_{ap+b} ≡ u_b v_a (mod p): **closest published analogue found.** A p^3-weighted
congruence for the rational part of a ζ(3)-linear form, of the same shape as the special case
b = 0, a = p^{r−1} iterated (p^{3r}v_{p^r} ≡ p^{3(r−1)}v_{p^{r−1}}). Differences: (i) different family
(NCHO spectral zeta, Heun-type second-order recurrence, not Apéry's); (ii) only n = p^r, no digit b,
no factor u_b, no general Lucas product; (iii) the modulus there is p^r (Dwork-type), here only p.
