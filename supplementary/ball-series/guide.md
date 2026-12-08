# Guide: the Ball-series route, for the person who defends it at a whiteboard

> Update, Nov 15: the searches recorded below are the first two. In a third search the authors' version of Ball–Rivoal 2001 was read (Lemmes 1, 3, 5; no congruence modulo a prime) and the records and reviews of zbMATH Open and MathOverflow were used (`refs/prior-art-nov15-part2.md`); a fourth search used MathSciNet (`refs/prior-art-nov15-mathscinet.md`). The outcome was unchanged; the report's §18.1 is the current account.

(The argument came as a draft from a member of the team, working with ChatGPT (GPT 6.1 sol), during
the event; AI sessions completed and checked it. Members of the team have since read Part II as it stood on Nov 15 at about 4:35 AM
of the report, which contains this argument as §14.)

## The statement

Ball's series Fₙ = Σ_{t≥1} n!²(2t+n)∏ᵣ₌₁ⁿ(t−r)(t+n+r)/∏ᵣ₌₀ⁿ(t+r)⁴ equals Uₙζ(3) − Vₙ, is positive and
smaller than 20(n+1)⁴(√2−1)⁴ⁿ (Ball's estimate, cited). The coefficientwise bounds give only
DₙUₙ ∈ ℤ, Dₙ⁴Vₙ ∈ ℤ (Dₙ = lcm(1..n)), too weak since e⁴(√2−1)⁴ ≈ 1.61 > 1.
**Here:** at every prime √(2n) < p ≤ n one power of p cancels, so vₚ(Uₙ) ≥ 0, vₚ(Vₙ) ≥ −3; hence
EₙUₙ ∈ ℤ and EₙDₙ³Vₙ ∈ ℤ with Eₙ ≤ n^{√(2n)} = e^{o(n)}. Then qEₙDₙ³Fₙ is a positive integer below
20q(n+1)⁴n^{√(2n)}(27(√2−1)⁴)ⁿ → 0, because 27(√2−1)⁴ ≈ 0.795 < 1 and Dₙ < 3ⁿ (Hanson). So ζ(3) ∉ ℚ.

## Why it matters

Zudilin (arXiv:math/0202159, p. 7) records Rivoal's open question: get the better denominators for
Ball's series "by elementary means without going back to Apéry's series", and adds that a solution
"accompanied with Ball's Lemma 4 can bring the 'most elementary' proof of Apéry's theorem". The
known routes to the sharp denominators go through an identity (Krattenthaler–Rivoal 2007, Andrews'
identity) or through identifying Ball's series with Apéry's (a second certificate, or Bailey's
identity). The known p-adic lemmas bound each coefficient separately; for Ball's series they remove
a factor Φₙ (the product of the large primes at which they gain) with, heuristically (prime number
theorem; not proved), log Φₙ/n → 0.241, while 0.4745 is needed. Our saving comes from a cancellation
*between* coefficients, which for n ≤ 40 (computed) is not visible term by term, and it is enough. We do not reprove the sharp
denominators: Eₙ remains.

## The one step that carries it

Fix p with p ≤ n < p²/2; write n = ap + b, j = cp + d (base-p digits). Look at the pole t = −j by
substituting **t = pz − d** with z = X − c (so t = −j + pX).
- Every linear factor t + k with k ≢ d (mod p) has a constant term prime to p: modulo p it is just the
  **unit constant k − d**.
- Every factor with k ≡ d (mod p) is t + k = p(z + h): it **gives up one p and leaves a linear factor
  z + h**, and these leftover factors are exactly the factors of the "level-a" function
  G_a(z) = a!²∏(z−r)(z+a+r)/∏(z+r)⁴.
- Counting the p's: for d ≤ b they cancel exactly (2a from n!², 2a from the numerator factors and 4
  from the (pX)⁴, against 4(a+1) from the denominator), unless b + d ≥ p or 2b − d ≥ p, when one is left over and both sides
  are 0 mod p; for d > b at least four are left over, so the coefficient is 0 mod p.
- The product of the unit constants is computed by Wilson's theorem on complete residue blocks; what
  is left is **C_d = (t+d)⁴T_b(t) at t = −d**, the top coefficient of the "level-b" function.

So p^{4−s}A_{s,cp+d} ≡ C_d·B_{s,c} (mod p): the coefficient factors as (level b) × (level a). Summing
over j = cp + d, Uₙ and Vₙ factor as (Σ over c) × (Σ_d C_d). And **Σ_d C_d = 0** because t ↦ −b − t
sends T_b to −T_b, so C_{b−d} = −C_d (visible in the formula: d ↔ b − d keeps the binomials and
flips the sign of b − 2d).

## What is ours and what is known

Known (all opened): Ball's series, the decomposition, Dₙ, Dₙ⁴ and the estimate (Ball, recorded by
Zudilin); the sharp denominators (Krattenthaler–Rivoal; the identification with Apéry's numbers);
the termwise large-prime lemmas (Zudilin 2004, Krattenthaler–Rivoal §11); a reduce-mod-p-then-symmetry
argument for a different series and primes above n (Krattenthaler–Rivoal §15). Not found in the
sources checked (two searches): the congruence above, and the use of the antisymmetry to save a power
of p at every prime in (√(2n), n]; hence this proof of Apéry's theorem whose arithmetic uses no recurrence,
certificate, hypergeometric identity or identification (Ball's estimate, cited, is proved by real
inequalities). "Not found" is not "new": MathSciNet, zbMATH, MathOverflow,
Ball–Rivoal 2001 and Zudilin's 2009 journal version were not reachable.

## How to check it in ten minutes

1. Run `uv run python check_ball_series.py` (about 6 seconds): it recomputes the numbers of the
   section in exact arithmetic for n ≤ 40, the congruence for all 176 pairs (n, p) with
   √(2n) < p ≤ n, n ≤ 40, checks Ball's estimate in floating point for n ≤ 40, and ends with
   `ALL CHECKS PASSED`. It does not cover the wider range of primes in the Remark on p² > 2n.
2. By hand, n = 7, p = 5: a = 1, b = 2; C = (12, 0, −12) (sum 0); G₁(z) = (z−1)(z+2)/(z⁴(z+1)⁴) has
   coefficients (46, −23, 9, −2) at z = 0. Then C₀·(46, −23, 9, −2) = (552, −276, 108, −24) ≡ (2, 4, 3, 1)
   mod 5, which is the residue of (p³A_{1,0}, p²A_{2,0}, pA_{3,0}, A_{4,0}). U₇ = 1168614730 and the
   denominator of V₇ is 686000 = 2⁴·5³·7³: 5³, not the 5⁴ the crude bound allows.
3. The Lean files: `BallTop.lean` (C_{b−d} = −C_d, ΣC_d = 0, and the product expression of the
   constant equals C_d, an identity in ℚ, not the congruence),
   `BallDenominators.lean` (saving ⇒ EₙUₙ, EₙDₙ³Vₙ ∈ ℤ; Eₙ ≤ n^{√(2n)}), `BallAssembly.lean` (the final
   deduction). Each `.gate.out` shows the statements as Lean prints them and `RESULT: PASS`.

## Three questions a judge would ask

**"Isn't this Krattenthaler–Rivoal?"** No, and we say what they have. They prove more — the sharp
Uₙ ∈ ℤ, Dₙ³Vₙ ∈ ℤ — by rewriting the coefficients as multiple sums of integers through Andrews'
identity, then bounding each summand. We prove less (up to Eₙ = e^{o(n)}) by one congruence and a
symmetry, with no identity. Their §15 has an argument of similar spirit (reduce mod p, use j ↦ n − j)
for another series and primes p > n; it does not cover Ball's series, where the primes that matter
are ≤ n.

**"What exactly does Lean verify?"** Three pieces: the antisymmetry and zero sum of C_d, and the
equality of the product expression of the constant with C_d (an identity in ℚ, not the congruence
κ ≡ C_d); the step from the saving at large primes to the corrected denominators, with
Eₙ ≤ n^{√(2n)}; and the final deduction "these properties of sequences U, V, F, E, D imply
irrationality". The sequences in Lean are arbitrary: nothing in Lean says they are Ball's. The
partial fractions, Fₙ = Uₙζ(3) − Vₙ, the congruence itself, Ball's estimate and Hanson's bound are not
in Lean (written proofs, computations, citations). So it is lean-conditional, and Lean does **not**
verify "ζ(3) is irrational".

**"Why p > √(2n), and what about small primes?"** The proof needs a < p (so the leftover factors
z + h with h ≠ c are units and a! is a unit), vₚ(Dₙ) = 1 and vₚ(n!) = a, and c < p in the harmonic
congruence; p² > 2n gives all of these, and so does p ≤ n < p² (Remark in the text, with its short
proof: the step that "uses p odd" is also true for p = 2; not used for Eₙ). Small primes p ≤ √(2n) get no saving: we keep the crude bound there, which costs the factor
Eₙ ≤ n^{√(2n)}. That is subexponential, so it does not affect the limit; the sharp statement at small
primes would need congruences modulo higher powers of p, which we do not have.
