# Henningsen–Straub 2022, "Generalized Lucas congruences and linear p-schemes"

**Citation.** J. A. Henningsen and A. Straub, "Generalized Lucas congruences and linear p-schemes",
Adv. in Appl. Math. 141 (2022), Paper No. 102409, doi:10.1016/j.aam.2022.102409 (volume, article
number and DOI confirmed from the Crossref record); e-print arXiv:2111.08641v1 (16 Nov 2021, 19 pp.).
MR number not checked here. **Read** (Nov 15): the arXiv PDF, §§1–3 in full and the statement of
Theorem 4.1; the rest of §4 and §5 skimmed. An earlier, shorter note from the research loop is
`research/refs/henningsen-straub-2021.md` (supplementary `refs/henningsen-straub-2021.md`).

## The definitions, quoted (arXiv v1)

- p. 1, (1): "We say that a sequence A(n) satisfies the Lucas congruences modulo p if, for all
  n ∈ Z≥0, A(n) ≡ A(n0)A(n1)···A(nr) (mod p), where n = n0 + n1 p + ··· + nr p^r is the expansion of
  n in base p."
- pp. 1–2, (2): "given a sequence A : Z≥0 → Z, a linear p-scheme for A(n) (mod p^r) consists of
  states A0, A1, …, Am : Z≥0 → Z with A0(n) = A(n) such that, for all i ∈ {0, 1, …, m},
  k ∈ {0, 1, …, p − 1} and n ≥ 0, Ai(pn + k) ≡ Σ_{j=0}^m α^{(k)}_{i,j} Aj(n) (mod p^r) for some
  integers α^{(k)}_{i,j}." (Linear p-schemes are due to Rowland and Zeilberger.)
- p. 3, Proposition 1.3: "Suppose that A(0) = 1. Then the sequence A(n) satisfies the Lucas
  congruences (1) modulo p if and only if the values A(n) modulo p can be encoded by a linear
  p-scheme with a single state."
- p. 3: "one might say that a sequence satisfies an order k version of the Lucas congruences if its
  values modulo p can be encoded by a linear p-scheme with k states."
- Results: Theorem 1.4/2.1 (Lucas congruences for ct[P(x)^n], Newton polytope with the origin as only
  interior point); Theorem 4.1 (A(n) = ct[P(x,y)^n Q(x,y)], P supported on {−1,0,1}², Q = α + βx + γy
  + δxy: A(pn + k) ≡ B(n)A(k) + [k = p−1]Ã(n) (mod p)); Corollary 4.5 (order 2). All sequences are
  integer sequences. Apéry appears only in Example 2.5 (Gessel's Lucas congruence for u_n as a
  consequence of Corollary 2.2) and the background on sporadic sequences; nothing on v_n, on rational
  sequences or on ζ(3) approximations.

## Comparison with Proposition `lucas:thm` (report §15)

The proposition: for p^k ≤ n < p^{k+1}, k ≥ 1, n = ap + b, 0 ≤ b < p, p^{3k}v_n ≡ u_b · p^{3k−3}v_a
(mod p), with both sides p-integral.

- **Not an instance as it stands.** The definition is for maps Z≥0 → Z (residues mod p^r). The v_n
  are rational and not p-integral (ν_p(v_n) = −3k in general), so "v_n mod p" is undefined; the
  proposition needs the normalising factor p^{3k}, whose exponent depends on the number of base-p
  digits of n, and it relates two sequences (u and v). No theorem of the paper applies to v_n.
- **It becomes a two-state linear p-scheme after normalisation.** Let v̄_n be the residue mod p of
  p^{3k}v_n for p^k ≤ n < p^{k+1} (k ≥ 0; for n < p this is v_n, p-integral because d_n^3 v_n ∈ Z and
  p ∤ d_n), with v̄_0 = v_0 = 0, and let e_n = 1 for n = 0, e_n = 0 for n ≥ 1. Then
  - v̄(pn + b) ≡ u_b v̄(n) + v_b e(n),
  - e(pn + b) = [b = 0] e(n),
  for all n ≥ 0, 0 ≤ b < p, with initial values v̄(0) = 0, e(0) = 1; coefficients α^{(b)} = u_b, v_b
  (residues; v_b ∈ Z_(p) as b < p) and [b = 0]. For n ≥ 1 (so a := n ≥ 1, e(a) = 0) the first line is
  exactly the proposition for pa + b; for n = 0 it is the definition v̄_b = v_b. So the first
  congruence of the proposition (for all k ≥ 1) is *equivalent* to this scheme, given its integrality
  statement. In the paper's vocabulary v̄ satisfies an "order 2 version of the Lucas congruences".
  Two states are needed for p ≥ 5: a single state forces v̄(b) = α^{(b)}v̄(0) = 0 for b < p, but
  v̄_1 = v_1 = 6 ≢ 0. For p = 2, 3, v̄ ≡ 0 (consistent with Proposition `lucas:cons`(c)).
- Checked numerically: the scheme reproduces the residues of p^{3k}v_n computed exactly from Apéry's
  recurrence for all 1 ≤ n ≤ 1400 and p ∈ {2, 3, 5, 7, 11, 13}, no mismatch (script run from
  `compute/` with exact fractions, Nov 15).
- Shape: Theorem 4.1's congruence A(pn + k) ≡ B(n)A(k) + … has the factor depending on the high part n
  from the sequence B; in the scheme above the factor u_b depends on the low digit. Theorem 4.1 does not
  cover v̄ (not given as an integer constant term of that form, as far as we know).

## In the report

§18.1 (third-search paragraph), after the sentence on the Lucas property of ABD and Delaygue: the
definition of a linear p-scheme, what the paper proves, and the two-state scheme for v̄ with the
statement that the normalisation depends on the number of digits. Bibliography key `HenningsenStraub`
(no dagger: read in the arXiv version).
