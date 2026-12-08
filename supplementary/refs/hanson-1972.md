# Hanson 1972: lcm(1,...,n) < 3^n

**Citation.** Denis Hanson, "On the product of the primes", *Canadian Mathematical Bulletin* 15 (1)
(1972), 33–37. DOI 10.4153/CMB-1972-007-7. Received 12 Feb 1971, revised 16 Mar 1971.

**Status: CITED, OPENED (full text).** I read the scanned PDF from Cambridge Core
(https://www.cambridge.org/core/services/aop-cambridge-core/content/view/EBCBB4096EBC2A145C743C4C0E123E69/S0008439500060835a.pdf/div-class-title-on-the-product-of-the-primes-div.pdf),
rendering all five pages as images. The bibliographic data were also checked against the Mathdoc record
https://geodesic.mathdoc.fr/articles/10.4153/CMB-1972-007-7/ (opened).

## The exact statement (p. 33)

> THEOREM 1. *Let B(n) denote the least common multiple of the integers 1, 2, ..., n. Then B(n) < 3ⁿ.*

- It is stated for **lcm(1..n)**, not for the product of the primes. Hanson writes A(n) = ∏_{p≤n} p
  for the product of the primes, Θ(n) = Σ_{p≤n} log p and Ψ(n) = Σ_{p^α≤n} log p, and remarks right
  after the theorem that B(n) = ∏_{p^α ≤ n} p, so log B(n) = Ψ(n).
- The inequality is **strict**. The theorem states **no range restriction**, so it holds for every positive
  integer n (B(1) = 1 < 3).
- **How it is proved (p. 36, end of §2).** The proof is elementary: it uses a multinomial coefficient
  C(n) = n!/([n/a₁]![n/a₂]!⋯) with a₁ = 2, a_{i+1} = a₁⋯a_i + 1 (Sylvester's sequence), together
  with Lemmas 1–4. But it gives the bound only for large n. Verbatim: "A check of tables reveals
  C(n) < 3ⁿ for n > 1300 and a check of tables of Ψ(n), such as those of Appel and Rosser [1], for
  n ≤ 1300 concludes the proof of Theorem 1." **So "elementary" means elementary for n > 1300 plus a
  finite table check for n ≤ 1300.** The text should say this if it calls the bound "elementary".
- In the introduction (p. 33) Hanson quotes A(n) < 4ⁿ (Erdős and Kalmár, via Hardy–Wright Ch. XXII),
  A(n) < (3.37)ⁿ (Moser 1959), A(n) < (3.05)ⁿ (Selfridge, unpublished), and Θ(n) < 1.01624n
  (Rosser–Schoenfeld [4], 1962, "considerably deeper").
- Bibliography (p. 37): [1] Appel and Rosser, *Tables for estimating functions of primes*, Comm. Research
  Div. Technical No. 4, Princeton (Sept. 1961); [2] Hardy and Wright, 4th ed., 1959; [3] L. Moser, Canad.
  Math. Bull. 2 (1959), 119–121; [4] Rosser and Schoenfeld, Illinois J. Math. 6 (1962), 64–94.

## Fallback: an explicit bound ψ(x) < c·x

- **Rosser–Schoenfeld 1962.** J. B. Rosser and L. Schoenfeld, "Approximate formulas for some functions
  of prime numbers", *Illinois J. Math.* 6 (1962), 64–94 (DOI 10.1215/ijm/1255631807).
  **NOT OPENED**: Project Euclid returned an empty page. Secondary source opened: the Metamath
  entry ax-ros335 (https://us.metamath.org/mpeuni/ax-ros335.html) states, as an axiom, "Theorem 12. of
  Rosser Schoenfeld p. 71": ψ(x) < 1.03883·x for every real x > 0. The citation details (journal,
  volume, pages) are confirmed by Hanson's bibliography [4] (opened).
- **Second secondary source (opened):** van der Poorten, Math. Intelligencer 1 (1979), p. 198, footnote 5,
  says "ψ(n)/n ≤ 1.03883 (with maximum at n = 113)" and cites J. Barkley Rosser and Lowell Schoenfeld,
  *Math. Comp.* 29 (1975), 243–269 (the 1975 paper, not opened).
- **Consequence.** lcm(1..n) = e^{ψ(n)} < e^{1.03883n} < 2.83ⁿ. Since 1.03883 < log 3 = 1.0986 <
  log 3.23 = 1.1725, either source gives what the proof needs (it needs lcm(1..n) < 3.23ⁿ; 4ⁿ is not
  enough). Hanson's bound is the one with an elementary proof.

## How other proofs handle this step (opened, for comparison)

- Zudilin, arXiv:math/0202159, p. 6: "using a trivial bound Dₙ < 3ⁿ". He gives no citation and no proof.
- Nesterenko 1996, p. 871: Dₙ < e^{(1+ε)n} for large n (the prime number theorem), and e³(√2−1)⁴ < 1.
- Apéry 1979, pp. 12–13: "D'après un résultat classique sur le p.p.c.m. des n premiers entiers";
  μ = e³ for ζ(3).
