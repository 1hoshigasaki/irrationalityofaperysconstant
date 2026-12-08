# Prior-art search, cycle 1: Lucas congruence for Apéry's second sequence v_n (pass 1)

Searcher: prior-art subagent, 2026-11-14, 22:45–22:59 PST (budget 30 min).

## Statement searched
For p prime, n = ap + b, 0 ≤ b < p, 1 ≤ a < p:  p^3 v_{ap+b} ≡ u_b v_a (mod p) in Z_(p)
(COMPUTED by the loop, 15210 cases; not proved). Variants: several digits; two-index U(n,m)/V(n,m);
p^3 v_p ≡ 6; consequence: v_p(v_n) = −3 iff p ∤ u_b·num(v_a) for √n < p ≤ n (exact denominator);
proof route: Lucas congruence for ρ_n(t) = (1−t)_n/(t)_{n+1} at the function level plus
p^s H^{(s)}_{cp+d} ≡ H^{(s)}_c.

## Verdict
**Not found in the sources checked.** No opened source states a Lucas-type (or any mod p) congruence
for v_n (in any normalisation: v_n, d_n^3 v_n, A059415 numerators), nor the exact p-adic valuation of
v_n for √n < p ≤ n, nor the ζ(2) analogue, nor the function-level congruence for ρ_n. This is not
proof of novelty: Gessel 1982 (the most likely place) could not be opened, and MathSciNet/zbMATH and
MathOverflow (blocked to the search tool) were not reachable.

Nearest known results (what differs) — the three closest are 1, 3 and 2:
1. **Gessel 1982 / Straub 2023 / RYK 2021**: Lucas congruence u_{ap+b} ≡ u_a u_b (mod p) and its mod p^2
   extension u_{d+pn} ≡ (u_d + pn u'_d) u_n with the *derivative* sequence
   u'_n = 2Σ C(n,k)^2C(n+k,k)^2(H_{n+k} − H_{n−k}) ("As recorded by Gessel [Ges82]", Straub 2023,
   Example 4.2, p. 10–11; RYK Theorem 8, p. 10). u'_n is the coefficient sequence of the logarithmic
   second solution of the *homogeneous* Picard–Fuchs equation (Straub Remark 4.3), not v_n (which
   belongs to the inhomogeneous equation and carries ζ(3)). Difference: the companion sequence, the
   factor p^3, and the fact that v_n is not p-integral. The RYK/Gessel proof (substitute d+pn in the
   recurrence and induct on the digit using r_0(d) = d^3 ≢ 0) is the obvious alternative proof
   method for the v_n statement — a referee will expect it to be mentioned.
2. **Arithmetic method for denominators (Chudnovsky, Rukhadze, Hata, Rhin–Viola; Zudilin 2002 §5,
   eq. (5.6), Lemma 10, p. 17)**: extra p-divisibility of d_n^3·(coefficients) for √n < p as a
   function φ(n/p) of the fractional part of n/p. Difference: it gives lower bounds on the saving from
   a permutation group (trivial for Apéry's symmetric parameters, my reading), not an exact
   valuation, and not a criterion depending on u_b mod p and v_a mod p.
3. **Kimoto–Wakayama, Kyushu J. Math. 60 (2006) 383–404 (arXiv:math/0603700, opened), Theorem 6.2,
   eq. (6.6), p. 12; restated as Prop. 8.2 in Kimoto, arXiv:0901.0658, p. 21–22** (`kimoto-2009-higher-apery-like.md`): "J̃_3(p^r)p^{3r} ≡
   J̃_3(p^{r−1})p^{3(r−1)} (mod p^r)" for the *rational part* J̃_3 of the linear forms
   J_3(n) = ζ(3,1/2)J̃_2(n) + J̃_3(n) attached to the non-commutative harmonic oscillator (Prop. 7.5).
   This is the closest published analogue: a p^3-weighted congruence for the rational part of a
   ζ(3) linear form. Differences: another family (Heun-type second-order recurrence), only n = p^r
   (no digit b, no factor u_b, no Lucas product), modulus p^r. The same paper lists the Lucas
   congruence for Apéry's A_3 (Prop. 2.1) next to B_3 and states none for B_3. KW 2006 also has the
   Lucas congruence mod p for J̃_2 (eq. (6.1), p. 11) but none for J̃_3.
4. **Adamczewski–Bell–Delaygue (arXiv:1603.04187; journal Ann. Sci. ENS from memory (m), not checked)**: general p-Lucas property
   f(z) ≡ A(z) f(z^p) mod pZ_(p)[[z]] (p. ~5, def. lines 505–521; line 1261) for series with
   Z_(p)-coefficients. The v_n statement is the twisted form p^3 V(z) ≡ U_{<p}(z)·V(z^p) mod p (for
   digits a < p), with V not p-integral — outside their definition.

## Sources
Opened and searched (notes in this directory): OEIS A059415, A059416, A257045, A005259
(`oeis-A059415-A059416-A257045.md`); Straub arXiv:2301.12248 (`straub-2023-gessel-lucas.md`);
Rowland–Yassawi–Krattenthaler arXiv:2005.04801 (`ryk-2020-lucas-p2.md`); Beukers, Irrationality of
some p-adic L-values, arXiv:math/0603277 (`beukers-2008-padic-L.md`); Beukers, Consequences of Apéry's
work on ζ(3), 2003 notes (`beukers-2003-caen.md`); Zagier, Arithmetic and topology of differential
equations, ECM 2016 (`zagier-2018-arith-topology.md`); Zudilin arXiv:math/0206176 §5
(`zudilin-2002-arith-linear-forms.md`); Kimoto arXiv:0901.0658 §§2,3,7.3,8
(`kimoto-2009-higher-apery-like.md`). Grepped only (no overlap): Malik–Straub arXiv:1508.00297;
Henningsen–Straub arXiv:2111.08641 (linear p-schemes, integer sequences only); Gorodetsky
arXiv:2102.11839; Rowland–Yassawi arXiv:1310.8635; Beukers arXiv:2403.03301 (supercongruences via
modular forms); Beukers–Vlasenko arXiv:2302.09603 (Frobenius structure, p-adic zeta values — homogeneous
equation only); Caruso–Fürnsinn–Vargas-Montoya–Zudilin, Galois groups of Apéry-like series mod p;
Adamczewski–Bell–Delaygue arXiv:1603.04187. Abstract only: Bortolotto–Oliveira arXiv:2605.00673
(2026, modular forms and ζ(3) approximations; abstract has no congruences); Hessami Pilehrood
arXiv:1108.1893 (p-analogues of Apéry series; different object).
Not opened: Gessel 1982 (JNT 14, 362–368; ScienceDirect 403, no free copy); Chowla–Cowles–Cowles
1980; Beukers 1985, 1987 (JNT); Calegari 2005; Delaygue Compositio 2018; Zagier "Integral solutions of
Apéry-like recurrence equations"; Osburn–Sahu–Straub; Apéry-limit papers (Almkvist–van
Straten–Zudilin, Yang); Krattenthaler–Rivoal memoir (another note in this directory may cover it);
preprints.org 202607.0075 ("Eventual p^4-divisibility ... Apéry-type numerator family", 2026 — from the
search snippet it concerns OEIS A357513 sums u_m(p−1), not v_n; not opened); MathOverflow (search
tool blocked).

## Queries run (web search)
Lucas congruence "second solution" Apéry recurrence numerators; Gessel 1982 Lucas property (+ pdf,
core.ac.uk, theorem statements); denominator of Apéry approximations p-adic valuation √n<p≤n;
congruences b_n second sequence p-integral "b_{pn}"; Lucas congruence rational function partial
fractions p^s H^{(s)}_{cp+d}; Lucas ζ(2) numerators p^2 second solution; denominators of b_n much
smaller than lcm^3; p-adic Apéry limits Frobenius inhomogeneous; Lucas property inhomogeneous
generating function F(t^p); Lucas linear forms zeta values; Lucas-type harmonic numbers H_{np+k};
exact/reduced denominator Apéry approximants Krattenthaler–Rivoal–Zudilin; math.stackexchange
denominators of b_n; Zagier survey pdf.

## What a second pass should cover
0. Papers citing Kimoto–Wakayama 2006 for congruences of the rational part J̃_3 (e.g. Liu, "A
   supercongruence relation among Apéry-like numbers", Colloq. Math. 163), and follow-ups: Long–Osburn–Swisher "On a conjecture of Kimoto and
   Wakayama" (PAMS 2016), Kimoto–Wakayama "Elliptic curves arising from the spectral zeta function";
   any paper citing them for congruences of "rational parts" / "normalized Apéry-like numbers".
1. Obtain Gessel 1982 (library/interlibrary, or Gessel's homepage) and read every section; check
   whether Theorem 3/4 or a remark treats Apéry's b_n.
2. Chowla–Cowles–Cowles JNT 12 (1980) and Beukers JNT 1985/1987 full texts; Cowles' other papers.
3. MathOverflow directly (fetch tool, not search): "denominator Apéry", "Apéry numbers b_n mod p".
4. Zagier "Integral solutions of Apéry-like recurrence equations" and Almkvist–van Straten–Zudilin
   "Apéry limits of differential equations of order 4 and 5" — any p-adic statement on the second
   solution; Beukers–Vlasenko Dwork crystals I–III for "inhomogeneous"/"non-homogeneous".
5. Z.-W. Sun's and Z.-H. Sun's conjecture lists (arXiv:1302.5299, 2409.06544) for congruences on
   v_n or d_n^3 v_n; Tauraso's p-analogues of Apéry series.
6. Lucas-type theorems for binomial coefficients with polynomial/rational argument (C(x,n) mod p as
   polynomials, Granville's survey "Arithmetic properties of binomial coefficients") for the
   function-level congruence of ρ_n.
7. Chinese-language and Russian-language literature on "Apéry numbers of the second kind".
