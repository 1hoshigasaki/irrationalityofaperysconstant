# ζ(3) is irrational: an elementary proof with a reason for every step

**What this is.** A complete proof that ζ(3) = 1 + 1/8 + 1/27 + … = 1.2020569… is irrational (Apéry,
1979), organised so that each step starts from a question, names the familiar idea it uses, and only
then computes. It needs finite sums, partial fractions, telescoping, and one imported fact about
lcm(1,…,n). The ingredients are known (credits in §12). In particular the staircase of §7.1 and its two relations go back to §§2–3 of
Yu. V. Nesterenko's paper of 1996 (in the language of Meijer G-functions), and the two telescoping identities of
§7 are two cases of one identity in Yu. V. Nesterenko's elementary proof of 2009, whose sequence of
approximations is the "staircase" of §7.1, and the relations they give are in the tables of Apéry (1981)
as presented by K. Rajkumar (2012). What this text adds is in §12, with the sources that were opened
and what was not found in them. No new theorem is claimed.

**This text and the report.** This plain text keeps the wording and the section numbering of an
earlier state of Part I of the report and of the old §11; the report holds wherever the two differ.
Its §1–§10 are the report's §1–§10 (same numbering of Lemmas 1–9 and Propositions 6, 8, in an earlier
wording). Of its §11, the certificate block of §8 and Propositions 10 and 11 with the remark "What 6
means" are the report's §11 (the report gives a shorter proof of the uniqueness in Proposition 11);
the staircase table of §11.2 is in the report's §7.1; §11.4–§11.5 are the report's §12, whose
statements are numbered differently (here Propositions 13–16, there Proposition 12, Lemma 13 on rows 0
and 1, Propositions 14–16); §11.6 is the report's §13; the table of §11.7 is superseded by the report's
Appendix C, and the credits of §12 by the report's §18 and Appendix A. Some statements here are not in
the report (among them the table of constants of §11.1, Proposition 12 on growth rates, the log 2
identity, the uniqueness paragraphs for G₂ and S₂, and Proposition 17, (DAVID-2), which the report
replaces by a computation for 0 ≤ n, m ≤ 12); `claims.md` lists them with their last status. This text
does not contain the report's §14–§16 (Ball's series, the Lucas congruence for vₙ, the Ball–Rivoal
family).

**Status.** An informal proof, written out in full. Every numbered identity and every number is
recomputed by the scripts in `check/`. (This plain text keeps the Lean summary of an earlier state: the
Lean check now covers 206 declarations, of which the report's Appendix B prints the 33 it relies on,
and `Zeta3.lemma4` below is now named `Zeta3.row_step`.) Twenty-four declarations were verified in Lean
when this text was last revised: pieces of the argument, among them Apéry's recurrence for the
integers uₙ, not the proof as a whole (§11.7). How the text was produced and checked is at the end of
§12; the report's §20 gives the later account.

**Layers.** §1 is the strategy. The proof is §2–§10. §11 is background and is not used in the proof.

**Notation.** N = n(n+1); dₙ = lcm(1,…,n) (d₀ = 1); H_k^{(s)} = 1 + 1/2ˢ + … + 1/kˢ (H_0 = 0);
aₖ(n) = C(n,k)·C(n+k,k); bₙ = 34n³+51n²+27n+5; cₙ = (2n+1)(3n²+3n+1); ζ(2) = 1 + 1/4 + 1/9 + ….

---

## 1. The strategy

### 1.1 What has to be produced

A rational number a/b cannot be approximated too well by other fractions: if q·(a/b) − p is positive
for integers p, q, it is at least 1/b. So to prove ζ(3) irrational it is enough to produce

> integers pₙ, qₙ with 0 < qₙζ(3) − pₙ → 0.

Everything else is a way of manufacturing such integers. The difficulty is a conflict: the expressions
that naturally approximate ζ(3) have rational coefficients, and clearing their denominators multiplies
the error by a large number. The approximation must be so good that it survives this.

### 1.2 The plan as five questions

| # | Question | Answer | Familiar idea used | § |
|---|---|---|---|---|
| 1 | Which sums can be evaluated as (rational)·ζ(3) − (rational)? | Sums over t = 1,2,… of 1/(t+k)³: these are ζ(3) with its first k terms removed | tails of a series | 3 |
| 2 | Which function should be summed, so that the result is small and its coefficients are integers? | ρₙ(t) = (1−t)⋯(n−t)/(t(t+1)⋯(t+n)), squared and differentiated once | partial fractions; counting unknowns against equations | 3, 4 |
| 3 | What numbers come out, and what are their denominators? | zₙ = uₙζ(3) − vₙ with uₙ = ΣC(n,k)²C(n+k,k)² an integer and dₙ³vₙ an integer | partial fractions | 5 |
| 4 | How small is zₙ? A term-by-term estimate fails. What replaces it? | A recurrence satisfied by both uₙ and zₙ, found by telescoping. Then 0 < zₙ < 3/(n²uₙ) for n ≥ 1 | Γ(s+1) = sΓ(s) by "exact derivative"; Wronskian of a second-order equation | 6–9 |
| 5 | Does the smallness beat the denominators? | Yes: dₙ³ < 27ⁿ while uₙ ≥ 30ⁿ⁻¹⁵ for n ≥ 15 | comparison of growth rates | 10 |

### 1.3 How the pieces depend on each other

    design ρₙ (§3) ─► square, differentiate (§4) ─► uₙ, vₙ, zₙ = uₙζ(3) − vₙ, denominators dₙ³ (§5)
                                                              │
    two one-step rules for ρₙ (§3), telescoping lemma (§6) ─► two identities (§7) ─► one recurrence for u and z (§8)
                                                              │
                  recurrence, crude bound, Wronskian (§9) ─► 0 < zₙ < 3/(n²uₙ);  recurrence ─► uₙ ≥ 30ⁿ⁻¹⁵
                                                              │
                                  dₙ³ < 27ⁿ (imported) ─► 0 < dₙ³zₙ → 0 ─► ζ(3) is irrational (§10)

In words: the first line produces the numbers; the second produces a recurrence that both sequences
satisfy; the third turns the recurrence into a bound; the fourth compares the bound with the
denominators.

### 1.4 The three techniques behind the identities

1. **Partial fractions.** Used to read off integers and denominators (§3–§5).
2. **Telescoping.** If a summand is a difference F(t) − F(t−1), the sum collapses to boundary terms.
   This is the discrete form of ∫ₐᵇF′ = F(b) − F(a), whose continuous form proves Γ(s+1) = sΓ(s) (§6).
3. **Matching coefficients.** Each of the two telescoping identities we need is the difference of ρₙ²
   times a quadratic polynomial, chosen by looking at denominators. The weights are then found by
   comparing two quadratic polynomials: three unknowns, three equations (§7).

---

## 2. The criterion

**Lemma 1.** If ξ = a/b is rational (b ≥ 1) and p, q are integers with qξ − p > 0, then qξ − p ≥ 1/b.

*Proof.* b(qξ − p) = qa − pb is a positive integer. ∎

So integers pₙ, qₙ with 0 < qₙξ − pₙ → 0 cannot exist for rational ξ.

---

## 3. Designing the function ρₙ

**Question.** What should we sum over t = 1, 2, 3, … to get (integer)·ζ(3) − (rational), small?

### 3.1 Poles are where ζ(3) comes from

The sums we can evaluate are the shifted ones: for an integer k ≥ 0,

    Σ_{t≥1} 1/(t+k)³ = 1/(k+1)³ + 1/(k+2)³ + … = ζ(3) − H_k^{(3)}.                           (3.1)

So a combination Σₖ Aₖ/(t+k)³ with integer Aₖ and k ≤ n sums to (ΣAₖ)·ζ(3) − (a rational number whose
denominator divides dₙ³). The poles must sit at integers ≤ 0: a pole at a positive integer is a point
where we evaluate; a pole at a non-integer point gives a number that this formula does not connect
with ζ(3).

### 3.2 Zeros are where smallness is looked for

If the function vanishes at t = 1, …, n, the first n terms of the sum disappear and only a tail is left.
(That alone does not make the sum small; §6.1 says what does.)

### 3.3 Counting: n zeros need n+1 poles

A function c₀/t + c₁/(t+1) + … + cₙ/(t+n) has n+1 free coefficients. Vanishing at t = 1,…,n is n linear
equations. So there is exactly one such function up to scale: over the common denominator its numerator
is a polynomial of degree at most n with the n zeros 1,…,n. It is

    ρₙ(t) = (1−t)(2−t)⋯(n−t) / ( t(t+1)⋯(t+n) ),        ρ₀(t) = 1/t.

The poles are the unknowns and the zeros are the equations. Choosing the poles consecutive and as close
to the origin as allowed keeps every k ≤ n (so denominators stay within dₙ³) and makes the coefficients
integers:

    ρₙ(t) = Σ_{k=0}^{n} (−1)ᵏ aₖ(n)/(t+k),      aₖ(n) = C(n,k)·C(n+k,k).                    (3.2)

Indeed the coefficient at t = −k is the value of (t+k)ρₙ(t) there,
(k+1)(k+2)⋯(k+n) / ∏_{j≠k}(j−k) = (−1)ᵏ (n+k)!/(k!²(n−k)!); the denominator is ±k!(n−k)! precisely because
the poles are consecutive. (There is no polynomial part because the numerator has smaller degree than
the denominator.)

Example: ρ₁(t) = (1−t)/(t(t+1)) = 1/t − 2/(t+1), and ρ₂(t) = 1/t − 6/(t+1) + 6/(t+2).

### 3.4 The two one-step rules

Zeros 1,…,n and poles 0,…,−n are both blocks of consecutive integers, so stepping n or t by one changes
only the end factors:

    (a)  step in n:   ρₙ₊₁(t) = ρₙ(t)·(n+1−t)/(n+1+t)
    (b)  step in t:   t²·ρₙ(t) = (t−n)(t+n+1)·ρₙ(t+1) = (t² + t − N)·ρₙ(t+1)

For (b): going from t to t+1 multiplies the numerator by −t/(n−t) and the denominator by (t+n+1)/t.

**These two rules are all that is used about ρₙ to find the identities of §7** (applying Lemma 3 to them also uses where the poles are, ρₙ = O(1/t) and ρₙ(1) = 0). They say that every neighbour of ρₙ(t), in n or
in t, is ρₙ(t) times an explicit rational function of t.

*Remark (not used).* For t > 0, ρₙ(t) = ∫₀¹ x^{t−1}Lₙ(x)dx with Lₙ(x) = Σ(−1)ᵏaₖ(n)xᵏ the Legendre
polynomial of [0,1], up to the sign (−1)ⁿ in the usual normalisation. Rule (b) is Legendre's
differential equation, integrated by parts; zₙ below is half of Beukers' double integral (§12).

---

## 4. From simple poles to cubes

**Question.** ρₙ has simple poles, and Σ1/(t+k) diverges. How do we get 1/(t+k)³ while keeping the
zeros, and without letting ζ(2) = Σ1/t² appear?

There are two ways to raise the order of a pole: multiply (ρₙ² has double poles) and differentiate
(d/dt of 1/(t+k)ʲ has order j+1). We need (power) + (derivatives) = 3. Three candidates:

| Candidate | Poles | Zeros at 1..n survive? | ζ(2) absent? | Verdict |
|---|---|---|---|---|
| ρₙ, differentiated twice | triple | no: a simple zero does not survive a derivative | yes | not small: for n = 1, 2 the sums of ½ρₙ″ are 2 − ζ(3) = 0.80 and ζ(3) − 3/4 = 0.45 |
| ρₙ³, not differentiated | triple, double, simple | yes | no: for n = 1 the sum is −7ζ(3) − 18ζ(2) + 38 | not of the form qζ(3) − p |
| ρₙ², differentiated once | triple, double | yes: a double zero survives one derivative | yes (§5) | **works** |

So the function to sum is −½·(ρₙ²)′. The factor −½ cancels the −2 from differentiating 1/(t+k)².

(A second thing goes wrong with the first candidate. By (3.2) the coefficient of ζ(3) in the sum of
½ρₙ″ is Σ(−1)ᵏaₖ(n), which is (−1)ⁿ: the limit of tρₙ(t) at infinity. The signs cancel the large
integers. In ρₙ² the double poles have the positive coefficients aₖ(n)², and nothing cancels.)

---

## 5. Reading off the numbers

**Question.** What exactly does Σ_{t≥1} −½(ρₙ²)′(t) equal?

### 5.1 Two readings of one function

Let Q be a rational function whose poles are at integers ≤ 0 and have order at most two, and let c_k(Q)
be the coefficient of 1/(t+k)² in its partial fractions. Define

    Pol[Q] = Σ_{k≥0} c_k(Q)                 ("read at the poles": add the double-pole coefficients),
    Val[Q] = −½ Σ_{t≥1} Q′(t)               ("read at the positive integers"),

the second whenever the series converges, for instance when Q(t) = O(1/t²). Both are linear in Q. Put

    uₙ = Pol[ρₙ²],        zₙ = Val[ρₙ²].

By (3.1), Pol picks out what will become the coefficient of ζ(3), and Val is the whole sum.

### 5.2 The result

**Lemma 2.**
(i) uₙ = Σₖ aₖ(n)² = Σₖ C(n,k)²C(n+k,k)². It is a positive integer, u₀ = 1, u₁ = 5, and uₙ ≤ uₙ₊₁.
(ii) zₙ = uₙζ(3) − vₙ with

    vₙ = Σₖ aₖ² H_k^{(3)} + Σ_{k≠l} (−1)^{k+l} aₖ a_l H_k^{(2)} / (l−k)        (aₖ = aₖ(n)),

and dₙ³vₙ is an integer. v₀ = 0, v₁ = 6.

*Proof.* (i) Square (3.2): a double pole at t = −k arises only from the simple pole there times itself,
with coefficient aₖ². Monotonicity: aₖ(n+1)/aₖ(n) = (n+1+k)/(n+1−k) ≥ 1 for k ≤ n, and uₙ₊₁ has one more
term.

(ii) The cross terms of the square are split by 1/((t+k)(t+l)) = [1/(t+k) − 1/(t+l)]/(l−k):

    ρₙ(t)² = Σₖ [ Aₖ/(t+k)² + Bₖ/(t+k) ],   Aₖ = aₖ²,   Bₖ = 2 Σ_{l≠k} (−1)^{k+l} aₖa_l/(l−k).

Differentiate: −½(ρₙ²)′ = Σₖ [Aₖ/(t+k)³ + ½Bₖ/(t+k)²]. Sum over t ≥ 1, using (3.1) and its analogue
Σ_{t≥1} 1/(t+k)² = ζ(2) − H_k^{(2)}:

    zₙ = Σₖ Aₖ(ζ(3) − H_k^{(3)}) + ½ Σₖ Bₖ(ζ(2) − H_k^{(2)}).

*The ζ(2) term disappears.* Its coefficient is ½ΣₖBₖ, and ΣₖBₖ = 0: in this double sum the pair (k,l)
contributes 2(−1)^{k+l}aₖa_l/(l−k) and the pair (l,k) the negative. (Another way to see it: multiply the
partial fractions by t and let t → ∞; the left side t·ρₙ(t)² → 0 because ρₙ² = O(1/t²), and the right
side → ΣₖBₖ.) What remains is zₙ = uₙζ(3) − vₙ with the stated vₙ.

*Denominators.* dₙ³H_k^{(3)} is an integer for k ≤ n; and |l−k| ≤ n, k ≤ n make dₙ/(l−k) and dₙ²H_k^{(2)}
integers. For n = 1: a₀ = 1, a₁ = 2, so v₁ = 4·1 + (−1)·2·1/(0−1) = 6. ∎

Example, n = 1. ρ₁² = 1/t² + 4/(t+1)² − 4/t + 4/(t+1), so
−½(ρ₁²)′ = 1/t³ + 4/(t+1)³ − 2/t² + 2/(t+1)². At t = 1 this is 1 + ½ − 2 + ½ = 0, and the sum is
ζ(3) + 4(ζ(3) − 1) − 2ζ(2) + 2(ζ(2) − 1) = 5ζ(3) − 6 = 0.0103.

*Why dₙ³ and not more:* the term Aₖ/(t+k)³ contributes Aₖ·H_k^{(3)}, a sum of fractions 1/j³ with
j ≤ k ≤ n. The term ½Bₖ/(t+k)² contributes H_k^{(2)}, a sum of fractions 1/j², times the one division by
l−k that came from splitting a cross term. Never more than three numbers ≤ n.

### 5.3 Where we stand

We have the integers the criterion asks for: qₙ = dₙ³uₙ and pₙ = dₙ³vₙ, with qₙζ(3) − pₙ = dₙ³zₙ. It
remains to show that zₙ is positive and so small that dₙ³zₙ → 0. Since dₙ³ grows like e³ⁿ ≈ 20ⁿ (the
proof will use the cited bound 27ⁿ), we need zₙ to decay faster than that.

---

## 6. The plan for smallness

**Question.** How small is zₙ = −Σ_{t>n} ρₙ(t)ρₙ′(t)?

### 6.1 Why a term-by-term estimate fails

The terms with t ≤ n vanish, but the remaining terms are not individually small: bounding them one by
one gives only |zₙ| ≤ 1 (Lemma 7 below), while numerically zₙ shrinks by a factor of 38 or more at each
step for n ≤ 12 (§11.2). The smallness is a cancellation: for n = 3 the terms with 4 ≤ t ≤ 12 are negative and add up
to −4.55·10⁻⁴, those with t ≥ 13 are positive and add up to 4.58·10⁻⁴, and z₃ = 2.8·10⁻⁶ is what is left: each
part is about 160 times the sum (computed). Heuristically, the sum of the derivative of ρₙ² over t > n is close to its
integral, and ∫ₙ^∞(ρₙ²)′ = −ρₙ(n)² = 0. Estimating a cancellation term by term is hard, so we go around it.
(The sum can be bounded directly once it is rewritten as an integral: Beukers' double integral and
Nesterenko's contour integral with the saddle-point method, §12, do that. This text does not use them.)

### 6.2 What replaces it

If uₙ and zₙ satisfy the same second-order recurrence, then, as for two solutions of a second-order
differential equation, their "Wronskian" uₙzₙ₋₁ − uₙ₋₁zₙ is known exactly. It will turn out to be 6/n³.
Since uₙ is large and easy to bound from below, zₙ is forced to be at most about 1/uₙ. So the task
becomes:

> find a recurrence satisfied by both uₙ and zₙ.

### 6.3 How recurrences for sums are found

The model is Γ(s+1) = sΓ(s), where Γ(s) = ∫₀^∞ x^{s−1}e^{−x}dx. One notices that a combination of the two
integrands is an exact derivative,

    x^s e^{−x} − s·x^{s−1}e^{−x} = −d/dx ( x^s e^{−x} ),

integrates, and the boundary terms vanish. The recipe is: *find a combination of the integrands that is
an exact derivative.* For sums, "exact derivative" becomes "exact difference F(t) − F(t−1)", and the
following lemma says what the boundary terms are. It is the discrete form of
∫ₐᵇF′(x)dx = F(b) − F(a).

**Lemma 3 (telescoping).** Let F be a rational function with a finite limit at infinity, whose poles are
at negative integers and have order at most two. Then

    Pol[F(t) − F(t−1)] = 0     and     Val[F(t) − F(t−1)] = ½F′(0).

In particular both readings are 0 when F′(0) = 0.

*Proof.* Pol: replacing t by t−1 slides every pole one place to the right, so the coefficient of 1/(t+k)²
in F(t−1) is c_{k+1}(F). Hence Pol[…] = Σ_{k≥0}(c_k(F) − c_{k+1}(F)) = c₀(F) = 0, as F has no pole at 0.
Val: the sum of F′(t) − F′(t−1) over t = 1,…,J is F′(J) − F′(0), and F′(J) tends to 0 because a
rational function with a finite limit at infinity has F′(t) = O(1/t²). So the series has sum −F′(0),
and Val is −½ times it. ∎

**Why one recurrence will serve both u and z.** Both readings go through the integers one by one and add
up a local quantity (Pol at the poles 0, −1, −2, …; Val at the points 1, 2, 3, …). Any such sum is
unchanged by shifting the function one step, except at the end of its range, and both boundary terms sit at t = 0.
So an identity "combination of functions = difference F(t) − F(t−1)", with F free of a pole at 0 and F′(0) = 0, gives a relation
between the Pol values and the same relation between the Val values.

---

## 7. The two identities

**Question.** We want one relation between ρₙ₋₁², ρₙ², ρₙ₊₁² whose right side is an exact difference
F(t) − F(t−1). How do we find it, and why is it easy?

### 7.1 Idea 1: move in half-steps

Going from ρₙ² to ρₙ₊₁² changes both factors at once. Change one factor at a time instead:

    ρ₀²  →  ρ₁ρ₀  →  ρ₁²  →  ρ₂ρ₁  →  ρ₂²  →  ρ₃ρ₂  →  …

Each arrow multiplies by one simple fraction (rule (a)). Call this list the staircase. Give the mixed
product ρₙ₊₁ρₙ the index n+½, since it sits halfway between ρₙ² and ρₙ₊₁², and put

    u_{n+½} = Pol[ρₙ₊₁ρₙ] = Σₖ aₖ(n+1)aₖ(n),        z_{n+½} = Val[ρₙ₊₁ρₙ]

(both are defined, since ρₙ₊₁ρₙ = O(1/t²), and u_{n+½} is read off (3.2) as in Lemma 2(i)).

*Why this helps.* A relation between three consecutive terms of the staircase involves only simple
fractions and is found in a few lines. There are two kinds of consecutive triples:

    centred at a square:           ρₙρₙ₋₁,   ρₙ²,     ρₙ₊₁ρₙ        (Lemma 4)
    centred at a mixed product:    ρₙ²,      ρₙ₊₁ρₙ,  ρₙ₊₁²          (Lemma 5)

Once both are known, the half-step numbers are eliminated and Apéry's recurrence drops out (§8). The
half-steps are scaffolding: they appear in the middle of the argument and are gone at the end.

### 7.2 Idea 2: what to difference

In the Γ example the exact derivative was the derivative of the integrand times a simple factor
(x^s e^{−x} is x times the integrand of Γ(s)). Make the same guess: F is ρₙ² times a polynomial. Lemma 3
needs F to have a finite limit at infinity, and ρₙ² decays like 1/t², so the polynomial has degree at
most 2. Both rules together say what such an F looks like in terms of ρₙ(t)²:

    neighbours (rule (a)):     ρₙ₊₁ = ρₙ·(n+1−t)/(n+1+t),        ρₙ₋₁ = ρₙ·(n+t)/(n−t),
    shift (rule (b)):          ρₙ(t+1)² = ρₙ(t)²·t⁴/((n−t)²(n+1+t)²).

The shift brings in the denominator (n−t)²(n+1+t)². The neighbours only have (n+1+t) (going up) and
(n−t) (going down). So the polynomial should cancel the part of the denominator that the triple does not
have:

- for ρₙρₙ₋₁, ρₙ², ρₙ₊₁ρₙ we want (n−t)(n+1+t) left over, so we take F_sq(t) = (n−t)(n+1+t)·ρₙ(t+1)²;
- for ρₙ², ρₙ₊₁ρₙ, ρₙ₊₁² we want (n+1+t)² left over, so we take F_mix(t) = (n−t)²·ρₙ(t+1)².

Replacing t by t−1 gives F_sq(t−1) = (n+1−t)(n+t)·ρₙ(t)² and F_mix(t−1) = (n+1−t)²·ρₙ(t)² respectively. So the
function to difference is not pulled out of the air: it is the simplest one that the denominators
allow. (That it is a choice within a shape, and how far the shape determines it, is in §11.3.) For
n ≥ 1 both satisfy the hypotheses of Lemma 3: the poles are at −1,…,−n−1 and at most double, there is
a finite limit at infinity, and ρₙ(1) = 0 gives a double zero at t = 0, so F_sq′(0) = F_mix′(0) = 0.

After this, the weights are computed directly. In each case, dividing by ρₙ(t)² and clearing denominators
leaves an equation between two quadratic polynomials in t with three unknown weights: three unknowns,
three coefficients.

### 7.3 The triple centred at a square

We look for numbers α, β, γ, not depending on t, with

    α·ρₙ₊₁ρₙ + β·ρₙ² + γ·ρₙρₙ₋₁ = F_sq(t) − F_sq(t−1),        F_sq(t) = (n−t)(n+1+t)·ρₙ(t+1)².

Divide by ρₙ(t)²:

    α·(n+1−t)/(n+1+t) + β + γ·(n+t)/(n−t) = t⁴/((n−t)(n+1+t)) − (n+1−t)(n+t).

Multiply by (n−t)(n+1+t):

    α(n+1−t)(n−t) + β(n−t)(n+1+t) + γ(n+t)(n+1+t) = t⁴ − (n+1−t)(n+t)(n−t)(n+1+t).

On the right, (n+1−t)(n+t) = N + t − t² and (n−t)(n+1+t) = N − t − t², whose product is (N − t²)² − t².
So the right side is (2N+1)t² − N². Both sides are polynomials in t of degree at most 2, so three
conditions determine the three weights:

    put t = n:           γ·2n(2n+1) = n⁴                  so  γ = n³/(2(2n+1)),
    put t = −n−1:        α·(2n+2)(2n+1) = (n+1)⁴          so  α = (n+1)³/(2(2n+1)),
    coefficient of t²:   α − β + γ = 2N + 1               so  β = −(3N+1)/2 = −cₙ/(2(2n+1)).

(At t = n the right side is n⁴ because the second term vanishes; likewise at t = −n−1. For β:
α + γ = [(n+1)³ + n³]/(2(2n+1)) = (N+1)/2.) With these weights the two sides agree at two points and in
their leading coefficient, so they are equal. Multiply everything by 2(2n+1):

**Lemma 4.** For n ≥ 1,

    (n+1)³·ρₙ₊₁ρₙ − cₙ·ρₙ² + n³·ρₙρₙ₋₁ = 2(2n+1)·[ F_sq(t) − F_sq(t−1) ],     F_sq(t) = (n−t)(n+1+t)·ρₙ(t+1)²,    (SQ-id)

with cₙ = (2n+1)(3n²+3n+1). Consequently, for y = u and for y = z,

    (n+1)³·y_{n+½} + n³·y_{n−½} = cₙ·yₙ        (n ≥ 1).                                          (SQ)

*Proof.* The identity was just derived. Apply Pol and Val to it: the left side becomes the same
combination of the numbers u, respectively z, and the right side becomes 0 by Lemma 3. ∎

*Where the cubes come from.* At t = n the right side is n⁴ (the t⁴ of the shift rule: a t² for each of the
two factors of ρₙ²), and the left side is γ·2n(2n+1). So γ is n⁴/n = n³, up to the common factor 2(2n+1).
The same at t = −n−1 gives (n+1)³.

Check, n = 1, y = u: 8·13 + 1·1 = 105 = 21·5. For y = z: 8·z_{1½} + z_½ = 21·z₁ with z_½ = ζ(3) − 1,
z₁ = 5ζ(3) − 6, z_{1½} = 13ζ(3) − 125/8.

### 7.4 The triple centred at a mixed product

We look for numbers α, β, γ, not depending on t, with

    α·ρₙ₊₁² + β·ρₙ₊₁ρₙ + γ·ρₙ² = F_mix(t) − F_mix(t−1),        F_mix(t) = (n−t)²·ρₙ(t+1)².

Divide by ρₙ(t)²:

    α·(n+1−t)²/(n+1+t)² + β·(n+1−t)/(n+1+t) + γ = t⁴/(n+1+t)² − (n+1−t)².

Multiply by (n+1+t)²:

    α(n+1−t)² + β(n+1−t)(n+1+t) + γ(n+1+t)² = t⁴ − (n+1−t)²(n+1+t)².

On the right, (n+1−t)(n+1+t) = (n+1)² − t², so the right side is
t⁴ − ((n+1)² − t²)² = 2(n+1)²t² − (n+1)⁴. Compare the three coefficients:

    put t = 0:           (α + β + γ)(n+1)² = −(n+1)⁴     so  α + β + γ = −(n+1)²,
    coefficient of t:    −2(n+1)α + 2(n+1)γ = 0           so  α = γ,
    coefficient of t²:   α − β + γ = 2(n+1)².

Adding the first and third: α + γ = (n+1)²/2, so α = γ = (n+1)²/4, and then β = −(3/2)(n+1)².
Multiply everything by 4/(n+1)²:

**Lemma 5.** For n ≥ 0,

    ρₙ₊₁² − 6ρₙ₊₁ρₙ + ρₙ² = (4/(n+1)²)·[ F_mix(t) − F_mix(t−1) ],     F_mix(t) = (n−t)²·ρₙ(t+1)².       (MIX-id)

Consequently, for y = u and for y = z,

    yₙ₊₁ + yₙ = 6·y_{n+½}        (n ≥ 0).                                                         (MIX)

*Proof.* The identity was just derived. For n ≥ 1 apply Pol and Val and use Lemma 3. For n = 0,
F_mix(t) = t²/(t+1)² satisfies the hypotheses of Lemma 3 directly (F_mix′(t) = 2t/(t+1)³ vanishes at 0). ∎

*Where the 6 comes from.* It is the ratio |β|/α = (3/2)(n+1)²/((n+1)²/4). The three equations say: the
weights add up to −(n+1)², the two outer ones are equal, and outer minus middle is 2(n+1)². For this F_mix
no other constant is possible (for other F of the same shape see §11.3). A check at n = 0: (MIX) for u reads u₁ + u₀ = 6·u_½, that is 5 + 1 = 6·1.

Example, n = 0. F_mix(t) = t²/(t+1)². Pol: F_mix has one double pole, at −1; F_mix(t−1) has one, at 0; the pole has
slid one place and the count is unchanged. Result: u₁ + u₀ − 6u_½ = 5 + 1 − 6 = 0. And for z:
z₁ + z₀ = (5ζ(3) − 6) + ζ(3) = 6(ζ(3) − 1) = 6z_½.

### 7.5 What we have

Along the staircase, every three consecutive numbers are now related, alternately by (MIX) and (SQ):

    … yₙ₋₁ ── y_{n−½} ── yₙ ── y_{n+½} ── yₙ₊₁ …
       └──── (MIX) ────┘     └──── (MIX) ────┘
                └────── (SQ) ──────┘

In words: (MIX) ties each half-step number to the two whole-step numbers on either side of it, and (SQ)
ties each whole-step number to the two half-step numbers on either side of it. Three relations, two
half-step numbers to eliminate: one relation between yₙ₋₁, yₙ, yₙ₊₁ will remain.

---

## 8. Apéry's recurrence

**Proposition 6.** For n ≥ 1, both y = u and y = z satisfy

    (n+1)³yₙ₊₁ − (34n³+51n²+27n+5)yₙ + n³yₙ₋₁ = 0.                                                (A)

*Proof.* By (MIX) at n and at n−1, y_{n+½} = (yₙ₊₁ + yₙ)/6 and y_{n−½} = (yₙ + yₙ₋₁)/6. Put these into
(SQ) and multiply by 6:

    (n+1)³(yₙ₊₁ + yₙ) + n³(yₙ + yₙ₋₁) = 6cₙ·yₙ,

and 6(2n+1)(3n²+3n+1) − n³ − (n+1)³ = 34n³ + 51n² + 27n + 5. ∎

So the cubic that looks arbitrary is 6cₙ − (n³ + (n+1)³): six times the middle coefficient of (SQ),
minus the two cubes.

Check, n = 1: 8y₂ = 117y₁ − y₀. For u: 8·73 = 584 = 117·5 − 1. For z: 8(73ζ(3) − 351/4) and
117(5ζ(3) − 6) − ζ(3) are both 584ζ(3) − 702.

**The certificate of the standard proof (not needed).** Adding up the three identities used in this
proof (Lemma 5 at n with weight (n+1)³, Lemma 5 at n−1 with weight n³, Lemma 4 with weight 6) shows that
Apéry's recurrence is itself one exact difference: for n ≥ 1,

    (n+1)³ρₙ₊₁² − bₙρₙ² + n³ρₙ₋₁² = H_cert(t) − H_cert(t−1),      H_cert(t−1) = s(t)·ρₙ(t)²,
    s(t) = 4(n+1)(n+1−t)² + 12(2n+1)(n+1−t)(n+t) + 4n(n+t)² = 4(2n+1)(−2t² + t + (2n+1)²).

(The three terms of s are the three functions differenced, each at t−1: F_mix(t−1) at n, F_mix(t−1) at n−1
and F_sq(t−1). In order: 4(n+1)·(n+1−t)²ρₙ² from Lemma 5 at n;
4n·(n−t)²ρₙ₋₁² = 4n·(n+t)²ρₙ² from Lemma 5 at n−1, by rule (a); and 12(2n+1)·(n+1−t)(n+t)ρₙ² from
Lemma 4.) This s is the "certificate" that the elementary proofs in the literature are handed: Zudilin
(arXiv:math/0202159, eqs. (5)–(6)) takes it from Zeilberger's algorithm, and read at the poles it gives
the sequence B(n,k) = −s(−k)aₖ(n)² of van der Poorten's account (§12): the coefficient of 1/(t+k)² in
s(t)ρₙ(t)² is −B(n,k), and the identity says (n+1)³aₖ(n+1)² − bₙaₖ(n)² + n³aₖ(n−1)² = B(n,k) − B(n,k−1). Here its three terms are the
three triples of the staircase.

---

## 9. Smallness from the Wronskian

**Question.** Given that u and z satisfy (A), how small is zₙ?

**Familiar idea.** For two solutions of a second-order differential equation, the Wronskian
y₁y₂′ − y₁′y₂ satisfies a first-order equation and is known explicitly (Abel's formula). The same holds
for recurrences (the analogue is also called the Casoratian), and it gives the ratio zₙ/uₙ as an
explicit series.

We need one rough fact first, to know that zₙ/uₙ tends to 0.

**Lemma 7 (crude bound).** |zₙ| ≤ 1 for n ≥ 1.

*Proof.* ρₙ² has double zeros at t = 1,…,n, so (ρₙ²)′ vanishes there and zₙ = −Σ_{t>n} ρₙ(t)ρₙ′(t).
For t > n: |ρₙ(t)| ≤ 1/t, since each factor |(j−t)/(j+t)| is below 1. Also

    ρₙ′/ρₙ = Σ_{j=1}^{n} 1/(t−j) − Σ_{j=0}^{n} 1/(t+j);

the first sum lies between 0 and 1 + 1/2 + … + 1/n ≤ n, the second between 0 and (n+1)/t ≤ 1, so
|ρₙ′/ρₙ| ≤ n. Hence |zₙ| ≤ Σ_{t>n} n/t² < n·(1/n) = 1, as 1/t² < 1/(t−1) − 1/t. ∎

**Proposition 8.** For n ≥ 0,

    zₙ/uₙ = Σ_{k>n} 6/(k³uₖuₖ₋₁),      and for n ≥ 1:      0 < uₙζ(3) − vₙ < 3/(n²uₙ).

*Proof.* For k ≥ 1 let wₖ = uₖzₖ₋₁ − uₖ₋₁zₖ (the Wronskian). Substituting (A) for uₖ₊₁ and zₖ₊₁, the
middle terms cancel:

    (k+1)³wₖ₊₁ = (bₖuₖ − k³uₖ₋₁)zₖ − uₖ(bₖzₖ − k³zₖ₋₁) = k³wₖ.

So k³wₖ = w₁ = u₁z₀ − u₀z₁ = u₀v₁ − u₁v₀ = 6, that is

    zₖ₋₁/uₖ₋₁ − zₖ/uₖ = 6/(k³uₖuₖ₋₁)        (k ≥ 1).

Add these for k = n+1, …, J: zₙ/uₙ − z_J/u_J = Σ_{k=n+1}^{J} 6/(k³uₖuₖ₋₁). Let J → ∞: |z_J| ≤ 1 by
Lemma 7 and u_J ≥ a₁(J)² = J²(J+1)² → ∞, so z_J/u_J → 0. This gives the series. Its terms are positive,
and for k > n both uₖ and uₖ₋₁ are at least uₙ, so zₙ ≤ (6/uₙ)·Σ_{k>n}1/k³ < (6/uₙ)·1/(2n²). The last
step: 1/k³ < 1/((k−1)k(k+1)) = ½[1/((k−1)k) − 1/(k(k+1))], and these sum over k > n to
1/(2n(n+1)) < 1/(2n²). ∎

So no cancellation had to be estimated: one solution large forces the other small. (The simplest
instance of an exactly known Wronskian of a recurrence is Fibₖ₊₁Fibₖ₋₁ − Fibₖ² = (−1)ᵏ for the Fibonacci
numbers.) By hand: w₁ = 6 and w₂ = u₂z₁ − u₁z₂ = 5·351/4 − 73·6 = 3/4 = 6/2³. With n = 0 the series
reads ζ(3) = 6·Σ_{k≥1} 1/(k³uₖuₖ₋₁), the original series Σ1/k³ with each term divided by uₖuₖ₋₁/6. Its
partial sums are vₙ/uₙ: 6/5 = 1.2, then 351/292 = 1.2020548, then 62531/52020 = 1.20205690119, against
ζ(3) = 1.20205690316.

**Lemma 9 (growth).** uₙ₊₁ ≥ 30uₙ for n ≥ 15; hence uₙ ≥ 30^{n−15}u₁₅ ≥ 30^{n−15} for n ≥ 15.

*Proof.* By (A) and uₙ₋₁ ≤ uₙ, (n+1)³uₙ₊₁ ≥ (bₙ − n³)uₙ = (33n³+51n²+27n+5)uₙ. And
33n³+51n²+27n+5 − 30(n+1)³ = 3n³ − 39n² − 63n − 25, which equals 380 at n = 15 and is increasing for
n ≥ 15 (its derivative 9n² − 78n − 63 is positive there). ∎

(§10 needs a ratio above 27; 30 is round, and n = 15 is where this short proof starts to work. The
actual ratios uₙ₊₁/uₙ start at 5, 14.6, 19.8 and reach 30.9 at n = 15; the inequality already holds
from n = 12 (computed). Their limit is (1+√2)⁴ = 33.97…, the larger root of x + 1/x = 34
(Proposition 12 in §11.3; the proof of the theorem does not use it).)

---

## 10. Conclusion

**Imported fact.** dₙ = lcm(1,…,n) < 3ⁿ for every n ≥ 1 (Hanson 1972, Theorem 1; his proof is elementary
and ends with two checks against tables, §12), so dₙ³ < 27ⁿ. This is the one statement that the text
uses and does not prove. Alternatively the prime number theorem gives dₙ = e^{n+o(n)}, so dₙ³ < 21ⁿ for
large n. Either bound will do; we use 27ⁿ.

**Theorem (Apéry).** ζ(3) is irrational.

*Proof.* Put qₙ = dₙ³uₙ and pₙ = dₙ³vₙ, integers by Lemma 2. By Proposition 8 and Lemma 9, for n ≥ 15,

    0 < qₙζ(3) − pₙ < 3dₙ³/(n²uₙ) ≤ 3·27ⁿ/30^{n−15} = 3·30¹⁵·(27/30)ⁿ → 0.

By Lemma 1, ζ(3) is not rational. ∎

The proof is a race between three factors of dₙ and one factor uₙ, and it is won because 27 < 30. The
true sizes are dₙ³ ≈ e³ⁿ ≈ 20.09ⁿ and uₙ ≈ (1+√2)⁴ⁿ ≈ 33.97ⁿ (the second is Proposition 12; neither is used). As written the
proof works with any bound dₙ < cⁿ for large n with c³ < 30; a bound dₙ < 4ⁿ would not serve, since
4³ = 64. The last bound of the display is crude for small n (it falls below 1 only at n = 495); the
quantities themselves are small from the start: dₙ³zₙ = 0.0103, 0.0012, 0.00061, 0.00010 for
n = 1, 2, 3, 4.

---
## 11. Where each number comes from, and what lies around the proof

Nothing in this section is used in the proof of the theorem.

### 11.1 The numbers

| Number | Reason |
|---|---|
| ρₙ(t) | n+1 poles at 0,…,−n (the unknowns; sums give tails of ζ) and n zeros at 1,…,n (the equations; the first n terms vanish, and ρₙ(1) = 0 removes the boundary term of Lemma 3) |
| C(n,k)C(n+k,k) | Partial-fraction coefficients of ρₙ, up to sign; integers because the poles are consecutive |
| square, one derivative | The only one of three candidates that gives cubes, keeps the zeros, and loses ζ(2) |
| dₙ³ | Nothing divides by more than three numbers ≤ n |
| n³, (n+1)³ | Lemma 4: n³ = n⁴/n. The fourth power is t⁴ at t = n (a t² for each factor of ρₙ²); the division is by the n in 2n(2n+1) |
| cₙ = (2n+1)(3n²+3n+1) | Lemma 4: the middle weight, which the t² coefficient fixes, after clearing the common factor 2(2n+1) |
| 6 | Lemma 5: the ratio of the middle weight (3/2)(n+1)² to the outer weights (n+1)²/4 |
| 34n³+51n²+27n+5 | 6cₙ − (n³ + (n+1)³). Also (2n+1)(17n²+17n+5). Its leading coefficient is 34 = 6·6 − 2: the first 6 is the constant of (MIX), the second the leading coefficient of cₙ. For the equality of the two 6's there is only a heuristic reason (§11.3) |
| 6 in ζ(3) = 6Σ1/(k³uₖuₖ₋₁) | The Wronskian constant u₀v₁ − u₁v₀ = v₁ = 6, which is (MIX) at n = 0; see §11.3 |
| (1+√2)⁴ | Limit of uₙ₊₁/uₙ (Proposition 12; not used in the proof of the theorem), root of x + 1/x = 34 = 6² − 2 |
| 4(2n+1)(−2t²+t+(2n+1)²) | The certificate: the sum of the three functions differenced in §8 (two triples centred at a mixed product, one centred at a square) |

### 11.2 The staircase in numbers (z values numerical)

| index | 0 | ½ | 1 | 1½ | 2 | 2½ | 3 | 3½ | 4 |
|---|---|---|---|---|---|---|---|---|---|
| function | ρ₀² | ρ₁ρ₀ | ρ₁² | ρ₂ρ₁ | ρ₂² | ρ₃ρ₂ | ρ₃² | ρ₄ρ₃ | ρ₄² |
| u | 1 | 1 | 5 | 13 | 73 | 253 | 1445 | 5741 | 33001 |
| z | 1.202 | 0.2021 | 0.01028 | 0.00174 | 1.54e−4 | 2.61e−5 | 2.84e−6 | 4.84e−7 | 5.87e−8 |

Every three consecutive columns satisfy (MIX) or (SQ): 5 + 1 = 6·1, 73 + 5 = 6·13, 8·13 + 1·1 = 21·5,
27·253 + 8·13 = 95·73. The full-step ratios zₙ/zₙ₊₁ are 117, 67, 54, 48, 45, … and still decrease at
n = 12 (38.1); their limit is (1+√2)⁴ ≈ 34 (Proposition 12).

### 11.3 Four remarks and three propositions

- **What 6 means (heuristic).** At the pole t = −k the ratio ρₙ₊₁/ρₙ equals r = (n+1+k)/(n+1−k), and
  r² + 1 − 6r = 0 when r = 3 + 2√2 = (1+√2)², that is when k = (n+1)/√2. That is where the terms of uₙ are
  largest: aₖ(n) peaks at k ≈ n/√2 (numerically k/n = 0.7075 at n = 800). So 6 = λ + 1/λ with
  λ = (1+√2)², and a full step multiplies uₙ by about λ² and zₙ by about λ⁻² in the limit.
  (The limits are proved in Proposition 12 below, from (A); that the peak of the terms is the reason for
  them is the heuristic part.)
- **Why the two 6's agree (heuristic).** The constant of (MIX) is 6, and so is the limit of cₙ/n³ in
  (SQ); this is why 34 = 6·6 − 2. Let r₁ = u_{n+½}/uₙ and r₂ = uₙ₊₁/u_{n+½} be the growth over the two
  kinds of half-step. (MIX) divided by u_{n+½} reads r₂ + 1/r₁ = 6, exactly. Suppose one knew,
  without using (SQ), that the two ratios have limits. Then (SQ) divided by n³uₙ gives r₁ + 1/r₂ = c in the limit, with c = lim cₙ/n³. Subtracting,
  (r₁ − r₂)(1 + 1/(r₁r₂)) = c − 6: the two constants are equal exactly when the two kinds of half-step
  grow at the same rate. They should, because the table of §11.4 is symmetric: r₂ = U(n+1,n+1)/U(n,n+1)
  and r₁ = U(n+1,n)/U(n,n) are the same step in the first index, taken in two neighbouring rows, and
  neighbouring rows differ little when n is large. Numerically r₁ = 5.786, 5.807 and r₂ = 5.8272, 5.8278
  at n = 200, 400, against 3 + 2√2 = 5.8284 (`check/two_sixes.py`). The limits do exist and are both
  3 + 2√2 (Proposition 12 below), but that proof starts from (A), which already contains both 6's, so it
  cannot explain why they are equal. An explanation would be a proof, not using (SQ), that the ratio
  varies little from one row to the next; that is not proved here.
- **The 6 in the series.** ρ₁ρ₀ = 1/t² − 2/t + 2/(t+1) gives z_½ = ζ(3) − 1, and (MIX) at n = 0 says
  z₁ + z₀ = 6z_½, that is (5ζ(3) − v₁) + ζ(3) = 6ζ(3) − 6, so v₁ = 6. So the 6 in ζ(3) = 6Σ1/(k³uₖuₖ₋₁) is
  the 6 of (MIX). On half-steps, uₙz_{n+½} − zₙu_{n+½} = −1/(n+1)³ (exact check, n ≤ 5; it follows from
  (MIX) and k³wₖ = 6).
- **Why Lemma 3 carries the term ½F′(0).** For n = 0 the identity of Lemma 4 still holds (with no third
  term), but F_sq(t) = (0−t)(1+t)·ρ₀(t+1)² = −t/(t+1) has F_sq′(0) = −1: for n = 0 the double zero at t = 0 is
  missing. The relation then holds for u and fails for z by exactly the boundary term:
  z_½ − z₀ = 2·½F_sq′(0) = −1, and indeed (ζ(3) − 1) − ζ(3) = −1.
- **Proposition 10 (the functions F are forced).** Within the shape "a polynomial times ρₙ(t+1)²", for
  n ≥ 1, the functions F_sq and F_mix of Lemmas 4 and 5 and their weights are the only ones. Proof. In Lemma 5, let n ≥ 1 and F(t) = p(t)ρₙ(t+1)² with a polynomial
  p. Then F(t) − F(t−1) is ρₙ²/(n+1+t)² times p(t)t⁴/(t−n)² − p(t−1)(n+1+t)², and for a relation between
  ρₙ², ρₙ₊₁ρₙ, ρₙ₊₁² this must be a polynomial of degree at most 2. Then p(t)t⁴/(t−n)² is a polynomial,
  and as t−n does not divide t⁴, p(t) = (t−n)²q(t); the bracket becomes
  t⁴[q(t) − q(t−1)] + (n+1)²[2t² − (n+1)²]q(t−1). If q had degree d ≥ 1 and leading coefficient ℓ, the
  bracket would have degree d+3 (leading coefficient dℓ). So q is constant: F is F_mix
  (Lemma 5) up to a factor, and the weights 1, −6, 1 are forced for an F of this shape. (At n = 0,
  t−n = t and this argument does not apply.) The same argument serves Lemma 4: there the triple allows
  only simple poles at n and −n−1, so p = (n−t)(n+1+t)q, the bracket is
  t⁴[q(t) − q(t−1)] + [(2N+1)t² − N²]q(t−1), again of degree d+3 if q is not constant, and F is F_sq
  (Lemma 4) up to a factor.

**Proposition 11 (a count: why a recurrence of order two had to exist, and why it is the only one).** Let
n ≥ 1. For every polynomial p of degree at most 2, with H_p(t−1) = p(t)ρₙ(t)², the difference
H_p(t) − H_p(t−1) is a combination, with coefficients free of t, of the five staircase terms ρₙ₋₁²,
ρₙρₙ₋₁, ρₙ², ρₙ₊₁ρₙ, ρₙ₊₁². Consequently there is a p ≠ 0 for which the two mixed products do not occur: a
relation between ρₙ₋₁², ρₙ², ρₙ₊₁² whose right side is an exact difference. This p is unique up to a
constant factor: it is a multiple of the s of §8, and the relation is the same multiple of (A).

*Proof.* By rule (b), H_p(t) − H_p(t−1) is ρₙ(t)² times p(t+1)t⁴/((n−t)²(n+1+t)²) − p(t), a rational
function with poles only at t = n and t = −n−1, of order at most two, and bounded at infinity
(t⁴/((n−t)²(n+1+t)²) = 1 − 2/t + O(1/t²), and p(t+1)(1 − 2/t) − p(t) is bounded when deg p ≤ 2). Such
functions form a space of dimension 5 (a constant, and two partial-fraction coefficients at each of the
two poles). By rule (a) the five staircase terms from ρₙ₋₁² to ρₙ₊₁² are ρₙ² times (n+t)²/(n−t)²,
(n+t)/(n−t), 1, (n+1−t)/(n+1+t), (n+1−t)²/(n+1+t)², and these five functions are a basis of that space
(their poles are a double and a simple one at n, none, a simple and a double one at −n−1). So every p
gives a relation between five consecutive staircase terms, whose right side is a difference. Three
parameters in p, two linear conditions (the coefficients of the two mixed products vanish): at least one
p ≠ 0 satisfies both. The relation is not the empty one: H_p(t) = H_p(t−1) would make the rational
function H_p periodic, hence constant, and pρₙ² is not constant for p ≠ 0.

*Uniqueness.* The two conditions are independent, so the p that satisfy both form a space of dimension
exactly 3 − 2 = 1. To see it, use a basis of the polynomials of degree at most 2 for which the relation
is already known. Put x = n+1−t and y = n+t, so that x + y = 2n+1, and take p₁ = x², p₂ = y², p₃ = xy.
They are a basis: in terms of x alone they are x², (2n+1−x)² and (2n+1)x − x², and a combination
e₁p₁ + e₂p₂ + e₃p₃ = 0 gives e₂(2n+1)² = 0 (constant term), then e₃(2n+1) = 0 (coefficient of x), then
e₁ = 0. Their relations are the three identities of §8:

- p₁ = (n+1−t)² is Lemma 5 at n: the relation is ¼(n+1)²·(ρₙ₊₁² − 6ρₙ₊₁ρₙ + ρₙ²), in which ρₙ₊₁ρₙ has the
  coefficient −(3/2)(n+1)² and ρₙρₙ₋₁ the coefficient 0;
- p₂ = (n+t)² is Lemma 5 at n−1 (by rule (a), (n−t)²ρₙ₋₁² = (n+t)²ρₙ²): the relation is
  ¼n²·(ρₙ² − 6ρₙρₙ₋₁ + ρₙ₋₁²), in which ρₙ₊₁ρₙ has the coefficient 0 and ρₙρₙ₋₁ the coefficient −(3/2)n²;
- p₃ = (n+1−t)(n+t) is Lemma 4.

(The coefficients are well defined because the five staircase terms are linearly independent.) So for
p = e₁p₁ + e₂p₂ + e₃p₃ the coefficient of ρₙ₊₁ρₙ is −(3/2)(n+1)²e₁ + (…)e₃ and that of ρₙρₙ₋₁ is
−(3/2)n²e₂ + (…)e₃. As (n+1)² ≠ 0 and n² ≠ 0, the two conditions determine e₁ and e₂ from e₃: the
solutions form a line. The polynomial s = 4(n+1)p₁ + 4np₂ + 12(2n+1)p₃ of §8 is on it and is not 0, and
its relation is (A); so every solution is e·s for a constant e, with the relation e times (A). ∎

(Recomputed for n = 1,…,5 in `check/prior/count_check.py`. A p of degree 3 leaves the space, since the
function is then unbounded.) In this count Lemma 5 is the p that leaves only the upper three terms,
(n+1−t)², and Lemma 4 the p that leaves only the middle three, (n+1−t)(n+t). The principle is standard
(§12).

The last statement of this subsection proves the growth rates that the heuristic remarks above refer
to. It is not used in the proof of the theorem.

**Proposition 12 (the growth rates).** Let μ = (1+√2)⁴ = 17 + 12√2 = 33.97…, the larger root of
x + 1/x = 34 (the square of the λ of the first remark). Then

    uₙ₊₁/uₙ → μ,        zₙ₊₁/zₙ → 1/μ,        u_{n+½}/uₙ → 3 + 2√2,        uₙ₊₁/u_{n+½} → 3 + 2√2.

*Proof.* *The integers.* Put xₙ = uₙ₊₁/uₙ. Dividing (A) by (n+1)³uₙ,

    xₙ = θₙ − ηₙ/xₙ₋₁,        θₙ = bₙ/(n+1)³ → 34,        ηₙ = n³/(n+1)³ → 1.

By Lemma 9, xₙ ≥ 30 for n ≥ 15, and xₙ < θₙ < 34 always. Since μ = 34 − 1/μ,

    xₙ − μ = εₙ + (1/μ − 1/xₙ₋₁) = εₙ + (xₙ₋₁ − μ)/(μ·xₙ₋₁),        εₙ = (θₙ − 34) − (ηₙ − 1)/xₙ₋₁ → 0.

For n ≥ 16 the denominator μxₙ₋₁ is at least 900, so |xₙ − μ| ≤ |εₙ| + |xₙ₋₁ − μ|/900. The numbers
|xₙ − μ| are bounded (by 34); let L be their upper limit. The inequality gives L ≤ 0 + L/900, so L = 0.
(This is the usual argument for a contraction: the map x ↦ 34 − 1/x shrinks distances by a factor of at
least 900 on x ≥ 30, and μ is its fixed point there.)

*The half-steps.* By (MIX), u_{n+½}/uₙ = (xₙ + 1)/6 → (μ+1)/6 = (18 + 12√2)/6 = 3 + 2√2, and
uₙ₊₁/u_{n+½} = 6xₙ/(xₙ+1) → μ/(3+2√2) = 3 + 2√2, since (3+2√2)² = μ.

*The linear forms.* By Proposition 8, zₙ > 0 and

    (n+1)³uₙzₙ = Σ_{j≥1} τⱼ(n),        τⱼ(n) = 6·((n+1)³/(n+j)³)·(uₙ/u_{n+j})·(uₙ/u_{n+j−1}).

For fixed j, τⱼ(n) → 6μ^{−(2j−1)} as n → ∞ (first part), and for n ≥ 15, 0 < τⱼ(n) ≤ 6·30^{−(2j−1)}
(Lemma 9). So the tail Σ_{j>J} τⱼ(n) is at most 30^{−2J} for every n ≥ 15, the first J terms converge,
and therefore

    (n+1)³uₙzₙ → 6 Σ_{j≥1} μ^{−(2j−1)} = 6μ/(μ² − 1).

The Wronskian uₙ₊₁zₙ − uₙzₙ₊₁ = 6/(n+1)³ (proof of Proposition 8), divided by uₙzₙ, reads
xₙ − zₙ₊₁/zₙ = 6/((n+1)³uₙzₙ) → (μ²−1)/μ = μ − 1/μ. So zₙ₊₁/zₙ → 1/μ. ∎

The proof starts from (A), in which the two 6's are already equal (34 = 6·6 − 2). So it proves the
growth rates and does not explain that equality: the second remark above stays heuristic. In particular
zₙ = μ^{−n+o(n)} and uₙ = μ^{n+o(n)}, the "true sizes" quoted in §10. The convergence is slow, of order
1/n: uₙ₊₁/uₙ = 30.21, 32.98, 33.72 and zₙ/zₙ₊₁ = 38.05, 34.98, 34.22 at n = 12, 50, 200, and
(n+1)³uₙzₙ = 0.1988, 0.1821, 0.1781 there, against 6μ/(μ²−1) = 0.1768 (computed, `check/growth_rates.py`,
which also checks the two inequalities of the proof: the contraction inequality for 16 ≤ n ≤ 200 and the bound on τⱼ(n) for 15 ≤ n ≤ 60, j ≤ 20).

### 11.4 The wider picture: a table

The products ρₙρₘ for arbitrary n, m ≥ 0 can all be read in the two ways of §5.1 (ρₙρₘ = O(1/t²)). Put

    U(n,m) = Pol[ρₙρₘ] = Σₖ aₖ(n)aₖ(m),        Z(n,m) = Val[ρₙρₘ] = U(n,m)ζ(3) − V(n,m),

with V(n,m) rational (as in Lemma 2). Both tables are symmetric. The staircase is the diagonal and
the line next to it: uₙ = U(n,n), u_{n+½} = U(n+1,n), and the same for z. In this language (MIX) is a
relation between the diagonal and the line next to it, and (SQ) is the case m = n of a relation along a row:

**Row identity.** For n ≥ 1 and m ≥ 0, with M = m(m+1) and S(t) = t²ρₘ(t)ρₙ(t+1),

    (n+1)³(ρₙ₊₁ρₘ − ρₙρₘ) − n³(ρₙρₘ − ρₙ₋₁ρₘ) − 2M(2n+1)ρₙρₘ = −2(2n+1)·[ S(t) − S(t−1) ],        (ROW)

and so, for T = U and T = Z,

    (n+1)³ T(n+1,m) + n³ T(n−1,m) = [ n³ + (n+1)³ + 2m(m+1)(2n+1) ]·T(n,m)      (n ≥ 1, m ≥ 0).    (R)

Proof. By rule (a), ρₙ₊₁ − ρₙ = −2tρₙ/(n+1+t) and ρₙ − ρₙ₋₁ = −2tρₙ/(n−t). So

    (n+1)³(ρₙ₊₁ − ρₙ) − n³(ρₙ − ρₙ₋₁) = −2tρₙ·[(n+1)³(n−t) − n³(n+1+t)]/((n+1+t)(n−t)) = −2(2n+1)·W(t)·ρₙ(t),

with W(t) = t[(N+1)t − N]/(t² + t − N): the bracket is (2n+1)[N − (N+1)t] and the denominator is
−(t² + t − N). On the other side, rule (b) for ρₘ at t−1 gives S(t−1) = (t² − t − M)ρₘρₙ, and rule (b)
for ρₙ gives S(t) = t⁴ρₘρₙ/(t² + t − N); as t⁴ − (t² − t)(t² + t − N) = t[(N+1)t − N],
S(t) − S(t−1) = (W(t) + M)ρₙρₘ. Multiply the first display by ρₘ and subtract 2M(2n+1)ρₙρₘ. Lemma 3
applies to S: S(t) = t·(tρₘ(t))·ρₙ(t+1), where tρₘ(t) has no pole at 0 and takes the value 1 there, so
S has no pole at 0 and S′(0) = ρₙ(1) = 0 for n ≥ 1; its poles are at negative integers and at most
double; it has a finite limit at infinity. ∎

At m = n, S(t) = t²ρₙ(t)ρₙ(t+1) = −(n−t)(n+1+t)ρₙ(t+1)² by rule (b): minus F_sq (Lemma 4), and (ROW)
is (SQ-id), since n³ + (n+1)³ + 2N(2n+1) = cₙ.

*The weights are forced for this S.* Take arbitrary weights c′ and c in place of (n+1)³ and n³. Then
c′(ρₙ₊₁ − ρₙ) − c(ρₙ − ρₙ₋₁) = 2tρₙ·L(t)/(t² + t − N) with L(t) = (n·c′ − (n+1)c) − (c′ + c)t. For this,
times ρₘ, plus κ·ρₙρₘ, to be γ[S(t) − S(t−1)] one needs
2t·L(t) + κ(t² + t − N) = γ·(t[(N+1)t − N] + M(t² + t − N)). At t = 0: κ = γM (N ≠ 0). What is left is
2L(t) = γ[(N+1)t − N], so (n·c′ − (n+1)c)(N+1) = (c′ + c)N, that is c′·[n(N+1) − N] = c·[(n+1)(N+1) + N],
and n(N+1) − N = n³, (n+1)(N+1) + N = (n+1)³. So n³c′ = (n+1)³c: for a relation with this S the cubes
are forced, up to a common factor.

*Row 0 is the series itself.* U(n,0) = 1, and Z(n,0) = ζ(3) − H_n^{(3)}: indeed Z(0,0) = ζ(3),
Z(1,0) = z_½ = ζ(3) − 1, and at m = 0 the relation (R) reads (n+1)³(yₙ₊₁ − yₙ) = n³(yₙ − yₙ₋₁), which the
sequence ζ(3) − H_n^{(3)} satisfies (yₙ₊₁ − yₙ = −1/(n+1)³) with the same two starting values. So row 0
is ζ(3) minus its partial sums, and the cubes are those of Σ1/n³.

*The case n = 0.* Rule (a) gives ρ₁ − ρ₀ = −2tρ₀/(1+t), and the computation above holds with N = 0 and
no n³ term: ρ₁ρₘ − (1+2M)ρ₀ρₘ = −2[S(t) − S(t−1)], S(t) = t²ρₘ(t)ρ₀(t+1). Now S′(0) = ρ₀(1) = 1. So
U(1,m) = (1+2M)U(0,m), but Z(1,m) − (1+2M)Z(0,m) = −2·½S′(0) = −1: the boundary term of Lemma 3.

**A third identity (COL): one step along an antidiagonal.** For n, l ≥ 0 put a = n+1, b = l+1,
r = (b−a)(a² − ab + b²) and C(t) = (t−n)(t−l)ρₙ(t+1)ρ_l(t+1) (a function of t, not a
binomial coefficient). Then

    b³ρₙρ_{l+1} − a³ρₙ₊₁ρ_l − r·ρₙρ_l = 2(a−b)·[ C(t) − C(t−1) ],                                  (COL)

and so, for T = U and T = Z, (l+1)³T(n,l+1) = (n+1)³T(n+1,l) + r·T(n,l). Proof: by rule (a),
ρ_{l+1} = ρ_l(b−t)/(b+t) and ρₙ₊₁ = ρₙ(a−t)/(a+t), and over the denominator (t+a)(t+b) the left side is
2(a−b)ρₙρ_l·[(a²+b²)t² − a²b²]/((t+a)(t+b)). By rule (b), (t−n)ρₙ(t+1) = t²ρₙ(t)/(t+a), so
C(t) = t⁴ρₙρ_l/((t+a)(t+b)) and C(t−1) = (t−a)(t−b)ρₙρ_l; as t⁴ − (t²−a²)(t²−b²) = (a²+b²)t² − a²b²,
the difference C(t) − C(t−1) is the same expression without the factor 2(a−b). Lemma 3 applies: the
poles of C are at negative integers and at most double, C has a finite limit at infinity, and both
factors (t−n)ρₙ(t+1), (t−l)ρ_l(t+1) vanish at t = 0, so C′(0) = 0. ∎ At l = n, C is F_mix (Lemma 5),
and the identity reads ρₙρₙ₊₁ = ρₙ₊₁ρₙ.

### 11.5 The table is the known tables: two statements with proofs

They settle, for all n and m, comparisons with the literature that §12 would otherwise only compute in
a range.

*(DAVID) The table is David's, for all n, m.* In O. David's matrix field for ζ(3) (§12; his
Example 16 and Definitions 22, 26) the matrices are M_X(x,y) = [[0, 1], [−(x+1)⁶, a(x,y)]] with
a(x,y) = x³ + (x+1)³ + 2y(y−1)(2x+1), and M_Y(0,k) = [[k³, 1], [0, k³]] (rows listed in order), and
(P(n,y), Q(n,y)) is the second column of M_Y(0,1)⋯M_Y(0,y−1)·M_X(0,y)M_X(1,y)⋯M_X(n−1,y) (factors in
increasing order of the first argument from left to right: the order that his Remark 27 requires).
Claim: for all n, m ≥ 0,

    Q(n,m+1) = (n!m!)³·U(n,m),        P(n,m+1) = (n!m!)³·V(n,m).

Proof. Fix m and y = m+1. One more factor M_X(n,y) on the right makes the new second column equal to
the old first column plus a(n,y) times the old second, and makes the new first column −(n+1)⁶ times
the old second. So the second columns gₙ satisfy gₙ₊₁ = a(n,m+1)gₙ − n⁶gₙ₋₁ for n ≥ 1, with
a(n,m+1) = n³ + (n+1)³ + 2M(2n+1); divided by (n!m!)³ this is (R) for both entries. The start:
M_Y(0,k) = k³·[[1, 1/k³], [0, 1]], so the product of the M_Y is A = (m!)³[[1, H_m^{(3)}], [0, 1]] (the identity for m = 0), and
g₀ = (m!)³(H_m^{(3)}, 1), g₁ = (first column of A) + (1+2M)g₀ = (m!)³(1 + (1+2M)H_m^{(3)}, 1+2M). On
our side U(0,m) = 1 and U(1,m) = 1 + 2M (the formula for U), V(0,m) = H_m^{(3)} (§11.4, row 0, and the
symmetry), and V(1,m) = (1+2M)V(0,m) + 1, which is the case n = 0 of §11.4: Z(1,m) − (1+2M)Z(0,m) = −1.
So (V, U) and gₙ/(n!m!)³ agree at n = 0 and n = 1, and both satisfy (R) for n ≥ 1 (V does because U and Z do and (R) is linear), whose leading
coefficient (n+1)³ is not 0: they agree for all n. ∎ The proof uses one row of his field and its
axis x = 0; his conservation identity is not needed for it. The term +1 in V(1,m), the boundary term
of §11.4 at n = 0, is on his side the first column of A.

*(PADÉ) The table is the table of Prévost's Padé approximants, for all n, m.* With Pₙ, Qₙ and ϕ as
quoted in §12 (Qₙ(m) meaning the value at m of the polynomial Qₙ), Z(n,m) = Pₙ(m)ϕ(m) − Qₙ(m) for all
n, m ≥ 0. Proof. Put hₖ(m) = (−1)ᵏVal[ρₘ(t)/(t+k)]. By (3.2) for ρₙ, Z(n,m) = Σₖ aₖ(n)hₖ(m); and
Pₙ(m)ϕ(m) − Qₙ(m) = Σₖ aₖ(n)Dₖ(m), where Dₖ(m) = aₖ(m)ϕ(m) − Σ_{j=1}^{k}(−1)^{j−1}R_{k,j}(m)/(2j³) and
R_{k,j}(x) is the polynomial C(x,k)C(x+k,k)/(C(x,j)C(x+j,j)). It suffices to show hₖ = Dₖ. For k = 0:
h₀(m) = Z(0,m) = ζ(3) − H_m^{(3)} = ϕ(m) = D₀(m). For k ≥ 1, since
C(x,k)C(x+k,k) = C(x,k−1)C(x+k−1,k−1)·(x−k+1)(x+k)/k² and (m−k+1)(m+k) = M − k² + k,

    k²Dₖ(m) − (M − k² + k)Dₖ₋₁(m) = (−1)ᵏ/(2k).

The hₖ satisfy the same recursion, by Lemma 3 applied to F_k(t) = t²ρₘ(t)/(t+k): rule (b) at t−1 and
the divisions t² = (t+k)(t−k) + k², t² − t − M = (t+k−1)(t−k) + (k² − k − M) give
F_k(t) − F_k(t−1) = ρₘ(t)·[k²/(t+k) + (M − k² + k)/(t+k−1)]; F_k has no pole at 0, poles of order at most two
at negative integers and a finite limit at infinity, and F_k′(0) = 1/k (the value of tρₘ(t) at 0 is 1),
so Val of the right side is 1/(2k). Induction on k. ∎ Consequence, by the symmetry Z(n,m) = Z(m,n):
for m ≤ n, Z(n,m) = Σₖ aₖ(n)aₖ(m)(ζ(3) − c_{n,k}) with van der Poorten's numbers c_{n,k} of §12 (for
k ≤ m ≤ n, Dₖ(n) = aₖ(n)(ζ(3) − c_{n,k})).

### 11.6 The same two steps for ζ(2)

A test of the method: does the way the two functions F_sq, F_mix were found in
§7.2 give anything for another constant? It gives Apéry's recurrence for ζ(2), with two changes, each
with a reason, and a third for log 2. The reading at the positive integers is now Val₂[Q] = Σ_{t≥1} Q(t), with no derivative (the index 2 is for ζ(2)): a double pole A/(t+k)²
summed over t ≥ 1 is already A(ζ(2) − H_k^{(2)}). Pol stays the sum of the double-pole coefficients.
Lemma 3 becomes: if F has poles of order at most two at negative integers and tends to 0 at infinity,
then Pol[F(t) − F(t−1)] = 0 and Val₂[F(t) − F(t−1)] = −F(0) (the sum telescopes to F(J) − F(0)).

*First change: the second factor.* The square ρₙ² is now useless: without the derivative its terms
are ≥ 0, and those with t ≥ 2N alone add up to at least 1/(8N) (there |tρₙ(t)| = ∏_{j=1}^{n}(1 − 2j/(t+j)) ≥ 1 − N/t ≥ ½;
Σ_{t≥2N} 1/t² ≥ 1/(2N)), so d_n² times the sum is at least d_n²/(8N), which does not tend to 0. So keep ρₙ for its zeros and take as second factor the
combination of 1/t, …, 1/(t+m) that decays fastest at infinity, the one with constant numerator:

    σₘ(t) = m!/(t(t+1)⋯(t+m)) = Σₖ (−1)ᵏC(m,k)/(t+k),
    σₘ₊₁(t) = σₘ(t)·(m+1)/(t+m+1),        (t−1)·σₘ(t−1) = (t+m)·σₘ(t).

Its signs are those of (3.2), so the double-pole coefficients of ρₙσₘ are aₖ(n)C(m,k) ≥ 0. Put
U₂(n,m) = Pol[ρₙσₘ] = Σₖ aₖ(n)C(m,k) and Z₂(n,m) = Val₂[ρₙσₘ] (the series converges, and as in Lemma 2 the
simple-pole coefficients add up to 0, so Z₂(n,m) = U₂(n,m)ζ(2) minus a rational number). On the diagonal
U₂(n,n) = Σₖ C(n,k)²C(n+k,k) = 1, 3, 19, 147, …, and Z₂(1,1) = 3ζ(2) − 5, Z₂(2,2) = 19ζ(2) − 125/4. The
table is not symmetric.

*Along a row.* Try S₂(t) = p(t)σₘ(t)ρₙ(t+1), as S in §11.4. The shift rule of σₘ produces the factor t−1
where that of ρₘ produced (t−1)², so p(t) = t instead of t²: S₂(t−1) = (t+m)ρₙσₘ and
S₂(t) = t³ρₙσₘ/(t² + t − N). So

    S₂(t) − S₂(t−1) = (W₂(t) − m)ρₙσₘ,        W₂(t) = t(N−t)/(t² + t − N)

(as t³ − t(t² + t − N) = t(N−t)). The weights are again forced up to a common factor for this S₂, by the
computation of §11.4. Take arbitrary weights c′, c; as there,
c′(ρₙ₊₁ − ρₙ) − c(ρₙ − ρₙ₋₁) = 2tρₙ·L(t)/(t² + t − N) with L(t) = (n·c′ − (n+1)c) − (c′ + c)t. For this,
times σₘ, plus κ·ρₙσₘ, to be γ[S₂(t) − S₂(t−1)] one needs

    the polynomial equation:   2t·L(t) + κ(t² + t − N) = γ[ t(N−t) − m(t² + t − N) ],
    at t = 0:                  κ = −γm        (N ≠ 0),
    what is left:              2L(t) = γ(N − t).

The last line says that L is proportional to N − t: n·c′ − (n+1)c = N(c′ + c), that is
c′(n − N) = c(n + 1 + N), and n − N = −n², n + 1 + N = (n+1)². So n²c′ = −(n+1)²c: the weights are now
squares, with opposite signs. With c′ = (n+1)², c = −n²: c′ + c = 2n+1, γ = 2(2n+1), κ = −2m(2n+1), and
the middle coefficient is −(n+1)² + n² − 2m(2n+1) = −(2n+1)(2m+1):

    (n+1)²ρₙ₊₁σₘ − (2n+1)(2m+1)ρₙσₘ − n²ρₙ₋₁σₘ = 2(2n+1)·[ S₂(t) − S₂(t−1) ],     S₂(t) = tσₘ(t)ρₙ(t+1).

For n ≥ 1, S₂(0) = ρₙ(1) = 0, and S₂ tends to 0. So for T = U₂ and T = Z₂, n ≥ 1, m ≥ 0:
(n+1)²T(n+1,m) = (2n+1)(2m+1)T(n,m) + n²T(n−1,m).

*Along the diagonal.* Try G₂(t) = p(t)ρₙ(t+1)σₙ(t+1), both factors shifted, as the F_mix of Lemma 5. Now p(t) = t − n
(instead of (t−n)²) cancels what rule (b) produces. With n′ = n+1 and β = n′ + t,
aρₙ₊₁σₙ₊₁ + bρₙσₙ − cρₙ₊₁σₙ = ρₙσₙ·[(a+b−c)n′² + (2b−a)n′t + (b+c)t²]/β² and
G₂(t) − G₂(t−1) = n′ρₙσₙ·[n′² + n′t − t²]/β²; the first bracket is a multiple of the second exactly when
a+b−c = 2b−a = −(b+c), that is a = −2b, c = −5b. So, up to a common
factor, the numbers are 2, −1, 5 in place of 1, 1, 6:

    2ρₙ₊₁σₙ₊₁ − ρₙσₙ − 5ρₙ₊₁σₙ = −(4/(n+1))·[ G₂(t) − G₂(t−1) ],     G₂(t) = (t−n)ρₙ(t+1)σₙ(t+1).

G₂(0) = 0 for every n ≥ 0 (ρₙ(1) = 0 for n ≥ 1; the factor t for n = 0), and G₂ tends to 0. So
2T(n+1,n+1) − T(n,n) = 5T(n+1,n) for n ≥ 0.

*Second change: no symmetry.* In §8 one sequence of half-step numbers served on both sides of yₙ, because Z(n−1,n) = Z(n,n−1); that is lost. It is replaced by an
identity with no telescoping at all, (ρₙ + ρₙ₊₁)σₙ = 2ρₙσₙ₊₁ (rule (a) for ρₙ and its analogue for σₙ:
both sides are 2(n+1)ρₙσₙ/(t+n+1)), so T(n,n) + T(n+1,n) = 2T(n,n+1).

*The recurrence.* Let yₙ = T(n,n) (n ≥ 0), and let n ≥ 1. The diagonal relation gives T(n+1,n) = (2yₙ₊₁ − yₙ)/5; the
last identity and the diagonal relation, both at n−1, give T(n−1,n) = (yₙ + 2yₙ₋₁)/5. Put these into
the row relation at m = n and multiply by 5/2:

    (n+1)²yₙ₊₁ = (11n² + 11n + 3)yₙ + n²yₙ₋₁,        11n² + 11n + 3 = ½[ 5(2n+1)² + n² + (n+1)² ],

for the integers U₂(n,n) and for the numbers Z₂(n,n) alike. This is Apéry's recurrence for ζ(2), and
since the starting values are 1, 3 and ζ(2), 3ζ(2) − 5, the numbers Z₂(n,n) are his approximations
(van der Poorten's report, p. 195 and p. 199; what is known here is in §12). By hand, n = 1: 4y₂ = 25y₁ + y₀ is 4·19 = 75 + 1 for the integers
and 4(19ζ(2) − 125/4) = 25(3ζ(2) − 5) + ζ(2) for the sums.

**ζ(2) is irrational, by the same five questions.** In this paragraph only, write u*ₙ = U₂(n,n) and
z*ₙ = Z₂(n,n); both satisfy the recurrence just proved (n ≥ 1), with u*₀ = 1, u*₁ = 3 and z*₀ = ζ(2),
z*₁ = 3ζ(2) − 5.

*Integers* (question 3). As in Lemma 2, ρₙσₙ = Σₖ[A*ₖ/(t+k)² + B*ₖ/(t+k)] with A*ₖ = aₖ(n)C(n,k) and
B*ₖ = Σ_{l≠k}(−1)^{k+l}[aₖ(n)C(n,l) + a_l(n)C(n,k)]/(l−k). The summand of B*ₖ changes sign when k and l
are exchanged, so ΣₖB*ₖ = 0, and the simple poles can be summed as Σ_{t≥1}B*ₖ[1/(t+k) − 1/t] = −B*ₖH_k^{(1)}.
Hence z*ₙ = u*ₙζ(2) − rₙ with rₙ = ΣₖA*ₖH_k^{(2)} + ΣₖB*ₖH_k^{(1)}, and dₙ²rₙ is an integer: for k ≤ n,
dₙ²H_k^{(2)}, dₙH_k^{(1)} and dₙB*ₖ are integers (the last because 1 ≤ |l−k| ≤ n). By hand: r₁ = 5,
r₂ = 125/4.

*Sign and a crude bound* (question 4). For n ≥ 1 the terms with t ≤ n vanish, and for t > n each term
has the sign (−1)ⁿ of (1−t)⋯(n−t), with |ρₙ(t)| ≤ 1/t and 0 < σₙ(t) ≤ 1/t. So (−1)ⁿz*ₙ > 0 and
|z*ₙ| < Σ_{t>n}1/t² < 1/n. There is no derivative here, so the terms do not change sign and nothing
cancels: unlike §6.1, the sign comes for free.

*Growth.* The recurrence has +n²u*ₙ₋₁ with u*ₙ₋₁ > 0, so (n+1)²u*ₙ₊₁ ≥ (11n²+11n+3)u*ₙ for n ≥ 1. As
11n²+11n+3 − 3(n+1)² = 8n²+5n ≥ 0 and u*₁ = 3u*₀, u*ₙ₊₁ ≥ 3u*ₙ for n ≥ 0; and as
11n²+11n+3 − 10(n+1)² = n²−9n−7 ≥ 3 for n ≥ 10, u*ₙ₊₁ ≥ 10u*ₙ there, so u*ₙ ≥ 10^{n−10}u*₁₀ ≥ 10^{n−10}
for n ≥ 10.

*Smallness.* For w*ₖ = u*ₖz*ₖ₋₁ − u*ₖ₋₁z*ₖ (k ≥ 1) the recurrence gives (k+1)²w*ₖ₊₁ = −k²w*ₖ (the sign of
the term n²yₙ₋₁ is now +, which flips the Wronskian at each step), and w*₁ = 3ζ(2) − (3ζ(2) − 5) = 5. So
z*ₖ₋₁/u*ₖ₋₁ − z*ₖ/u*ₖ = 5(−1)^{k−1}/(k²u*ₖu*ₖ₋₁) for k ≥ 1; adding these and using z*_J/u*_J → 0 (crude bound),

    z*ₙ/u*ₙ = 5 Σ_{k>n} (−1)^{k−1}/(k²u*ₖu*ₖ₋₁)  (n ≥ 0),     so |z*ₙ| ≤ (5/u*ₙ)Σ_{k>n}1/k² < 5/(n·u*ₙ)  (n ≥ 1),

since u*ₖu*ₖ₋₁ ≥ (u*ₙ)² for k > n (growth). With n = 0 the series reads ζ(2) = 5/3 − 5/228 + 5/25137 − …,
with partial sums rₙ/u*ₙ = 5/3, 125/76 = 1.64474, 8705/5292 = 1.644936, against ζ(2) = 1.644934.

**Theorem (Apéry).** ζ(2) is irrational.

*Proof.* qₙ = dₙ²u*ₙ and pₙ = dₙ²rₙ are integers, dₙ² < 9ⁿ by the bound cited in §10, and for n ≥ 10

    0 < (−1)ⁿ(qₙζ(2) − pₙ) = dₙ²|z*ₙ| < 5·9ⁿ/(n·10^{n−10}) → 0.

Lemma 1, applied to the integers (−1)ⁿqₙ and (−1)ⁿpₙ, shows that ζ(2) is not rational. ∎

The race is 9 against 10, where that of §10 was 27 against 30. (The true sizes are dₙ² ≈ e^{2n} ≈ 7.39ⁿ,
by the prime number theorem, and u*ₙ ≈ ((1+√5)/2)^{5n} ≈ 11.09ⁿ, not proved here; neither is used.) The
bound dₙ < 4ⁿ would not serve in this argument either: u*ₙ₊₁ < 12u*ₙ (the recurrence with u*ₙ₋₁ ≤ u*ₙ), so
5·16ⁿ/(n·u*ₙ) → ∞. The quantities themselves are small from the start: dₙ²|z*ₙ| = 0.065, 0.015, 0.0089,
0.0025 for n = 1, 2, 3, 4 (computed). The theorem, the approximations, the recurrence and its starting
values are Apéry's (van der Poorten's report, p. 195), and the Wronskian step is the one that report
gives for ζ(3) (its §5). Nothing in this paragraph is claimed as new: it is here to show that the five
questions of §1, asked again, are answered by the same ideas, with the recurrence coming from the two
identities above (recomputed in `check/zeta2/irrationality.py`).

*Third change, for log 2: no table is needed.* One function suffices:
(n+1)ρₙ₊₁ − 3(2n+1)ρₙ + nρₙ₋₁ = −2(2n+1)[ρₙ(t+1) + ρₙ(t)] for n ≥ 1, and a sum F(t+1) + F(t) telescopes
when summed with alternating signs, in both readings: Σ_{t≥1}(−1)^{t−1}[F(t+1) + F(t)] = F(1) when F
tends to 0, and the alternating sum Σ_{k≥0}(−1)ᵏ(coefficient of 1/(t+k)) of F(t+1) + F(t) is 0 when F has no pole at t = 1 (the coefficient at k of F(t+1) is that of F at k−1). Here
F = ρₙ and F(1) = ρₙ(1) = 0. So, for n ≥ 1, (n+1)yₙ₊₁ = 3(2n+1)yₙ − nyₙ₋₁ holds for
Σₖ aₖ(n) = 1, 3, 13, 63, … and for the numbers Σ_{t≥1}(−1)^{t−1}ρₙ(t), which are log 2, 3 log 2 − 2, ….

**The ζ(2) table is a known table, for all n, m.** As §11.5 does for ζ(3); the three paragraphs below
are not used elsewhere. In the irrationality paragraph above, rₙ = V₂(n,n) in the notation introduced
here.

*The case n = 0 of the row identity.* Rule (a) gives ρ₁ = ρ₀(1−t)/(1+t), and with
S₂(t) = tσₘ(t)ρ₀(t+1) = tσₘ(t)/(t+1) one has S₂(t) = t²ρ₀σₘ/(t+1) and S₂(t−1) = (t+m)ρ₀σₘ, so

    ρ₁σₘ − (2m+1)ρ₀σₘ = ρ₀σₘ·[ −2t/(t+1) − 2m ] = 2[ S₂(t) − S₂(t−1) ]:

the identity of the row relation with n = 0 and no n² term. Now S₂(0) = 1 (the value of tσₘ(t) at 0 is
m!/m! = 1, and ρ₀(1) = 1); S₂ = m!/((t+1)²(t+2)⋯(t+m)) (just 1/(t+1) for m = 0) has poles only at
negative integers, of order at most two, and tends to 0. So U₂(1,m) = (2m+1)U₂(0,m), but
Z₂(1,m) − (2m+1)Z₂(0,m) = 2·(−S₂(0)) = −2: the boundary term, as in §11.4.

*Column 0 is the series itself.* U₂(0,m) = 1 and Z₂(0,m) = ζ(2) − H_m^{(2)}. Indeed
Z₂(0,0) = Σ_{t≥1} 1/t² = ζ(2), and for m ≥ 1, by the step rule of σₘ,
ρ₀σₘ₋₁ − ρ₀σₘ = σₘ₋₁(t)/(t+m) = σₘ(t)/m, while σₘ(t) = σₘ₋₁(t) − σₘ₋₁(t+1) (both are
(m−1)!/((t+1)⋯(t+m−1)) times 1/t − 1/(t+m)), so Σ_{t≥1} σₘ(t) = σₘ₋₁(1) = 1/m and
Z₂(0,m) = Z₂(0,m−1) − 1/m². With V₂(n,m) = U₂(n,m)ζ(2) − Z₂(n,m), the rational part: V₂(0,m) = H_m^{(2)},
U₂(1,m) = 2m+1 (the formula for U₂) and V₂(1,m) = (2m+1)H_m^{(2)} + 2.

*(DAVID-2) The table is David's ζ(2) field, for all n, m.* In O. David's matrix field of his Example 19,
item 2 (row ḡ(x,y) = g(x,−y), C = 0; it is also the dual field of his Example 25),
f(x,y) = x² + 2xy + 2y², f̄(x,y) = x² − 2xy + 2y², b(x) = x⁴, and his Theorem 23 gives
M_X(x,y) = [[0, 1], [(x+1)⁴, (2x+1)(2y−1)]] and M_Y(0,k) = [[2k², 1], [0, 2k²]] (rows listed in order;
(2x+1)(2y−1) = f(x,y) − f̄(x+1,y), f(0,k) = f̄(0,k) = 2k², b(0) = 0). By his Definition 26,
(P(n,y), Q(n,y)) is the second column of M_Y(0,1)⋯M_Y(0,y−1)·M_X(0,y)M_X(1,y)⋯M_X(n−1,y). Claim: for all
n, m ≥ 0,

    Q(n,m+1) = (n!)²(m!)²2ᵐ·U₂(n,m),        P(n,m+1) = (n!)²(m!)²2ᵐ·½V₂(n,m).

Proof. Fix m and y = m+1. One more factor M_X(n,y) on the right makes the new second column equal to
the old first column plus (2n+1)(2m+1) times the old second, and makes the new first column (n+1)⁴
times the old second. So the second columns gₙ satisfy gₙ₊₁ = (2n+1)(2m+1)gₙ + n⁴gₙ₋₁ for n ≥ 1; with
gₙ = (n!)²ωₘhₙ, ωₘ = (m!)²2ᵐ, and division by (n!)²ωₘ this is (n+1)²hₙ₊₁ = (2n+1)(2m+1)hₙ + n²hₙ₋₁, the
row relation, for both entries. The start: M_Y(0,k) = 2k²·[[1, 1/(2k²)], [0, 1]], so the product of the
M_Y is A = ωₘ[[1, ½H_m^{(2)}], [0, 1]] (the identity for m = 0), and g₀ = ωₘ(½H_m^{(2)}, 1),
g₁ = (first column of A) + (2m+1)g₀ = ωₘ(1 + (2m+1)·½H_m^{(2)}, 2m+1). On our side (the two paragraphs
above) (½V₂, U₂) is (½H_m^{(2)}, 1) at n = 0 and (1 + (2m+1)·½H_m^{(2)}, 2m+1) at n = 1. So (½V₂, U₂) and
gₙ/((n!)²ωₘ) agree at n = 0 and n = 1, and both satisfy the row relation for n ≥ 1 (V₂ does because U₂
and Z₂ do and the relation is linear), whose leading coefficient (n+1)² is not 0: they agree for all
n. ∎ As for ζ(3), the proof uses one row of his field and its axis x = 0, not his conservation
identity. The boundary term −2 of the case n = 0 is, on his side, the first column of A; the factor ½
comes from f(0,k) = 2k² (his P/Q is half of V₂/U₂).

What is proved here and what is not: the identities and the three recurrences are proved (each
identity by rules (a), (b) and their analogues for σₘ, as in §7; recomputed in `check/zeta2/`,
symbolically in n and m and for n, m ≤ 8). That the weights and the numbers 2, −1, 5 are forced, for this S₂ and this G₂, is shown above. The two uniqueness statements are proved in the next two paragraphs.

*G₂ is the only function of its shape* (n ≥ 1). Let G(t) = p(t)ρₙ(t+1)σₙ(t+1) tend to 0 at infinity,
with G(t) − G(t−1) a combination of ρₙ₊₁σₙ₊₁, ρₙσₙ, ρₙ₊₁σₙ. As in Proposition 10, p = (t−n)q, and
G(t) − G(t−1) is ρₙσₙ/(n′+t)² times the bracket

    t³[q(t) − q(t−1)] + n′(n′² + n′t − t²)q(t−1),

which must have degree at most 2. If q has degree d ≥ 1 and leading coefficient ℓ, the coefficient of
t^{d+2} in the bracket is (d − n − 1)ℓ. The variant of Lemma 3 needs G → 0, that is d ≤ n, so this
coefficient is not 0 and the bracket has degree d + 2 ≥ 3. So q is constant. (A q of degree n+1 can
give a quadratic bracket, for example q = t² + 7t at n = 1, but then G tends to a nonzero constant.)

*p(t) = t is the only numerator in S₂* (n ≥ 1, m ≥ 0). Let p be a polynomial such that
S(t) = p(t)σₘ(t)ρₙ(t+1) satisfies the two conditions of the variant of Lemma 3, S → 0 and S(0) = 0, and
such that S(t) − S(t−1) is a combination, with coefficients free of t, of ρₙ₊₁σₘ, ρₙσₘ, ρₙ₋₁σₘ. Near
t = 0, tσₘ(t) → 1 and ρₙ(t+1)/t → ρₙ′(1) = −1/N (the factor 1 − s of ρₙ(s) vanishes at s = 1, and the
rest is (n−1)!/(n+1)! there), so S(0) = −p(0)/N and p(t) = t·q(t) with q a polynomial. At infinity
σₘ(t)ρₙ(t+1) is of exact order t^{−m−2}, so S → 0 means deg q ≤ m. By rule (b) and the shift rule of σₘ,
S(t) − S(t−1) = E(t)·ρₙσₘ with

    E(t) = t³q(t)/(t² + t − N) − (t+m)·q(t−1)
         = t[q(t) − q(t−1)] − q(t) − m·q(t−1) + q(t)·((N+1)t − N)/(t² + t − N),

using t³ = (t² + t − N)(t−1) + (N+1)t − N. By rule (a) the three allowed functions are ρₙσₘ times
(n+1−t)/(n+1+t), 1, (n+t)/(n−t), all bounded at infinity, so E must be bounded at infinity. If q had
degree d ≥ 1 and leading coefficient ℓ, the first term of E would contribute dℓtᵈ, the next two
−(1+m)ℓtᵈ, the last only O(t^{d−1}): the coefficient of tᵈ in E would be (d − 1 − m)ℓ, which is not 0 as
d ≤ m, and E would be unbounded. So q is a constant, p is a multiple of t, and the weights are then
those computed above. Both conditions are needed: a q of degree m+1 can make E bounded (the coefficient
above vanishes), but then S tends to a nonzero constant; and at n = 1 the constant p = 1 gives a
relation, with S(0) = −½ (recomputed for n, m ≤ 8 in `check/zeta2/uniqueness_s2.py`).

The irrationality of ζ(2) is
proved in the paragraph above, given the cited bound on dₙ. The cubes of Lemma 4 have become squares and the 6 a 5; the text has no explanation of the 5
beyond the computation.

---

### 11.7 What is verified, and how

Three kinds of support, kept apart. **Proved**: a full proof is written in this text. **Computed**: a
script in `check/` recomputes it, over the stated range. **Lean**: a declaration of the Lean project in
this repository (`lean/`, library `Zeta3`) that builds under the pinned toolchain with no `sorry` and
only the standard axioms.

| Statement | Proved | Computed (script, range) | Lean (this repository) |
|---|---|---|---|
| Lemma 1 | §2 | — | `Zeta3.criterion` |
| (3.2); rules (a), (b) | §3 | symbolic, n ≤ 5 | rules (a), (b): `Zeta3.rho_succ`, `Zeta3.rho_shift` (ρₙ defined as a product over any field; (b) for t ≠ −(n+1)) |
| The three candidates of §4 | §4 (the coefficient (−1)ⁿ); the sizes are computed | the sums for n = 1, 2; ρ₁³ | — |
| Lemma 2: uₙ integer, zₙ = uₙζ(3) − vₙ, dₙ³vₙ integer | §5 | v₀, v₁, v₂ exactly; dₙ³vₙ ∈ ℤ for n ≤ 8; zₙ = uₙζ(3) − vₙ to 20 digits, n ≤ 4 | for uₙ = Σaₖ(n)² (the sum is the definition in Lean): `Zeta3.aperyU_pos`, `Zeta3.aperyU_mono` (with `Zeta3.aCoeff_mono`), `Zeta3.aperyU_zero`, `Zeta3.aperyU_one`, `Zeta3.aperyU_two` |
| Lemma 3 (Pol = 0, Val = ½F′(0)) | §6 | on examples, and the boundary term −1 at n = 0 (20 digits) | — |
| Lemma 4: the identity (SQ-id) and the relation (SQ) | §7.3 | the identity symbolically, n = 1..6; (SQ) exactly for u (n ≤ 12) and for the rational parts v (n ≤ 8) | the identity: `Zeta3.row_identity` at m = n (stated for general m, with S(t) = t²ρₘ(t)ρₙ(t+1) written out; at m = n, S = −F by rule (b), a step not in Lean), using `Zeta3.lemma4` and `Zeta3.rho_succ_shift` |
| Lemma 5: the identity (MIX-id) and the relation (MIX) | §7.4 | the identity symbolically, n = 0..6; (MIX) exactly for u and v, as above | the identity: `Zeta3.six_identity` (all n ≥ 0; t ≠ −(n+1)) |
| Proposition 6: (A) for u and z | §8 | u exactly, n ≤ 12; z to 20 digits, n ≤ 3 | `Zeta3.apery_of_row_and_six`: (R) and (MIX) imply (A), for an abstract symmetric table (the elimination of §8, in the language of §11.4). For the integers uₙ, (A) itself: `Zeta3.aperyU_recurrence` (and `Zeta3.aperyU_recurrence_shift`), proved with the classical certificate B(n,k) (`Zeta3.recTerm_succ`), not through Lemmas 4 and 5 |
| The certificate s(t) as a sum of three pieces | §8 | symbolic in n; the identity for n = 1..4 | — |
| Lemma 7 | §9 | 0 < zₙ < 1 for n ≤ 4 | — |
| Proposition 8 | §9 | k³(uₖ₋₁vₖ − uₖvₖ₋₁) = 6 exactly, k ≤ 8; 0 < zₙ < 3/(n²uₙ), n ≤ 4 | for two abstract solutions of (A): `Zeta3.wronskian_step`, `Zeta3.wronskian_const`, `Zeta3.series_partial`. Not in Lean: w₁ = 6, the limit, the bound |
| Lemma 9 | §9 | uₙ₊₁ ≥ 30uₙ for n = 15..39; holds from n = 12, fails at n = 11 | `Zeta3.growth_step`, `Zeta3.growth_pow` (abstract); for Apéry's uₙ: `Zeta3.aperyU_growth` (given (A)), `Zeta3.aperyU_growth_uncond` (no hypothesis) |
| lcm(1,…,n) < 3ⁿ | not proved here: cited (§10, §12) | — | — |
| The theorem | §10, given the cited bound | — | — |
| §11.1–§11.3: the staircase table; the half-step Wronskian; how far F is forced (Proposition 10); the count (Proposition 11: existence and uniqueness); the growth rates (Proposition 12) | the half-step Wronskian, the forcing of F, the count (existence and uniqueness, all n ≥ 1) and the growth rates (from (A); not used): §11.3; the table is computed | the table for index ≤ 4; the count for n = 1..5 (`check/prior/count_check.py`); the three ratios and (n+1)³uₙzₙ at n = 12, 50, 100, 200 and the two inequalities of the proof of Proposition 12 (the contraction inequality for 16 ≤ n ≤ 200 and the bound on τⱼ(n) for 15 ≤ n ≤ 60, j ≤ 20; `check/growth_rates.py`) | — |
| §11.4: (ROW), (R), the forced weights, row 0, the case n = 0, (COL) | §11.4 | symbolic, n = 1..5, m = 0..3; (COL) exactly for n, l ≤ 6 | (ROW): `Zeta3.row_identity` (all n ≥ 1, m ≥ 0; away from the poles) |
| §11.5: (DAVID), (PADÉ) | §11.5 | exactly for n, m ≤ 6 (`check/prior/david_allnm_check.py`, `prevost_allnm_check.py`) | — |
| §11.6: the ζ(2) identities and recurrence; the irrationality of ζ(2); the two uniqueness statements; the table is David's ζ(2) field for all n, m (DAVID-2); log 2 | §11.6 (the irrationality given the cited bound) | `check/zeta2/`: symbolic in n, m and n, m ≤ 8; the numerator of S₂ for n, m ≤ 8 (`check/zeta2/uniqueness_s2.py`); (DAVID-2) exactly for 0 ≤ n, m ≤ 12 (`check/prior/david_zeta2_allnm.py`) | — |
| Statements marked "heuristic" ("What 6 means", "Why the two 6's agree") or "numerically" | not proved, not used | see `check/` (`check/two_sixes.py`) | — |

So the proof stands on the written argument and on recomputation. Lean covers Lemma 1, the two rules,
the two identities of §7 (away from the poles: in Lean a quotient with denominator 0 is 0, so the
statements carry hypotheses), and the purely algebraic steps that start from the relations. For the
actual integers uₙ it verifies positivity, monotonicity, the recurrence (A) (by the classical
certificate, a different route from §7–§8) and Lemma 9. Lean does not verify anything about zₙ: Lemma
2(ii), Lemma 3 and the two readings are not formalised. A Lean proof of the irrationality of ζ(3) is
not claimed.

---

## 12. Credits and relation to other proofs

Each source is marked *opened* (the note in `refs/` quotes the passages used) or *not opened* (the
credit then rests on a secondary source, as stated).

- **The theorem**: Apéry, Astérisque 61 (1979), 11–13 (*opened*). The recurrence (A) is stated there
  (p. 13) without proof, with the values uₙ = 1, 5, 73, 1445, … and vₙ = 0, 6, 351/4, ….
- **The recurrence verified by a certificate**: van der Poorten, Math. Intelligencer 1 (1979), 195–203
  (*opened*), §8, "principally due to Zagier and Cohen": for the integers uₙ, the sequence
  B(n,k) = 4(2n+1)(k(2k+1) − (2n+1)²)·C(n,k)²C(n+k,k)² is "cleverly constructed" so that
  B(n,k) − B(n,k−1) is the k-th term of (A). Zudilin, arXiv:math/0202159 (*opened*), eqs. (5)–(6): the
  same identity for the rational function Rₙ(t) = ρₙ(t)², with sₙ(t) = 4(2n+1)(−2t² + t + (2n+1)²)
  obtained "with a help of Zeilberger's algorithm of creative telescoping" (an algorithm that finds such
  certificates). The two certificates are one
  polynomial: B(n,k) = −sₙ(−k)·C(n,k)²C(n+k,k)² (recomputed in `check/numbers_check.py`). The first
  proof of (A) by such a telescoping sequence is credited to Zagier: van der Poorten, Sém.
  Delange–Pisot–Poitou 20 (1978–79), exp. 29, p. 4 (*opened*: a scan, text only), "the ingenious argument
  of ZAGIER reported in [5]" ([5] is the Intelligencer article); Zeilberger, "Closed form (pun
  intended!)", Contemp. Math. 143 (1993), §13 (*opened*), for whom B(n,k) is there manufactured "out of
  the blue" and is an instance of what his algorithm produces.
- **The function ρₙ² and the series of its derivative** (§3–§5, Lemma 2): Nesterenko, Mat. Zametki 59
  (1996), 865–880, §1, Lemma 1 (*opened*: the Russian original, pp. 865–871), who says the approach was
  initiated by work of Gutnik (Uspekhi Mat. Nauk 34:3 (1979), 190, and Acta Arith. 42 (1983), 255–264:
  *not opened*; Fischler, Sém. Bourbaki 2002–03, exp. 910, arXiv:math/0303066, *opened*, expands Rₙ in
  partial fractions "en suivant" Beukers, Gutnik and Nesterenko (p. 10) and credits to Gutnik the
  formula that links a contour integral to the series of Rₙ′ (p. 12)); repeated by Zudilin, Lemma 1 ("repetition of [Nesterenko, Section 1]"),
  whose proof that dₙ³vₙ is an integer (squaring the partial fractions, the sum of the simple-pole
  coefficients vanishing because Rₙ = O(t⁻²)) is the route of our Lemma 2 (which reads that vanishing
  off the formula for the coefficients instead). Normalisations: Zudilin's
  linear form is −ΣRₙ′(t) = 2zₙ, Nesterenko's is +ΣR′(t) = −2zₙ.
- **One identity read two ways** (§6, Lemma 3): in Zudilin. His Lemma 3 differentiates the certificate
  identity and sums over t ≥ 1 (our Val); his footnote on p. 6 reads the same identity at the poles
  ("multiply both sides of (6) by (t+k)², substitute t = −k and sum over all integers k") to get the
  recurrence for uₙ (our Pol). What §6 adds is the statement as one lemma for any difference
  F(t) − F(t−1), with the boundary term ½F′(0) made explicit.
- **The Wronskian and the series** (Proposition 8): van der Poorten, §5, eq. (7) (*opened*): from the
  recurrence, aₙbₙ₋₁ − aₙ₋₁bₙ = 6/n³, hence ζ(3) − aₙ/bₙ = Σ_{k>n} 6/(k³bₖbₖ₋₁) (his bₙ is our uₙ,
  his aₙ our vₙ). Our proof of Proposition 8 is this argument. The sources opened obtain smallness
  in three ways: van der Poorten as here; Nesterenko by estimating a contour integral near its saddle
  point (Laplace's method); Zudilin from a second series, of K. Ball's rational function, with a second
  certificate.
- **The bound on lcm(1,…,n)**: Hanson, Canad. Math. Bull. 15 (1972), 33–37, Theorem 1 (*opened*):
  "Let B(n) denote the least common multiple of the integers 1, 2, …, n. Then B(n) < 3ⁿ." His proof is
  elementary and ends with two checks against tables: "A check of tables reveals C(n) < 3ⁿ for n > 1300
  and a check of tables of Ψ(n) … for n ≤ 1300 concludes the proof" (C(n) is the multinomial coefficient
  of his argument). An alternative is
  Rosser and Schoenfeld, Illinois J. Math. 6 (1962), 64–94, Theorem 12, p. 71 (*opened* in part: pp. 64–68
  and 71 from a scan; the proofs were not read): "ψ(x) < 1.03883x for 0 < x", where
  ψ(x) = log lcm(1,…,⌊x⌋). This gives dₙ < 2.83ⁿ for every n ≥ 1. It is not an elementary bound: the paper
  says (p. 68) that such bounds rest on machine computation and on the zeros of the zeta function.
  (Van der Poorten's report, p. 198, footnote 5 (*opened*), quotes the constant 1.03883 with a reference
  to a later paper of the same authors, Math. Comp. 29 (1975), 243–269, *not opened*.)
- **Beukers' integrals**: Bull. London Math. Soc. 11 (1979), 268–272 (*not opened*: no copy could be
  reached). The remark in §3.4 rests on Nesterenko, p. 866, who writes Beukers' integral as 2(uₙζ(3) − vₙ);
  that double integral equals 2zₙ to 25 digits for n ≤ 4 (`check/prior/beukers_vdp.py`).
- **van der Poorten's array**: his §§3–4 (*opened*) work with the numbers
  c_{n,k} = H_n^{(3)} + Σ_{j=1}^{k} (−1)^{j−1}/(2j³C(n,j)C(n+j,j)), for which vₙ = Σₖ aₖ(n)²c_{n,k}. This is
  not the table of §11.4. But for m ≤ n,
  Z(n,m) = Σₖ aₖ(n)aₖ(m)(ζ(3) − c_{n,k}): the c_{n,k} are weights, one for each k, shared by all entries
  of row n (proved in §11.5, (PADÉ); computed for m ≤ n ≤ 6).
- **The two-index table and its relations**: K. Rajkumar, "A simplification of Apéry's proof of the
  irrationality of ζ(3)", arXiv:1212.5881 (2012; *opened*). He defines two tables q_{i,j}, p_{i,j} by a
  recurrence with 2×2 matrices built from f(i,j) = i³ + 2i²j + 2ij² + j³ and g(i,j) = f(−i,j), with
  q_{0,j} = q_{i,0} = 1. They are our tables, with no normalisation: q_{i,j} = U(i,j) and
  q_{i,j}ζ(3) − p_{i,j} = Z(i,j) (exactly for 0 ≤ i, j ≤ 6, `check/prior/rajkumar_check.py`; for all i, j by
  the argument of (DAVID) in §11.5, since his (9) is (R) and he states the columns j = 0 and j = 1). His
  recurrence (9) is (R); his (6) at i = j = n reads "6n³u_{n−1,n} − n³u_{n−1,n−1} = n³u_{n,n}", which is
  (MIX), for q and for p; the other row of (6) is the relation of (COL) in §11.4. He proves integrality by a gcd
  argument and smallness by Casoratians, without a rational function, a series or a binomial formula;
  he does not derive (A) (it "can easily be verified from our recurrence relations") and concludes
  with a theorem of Poincaré–Perron type. He writes that "the construction of the tables … is entirely
  from" R. Apéry, "Interpolation de fractions continues et irrationalité de certaines constantes",
  Bull. Sect. Sci. C.T.H.S. III (1981), 37–53 (*not opened*: no copy could be reached). So the table
  and both relations, for U and for Z, are Apéry's and Rajkumar's.
- **The staircase and its two relations, first**: Nesterenko 1996 (the paper of the item on ρₙ² above),
  §§2–3 (*opened*: the Russian original, all of it). His numbers
  r_{2n} = G(−α_{n+1}, −α_{n+2}, α_{n+1}+1, α_{n+2}+1 | 1), α_n = ⌊n/2⌋, are contour integrals of
  (π/sin πz)² times a product that is ±ρ_a(t)ρ_b(t) at z = −t (p. 875); by our computation they are 2z
  along the staircase, starting at ρ₁ρ₀. The recurrences (13) of his proof, with one further linear form
  interleaved between each two staircase terms, give his continued fraction
  2ζ(3) = 2 + 1/(2 + 2/(4 + 1/(3 + 4/(2 + ⋯)))) (Theorem 2, p. 868), whose convergents of even index
  are 2v/u along the staircase; with the interleaved forms eliminated they are (MIX) at the half-steps
  and (SQ) at the whole steps, with no renormalisation (Lemma 6, (19), p. 879; checked exactly for the
  first 40 partial quotients and the staircase up to ρ₉², `check/prior/nesterenko1996_cf_check.py`; the
  printed starting value r₀ = 2ζ(3) − 1 is a misprint for 2ζ(3) − 2). He states that the recurrence
  which (13) gives for r_{4n−2} "coincides exactly" with Apéry's (p. 875), without displaying the
  elimination, and gives a binomial formula for the half-step integers (p. 877). His proofs use the
  differential equation of the Meijer G-function; no identity is read at the poles. So both relations
  of §7, for u and for z, and the fact that they imply (A), are his, thirteen years before the paper of
  the next item. L. A. Gutnik, "Elementary proof of Yu. V. Nesterenko expansion of the number zeta(3)
  in continued fraction", Adv. Difference Equ. 2010, Art. ID 143521 (*opened*), proved the continued
  fraction again with products of 2×2 matrices, starting from Apéry's; his paper has no staircase of
  rational functions and no telescoping identity. This item was found by a check made after a reviewing
  session suspected the omission; our earlier note on the 1996 paper had read only its §1.
- **The staircase and the two identities of §7**: Yu. V. Nesterenko, "An elementary proof of the
  irrationality of ζ(3)", Vestnik Moskov. Univ. Ser. I Mat. Mekh. 2009, no. 4, 28–35 (*opened*: the
  Russian original). He works with the functions R_{u,v} = (−1)^{u+v}ρ_uρ_v for all u, v and with a
  sequence of approximations "twice as dense" as Apéry's, which is 2Z(⌊n/2⌋, ⌊(n−1)/2⌋): the staircase
  of §7.1, half-steps included (checked for n ≤ 9). His Lemma 2 rests on the identity
  u³R_{u−1,v−1} + (u³ + 2u²v + 2uv² + v³)R_{u,v−1} + v³R_{u,v} = 2(u+v)[Q(s+1) − Q(s)], which he verifies as
  a polynomial identity and sums over the positive integers ("Q has a zero of second order at s = 1").
  At u = v = n+1 this is the identity of Lemma 5, with Q(t+1) = F_mix(t); at (u,v) = (n, n+1) it is the
  identity of Lemma 4, with Q(t+1) = −F_sq(t) (`check/prior/nesterenko2009_check.py`, n ≤ 5). For general
  u, v his Q is, up to sign, the function C of (COL), in a different three-term combination. So the
  staircase, the two identities of §7 and the relations (SQ) and (MIX) for z are his; this text was
  written without knowledge of his paper, which a search of the literature found afterwards. He does
  not read the identities at the poles (the integers are not treated through them), does not derive
  (A) (he uses the interleaved recurrence and a theorem of Poincaré), and takes the size of dₙ from the
  prime number theorem.
- **The same table as a matrix field, and the route from the two relations to the recurrence**:
  O. David, "The conservative matrix field", arXiv:2303.09318 (v3, 2023; *opened*). His matrix field
  for ζ(3) (Example 16, Definitions 22 and 26) is the table of §11.4: his Q(n,m+1) and
  P(n,m+1) are (n!m!)³·U(n,m) and (n!m!)³·(U(n,m)ζ(3) − Z(n,m)) for all n, m ≥ 0 (proved in §11.5,
  (DAVID); computed for 0 ≤ n, m ≤ 6, `check/prior/david_allnm_check.py`; he gives no binomial formula). Each row of his table holds the numerators and denominators
  of a continued fraction, whose three-term recurrence is (R). His proof that ζ(3) is irrational
  (Theorem 40, Step 1) contains (MIX) implicitly: a matrix step with entries f(k,k) = 6k³ and
  f(−k,k) = 0 gives Q(k,k+1) = 6k³Q(k,k) − k⁶Q(k−1,k), which is (MIX) for U after division by (k!)⁶,
  by the agreement of the tables. He derives Apéry's recurrence with the cubic
  written as "F(n) = 6f(n,n+1) − (n+1)³ − n³ = 34n³ + 51n² + 27n + 5", where f(n,n+1) is the bracket of
  (R) at m = n (his f is the polynomial f(x,y) = x³ + 2x²y + 2xy² + y³). So the arrangement of §7–§8 (a table, a row relation, a diagonal relation: all three already in Rajkumar's paper, which David does not cite; and the
  cubic as 6 × bracket − (n³ + (n+1)³), which we found only here) is in his paper; a table with a row relation and a diagonal step
  is also in Cohen's (next item). What differs here is how the two relations are proved:
  his relations come from the identity M_X(x,y)M_Y(x+1,y) = M_Y(x,y)M_X(x,y+1) between polynomial
  matrices, one for a step in each index (his "conservative matrix field");
  §7 and §11.4 obtain them from identities of rational functions by Lemma 3.
- **The same table in Apéry's acceleration method**: H. Cohen, "Apéry acceleration of continued
  fractions", arXiv:2401.17720 (2024; *opened*). His §3, headed "Apéry's method", works with
  two-dimensional arrays u(n,l) that have a three-term recurrence along each row,
  "u(n+1,l) = a(n+1,l)u(n,l) + b(n,l)u(n−1,l)", and a "staircase" step from one row to the next. For ζ(3)
  (§4.3) he gives a(n,l) = 2n³ − 3n² + (4l²+4l+3)n − (2l²+2l+1) and b(n,l) = −n⁶. Then
  a(n+1,l) = n³ + (n+1)³ + 2l(l+1)(2n+1), the bracket of (R); and his staircase step on the diagonal has
  the coefficients 6(n+1)³ and (n+1)⁶ (our computation from his formulas, `check/prior/cohen_staircase.py`;
  he does not display the 6), which is (MIX) for the numbers (n!m!)³U(n,m). These numbers satisfy his row
  recurrence (l ≤ 6, 1 ≤ n ≤ 6) and his staircase formulas (shift at most 3, n ≤ 5) in the range computed
  (`check/prior/cohen_walks.py`), and his column step for all n, l: it is the relation that (COL) of §11.4
  gives, in the order of his §2 (not in the order printed in his §3, which we read as a misprint).
  With that reading, and his first row (n!)³ as recorded in our note of his paper, his integer array is
  (n!l!)³U(n,l); his second array was not compared. He gives no binomial formula and no series over t. He attributes the method to Apéry,
  citing Batut and Olivier (Sém. Théorie des Nombres de Bordeaux, 1979–80; *not opened*). So (R) and
  (MIX) are known in these two presentations, and for U also from the OEIS (next item).
- **The integer table in the OEIS** (*opened*: the entries as displayed in November 2026). Entry A143007
  (P. Bala, 2008) is the table U: it gives T(n,k) by a binomial sum and (in a formula dated 2023) as
  "hypergeom([n+1, −n, k+1, −k], [1, 1, 1], 1)", states that T is symmetric, states the recurrence
  "n³T(n,k) + (n−1)³T(n−2,k) = (2n−1)(n² − n + 1 + 2k² + 2k)T(n−1,k)", which is (R) for U, and the series
  "zeta(3) = 6·Sum_{n ≥ 1} 1/(n³T(n−1,n−1)T(n,n))" of Proposition 8. Entry A352653 (P. Bala, 2022) is
  U(n,n−1), with the formula (dated 2023) "a(n) = 1/6·(A005259(n) + A005259(n−1))": that is (MIX) for U,
  written out. No proofs are given there. So for the integers U both relations are also stated there.
- **The numbers Z(n,m) as known linear forms**: with Zudilin's dictionary between series and integrals
  (arXiv:math/0206176, Lemma 6; *opened*), 2Z(n,m) is the integral I(n,n,n,n,m,m,m,m) of Rhin and Viola,
  Acta Arith. 97 (2001), 269–293 (*opened*); the identification is ours (parameters matched
  symbolically for m ≤ n ≤ 4, five values compared numerically, `check/prior/rv_check.py`). Neither
  paper states a relation between neighbouring entries. Krattenthaler and Rivoal, *Hypergéométrie et
  fonction zêta*, arXiv:math/0311114 (*opened*), have forms with one index only.
- **The ζ(2) section, §11.6**: its table and its two relations are known in matrix form. Rajkumar
  (above), §4, says in one sentence that his construction works for ζ(2) and log 2 with other f, g;
  the g printed for ζ(2) does not satisfy his own condition, and with the sign corrected
  (g = i² − ij + ½j²) his tables are the transposes of ours for n, m ≤ 5, his (6) on the diagonal is
  our diagonal relation with the 5, and his (9) is our row relation (our computation, same script; he
  writes neither relation, nor Apéry's recurrence for ζ(2)); for log 2 his corrected choice gives a
  two-index table, where §11.6 uses one function. David's paper
  (*opened*) has a matrix field for ζ(2) (the table of his Example 19; Example 25) with
  f(x,y) = x² + 2xy + 2y²; his Q(n,m+1) and P(n,m+1) are (n!)²(m!)²2ᵐ·U₂(n,m) and the same factor times
  ½(U₂(n,m)ζ(2) − Z₂(n,m)) (half the rational part of Z₂) for all n, m ≥ 0 (proved in §11.6, (DAVID-2);
  recomputed exactly for 0 ≤ n, m ≤ 12, `check/prior/david_zeta2_allnm.py`; the identification is ours). His row recurrence is our row relation,
  and his step in the other index gives, on the diagonal, our diagonal relation, with 5 = f(k,k)/k² as
  6 = f(k,k)/k³ for ζ(3); he writes neither this relation nor Apéry's recurrence for ζ(2). Cohen
  (*opened*), §4.2, has the arrays with a(n,l) = 2n² − 2n + 1 + l² + l, b = −n⁴ and obtains Apéry's
  continued fraction for ζ(2) by his staircase (our columns satisfy his row recurrence; entries not
  compared); the same field, transposed, is in arXiv:2308.11829, App. D.3 (*opened*). For the integers,
  the row relation is the recurrence of the continuous Hahn polynomials with a = b = c = d = ½
  (Koekoek and Swarttouw, (1.4.3); computed for m, n ≤ 9). The series Σρₙ(t)σₙ(t) is standard: Zudilin,
  arXiv:math/0307058, §4, eq. (13) at α = 0 (*opened*), who gets the recurrence from Zeilberger's
  algorithm, and his eq. (12) is the log 2 series with its recurrence. Van der Poorten's report, §9,
  verifies the ζ(2) recurrence with a certificate. Not found in these sources: the row identity, the
  diagonal identity and (ρₙ + ρₙ₊₁)σₙ = 2ρₙσₙ₊₁ as identities of rational functions read both ways, and
  the log 2 identity in that form (search recorded in `refs/zeta2-transfer-search.md`).
- **The two-index sum**: Fischler (above; *opened*), §1.2, p. 8, quotes from Prévost (J. Comput. Appl.
  Math. 67 (1996), 219–235; *not opened*) the polynomials Pₙ(x) = Σₖ C(n,k)C(n+k,k)C(x,k)C(x+k,k) and
  Qₙ(x) = Σₖ C(n,k)C(n+k,k)C(x,k)C(x+k,k)·Σ_{j=1}^{k} (−1)^{j−1}/(2j³C(x,j)C(x+j,j)) (a polynomial of degree
  2n − 2, evaluated as such at an integer), with Pₙ(x)ϕ(x) − Qₙ(x) = O(x^{−2n−1}) for ϕ(x) = Σ_{k≥1} 1/(k+x)³: a Padé approximation of ϕ.
  At an integer x = m, Pₙ(m) = U(n,m), and Z(n,m) = Pₙ(m)ϕ(m) − Qₙ(m) for all n, m ≥ 0 (proved in §11.5,
  (PADÉ); rational parts compared exactly for n, m ≤ 6, `check/prior/prevost_allnm_check.py`). So the
  two tables of §11.4 are these approximants at the integers. Fischler uses the diagonal x = n only and states no
  relation between neighbouring entries.
- **The row relation for U as a classical recurrence**: for T = U, (R) agrees with the three-term
  recurrence of the Wilson polynomials with a = b = c = d = ½ at x² = −(m+½)² (Koekoek and Swarttouw, *The
  Askey-scheme of hypergeometric orthogonal polynomials and its q-analogue*, arXiv:math/9602214,
  (1.1.4); *opened*; the agreement is computed for m < 8, n < 10 in `check/prior/wilson.py`, not proved
  here). For Wilson functions the recurrence in the degree and the difference equation in the variable
  "are the same after a change of the parameters" (Groenevelt, *The Wilson function transform*,
  arXiv:math/0306424, §2; *opened*), and a = b = c = d = ½ is fixed by that change: the symmetry of U. Askey and Wilson, J. Austral.
  Math. Soc. Ser. A 36 (1984), 267–278 (*opened*), give a three-term recurrence for n ↦ U(n,n+j) for each
  fixed j (j = 0 is Apéry's): lines parallel to the diagonal, which is neither (R) nor (MIX).
- **(R) and Ramanujan** (at second hand
  only): Bhatnagar and Rajkumar, "The method of telescoping continued fractions", arXiv:2609.07092, eq. (A.7) (*opened*), quote as Ramanujan's
  Entry 32(iii) a continued fraction for Σ_{k≥0} 1/(x+k+½)³ whose recurrence, at x = m + ½, is (R)
  (Berndt, *Ramanujan's Notebooks, Part II*, Chapter 12: *not opened*). Cohen (above; *opened*), §4.3,
  obtains from his arrays "the CF ζ(3, z+1) = −ψ″(z+1)/2 = ((0, n³ + (n−1)³ + 2z(z+1)(2n−1)), (1, −n⁶)),
  … a formula due to Ramanujan": the same recurrence, one index lower.

- **The series and the self-adjoint form**: ζ(3) = 6Σ_{k≥1} 1/(k³uₖuₖ₋₁) and the reading of (A) as a
  self-adjoint difference equation cₙyₙ₊₁ + cₙ₋₁yₙ₋₁ = bₙyₙ with cₙ = (n+1)³ are classical; see
  A. B. Mingarelli, "Principal solutions of recurrence relations and irrationality questions in number
  theory", arXiv:math/0608577, eqs. (4), (18), (23) (*opened*), who credits the series to Fischler's
  Bourbaki report, Remarque 1.3.
- **The count of §11.3** is an instance of a standard principle. Proving that a recurrence exists by
  counting unknowns against linear equations goes back to Sister Celine Fasenmyer (1945; Bull. Amer.
  Math. Soc. 53 (1947); Amer. Math. Monthly 56 (1949); *not opened*); Wilf and Zeilberger, Invent. Math.
  108 (1992), 575–633 (*not opened*), made it a theorem for proper hypergeometric terms with order
  bounds (Petkovšek, Wilf and Zeilberger, *A = B*, Theorem 4.4.1, pp. 65–68, *opened*: "This will surely
  happen if the number of unknowns exceeds the number of equations"). The count was made directly for
  the telescoped form by Mohammed and Zeilberger, "Sharp upper bounds for the orders of the recurrences
  outputted by the Zeilberger and q-Zeilberger algorithms", J. Symbolic Comput. 39 (2005), 201–207
  (*opened*: the preprint). In present terms it is reduction-based creative telescoping: the remainders
  modulo exact differences span a finite-dimensional space, so a telescoper exists, of order at most
  that dimension (H. Huang, "New bounds for hypergeometric creative telescoping", ISSAC 2016,
  arXiv:1604.08059, *opened*). §11.3 carries this out by hand for ρₙ²; that specific count (dimension 5,
  the five-neighbour basis, the certificate as the only quadratic without mixed products) was not
  found in these sources.

**Not found in the sources opened** (Apéry 1979; van der Poorten, both notes; Nesterenko 1996
and 2009; Zudilin, three papers; Hanson; Rajkumar; David; Cohen; Askey and Wilson; Koekoek
and Swarttouw, §1.1; Fischler; Zeilberger, §13; Strehl, Sém. Lothar. Combin. B29b (1992); Rhin and
Viola; Krattenthaler and Rivoal; Groenevelt, §2; Bhatnagar and Rajkumar; Mohammed and Zeilberger, "The
Markov–WZ method" (2004); Hessami Pilehrood, DMTCS 2008; three further papers on conservative matrix
fields, arXiv:2308.11829, 2502.17533, 2507.08138; the OEIS entries above): the reading of the two
identities at the poles as well as at the integers by one lemma, so that the integers uₙ get their
relations from the same identities (Nesterenko reads his identity at the integers only; Zudilin's
footnote reads the certificate identity both ways); the elimination of the half-steps to Apéry's
recurrence (A) written out, with the cubic as 6cₙ − (n³ + (n+1)³) in this setting (Nesterenko 1996 states that the elimination gives Apéry's recurrence; David has this form of the cubic for his matrix field) and the certificate as the sum of three pieces, one for each triple; the way the two
functions F_sq, F_mix are found (§7.2) and, within the shapes tried, the computations that force the weights
(§11.3, §11.4); the count of §11.3; the row identity (ROW) for m ≠ n; the proofs in §11.5 that David's
table and the Padé table are the table of §11.4 for all n, m; and, for ζ(2), the three identities of
§11.6 and the derivation of Apéry's ζ(2) recurrence from them. Known: the staircase and its two relations (Nesterenko 1996, §§2–3) and the two
identities of §7 (Nesterenko 2009); the table and the relations (R), (MIX) and that of (COL), for U and
Z (Rajkumar, who credits Apéry 1981; David; Cohen; the OEIS for U); the ζ(2) table with its relations,
in matrix form. This is a statement about the sources listed, not about the literature: earlier
rounds of this same search missed Rajkumar's paper, Nesterenko's paper of 2009 and §§2–3 of his paper of 1996. (Not opened: Apéry 1981,
Prévost's paper, Batut and Olivier, Gutnik, Beukers, Berndt, the 1985 memoir of Askey and Wilson. The
searches are recorded in the notes of `refs/`.)

**How this text was produced.** All of the work was done during the event (Mathathon 2026, Round 1).
The organisation of the proof in §1–§10 (the five questions, the staircase of half-steps, the two
triples) is in large part the work of a member of the team, who worked it out with Claude (Anthropic)
and understands all of it; the computations, the wording and §11–§12 were written with Claude, in
sessions that members of the team ran and directed. AI test readers, AI checking sessions and scripts
then examined the text (`changes.md` records every change and who checked it; the report's section on
AI use gives the details). §11.4–§11.6 have been checked by AI sessions and scripts only.
