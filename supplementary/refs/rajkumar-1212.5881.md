# K. Rajkumar, "A simplification of Apéry's proof of the irrationality of ζ(3)" (arXiv:1212.5881)

**Citation.** Krishnan Rajkumar, *A simplification of Apéry's proof of the irrationality of ζ(3)*,
arXiv:1212.5881v1 [math.NT], 24 Dec 2012, 7 pp. Comments field: "presented in the conference 'The Legacy
of Srinivasa Ramanujan', Delhi, 2012". Only version v1 exists. **Opened: the full arXiv PDF, all 7 pages.**

## What the paper contains (quotations; equation numbers are his)

**Abstract.** "The construction of approximations is motivated from the viewpoint of 2-dimensional
recurrence relations which simplifies many of the details of the proof. Conclusive evidence is also
presented that these constructions arise from a continued fraction due to Ramanujan."

**(2), Ramanujan's Entry 32(iii)** (quoted from Berndt, Part II, p. 153):
ζ(3, x+1) = 1/(P(0,x) +) (−1⁶)/(P(1,x) +) (−2⁶)/(P(2,x) +) ⋯, "where P(n,x) = n³ + (n+1)³ + (4n+2)x(x+1)".

**(3)** "f(i,j) = i³ + 2i²j + 2ij² + j³, g(i,j) = i³ − 2i²j + 2ij² − j³."
**(4)** f(i,j)g(i,j) = f(i,0)g(i,0) + f(0,j)g(0,j); **(5)** f(i+1,j) − f(i,j+1) = g(i+1,j+1) − g(i,j).

**Proposition 1, (6).** "The recurrence
  [[f(i,j), g(0,j)], [f(0,j), g(i,j)]] · (u_{i−1,j}, u_{i−1,j−1})ᵀ = f(i,0) · (u_{i,j}, u_{i,j−1})ᵀ
for integers i, j ≥ 1 has a rational valued solution u_{i,j} for each of the following boundary conditions
(a) ∀i, j ≥ 0, u_{0,j} = u_{0,i} = 1, (b) u_{0,0} = 0 and ∀i, j ≥ 1, u_{0,j} = Σ_{n≤j} n⁻³, u_{i,0} = Σ_{n≤i} n⁻³"
(the sums are first written as Σ_{n≤j} (1/f(0,n)) Π_{k<n} (−g(0,k)/f(0,k)) etc.). [(a) as printed says
u_{0,i}; u_{i,0} is meant.] "Call the solutions to (6) corresponding to the initial conditions (a) and (b)
of Prop. 1 as q_{i,j} and p_{i,j} respectively."

**(7)** f(0,j+1)u_{i−1,j+1} = (f(i,j) − g(i,j+1))u_{i−1,j} + g(0,j)u_{i−1,j−1} (from the overlap of the
two rows of (6)); **(8)** the inverse of (6), obtained "by inverting (6) and using property (4)";
**(9)** f(0,j+1)u_{i,j+1} = (f(i,j+1) − g(i,j))u_{i,j} + g(0,j)u_{i,j−1}, "which, by property (5), is
the same as (7) with i − 1 replaced by i". **Proof of Prop. 1**: row i is built from row i−1 by (6)
when row i−1 satisfies (7); induction on rows; then the column j = 0 is checked through a column
relation f(i+1,0)u_{i+1,j−1} = (f(i,j) + g(i+1,j))u_{i,j−1} − g(i,0)u_{i−1,j−1}.
So **the tables are defined by the recurrence (6)**; the proof of Prop. 1 is a consistency (compatibility)
argument using only the polynomial identities (4), (5).

**Proposition 2.** "Any solution u of (6) has the property that u_{i,j} is a Z-linear combination of
u_{i−1,j}, u_{i,j−1} and u_{i−1,j−1} for i, j ≥ 1. Hence q_{i,j} and d³_{max(i,j)} p_{i,j} are integers."
Proof: for gcd(i,j) = 1, (10) f(0,x), f(x,0) ∈ {x³, −x³} gives gcd(f(0,j), f(i,0)) = 1, an integer x
with f(i,j) ≡ x f(0,j) mod f(i,0), and with (4) g(0,j) ≡ x g(i,j) mod f(i,0); subtracting x times the
second row of (6) from the first gives coefficients divisible by f(i,0). General gcd d by homogeneity.
Then u_{i,j} is a Z-combination of the boundary values. **No bound on lcm(1,…,n) is used here.**

**Proposition 3.** "The table ε_{i,j} → 0 uniformly as i, j → ∞", with **(12)** ε_{i,j} = q_{i,j}ζ(3) − p_{i,j}.
Proof: q_{i,j} increasing along rows (from (11) f(i,j) − f(0,j) > g(i,j) − g(0,j)); δ^row_{i,j} =
p_{i−1,j}q_{i−1,j−1} − p_{i−1,j−1}q_{i−1,j}, δ^col_{i,j} = p_{i,j−1}q_{i−1,j−1} − p_{i−1,j−1}q_{i,j−1};
(13) j³δ^row_{i,j} = i³δ^col_{i,j}, (14) −j³δ^row_{i+1,j} = −i³δ^col_{i,j}; "δ^row_{i,j} = j⁻³ and
δ^col_{i,j} = i⁻³"; hence "|ζ(3) − r_{i,j}| ≤ (1/q²_{i,j}) Σ_{k≥j} 1/k³" and "|ε_{i,j}| ≤ ζ(3)/q_{i,j}".
(This is the Casoratian/Wronskian argument, in two indices.)

**§3.** Criterion (15); **Proposition 4** (Poincaré–Perron in vector form, quoted from Aptekarev,
Buslaev, Martínez-Finkelshtein, Suetin, Russ. Math. Surv. 66 (2011), p. 1104). "We use Prop. 4 by defining
x_n = (ε_{n,n+1}, ε_{n,n}) and **(18)** A_n = [[(6n³+9n²+5n+1)/(n+1)³, −n³/(n+1)³], [1, 0]] · [[6, −1], [1, 0]]."
"The second matrix on the right in (18) is from (6) with i = n, j = n which transforms (ε_{n−1,n},
ε_{n−1,n−1}) to (ε_{n,n}, ε_{n,n−1}). The first matrix is from (7) with i = n + 1, j = n which transforms
(ε_{n,n}, ε_{n,n−1}) to (ε_{n,n+1}, ε_{n,n})." Limit A = [[35, −6], [6, −1]], eigenvalues 17 ± 12√2;
(19) |ε_{n,n}| = e^{n(log λ + o(1))}, λ = 17 − 12√2 (17 + 12√2 excluded by Prop. 3). "the prime number
theorem implies that d_n = e^{n(1+o(1))} ([7], p.198)"; (20) |d³_n q_{n,n}ζ(3) − d³_n p_{n,n}| = e^{n(3+log λ+o(1))}.

**§4 "Concluding remarks", "Comparison with Apéry's approach":** "the construction of the tables p_{i,j}
and q_{i,j} is entirely from [2] and it is Apéry's method that we have adapted for the proof of Prop. 1.
The only novelty in our approach is in viewing these tables as the solutions of a 2-dimensional
recurrence, whereas in [2] they appear as a sequence of continued fractions (indexed by row)." "in [2], a
proof for q_{i,j} ∈ Z is given using differential equations and there is no indication of the proof for
the properties of p_{i,j}." "Proposition 3 is also an easy consequence of the recurrence (6), while there
is not even a mention of this fact in [2]." "The last step in [2] is the claim that the 'diagonal'
sequences p_{i,i} and q_{i,i} satisfy the recurrence (1) … We remark that his claim can easily be verified
from our recurrence relations. We have preferred to follow the vector based approach".
**"Relation to Ramanujan's continued fraction":** "the recurrence satisfied by j!³p_{i,j} and j!³q_{i,j}
is **(21)** u_{i,j+1} = P(j,i)u_{i,j} − j⁶u_{i,j−1}, for j ≥ 1. Here we used the fact that f(i+1,j) −
g(i+1,j+1) = P(j,i) where P(j,i) = j³ + (j+1)³ + (4j+2)i(i+1) is the same polynomial appearing in (2)."
(22) ζ(3) = (ω(i)p_{i,0} + p_{i,1})/(ω(i)q_{i,0} + q_{i,1}); "q_{i,1} = P(0,i) and p_{i,1} = P(0,i)p_{i,0} + 1";
"exactly the identity of Ramanujan (2) specialized at x = i"; Carlson's theorem mentioned "in principle".
**"Generalisations":** "these methods can be used as in [2] to show that log 2 and ζ(2) are irrational by
suitable choices for f(i,j) and g(i,j). For log 2, the choice f(i,j) = i + j, g(i,j) = i − j satisfies all
the conditions specified in Sec. 2 and yields a proof of irrationality as in Sec. 3. This is indeed
related to continued fraction Entry 29 (Cor.) of [5]. Similarly for ζ(2), the choice f(i,j) = i² + ij +
½j², g(i,j) = −i² + ij − ½j² yields a proof of irrationality and is related to Entry 30 (Cor.) of [5].
Note that (10) is not satisfied in this case, and more work is needed to establish the analogue of
Prop. 2." No tables, boundary values or recurrences are written out for log 2 or ζ(2). Degree > 3: "there
exist no nontrivial homogenous polynomials f(i,j), g(i,j) of degree > 3 which satisfy the conditions (4)
and (5)".

**References / attributions.** [1] Apéry, Astérisque 61 (1979); [2] R. Apéry, "Interpolation de fractions
continues et irrationalité de certaines constantes. C.T.H.S., Bull. de la Sect. des Sc. (Math.) III Bibl.
Nationale, Paris, 1981, 37–53" (the tables, the method of Prop. 1, the diagonal claim); [3] F. Apéry,
Math. Intelligencer 18 (1996) ("number table due to Ramanujan"); [4] Aptekarev et al. (Poincaré–Perron);
[5] Berndt, Part II (Entry 32(iii), p. 153, and the remark that x = 1 is "of crucial importance" in [2]);
[6] Fischler, Sém. Bourbaki 910; [7] van der Poorten (history; PNT, p. 198). **Not cited:** Batut–Olivier,
Cohen, Zagier, Nesterenko's papers (Nesterenko is thanked in the acknowledgements), Beukers.

## Comparison with the text (recomputed exactly, 0 ≤ i, j ≤ 6 for ζ(3), ≤ 5 for ζ(2) and log 2)

The tables were rebuilt from (6) (top row, with the stated boundary values), the bottom row of (6), (7),
(9), (13)–(14), (18), (21) checked, and compared with U, V computed from the partial fractions of ρ_iρ_j.

1. **ζ(3): q_{i,j} = U(i,j), p_{i,j} = V(i,j) = U(i,j)ζ(3) − Z(i,j), ε_{i,j} = Z(i,j), with no
   normalisation** (exact equality, 0 ≤ i, j ≤ 6). For all i, j this follows from the argument of the
   text's (DAVID) proof: (9) is (5.4) (his coefficient f(i,j+1) − g(i,j) equals P(j,i), the bracket of
   (5.4) with n = j, m = i), and the columns j = 0, 1 agree (q_{i,0} = 1, q_{i,1} = P(0,i) = 1 + 2i(i+1),
   p_{i,0} = H_i^{(3)}, p_{i,1} = P(0,i)p_{i,0} + 1, all stated by him).
2. **(5.5) is (6) at i = j = n**, since f(n,n) = 6n³, g(0,n) = −n³, f(n,0) = n³:
   n³u_{n,n} = 6n³u_{n−1,n} − n³u_{n−1,n−1}, for q, p and ε (the matrix [[6, −1], [1, 0]] of (18)).
   **(5.4) at m = n is the first matrix of (18)**: (n+1)³u_{n,n+1} = (6n³+9n²+5n+1)u_{n,n} − n³u_{n,n−1},
   and 6n³+9n²+5n+1 = n³+(n+1)³+2n(n+1)(2n+1).
3. **(COL) of the text is the bottom row of (6)** with i = n+1, j = l+1:
   (n+1)³u_{n+1,l} = (l+1)³u_{n,l+1} + g(n+1,l+1)u_{n,l}, and g(a,b) = −(b−a)(a²−ab+b²) = −r.
   The top row of (6), i³u_{i,j} = f(i,j)u_{i−1,j} − j³u_{i−1,j−1}, is Nesterenko's 2009 relation (12)
   (see `nesterenko-2009.md`).
4. **How he proves the relations:** the tables are *defined* by (6); his proofs are matrix/compatibility
   manipulations based on the polynomial identities (4), (5). There is **no rational function in a
   variable t, no ρₙ, no series over t, no "poles/integers" reading, no telescoping, and no binomial
   formula for q_{i,j}**. No identity of rational functions equivalent to (ROW), (SIX) or (COL) appears.
5. **Apéry's recurrence (A):** not derived. It is stated as (1) and "can easily be verified from our
   recurrence relations"; the proof uses the vector recurrence (18) instead. The cubic is **not** written
   as 6 × bracket − (n³ + (n+1)³) (the limit matrix A = [[35, −6], [6, −1]] has trace 34).
6. **Integrality/smallness:** integrality by the gcd argument of Prop. 2 (boundary values, no partial
   fractions); smallness by δ^row = j⁻³, δ^col = i⁻³ (Wronskian, as in van der Poorten) and the vector
   Poincaré–Perron theorem (cited); the size of d_n from the prime number theorem (cited via van der
   Poorten, p. 198). The text instead uses partial fractions (Lemma 2), the one-index Wronskian
   (Proposition 7) and Hanson's elementary bound.
7. **ζ(2):** the printed g = −i² + ij − ½j² satisfies (4) but **not (5)**: f(i+1,j) − f(i,j+1) = i + ½,
   g(i+1,j+1) − g(i,j) = −i − ½. With g(i,j) = i² − ij + ½j² (= f(i,−j), as in the ζ(3) case) both hold.
   With that g, q_{0,j} = q_{i,0} = 1, and the boundary values given by the formula of Prop. 1(b)
   (p_{0,j} = 2Σ_{n≤j}(−1)^{n−1}/n², p_{i,0} = H_i^{(2)}; the paper does not state them), his tables are
   **the transposes of the text's ζ(2) tables**: q_{i,j} = f(j,i) = Σₖ aₖ(j)C(i,k), p_{i,j} = the rational
   part of V(j,i) (0 ≤ i, j ≤ 5). (6) at i = j = n then reads 2u_{n,n} − u_{n−1,n−1} = 5u_{n−1,n}, the
   text's diagonal relation with "2, −1, 5", and (9) reads (j+1)²u_{i,j+1} = (2i+1)(2j+1)u_{i,j} + j²u_{i,j−1},
   the text's row relation. **None of this is written in the paper** (one sentence, quoted above); the
   recurrence 11n² + 11n + 3 does not appear.
8. **log 2:** with the printed g = i − j the construction degenerates (q ≡ 1, and the formula of
   Prop. 1(b) gives harmonic numbers, not log 2). With g = j − i: q_{i,j} = Σₖ C(i,k)C(j,k)2ᵏ (Delannoy
   numbers; diagonal 1, 3, 13, 63, … = Σₖ aₖ(n)), boundary values alternating harmonic sums. So the paper
   has, implicitly, a **two-index table for log 2**, which the text's §9 ("no table") does not use.

## Apéry 1981 (the source Rajkumar credits)

R. Apéry, "Interpolation de fractions continues et irrationalité de certaines constantes", Bull. Section
des Sciences du C.T.H.S. III (1981), 37–53. **Not opened**: no scan was found on NUMDAM or Gallica, or
through web searches for the title. What is said here about it rests on Rajkumar (quoted above): the
tables are "entirely from [2]", appear there "as a sequence of continued fractions (indexed by row)",
q_{i,j} ∈ Z is proved there "using differential equations", the properties of p_{i,j} and the analogue of
Prop. 3 are not there, and the diagonal recurrence is claimed there.

## Other sources checked in the same search

- **G. Bhatnagar, K. Rajkumar, "The method of telescoping continued fractions", arXiv:2609.07092v1**
  (*opened*: the full PDF). Their telescoping is 1/f(x) = CF(x) − εCF(x+1) (eq. (1.3)), a telescoping in
  the parameter x of a continued fraction, with the algorithm TCF choosing a_k, b_k(x). p. 2: "Our
  technique develops an idea implicit in Rajkumar [6]". §6: Apéry "used the continued fraction (A.7)",
  writing η_k(n) as ζ(3) + r_{k,n} and using "the decay of the diagonal η_n(n) (which is available thanks
  to an explicit polynomial recurrence relation satisfied by a variant)". **No two-index table of linear
  forms with relations equivalent to (5.4)/(5.5) is derived, and no identity of rational functions in a
  summation variable equivalent to (ROW) or (SIX).** Verdict: not found.
- **M. Mohammed, D. Zeilberger, "The Markov-WZ method", Electron. J. Combin. 11 (2004), #R53**
  (*opened*, pp. 1–5 read, rest searched): Markov's ansatz U(x,z), V(x,z) = H(x,z)·polynomial in z with
  U(x+1,z) − U(x,z) = V(x,z+1) − V(x,z), leading to acceleration formulas; Apéry's proofs "can be recast in
  terms of WZ-theory". Two indices (x, z), but z is the summation variable: no table of ζ(3) linear forms
  with a row relation and a diagonal relation. Verdict: not found.
- **Kh. and T. Hessami Pilehrood, "Simultaneous generation for zeta values by the Markov-WZ method",
  DMTCS 10:3 (2008), 115–124, arXiv:0801.3310** (*opened*, pp. 1–3): bivariate generating-function
  identities proved by Markov-WZ pairs; no such table or relations. Verdict: not found. (Their EJC 15
  (2008) #R35 paper was not opened.)
- **C. Batut, M. Mendès France, "À propos de l'irrationalité de ζ(3)", Bull. APMEP 322 (1980)**
  (*opened*, found while searching for Apéry 1981): Stieltjes continued fractions, Legendre and Laguerre
  examples, Beukers' proof; no two-index table. Verdict: not relevant.
