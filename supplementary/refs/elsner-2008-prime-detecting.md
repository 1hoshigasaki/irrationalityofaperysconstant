# Elsner 2008, prime-detecting sequences from Apéry's recurrences

**Citation.** C. Elsner, "On Prime-Detecting Sequences From Apéry's Recurrence Formulae for ζ(3) and ζ(2)",
J. Integer Sequences 11 (2008), Article 08.5.1. https://cs.uwaterloo.ca/journals/JIS/VOL11/Elsner/elsner7.pdf
**Status: OPENED** (15-page PDF, text layer; §1 theorems, §2 proof at primes, §4 read).

## Statements (verbatim up to typography)
- **Theorem 3** (p. 4): a, b positive integers, 5a ≠ b; d_0 = a, d_1 = b, d_n = T(n)d_{n−1} − U(n)d_{n−2} with
  T(x) = 34(x−1)³+51(x−1)²+27(x−1)+5, U(x) = (x−1)⁶. "Then for all integers n ∈ N we have d_n ≢ 0 (mod n)
  ⇔ n ∈ P \ {p_1,…,p_s}, and for p ∈ P, d_p ≡ 5a − b (mod p). Moreover, d_n = n!³ Σ_k C(n,k)²C(n+k,k)²
  (a + (b−5a)/6 · c_{n,k}) (n ≥ 0)", with c_{n,k} Apéry's (3), so d_n = n!³(a·a_n + (b−5a)/6 · b_n).
- **Theorem 4** (p. 5): the same for Apéry's ζ(2) recurrence, d_p ≡ b − 3a (mod p), d_n = n!²(a a′_n +
  (b−3a)/5 · b′_n).
- **Theorem 5** (p. 5–6): the same for the log 2 recurrence (n+1)X_{n+1} − 3(2n+1)X_n + nX_{n−1} = 0,
  a″_n = Σ C(n,k)C(n+k,k) (central Delannoy), b″_n = Σ C(n,k)C(n+k,k)c_k, c_k = Σ_{m≤k}(−1)^{m−1}/m;
  d_p ≡ 3a − b (mod p), d_n = n!(a a″_n + (b−3a)/2 · b″_n).
- Proof at primes (§2, Case 2, pp. 8–10): termwise reduction mod p with Lucas-type facts (22)–(25)
  ("C(p,k) ≢ 0 ⇔ k ∈ {0,p}", "C(p+k,k) ≡ 1 for k ≤ p−1", "C(2p,p) ≡ 2"), e.g. (26):
  "S_1 = 2(b−5a)p!³ Σ C(p,k)²C(p+k,k)² /p³ … ≡ −2(b−5a)(1+4) ≡ 10(5a−b) (mod p)".
- §4 item 3: (n!)^s Σ_{m≤n} a_m/m^s ≡ (−1)^s a_n (mod n) for n prime (Wilson) — the mechanism.

## Overlap with (G) of `work/lucas-forms` (and with cycle 1's p³v_{ap+b} ≡ u_b v_a)
Taking n = p in Theorem 3: p!³a_p ≡ 0 and p!³ = (p−1)!³p³ ≡ −p³ (mod p) give −((b−5a)/6)·p³b_p ≡ 5a − b,
i.e. **p³b_p ≡ 6 = a_0·b_1 (mod p)** — exactly the case (a, b) = (1, 0) (one digit, n = p) of the Apéry
congruence p³v_{ap+b} ≡ u_b v_a. Likewise Theorem 5 gives p·b″_p ≡ 2 = D_0·w_1 (log 2) and Theorem 4 the
ζ(2) analogue. Not in Elsner: general n = ap+b (b ≠ 0 or a ≥ 2), the coefficientwise lemma for R_n, the
ζ-coefficients, the general block family, the vanishing top sum S(b) and any denominator saving.
