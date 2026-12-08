# Summary of the submission

## 1. The result

- Part I (§2–§11 of the report): a complete proof that ζ(3) is irrational (Apéry's theorem), using
  series, partial fractions, telescoping and one cited bound, lcm(1,…,n) < 3ⁿ (Hanson 1972),
  organised as five questions.
- Apéry's recurrence (n+1)³yₙ₊₁ = (34n³+51n²+27n+5)yₙ − n³yₙ₋₁ is derived, not verified with a
  certificate. The squares ρₙ² are joined by half-steps ρₙ₊₁ρₙ (the staircase); two telescoping
  identities relate three consecutive terms, (SQ) and (MIX); eliminating the half-steps gives the
  recurrence. Each identity is read once at the poles (integers) and once at the positive integers
  (linear forms), by one lemma with an explicit boundary term (Lemma 3).
- The staircase and its two relations go back to Nesterenko's paper of 1996 (§§2–3, Meijer
  G-functions); the two identities are in his proof of 2009; the relations are those of Apéry's
  tables (Rajkumar 2012; David 2023; Cohen 2024). This was found by a search of the literature after
  the proof was organised, and is credited.
- §11 (not used in the proof): the certificate as a sum of three pieces; Proposition 10 (within the
  shape used, the differenced functions and their weights are forced); Proposition 11 (a count
  showing why a three-term relation exists and why it is unique up to a factor); one heuristic remark
  on the 6.
- Appendix D (not used in the proof): the relation between three consecutive squares looked for
  directly, by the same kind of search; one identity (Lemma 32, Zudilin's eq. (6)) replaces Lemmas 4,
  5 and Proposition 6, the certificate polynomial is derived by hand, and the two routes are compared.
- Part II (§12–§16; results not used in the proof; every numbered statement is proved in full; members
  of the team have read all of Part II as it stood on Nov 15 at about 4:35 AM, and a member of the team
  has read the application added to §16 afterwards as it stood at about 5:10 AM; the proofs were also re-derived by AI checking sessions and
  checked by computation):
  - §14, denominators from one congruence: for Ball's series, a congruence modulo every prime p with
    √(2n) < p ≤ n (Proposition 18) saves one power of p and gives Eₙ𝒰ₙ ∈ ℤ, Eₙdₙ³𝒱ₙ ∈ ℤ with
    Eₙ ≤ n^{√(2n)} (Proposition 20). These inclusions are weaker than the sharp ones of Krattenthaler
    and Rivoal (Théorème 1), but with Ball's estimate (cited) and Hanson's bound they prove Apéry's
    theorem with no recurrence, certificate or hypergeometric identity in the arithmetic.
  - §15, a Lucas congruence for the rational parts: p^{3k}vₙ ≡ u_b·p^{3k−3}v_a (mod p) when
    pᵏ ≤ n < p^{k+1}, k ≥ 1, n = ap + b, 0 ≤ b < p (Proposition 22); the case n = p follows for p ≥ 5
    from a theorem of Elsner (2008). Consequences for the denominators of vₙ (Proposition 23).
  - §16, the Ball–Rivoal family: the congruence of §14 holds for the whole family at every prime p with
    n < p² (Proposition 25) and gives its denominators up to a factor E*ₙ ≤ n^{√n} (Proposition 26), a
    weaker form of Krattenthaler and Rivoal's Théorème 1 obtained without a hypergeometric identity.
  - §12, the table of products ρₙρₘ: the row identity (Proposition 12), rows 0 and 1 (Lemma 13), the
    column identity (Proposition 14), and proofs for all n, m that the table is David's matrix field
    (Proposition 15, (DAVID)) and the table of Prévost's Padé approximants (Proposition 16, (PADÉ)).
  - §13, the same method for ζ(2): three identities, Apéry's ζ(2) recurrence (squares in place of
    cubes, 5 in place of 6) and a proof that ζ(2) is irrational; by computation for 0 ≤ n, m ≤ 12, the
    ζ(2) table is David's ζ(2) field.
- Except for the case n = p of Proposition 22 (Elsner's), the congruences and the identifications were
  not found in the sources checked; the report does not call them new and says how far the searches
  went (§18).

## 2. The proof as five questions

1. Which sums can be evaluated as (rational)·ζ(3) − (rational)? Sums over t ≥ 1 of 1/(t+k)³: tails
   of the series.
2. Which function should be summed? ρₙ(t) = (1−t)⋯(n−t)/(t(t+1)⋯(t+n)), the only combination of
   1/t, …, 1/(t+n) vanishing at 1, …, n; squared and differentiated once.
3. What numbers come out? zₙ = uₙζ(3) − vₙ with uₙ = ΣC(n,k)²C(n+k,k)² an integer and dₙ³vₙ an integer
   (dₙ = lcm(1,…,n)).
4. How small is zₙ? A term-by-term estimate fails. Both uₙ and zₙ satisfy Apéry's recurrence, found by
   telescoping along the staircase; then the Wronskian gives 0 < zₙ < 3/(n²uₙ).
5. Does the smallness beat the denominators? Yes: dₙ³ < 27ⁿ (cited) while uₙ ≥ 30ⁿ⁻¹⁵ for n ≥ 15, so
   0 < dₙ³uₙ·ζ(3) − dₙ³vₙ → 0, and ζ(3) is irrational.

## 3. What is in the submission

| Item | State |
|---|---|
| Report (`report/report.tex`, PDF) | 55 pages; one self-contained LaTeX file; compiles with pdflatex alone |
| Check scripts (`supplementary/check/`, `supplementary/ball-series/`) | `check/identities_check.py` (101 checks) and `check/numbers_check.py` pass; `check/direct_check.py` checks Appendix D; `check/prior/` recomputes the comparisons with the literature, the count (`count_check.py`) and the identifications of §12.3; `check/zeta2/` the ζ(2) section; `check/research/check_lucas_section.py` and `check/research/check_br_section.py` §15 and §16; `ball-series/check_ball_series.py` §14; each with the output of its last run. Scripts for statements no longer in the report (`check/growth_rates.py`, `check/two_sixes.py` and a few of `check/prior/` and `check/zeta2/`) are kept with their outputs |
| Lean project (`lean/`, library `Zeta3`) | 206 declarations (`lean/CLAIMED.txt`) pass the check (build, no `sorry`, standard axioms only); the report prints the 35 it relies on (Appendix B); among them, since the last morning, Hanson's bound dₙ < 3ⁿ, proved in Lean. They verify pieces of the argument, not the whole proof (report §17) |
| Supplementary | the proof as plain text (an earlier state of Part I and of the old §11, with nothing of §14–§16; where it differs, the report holds), the package of §14 (`ball-series/`: result, guide, check script and its output), reference notes with quotations (including the research loop's notes on the sources of §14–§16), ledgers of changes, claims (following the report's Appendix C), reader questions and AI use |

## 4. How each claim is supported

| Claim | Support |
|---|---|
| Lemma 1; rules (a), (b); the identities (SQ-id), (MIX-id) of Lemmas 4 and 5 | proved; Lean; the rules and identities also computed |
| Lemma 2 (uₙ integer, zₙ = uₙζ(3) − vₙ, dₙ³vₙ integer) | proved; computed |
| Lemma 3 (both readings telescope; boundary term ½F′(0)) | proved; computed on examples |
| (SQ), (MIX) for u and z | proved; computed; Lean for (MIX) for u only (for the integers, by telescoping in k, not by reading the identity at the poles) |
| Apéry's recurrence for uₙ and zₙ (Proposition 6) | proved; computed; for uₙ also Lean, from (R) and (MIX) for the integers by the elimination of §8; nothing for zₙ |
| zₙ/uₙ = Σ6/(k³uₖuₖ₋₁), 0 < zₙ < 3/(n²uₙ) (Proposition 8) | proved; computed; Lean for the Wronskian steps (abstract sequences) |
| uₙ₊₁ ≥ 30uₙ for n ≥ 15 (Lemma 9) | proved; computed; Lean, for the actual sequence |
| lcm(1,…,n) < 3ⁿ | cited (Hanson 1972, Theorem 1; read) |
| The theorem | proved, given the cited bound; in Lean only the last step, as a conditional theorem whose hypotheses are Lemma 2(ii), Proposition 8 and the cited bound (not a Lean proof) |
| uₙ₊₁/uₙ → (1+√2)⁴ | Lean; not proved in the report and not used |
| The certificate in three pieces (§11) | proved; computed; Lean for the identity; the comparison with van der Poorten's account and Zudilin is cited |
| Propositions 10 and 11 (§11: the forced functions; the count) | proved; computed (n ≤ 4; n ≤ 5) |
| Appendix D: the recurrence from one identity (Lemma 32), the derivation of the certificate polynomial s by hand; the single identity for ζ(2) | the lemma and the derivation proved; Lean for the identity and the two forms of s (not the passage to (A)); computed (`check/direct_check.py`); the ζ(2) identity computed only, no proof printed; the identity cited (Zudilin, eq. (6)) |
| §12: Propositions 12, 14, 15, 16 and Lemma 13 (row and column identities, rows 0 and 1, (DAVID), (PADÉ)) | proved (proofs read by members of the team and re-derived by AI checking sessions); computed in stated ranges; Lean for (ROW) and for (R) for the integers U |
| §13: the three ζ(2) identities, Apéry's ζ(2) recurrence, the irrationality of ζ(2) | proved (the irrationality given the cited bound; proofs read by members of the team and re-derived by AI checking sessions); computed; Lean for the three identities and the recurrence for the integers; the identification with David's ζ(2) field computed only (0 ≤ n, m ≤ 12) |
| §14: Lemmas 17, 19, Propositions 18, 20, the theorem by Ball's series | proved (proofs read by members of the team and re-derived by AI checking sessions; the theorem given Ball's estimate and Hanson's bound, both cited); computed (n ≤ 40; the 176 pairs (n,p)); Lean for Lemma 19, for the second part of Proposition 20 with abstract hypotheses, and for the last step only as a conditional statement |
| §15: Lemma 21, Propositions 22, 23 | proved (proofs read by members of the team and re-derived by AI checking sessions); computed (up to 600); the case n = p cited (Elsner); Lean for Lemma 21 modulo p for the integers aⱼ(n), and for Proposition 22 in one step for p = 2, 3, 5 |
| §16: Lemma 24, Propositions 25, 26 | proved (proofs read by members of the team and re-derived by AI checking sessions); computed; nothing in Lean |
| §16, the application (Lemma 27, Propositions 28–31): the congruence for a larger family containing Rivoal's series; the denominators of the derived forms up to E*ₙ; one of ζ(5), …, ζ(19) irrational (first proved by Zudilin in 2001, not read; reproved by Krattenthaler and Rivoal) | Lemma 27 and Propositions 28–30 proved (written by one AI session, read line by line by a second; a member of the team read the subsection as it stood at about 5:10 AM, Nov 15); computed exactly in stated ranges; Proposition 31 proved from an analytic estimate that is not proved (cited as sketched; checked in floating point only); nothing in Lean |
| Comparisons with the literature (Appendix A) | each proved, computed in a stated range or cited, as its note says |
| "What 6 means" (§11); the estimate (2 log 2 − 1)n (§14.6) | heuristic; not used |

## 5. Known, and done during the event

- Known: the theorem and the recurrence (Apéry); the certificate (Zagier and Cohen in van der
  Poorten's report; Zudilin); the function ρₙ² and its series (Nesterenko 1996, Zudilin); the
  staircase and its two relations (Nesterenko 1996), the two identities (Nesterenko 2009); the
  relations as relations in a table (Apéry 1981 through Rajkumar; David; Cohen); the Wronskian and
  the series (van der Poorten); the principle of the count (Sister Celine; Wilf and Zeilberger). For
  Part II: Ball's series, its crude denominators and its estimate (Ball, through Zudilin); the sharp
  denominators of Ball's series and of the Ball–Rivoal family (Krattenthaler and Rivoal, Théorème 1,
  without Apéry's series, through an identity of Andrews); Gessel's congruence for uₙ; the case n = p
  of Proposition 22 for p ≥ 5 (Elsner).
- Done during the event (report §18.2): the proof of §2–§10 in its present organisation and §11,
  worked out without knowledge of Nesterenko's papers (§§2–3 of 1996; 2009) and of Rajkumar's, where
  the search then found the staircase, its relations and identities (credited, not claimed); §14 from
  a draft of Nov 14; §15 and §16; the identifications of §12 and the ζ(2) results of §13; the
  literature searches; the scripts and the Lean project.
- Not found in the sources checked (report §18.1), in two groups. (a) Statements of substance: the
  congruence for Ball's series (Proposition 18) and the use of the antisymmetry to save a power of p;
  the Lucas congruence for vₙ beyond the case n = p, and Proposition 23(a); the congruence for the
  Ball–Rivoal family (Proposition 25) and the use of the antisymmetry for its denominators.
  (b) Extensions of known material, and presentation: the row identity for m ≠ n; the proofs that
  David's table and the Padé table are the table of products ρₙρₘ for all n, m; the three identities
  for ζ(2) and the derivation of Apéry's ζ(2) recurrence from them; in Part I, the reading of each
  identity at the poles and at the integers by one lemma, the elimination written out in this
  setting with the cubic as 6cₙ − (n³ + (n+1)³) and the certificate as three pieces, the way F_sq and
  F_mix are found, Proposition 10, the count of Proposition 11 for ρₙ², and the computation of the
  certificate by hand in Appendix D. The report does not call any of these new.
- "Not found" is a statement about the sources listed, not about the literature: earlier rounds of
  the same search missed Rajkumar's paper, Nesterenko's paper of 2009 and §§2–3 of his paper of 1996,
  and the first two searches for §15 missed Elsner's theorem. A third search for §14–§16 (Nov 15)
  used the records and reviews of zbMATH Open, MathOverflow, the authors' version of Ball and Rivoal's
  paper, Zudilin's survey and the Lucas-property papers of Adamczewski–Bell–Delaygue and Delaygue; it
  found nothing beyond Elsner's case. A fourth search (MathSciNet, with a team member's library access, and MathDB; titles and
  reviews only; `refs/prior-art-nov15-mathscinet.md`) also found nothing; it read the review of Gessel's
  paper. Google Scholar was not used; the full texts of Gessel's paper, the
  papers of Mimura and of Chowla–Cowles–Cowles, Coster's thesis and the 2009 journal version of
  Zudilin's note remained out of reach.

## 6. Limits

- The derivations of Part I were done by two members of the team, alternating, one of them for most
  of the derivations, working alongside AI models (the orchestration of five models named below in the interactive sessions; Claude Code for the computations and the wording); the organisation of §1–§10 is in large part their
  work, and a member of the team understands all of it. Members of the team have read all of the report as
  it stood on Nov 15 at about 4:35 AM, Propositions 10 and 11 and Appendix D included (a statement of the
  team; the earlier mark "read by AI checking sessions only" is withdrawn). In the interactive sessions of Part I the two members used an
  orchestration of Claude Opus 5.5, GPT 6.1 sol, Kimi K3.1, DeepSeek V4.1 Flash 1017 and Mistral Large 4
  (a statement of the team; no record of which model handled which request). None of these readings and checks is a referee's verdict.
- Lean proves the recurrence for the integers uₙ from (R) and (MIX), which it proves by telescoping in
  k rather than by reading the identities at the poles. Nothing about the numbers zₙ, Z, Z₂ or V is in
  Lean. The theorems of §10 and §14 are in Lean only as conditional statements; the congruences of
  Propositions 18 and 25, and that of Proposition 22 for a general prime, are not in Lean. A Lean proof
  of the irrationality of ζ(3) or ζ(2) is not claimed.
- Some results of Part II are weaker than known ones: §14 and §16 lose the factors Eₙ, E*ₙ against
  Krattenthaler and Rivoal's sharp inclusions; in §15 the case n = p, p ≥ 5, is Elsner's.
- §14 imports Ball's estimate from Zudilin's note; the proof of Ball and Rivoal to which he refers was
  read only in the authors' version.
- The literature search is partial; the sources not read are named in the report.

## 7. Ten questions, with short answers

1. *Define Pol and Val.* Pol adds the coefficients of the double poles; Val is −½ times the sum of
   the derivative over t = 1, 2, …. A double pole A/(t+k)² contributes A to Pol and A(ζ(3) − H_k^{(3)})
   to Val (§5.1).
2. *What is the key step?* Lemma 3: a difference F(t) − F(t−1) is read as 0 at the poles and as
   ½F′(0) at the integers. So one identity with F′(0) = 0 gives the same relation for uₙ and for zₙ.
3. *Why cubes?* In Lemma 4 the weight is n⁴/n: the fourth power is the t⁴ of the shift rule at t = n,
   and the division is by the n in 2n(2n+1) (§7.3).
4. *Why 6?* In Lemma 5 the three coefficients of a quadratic give outer weights (n+1)²/4 and middle
   weight −(3/2)(n+1)²; 6 is their ratio. Check at n = 0: 5 + 1 = 6·1 (§7.4).
5. *Isn't the choice of F another certificate?* F is ρₙ² times the simplest polynomial that the
   denominators allow; within that shape it is forced (Proposition 10, §11), and a count shows that a
   three-term relation had to exist (Proposition 11). The shape itself is a choice.
6. *What is known and what is yours?* §5 of this summary; the report's §18.
7. *Does it work for anything else?* For ζ(2), with stated changes, up to a complete proof that ζ(2) is
   irrational (§13). The congruence of §14 extends to the Ball–Rivoal family (§16). The method of
   Part I was not tried on a constant whose table is not known.
8. *Why is zₙ small?* The Wronskian of two solutions of the recurrence is exactly 6/k³, which gives
   the series; uₙ grows by a factor of at least 30 per step (§9).
9. *How sure are you?* Every step is written out; every numbered identity and, except where the
   status table says otherwise, every number is recomputed by script; the proofs as printed were
   re-derived by separate AI checking sessions, which found no mathematical error; Lean covers pieces,
   not the whole proof. No referee has read it. Members of the team have read all of the report as it stood on Nov 15 at about 4:35 AM.
10. *Why does 3ⁿ suffice and 4ⁿ not?* The proof needs lcm(1,…,n)³ to grow more slowly than uₙ, that is
    c³ < 30; 27 < 30 < 64 (§10).
