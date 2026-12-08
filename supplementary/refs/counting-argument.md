# Sources for the counting remark ("why a recurrence of order two had to exist") and its credits

This note checks a draft remark and five credits attached to it. For each source: the exact citation,
whether it was opened, quotations with page or equation numbers, and a corrected credit. The
mathematics of the remark was checked by an exact sympy computation (COMPUTED, n = 1..5; §6).

---

## 1. Mingarelli, arXiv:math/0608577 (OPENED, full text, v2, 22 pp.)

**Citation.** Angelo B. Mingarelli, *Principal solutions of recurrence relations and irrationality
questions in number theory*, arXiv:math/0608577 [math.NT]; v1 23 Aug 2006, v2 27 Mar 2008 ("Revision of
previous versions"). No journal reference on the arXiv page (not checked elsewhere).
https://arxiv.org/abs/math/0608577

**What it says.**

- Self-adjoint form, p. 3, Lemma 2.1 and eq. (4): "cₙ yₙ₊₁ + cₙ₋₁ yₙ₋₁ − bₙ yₙ = 0, n ∈ ℕ" (4), with the
  Wronskian (Casoratian) identity "Aₙ₋₁Bₙ − AₙBₙ₋₁ = α/cₙ₋₁" (5) and, after dividing by AₙAₙ₋₁ and
  summing, lim Bₙ/Aₙ = B₀/A₀ + α Σₙ≥₁ 1/(cₙ₋₁AₙAₙ₋₁) (2), "where α = c₀(A₀B₁ − A₁B₀)".
- p. 11, before Theorem 3.2: a general three-term recurrence pₙyₙ₊₁ + qₙyₙ₋₁ = rₙyₙ can be brought
  "into the self-adjoint form (29) below by means of the substitution cₙ = cₙ₋₁pₙ/qₙ"; (29) is the same
  equation as (4).
- p. 7, Proposition 3.1 ("ζ(3) is irrational"; proof "originally due to Apéry [4], cf., also Van der
  Poorten [21], Beukers [6], Cohen [7]"): "Consider (4) with cₙ = (n + 1)³ and bₙ = 34n³ + 51n² + 27n + 5,
  n ≥ 0. This gives the recurrence relation of Apéry, (n + 1)³yₙ₊₁ + n³yₙ₋₁ = (34n³ + 51n² + 27n + 5)yₙ,
  n ≥ 1. (18)". So Apéry's recurrence is literally an instance of the self-adjoint form, with
  cₙ = (n+1)³ (cₙ₋₁ = n³). With A₀ = 1, A₁ = 5, B₀ = 0, B₁ = 6 he gets (20): L = α Σ 1/(cₙ₋₁AₙAₙ₋₁),
  "where α = 6 in this case".
- p. 8, Remark 3, eq. (23): "a consequence of the proof is that ([Fischler [9], Remarque 1.3, p.
  910-04]), ζ(3) = 6 Σ_{n=1}^∞ 1/(n³AₙAₙ₋₁)". Reference [9]: S. Fischler, *Irrationalité de valeurs de
  zêta*, Séminaire Bourbaki, 55ème année, 2002–2003, No. 910, Nov. 2002. (Fischler not opened here.)
  Mingarelli also says the proof "is basically a modification of Cohen's argument in [7]".

**Corrected credit (paste-ready).** "The series ζ(3) = 6Σ_{k≥1} 1/(k³uₖuₖ₋₁) and the reading of Apéry's
recurrence as a self-adjoint (Sturm–Liouville) difference equation cₙyₙ₊₁ + cₙ₋₁yₙ₋₁ = bₙyₙ with
cₙ = (n+1)³ are classical; see Mingarelli, arXiv:math/0608577, eqs. (4), (18), (23) (pp. 3, 7, 8), who
credits the series to Fischler, Sém. Bourbaki No. 910 (2002), Remarque 1.3."

---

## 2. Sister Celine, Wilf–Zeilberger, and the book A = B

**Citations (from the bibliography of A = B, which was opened; the originals were NOT OPENED).**
- M. C. Fasenmyer, *Some generalized hypergeometric polynomials*, Ph.D. dissertation, University of
  Michigan, November 1945.
- M. C. Fasenmyer, *Some generalized hypergeometric polynomials*, Bull. Amer. Math. Soc. 53 (1947),
  806–812.
- M. C. Fasenmyer, *A note on pure recurrence relations*, Amer. Math. Monthly 56 (1949), 14–17.
- H. S. Wilf and D. Zeilberger, *An algorithmic proof theory for hypergeometric (ordinary and "q")
  multisum/integral identities*, Invent. Math. 108 (1992), 575–633. (Same data in the bibliography of
  Mohammed–Zeilberger, item 3.)

**Book (OPENED, 217 pp. PDF from Zeilberger's Rutgers site; the Penn mirror returned 403).**
M. Petkovšek, H. S. Wilf, D. Zeilberger, *A = B*, A K Peters, Wellesley MA, 1996.
https://sites.math.rutgers.edu/~zeilberg/AeqB.pdf

- §4.1, p. 57 (Sister Celine's method on an example): "Success in finding a nontrivial solution is now
  guaranteed simply because there are more unknowns than there are equations." And: "The method works
  because one can prove (and we will!) that the number of unknowns can always be made larger than the
  number of equations, so a nontrivial solution must exist."
- §4.4, Theorem 4.4.1 (the "Fundamental Theorem", p. 65): every proper hypergeometric F(n,k) satisfies a
  k-free recurrence Σᵢ Σⱼ aᵢⱼ(n)F(n−j, k−i) = 0. Proof, p. 68: "This will surely happen if the number of
  unknowns exceeds the number of equations ... the number of unknowns would grow like IJ, for large I
  and J, whereas the number of equations would grow only as c₁I + c₂J + c₃." Then: "The above proof of
  the Fundamental Theorem is taken from Wilf and Zeilberger [WZ92a]. The theorem was proved earlier, in
  only slightly restricted generality, in the case of one summation variable, by Verbaeten [Verb74]."
  ([Verb74] P. Verbaeten, *The automatic construction of pure recurrence relations*, Proc. EUROSAM '74,
  ACM-SIGSAM Bulletin 8 (1974), 96–98.)
- §6.2, Theorem 6.2.1 (p. 105): existence of the telescoped (Zeilberger) recurrence. "The proof of the
  existence will follow at once from Theorem 4.4.1"; the nontriviality step is attributed to Graham,
  Knuth and Patashnik. **So in A = B the count of unknowns against equations proves the Sister Celine
  (k-free) recurrence; the telescoped form is deduced from it, not counted directly.** §6.3 (p. 108)
  sets up the linear system "in the ∆ + J + 2 unknowns a₀, …, a_J, β₀, …, β_∆" but uses it as the
  algorithm, not as an existence proof.

**Corrected credit.** "Proving that a recurrence exists by counting unknowns against linear equations
goes back to Sister Celine Fasenmyer (thesis 1945; Bull. AMS 53 (1947); Amer. Math. Monthly 56 (1949));
Wilf and Zeilberger, Invent. Math. 108 (1992) 575–633, made it a theorem for all proper hypergeometric
terms with explicit order bounds (A = B, Thm 4.4.1 and its proof, pp. 65–68, which says the system
'surely' has a solution 'if the number of unknowns exceeds the number of equations')."

---

## 3. Mohammed–Zeilberger 2005 (OPENED: TeX source and abstract page on Zeilberger's site)

**Citation.** Mohamud Mohammed and Doron Zeilberger, *Sharp upper bounds for the orders of the
recurrences outputted by the Zeilberger and q-Zeilberger algorithms*, J. Symbolic Comput. 39 (2005),
no. 2, 201–207. (The paper's own title says "Outputted"; Huang's bibliography writes "output by".)
Preprint: https://sites.math.rutgers.edu/~zeilberg/mamarim/mamarimhtml/sharpZ.html (the journal version
was not opened). The first author later published as Moa Apagodu; Huang (item 4, §6.1) calls this the
"Apagodu–Zeilberger" bound.

**The bound (Theorem, eq. (ZBound)).** For F(n,k) = POL(n,k)·H(n,k), H a product of Pochhammer symbols
(a″ⱼ)_{a′ⱼn+aⱼk}, (b″ⱼ)_{b′ⱼn−bⱼk} over (c″ⱼ)_{c′ⱼn+cⱼk}, (d″ⱼ)_{d′ⱼn−dⱼk}, times zᵏ:
"L = max( Σⱼ aⱼ + Σⱼ dⱼ , Σⱼ bⱼ + Σⱼ cⱼ ). There exist polynomials in n, e₀(n), …, e_L(n), not all zero,
and a rational function R(n,k) such that G(n,k) := R(n,k)F(n,k) satisfies Σᵢ eᵢ(n)F(n+i,k) =
G(n,k+1) − G(n,k). Furthermore, in general, L cannot be made any smaller."

**The proof is a direct count** for the telescoped form: "yields deg(h)+1 homogeneous linear equations
for the M+L+2 unknowns e₀(n), …, e_L(n), and x₀(n), …, x_M(n). For such a not-all-zero solution to
exist, we need # unknowns − # equations − 1 ≥ 0, i.e. ... L ≥ max(deg(f), deg(g))." Comment 1: "The
bounds in (ZBound) and (qZBound) considerably improve those of [WZ] (Theorems 3.1 and 5.1 ...), that
relied on Sister Celine's Technique", and "sometimes a system of linear equations with more equations
than unknowns does have a non-trivial solution ... so in specific cases, it is possible to have
recurrences of lower order."

**Corrected credit.** "The count was made directly for the telescoped form, with a bound that is sharp
in general, by M. Mohammed and D. Zeilberger, Sharp upper bounds for the orders of the recurrences
outputted by the Zeilberger and q-Zeilberger algorithms, J. Symbolic Comput. 39 (2005) 201–207."

---

## 4. Reduction-based creative telescoping

**Huang (OPENED, arXiv v1 PDF, 8 pp.).** Hui Huang, *New bounds for hypergeometric creative
telescoping*, Proc. ISSAC 2016, ACM, DOI 10.1145/2930889.2930893; arXiv:1604.08059 (the page numbers in
the proceedings were not checked). **The title is not "reduction-based creative telescoping"**, but the
paper is about exactly the principle in the draft, for bivariate hypergeometric terms, and it gives
order bounds.

- §1: "in order to find a telescoper for f, we can compute red_y(f), red_y(σ_x(f)), red_y(σ_x²(f)), …
  until we find a linear dependence over the field C(x). ... In order to show that this method
  terminates, one possible approach is to show that the C(x)-vector space spanned by red_y(f),
  red_y(σ_x(f)), red_y(σ_x²(f)), … for f ∈ D has a finite dimension. Then, as soon as ρ exceeds this
  dimension, we can be sure that a telescoper will be found. This approach was taken in [8, 9, 11]. As
  a nice side result, this approach provides an independent proof of the existence of telescopers, and
  even a bound on their order." Refs [8, 9, 11] are the differential/rational/algebraic cases
  (Bostan–Chen–Chyzak–Li–Xin ISSAC'13; Bostan–Lairez–Salvy ISSAC'13; Chen–Kauers–Koutschan ISSAC'16).
- Same page: the 2015 paper "showed that for every summable term f, we have red_y(f) = 0. This also
  ensures that the method terminates (assuming that we already know for other reasons that a telescoper
  exists) ... but it does not provide a bound on its order." The goal of the 2016 paper is to "show that
  the remainders belong to a finite-dimensional vector space. As a result, we obtain new bounds for the
  order of telescopers for hypergeometric terms."
- §5 "Finite-dimensional remainders"; Theorem 5.5 (upper bound on the order of a minimal telescoper),
  Theorem 5.6 (lower bound); §6.1 compares with the Mohammed(Apagodu)–Zeilberger bound and says the new
  bound is never worse.
- The reduction-based approach itself "first presented in [7]": Bostan, Chen, Chyzak, Li, *Complexity of
  creative telescoping for bivariate rational functions*, Proc. ISSAC 2010, 203–210 (NOT OPENED).

**Chen–Huang–Kauers–Li (OPENED, arXiv PDF).** S. Chen, H. Huang, M. Kauers, Z. Li, *A modified
Abramov–Petkovšek reduction and creative telescoping for hypergeometric terms*, Proc. ISSAC 2015,
117–124 (pages as in Huang's bibliography); arXiv:1501.04668. It introduces the reduction for
hypergeometric terms and the algorithm ReductionCT, but its termination theorem assumes existence:
Theorem 6.3, "If T has a telescoper, then the algorithm ReductionCT terminates and returns a telescoper
of minimal order for T"; existence comes from Abramov's criterion. **It is not the origin of the
finite-dimension argument in the hypergeometric case; Huang 2016 is.**

**Corrected credit.** "In modern terms this is the principle of reduction-based creative telescoping:
the remainders modulo exact differences span a finite-dimensional space, so a telescoper exists, of
order at most that dimension (for hypergeometric terms: H. Huang, New bounds for hypergeometric
creative telescoping, ISSAC 2016, arXiv:1604.08059, §1 and §5, building on the reduction of Chen,
Huang, Kauers and Li, ISSAC 2015, arXiv:1501.04668)."

---

## 5. Is the specific count for ρₙ(t)² stated anywhere?

**Verdict: not found in the sources checked.** This is not evidence that it is new.

Checked: Zudilin, arXiv:math/0202159 (our note `zudilin-0202159.md`: he obtains sₙ "with a help of
Zeilberger's algorithm of creative telescoping [PWZ, Chapter 6]" and verifies (6) by a "one-line" proof;
no dimension count); Zudilin, *Difference equation and permutation group for ζ(4)* (18 Jan 2002, PDF on
Zeilberger's site; same certificate route, no count); Mohammed–Zeilberger 2005; A = B ch. 4 and 6;
Huang 2016; Chen–Huang–Kauers–Li 2015; Mingarelli 2006/2008. Web queries: "Apéry recurrence existence
counting dimension argument rational function R_n(t)^2 creative telescoping certificate
-2t^2+t+(2n+1)^2"; "Apéry why recurrence order two dimension telescoper rational function double poles
finite-dimensional Nesterenko Zudilin"; "mathoverflow Apéry recurrence second order why does it exist
number of unknowns linear algebra ζ(3)". No hit states the 5-dimensional space, the five-neighbour basis
or the "unique quadratic without mixed terms" characterisation. The general principle (items 2–4) is
known; the specific count looks like an instance of it.

---

## 6. The mathematics of the remark (COMPUTED, n = 1..5, exact, sympy)

Convention: F(t−1) = p(t)ρₙ(t)², so [F(t) − F(t−1)]/ρₙ(t)² = p(t+1)·t⁴/((n−t)²(n+1+t)²) − p(t)
(the ratio ρₙ(t+1)²/ρₙ(t)² = t⁴/((n−t)²(n+1+t)²) was checked).

- (a) TRUE for n = 1..5: for p = 1, t, t², the function has poles only at t = n and t = −n−1, each of
  order exactly 2, and finite limits at infinity (0, −1, and 2n(n+1) for p = t²).
- (b) TRUE: the space {q(t)/((t−n)²(t+n+1)²) : deg q ≤ 4} has dimension 5.
- (c) TRUE: the five multipliers equal ρₙ₋₁²/ρₙ², ρₙρₙ₋₁/ρₙ², 1, ρₙ₊₁ρₙ/ρₙ², ρₙ₊₁²/ρₙ² and have
  rank 5, so they are a basis.
- (d) TRUE: setting the two mixed coefficients to zero leaves a 1-dimensional space of p:
  c₀ = −(2n+1)²c₂/2, c₁ = −c₂/2, i.e. p ∝ −2t² + t + (2n+1)². With the remark's convention
  F(t−1) = p(t)ρₙ(t)², taking p = 4(2n+1)(−2t² + t + (2n+1)²) gives coefficients exactly
  (n³, 0, −(34n³+51n²+27n+5), 0, (n+1)³) on (ρₙ₋₁², ρₙρₙ₋₁, ρₙ², ρₙ₊₁ρₙ, ρₙ₊₁²). This is Zudilin's
  identity (6) with Sₙ(t) = F(t−1). (Any other placement of the shift, e.g. F(t) = q(t)ρₙ(t)², does
  not give "polynomial × ρₙ(t)²" at the point where the certificate is evaluated.)
- (e) TRUE: if p has a t³ term c₃t³, the function behaves like c₃t² at infinity, so it is not in the
  5-dimensional space and no relation among the five staircase terms results.
- Hypothesis: n ≥ 1. For n = 0 the pole at t = 0 cancels and ρ₋₁ is undefined.
