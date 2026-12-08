# Bachmann, "A q-recurrence for a finite Apéry limit" (arXiv 2026)

**Citation.** Henrik Bachmann, *A q-recurrence for a finite Apéry limit*, arXiv:2609.18271v1
(16 Sep 2026). OPENED (full PDF text; §1, §3 read).

Recurrence AESZ #28: 4n²(16n²−1)u_{n−1} − (65n⁴+130n³+105n²+40n+6)uₙ + (n+1)⁴u_{n+1} = 0, integer
solution A (1, 6, 126, …), rational solution C (0, 1, 173/8, …), lim Cₙ/Aₙ = ζ(3)/7 (Panzer).
Main Theorem (i), p. 2: for p ≥ 11, "A_{p−1} ≡ −3p (mod p²), C_{p−1} ≡ −(2p/21)B_{p−3} (mod p²)", hence
Tasaka's conjecture (C_{p−1}/A_{p−1})_p = (2/21)Z(3) in the ring A = ∏Z/p / ⊕Z/p ("finite Apéry limit").
§3.3, p. 11–12: "For u = A or u = C, the quantities u_{p−1}/p and p³u_p are p-integral"; Lemma 3.8
(reflection across the block [0, p−1], eq. (24)); then, from the Casoratian W_{p−1} = A_{p−1}C_p −
A_pC_{p−1} multiplied by p², "This gives p³C_p ≡ 1 (mod p)".

Overlap with (S)/(T): this is the closest found statement **about the rational second solution at
index p** of an Apéry-like recurrence: p³C_p ≡ 1 (mod p), proved from the recurrence + Casoratian
(the same ingredients as (T)). Differences: another recurrence (order-4 coefficients, ζ(3)/7), modulus p
(not p³), only index p (no m, no tower), aim is the finite limit at p−1. References there: K. Tasaka,
"FAN of recurrent sequences", talk, Hawaii, March 2026 (not opened); J. Sun, "Apéry-like sequences and
the poor man's adèle ring", in preparation (not available) — either may treat Apéry's own vₙ mod p.

## Pass 2 addendum (prior-art cycle 2, super-v pass 2, 2026-11-15)
Re-read in full by a second searcher (arXiv v1, dated "September 17, 2026"; also the author's homepage
version, dated "July 23, 2026", https://www.henrikbachmann.com/uploads/7/7/6/3/77634444/bachmann_qrecforfiniteaperylimit.pdf,
same §3 argument with lemma numbers shifted: Lemma 2.8/2.10 there = Lemma 3.6/3.8 in v1).
- The p³u_p argument is stated only for AESZ #28, not for a class: §3.3, p. 11: "For u = A or u = C, the
  quantities u_{p−1}/p and p³u_p are p-integral. To see this, notice that u_0, …, u_{p−1} are p-integral by
  Lemma 3.1, while Lemma 3.7 gives p | u_{p−2} and p | u_{p−1}. The recurrence at n = p − 1 reads
  p⁴u_p = P(p−1)u_{p−1} − a_{p−1}u_{p−2}." It uses features absent from Apéry's recurrence (a_n ≡ 0 mod p
  at the quarter index r, so that A_{p−1} ≡ 0 mod p; factor (n+1)⁴).
- p. 12: "Multiplying by p² and reducing modulo p gives −3 ≡ p²W_{p−1} ≡ (A_{p−1}/p)p³C_p − p³A_p
  (C_{p−1}/p) ≡ −3p³C_p (mod p) … This gives p³C_p ≡ 1 (mod p)."
- Apéry's own ζ(3) recurrence appears only as motivation (§1: "as in Apéry's proof of the irrationality of
  ζ(3) [A]"); no statement about Apéry's a_n, b_n, about indices pm (m > 1), or about moduli beyond p
  (for C_p) / p² (for C_{p−1}). No citing papers found (Semantic Scholar citations: empty, 2026-11-15).
