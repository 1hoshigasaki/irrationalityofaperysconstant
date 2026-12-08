# STEPS: the scoreboard of the zeta3 loop

(Note, Nov 15: this scoreboard uses the section numbers of an earlier state of the text, `proof/zeta3.md`; the report was restructured afterwards and `claims.md` gives the correspondence.)

> Note. This file describes the steps of the earlier organisation of the text (rounds 1 to 5: steps S0 to S18, with its section numbers) and what test readers said about them. The present text follows another organisation of the same proof (five questions, a staircase of half-steps); `changes.md`, round 6, says what was kept.

One entry per step of the proof in `proof/zeta3.md`. The loop is steered by this file: slots go to
the steps where readers still get lost, oldest "Last slot" first among equals.

Fields. **Says**: the step. **Reason in the text**: the sentence a reader is given for why the
step is taken (quote or "none"). **Layers**: which of main line / by hand / every line / why this
exist. **Checked**: how. **First guess**: where the setup session thought the intuition is thin.
These guesses are UNTESTED and are replaced by what cold readers actually say. **Readers**: open
questions with the cycle they were asked in (`questions.md` has the full list). **Last slot**:
the last cycle that spent a writer on this step.

Verdicts for "Readers": `not read` / `stuck` (a reader could not say why, or could not verify) /
`asks` (followed, with questions) / `clear` (two different fresh readers had no question).

---

## S0. The proof in six sentences (§1)
- Says: criterion; ρₙ; the two readings uₙ and zₙ; one recurrence for both; the Wronskian makes zₙ small; dₙ³ loses to uₙ.
- Reason in the text: it is itself the reasons.
- Layers: this is Layer 0.
- Checked: by reading against §2–§8 at setup.
- First guess (setup, before any reader): sentence 3 uses "adding up at its poles" before the reader knows what that means; sentence 6 says 20ⁿ while the proof uses 27ⁿ; a seventh sentence saying where the difficulty is (sentence 4) is already there and is good.
- Readers: asks (cycle 3: the main-line reader retold the proof in 150 words; sentence 5 says "for n ≥ 1"; the closing paragraph says "in the elementary proofs by series (§11)" and credits the arrangement to David; q. 38 open in part; q. 48 open; the referee-reader notes that §1 states the credit flatly while the agreement of the tables is computed for n, m ≤ 4, q. 75). Last slot: 3 (lead).

## S1. The criterion, Lemma 1 (§2)
- Says: if ξ = a/b and qξ − p > 0 with p, q integers, then qξ − p ≥ 1/b.
- Reason in the text: "All the work is in producing them for ξ = ζ(3)."
- Layers: main line.
- Checked: by reading.
- First guess (setup, before any reader): clear. A by-hand line showing the criterion fail to apply to the plain partial sums (q = dₙ³, p = dₙ³H_n^{(3)}: the remainder times dₙ³ grows) would say why something cleverer is needed, and it sets up the 20ⁿ against 34ⁿ race at the start.
- Readers: clear (cycle 1: five readers, no question). Last slot: none.

## S2. Why ρₙ (§3, first half)
- Says: tails of ζ(3) are cheap; a combination of 1/(t+k)³ with integer coefficients sums to qζ(3) − p; ρₙ has zeros at 1..n; why ρₙ² and one derivative rather than ρₙ″ or ρₙ³.
- Reason in the text: for the zeros: ρₙ = P/(t⋯(t+n)) where "P can be any polynomial of degree at most n", so n free choices, spent on the terms at t = 1,…,n ("a hope, not a proof"). For the cubes: "Simple fractions give cubes by differentiation"; ½ρₙ″ sums to (−1)ⁿζ(3) − rational, of size 0.80, 0.45 against the tails 0.20, 0.077, because the multiple of ζ(3) is the fixed number dₙ³; "§7 will show zₙ < 3/(n²uₙ), and in §8 the growth of uₙ is what beats the factor dₙ³". For the square: the construction chooses the multiple uₙ, and double zeros survive one derivative.
- Layers: main line; why this (differentiate twice / cube / the choice / what the zeros do; new in cycle 3: "Cubes directly", the two combinations 1/t³ − 8/(t+1)³ and 217/t³ − 4104/(t+1)³ + 7992/(t+2)³ with their sums).
- Checked: (3.1) symbolically, n ≤ 5; Σ(−1)ᵏaₖ = (−1)ⁿ, n ≤ 6; the sums 0.80, 0.45 and the tails; the two cube combinations, their zeros and sums; Σρ₁³; the far-term bound on sampled t, n ≤ 6. Proof-checker passes in cycles 1, 2 and 3 (cycle 3: the rewritten section, twice).
- First guess (setup, before any reader): this is the place most likely to mislead. Dropping n terms of a series whose terms are about 1/t² does not by itself make the sum exponentially small, and the proof never uses the zeros that way: smallness comes from the Wronskian in §7 (the zeros are used in Lemma 6 and for F′(0) = 0). The reason given and the reason used differ. Also "we will use ρₙ² and differentiate once" is announced, not motivated: why a square, why a derivative, why not a function with triple poles?
- Readers: asks (cycle 3: the section was rewritten by a writer; three fresh readers gave the reason for the square and for one derivative unprompted, q. 44 closed; still open: why a coefficient ±1 is fatal and a large one good, answered only by a forward pointer, q. 25; why not cubes directly: the last reader could repeat the claim, not the reason, which is in a block, q. 56; Σ(−1)ᵏaₖ = (−1)ⁿ, q. 45; both presenters stopped again at "a hope, not a proof", q. 2). Last slot: 3.

## S3. Partial fractions of ρₙ and the integers aₖ(n) (§3, (3.1))
- Says: ρₙ(t) = Σ(−1)ᵏ aₖ(n)/(t+k), aₖ(n) = C(n,k)C(n+k,k).
- Reason in the text: "the coefficient of 1/(t+k) is the value of (t+k)ρₙ(t) at t = −k", one line.
- Layers: main line; by hand (n = 1, 2).
- Checked: symbolically, n ≤ 5.
- First guess (setup, before any reader): needs "by hand": ρ₁ = 1/t − 2/(t+1), ρ₂ = 1/t − 6/(t+1) + 6/(t+2). The residue line skips two steps a student would want.
- Readers: clear (cycle 2: the product step is written out in the by-hand block; two fresh readers had no question; q. 32 closed). Last slot: 2 (lead).

## S4. The two one-step rules (a), (b) (§3)
- Says: (a) ρₙ₊₁ = ρₙ·(n+1−t)/(n+1+t); (b) t²ρₙ(t) = (t² + t − N)ρₙ(t+1).
- Reason in the text: "Everything later follows from these."
- Layers: main line, and every line for (b).
- Checked: symbolically, n ≤ 5.
- First guess (setup, before any reader): clear, and the sentence "everything later follows from these" is the best signpost in the text. The remark on Legendre polynomials and Beukers' integral sits in the main line; it is Layer 3.
- Readers: clear (cycle 1: five readers verified (a), (b) and asked nothing). The remark on Legendre polynomials moved to §9. Last slot: none.

## S5. The two readings Pol and Val (§4, definitions)
- Says: Pol[Q] = sum of the coefficients of the double poles; Val[Q] = −½ΣQ′(t) over t ≥ 1; U(n,m), Z(n,m) are these applied to ρₙρₘ.
- Reason in the text: "Why these two: −½·d/dt turns a double pole A/(t+k)² into A/(t+k)³ … So the double-pole coefficients, which Pol adds up, are what multiplies ζ(3) in Val."
- Layers: main line.
- Checked: definitions.
- First guess (setup, before any reader): a reader meets two functionals and a two-index table with no stated purpose. The purpose can be said in one sentence before the definitions: whenever Q = O(1/t²), Val[Q] = Pol[Q]·ζ(3) − (a rational number), so Pol is the coefficient of ζ(3) and Val is the whole linear form (this is what the proof of Lemma 2(ii) shows; check that it holds as stated for Q = ρₙρₘ before writing it). Then say why a table in (n, m) when only the diagonal is wanted: the diagonal alone has no one-line identity; the neighbours (n+1, n) do.
- Readers: asks (cycle 3: the definitions now say "defined for all n, m ≥ 0" and why two indices in one clause, added after the last reader and not re-read, q. 47; open: why Pol ignores the simple poles, q. 4; the cross terms of the square are not mentioned until Lemma 2, q. 77). Last slot: 3 (lead).

## S6. Lemma 2: uₙ is an integer, zₙ = uₙζ(3) − vₙ, dₙ³vₙ is an integer (§4)
- Says: as stated; the ζ(2) term disappears; "why dₙ³ and not more".
- Reason in the text: for the ζ(2) term: "multiply the partial fractions of ρₙ² by t and let t → ∞ … so t·ρₙ(t)² → ΣBₖ. But t·ρₙ(t)² → 0"; for dₙ³, the paragraph after the proof.
- Layers: main line; by hand (n = 1, and u₂, v₂); why this (dₙ³).
- Checked: v₀, v₁, v₂ exactly; dₙ³vₙ ∈ ℤ for n ≤ 8; zₙ = uₙζ(3) − vₙ to 30 digits, n ≤ 4.
- First guess (setup, before any reader): the densest proof in the text. The by-hand case should be complete: ρ₁² = 1/t² − 4/t + 4/(t+1) + 4/(t+1)², then the sum term by term, giving 5ζ(3) − 6 = 0.01028. "ΣBₖ = lim t·ρₙ(t)²" needs one more line (the sum of the residues). The integrality of dₙ³vₙ is stated in half a sentence.
- Readers: clear (cycle 2: q. 5, 32 closed; two fresh readers had no question). Last slot: 2 (lead).

## S7. Lemma 3: both readings of a difference F(t) − F(t−1) telescope; Pol gives 0, Val gives ½F′(0) (§4)
- Says: for F with a finite limit at infinity, poles at negative integers of order ≤ 2 and F′(0) = 0: Pol and Val of F(t) − F(t−1) vanish.
- Reason in the text: "The key step. Both readings of a difference F(t) − F(t−1) telescope. At the poles nothing is left over. At the positive integers one boundary term is left, ½F′(0)." Then: "This is the reason one recurrence serves both uₙ and zₙ."
- Layers: main line; by hand (F = t²/(t+1)² with F′(0) = 0, and F = 1/(t+1)² without).
- Checked: proof-checker (cycle 2); Val = ½F′(0) to 30 digits on the two examples of the block and on S for n = 0..3, m = 0..2; boundary term −1 of (5.4) for Z at n = 0.
- First guess (setup, before any reader): this is the hinge of the whole proof and deserves to be announced as such before it is proved. A reader may not see why "no pole at 0" gives c₀(F) = 0 while F(t−1) can have one. A tiny example (F = 1/(t+1)², both readings by hand) would fix it.
- Readers: clear (cycle 2: the lemma is stated with its boundary term instead of a hypothesis; a by-hand block shows one F with F′(0) = 0 and one without; two fresh readers gave the role of F′(0) unprompted; q. 7, 34 closed). Last slot: 2 (lead).

## S8. The plan of §5.1 and how S is found (§5.1)
- Says: we want numbers free of t that combine ρₙ₋₁ρₘ, ρₙρₘ, ρₙ₊₁ρₘ into S(t) − S(t−1); with S(t) = t²ρₘ(t)ρₙ(t+1), S(t) − S(t−1) = (W + M)ρₙρₘ.
- Reason in the text: "What we want. Numbers, free of t, that combine ρₙ₋₁ρₘ, ρₙρₘ and ρₙ₊₁ρₘ into a constant times a difference S(t) − S(t−1)"; "Finding S": the denominator t² + t − N of W is what rule (b) produces when ρₙ is shifted, so try S = p(t)ρₘ(t)ρₙ(t+1); p = t² cancels the (t−1)².
- Layers: main line; every line; by hand (n = 1, rows m = 0, 1). The operator language is Layer 3 (§9).
- Checked: the step in t symbolically, n = 1..5, m = 0..3; the by-hand rows; proof-checker.
- First guess (setup, before any reader): the most abstract passage ("eigenfunction of a difference operator"). Two lenses compete: "name the principle" (keep T, T*, say what summation by parts is in one line with an example) and "remove something" (state (ROW) directly and verify it from rules (a), (b), with T and T* moved to a "where it comes from" block). Let a first-year reader decide.
- Readers: asks (cycle 3: the last reader read three times why the weights of row 0 are applied to the functions ρₙ, q. 68; the sentence was reworded afterwards and not re-read; why two indices, q. 47, one clause added). Last slot: 3 (lead).

## S9. The row-0 recurrence (5.1), Lemma 4 with the function W, and why cubes (§5.1, (5.1)–(5.3))
- Says: (n+1)³(ρₙ₊₁ − ρₙ) − n³(ρₙ − ρₙ₋₁) = −2(2n+1)W(t)ρₙ(t), W(t) = t[(N+1)t − N]/(t² + t − N); the weights are forced for a relation with this S.
- Reason in the text: "Relations between the numbers come from identities between the functions (Lemma 3) … we apply its weights to the differences of the functions ρₙ and see what comes out"; after Lemma 4: "m enters only through the constant M, because m enters rule (b) only in that way: this is why one choice of weights serves every row"; and "for a relation with this S the cubes are the only weights, up to a common factor (block)".
- Layers: main line; why this ("Why cubes, in full"); every line.
- Checked: (5.3) in both forms symbolically, n = 1..5; the forcing symbolically in the weights, n = 1..6; Lean `Zeta3.lemma4` (right side in the older, equivalent form); two proof-checker passes.
- First guess (setup, before any reader): the reason comes after the lemma; a reader meets the cubes before knowing why to try them. The row-0 remark (the partial sums of Σ1/n³ satisfy (n+1)³(yₙ₊₁ − yₙ) = n³(yₙ − yₙ₋₁)) is the natural way in and could come first. The proof compresses two factorisations into "using …".
- Readers: clear for the question of cycle 2 (cycle 3: two fresh readers and the last reader said unprompted why one choice of weights serves every row, q. 57 closed; the proof of Lemma 4 now shows the division; open: q. 68, see S8). Last slot: 3 (lead).

## S10. The row identity (ROW) and the row relation (5.4) (§5.1)
- Says: (n+1)³f(n+1,m) + n³f(n−1,m) = [n³ + (n+1)³ + 2m(m+1)(2n+1)]f(n,m) for f = U, Z, n ≥ 1.
- Reason in the text: "Multiply (5.3) by ρₘ and subtract 2M(2n+1)ρₙρₘ from both sides"; "the same W; m enters only through the constant M".
- Layers: main line; by hand (8·13 + 1 = 105 = 21·5; in cycle 3 also ρ₂ρ₁ and Z(2,1) = 13ζ(3) − 125/8); every line (the case n = 0 with its boundary term, to which the main line now only points).
- Checked: (ROW) symbolically n = 1..5, m = 0..3; Lean `Zeta3.row_identity` (all n ≥ 1, m ≥ 0; t ≠ −n, −(n+1), −m); (5.4) exactly for U and to 30 digits for Z; boundary term −1.
- First guess (setup, before any reader): needs numbers: n = 1, m = 1 reads 8·U(2,1) + U(0,1) = (9 + 12)·U(1,1), i.e. 8·13 + 1 = 105 = 21·5. The check that S satisfies Lemma 3 is one dense sentence. "Adjoint of Legendre's operator" explains nothing to a reader who has not met it.
- Readers: clear (cycle 3: three fresh readers verified the by-hand lines and asked nothing; the n = 0 case moved from a main-line parenthesis to the block). Last slot: 3 (lead).

## S11. The diagonal identity (SIX) and (5.5); why 6 (§5.2)
- Says: f(n+1,n+1) + f(n,n) = 6f(n+1,n) for f = U, Z, n ≥ 0.
- Reason in the text: "we need f(n+1,n) in terms of diagonal entries: numbers a, b, c for which aρₙ₊₁² + bρₙ² − cρₙ₊₁ρₙ is a difference F(t) − F(t−1)"; try F(t−1) = p(t)ρₙ(t)²; "the factor (t−n)² must be cancelled by p(t+1)"; "This bracket has no term of first degree in t, so a = b … c = 6". (The sentence "With equal weights no other constant can appear" was cut in cycle 3: it assumed that the constant does not depend on n.)
- Layers: main line; by hand (n = 0 and n = 1: 5 + 1 = 6·1, 73 + 5 = 6·13); why this ("What 6 means", heuristic); uniqueness of G within its shape is a remark in §9.
- Checked: (SIX) symbolically n = 1..5 and in Lean (`Zeta3.six_identity`); (5.5) exactly for U (n ≤ 5), 30 digits for Z; the general weights a, b, c and the forcing, symbolically; two proof-checker passes (cycle 2).
- First guess (setup, before any reader): the strongest passage for a talk ("why 6?" has a one-line answer: u₁ + u₀ = 6·U(1,0)). Thin spots: "the natural candidate is built from the quantity that ρₙ and ρₙ₊₁ share" (why is that natural?), and the heuristic paragraph is long and sits in the main line.
- Readers: asks (cycle 3: the last reader read three times that the shift runs the opposite way from §5.1 (G(t+1) − G(t) against F(t) − F(t−1)), q. 69 open; the half-step heuristic, q. 14; §9 remark (ii) was read by the referee-reader, who verified it). Last slot: 3 (lead).

## S12. Proposition 5: Apéry's recurrence and its coefficients; the certificate (§6)
- Says: (n+1)³yₙ₊₁ − (34n³+51n²+27n+5)yₙ + n³yₙ₋₁ = 0 for y = u, z; the cubic is 6 × (row coefficient) − (n³ + (n+1)³); the known certificate sₙ(t) is the sum of three pieces.
- Reason in the text: the proof is the reason; a picture (corner steps on the lattice) is implied, not drawn.
- Layers: main line (Proposition 5 and the two displayed forms of the cubic); by hand, n = 1 (new in cycle 3: 8y₂ = 117y₁ − y₀, 8·73 = 584 = 117·5 − 1, both sides 584ζ(3) − 702); why this ("The certificate, taken apart", now with the coefficient −bₙ of Rₙ and the reading at the poles).
- Checked: (A) for u exactly (n ≤ 12), for z to 30 digits; both forms of bₙ; sₙ(t), the coefficient of Rₙ, the certificate identity and its reading at the poles symbolically (n = 1..4; the split in n); the by-hand numbers; proof-checker (cycle 3).
- First guess (setup, before any reader): wants the picture in words (three lattice points (n−1,n), (n,n), (n+1,n) in a row, and the two corners) and one numerical line: n = 1 gives 8·73 = 117·5 − 1. "The certificate, explained" matters to a specialist and to the Novelty score, not to the proof: Layer 3.
- Readers: clear for the block (cycle 3: the fresh presenter and the referee-reader verified the certificate block line by line, q. 16, 33 closed; the by-hand block n = 1 was read by three fresh readers without a question; which 6 is which, q. 52, answered: the text has no reason for their equality; the form n³ + (n+1)³ + 4(2n+1)³ cut, q. 23, 65). Last slot: 3 (lead).

## S13. Lemma 6: |zₙ| ≤ 1 (§7)
- Says: a crude bound, used only to get z_K/u_K → 0.
- Reason in the text: the title "(a crude bound)", and after the lemma: "their limit is 0, by Lemma 6 and uₖ → ∞". In cycle 3 one line was added for ρₙ′/ρₙ (each factor of the numerator contributes 1/(t−j), each factor of the denominator −1/(t+j)).
- Layers: main line.
- Checked: by reading; z₁..z₄ numerically.
- First guess (setup, before any reader): say before the lemma what it is for. The inequality |ρₙ′/ρₙ| ≤ n deserves one more line.
- Readers: clear (cycle 3: three fresh readers, no question; the last reader notes there is no worked case, q. 78). Last slot: 3 (lead).

## S14. Proposition 7: the Wronskian; zₙ/uₙ = Σ_{k>n} 6/(k³uₖuₖ₋₁) (§7)
- Says: k³(uₖzₖ₋₁ − uₖ₋₁zₖ) = 6, hence the series and 0 < zₙ < 3/(n²uₙ).
- Reason in the text: "Why the recurrence makes zₙ small. Two solutions of one three-term recurrence are tied together: the cross-difference wₖ = uₖzₖ₋₁ − uₖ₋₁zₖ satisfies a recurrence with one step only, so it is known exactly. (… Fibonacci …) So if uₖ grows fast the ratios settle fast; their limit is 0, by Lemma 6 and uₖ → ∞."
- Layers: main line; by hand, k = 1, 2, 3 (new in cycle 3: w₁, w₂, w₃ = 6, 3/4, 2/9; vₙ/uₙ = 6/5, 351/292, 62531/52020); why this ("Row 0, and the 6 in this series").
- Checked: k³(uₖ₋₁vₖ − uₖvₖ₋₁) = 6 exactly, k ≤ 8; the bound for n ≤ 4; the by-hand numbers; Lean: `Zeta3.wronskian_step`, `Zeta3.wronskian_const`, `Zeta3.series_partial` (abstract solutions of (A) in a field; not w₁ = 6, not the limit); proof-checker (cycle 3).
- First guess (setup, before any reader): this is the second key step and the answer to "why is zₙ small", which S2 currently answers differently. A familiar analogy (Cassini's identity for Fibonacci numbers; p_n q_{n−1} − p_{n−1} q_n = ±1 for continued fractions) would let a reader see it coming. By hand: w₁ = u₁z₀ − u₀z₁ = 5ζ(3) − (5ζ(3) − 6) = 6.
- Readers: clear (cycle 3: three fresh readers verified the by-hand block and asked nothing). Last slot: 3 (lead).

## S15. Lemma 8: uₙ₊₁ ≥ 30uₙ for n ≥ 15 (§7)
- Says: growth of uₙ from the recurrence alone.
- Reason in the text: "30 is enough for the proof" and "(30 is a round choice)"; paragraph "Why 30 and 15": 30 only has to exceed 27, and 15 is where this short argument starts to work (the inequality itself holds from n = 12).
- Layers: main line; why this ("How fast uₙ really grows", a block).
- Checked: the polynomial value 380 at n = 15; the inequality for n = 15..39; ratios; Lean: `Zeta3.growth_step`, `Zeta3.growth_pow` (a real sequence with uₙ ≥ 0, uₙ₋₁ ≤ uₙ and (A)); proof-checker (cycle 3).
- First guess (setup, before any reader): why 30 and why 15 are not said until §8 (anything between 27 and 33.97 works; 15 is where this one-line argument starts to work, the inequality itself holds from n = 12).
- Readers: clear for the question of cycle 2 (cycle 3: no fresh reader asked why 30 or 15, q. 59 closed; the last reader notes that u₁₅ is never given, q. 78). Last slot: 3 (lead).

## S16. The imported fact: lcm(1..n) < 3ⁿ (§8)
- Says: Hanson 1972, or the prime number theorem.
- Reason in the text: "his proof is elementary and ends with two checks against tables, §11 … This is the one statement that the text uses and does not prove. Only large n matter below (block *The margin*)".
- Layers: main line.
- Checked: not re-proved; Hanson opened in cycle 1; in cycle 3 Rosser–Schoenfeld opened in part (Theorem 12 verbatim; a second, non-elementary bound, not used) and its constant recomputed for n ≤ 20000 (`check/prior/rosser_schoenfeld.py`).
- First guess (setup, before any reader): the one thing the proof does not prove, so it should be stated exactly, with the reference, and with the reason the easy bound 4ⁿ does not suffice (64 > 34). Whether a short self-contained proof of a bound below 3.23ⁿ exists that fits a detail block is a question for a prior-art pass, not a claim.
- Readers: asks (cycle 3: the specialist asked why a bound for every n is cited if only large n matters, q. 71, reworded; §11 quotes Hanson's sentence on the two checks; q. 42 open, reduced). Last slot: 3 (lead, prior-art).

## S17. The conclusion (§8)
- Says: 0 < dₙ³uₙζ(3) − dₙ³vₙ < 3·30¹⁵·(27/30)ⁿ → 0, so ζ(3) is irrational.
- Reason in the text: "The proof is a race between three factors of dₙ and one factor uₙ, and it is won because 27 < 30." Block "The margin": c³ < 30 for the proof as written; 4ⁿ would not serve; the bound 3·30¹⁵·(27/30)ⁿ drops below 1 only at n = 495, while dₙ³zₙ is already 0.0103, 0.0012, 0.00061, 0.00010 for n = 1..4.
- Layers: main line; why this ("The margin", a block).
- Checked: by reading; 27 < 30 < 33.97; the number 495 and the four values of dₙ³zₙ by script; proof-checker (cycle 3).
- First guess (setup, before any reader): clear. The closing sentence is the motivation of the whole proof and could be said in §1 or §2 as the race to be won. "What breaks" for ζ(5) belongs in a Layer 3 block, labelled heuristic.
- Readers: clear (cycle 3: no question from the fresh readers; the numbers of the margin block were verified by two of them). Last slot: 3 (lead).

## S18. Tables, status and credits (§9, §10, §11, header)
- Says: where each number comes from; the table of Z(n,m); what is verified and how; credits.
- Reason in the text: not applicable.
- Layers: Layer 3.
- Checked: the Z table and every number of §9 by script; §10 against `lean/CLAIMED.txt` and the scripts; §11 against the notes in `refs/` (proof-checker, cycles 2 and 3), with the comparisons recomputed in `check/prior/` (new in cycle 3: Beukers' integral for n ≤ 4, van der Poorten's array, the Rosser–Schoenfeld constant).
- First guess (setup, before any reader): §9 is the best page of the text and duplicates reasons that should be findable at the step itself. §10 and §11 point at files a reader does not have and must be relabelled in cycle 1 (STATE.md, preparation). The credits need opened sources before the report can rely on them.
- Readers: asks (cycle 3: §9–§11 were trimmed by a writer and read by a reader acting as referee: glosses for the terms of q. 63, the Legendre remark shows its step, the chain to n³ + (n+1)³ + 4(2n+1)³ cut; a credit that misdescribed the certificate comparison was corrected; an item on van der Poorten's array added, q. 61; thirteen Lean declarations named; open: repetition of the credits across the report (panel, q. 80), letters used twice, q. 55, 79, sources still to open, q. 82). Last slot: 3 (writer, lead, prior-art).
