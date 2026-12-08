# Claims of the text and their status

The first table follows, row by row, the status table of the report (Appendix C, "Status of each
claim"), which is the authority: each row here has the same statement, the same status, the same
ranges, the same Lean declarations. Members of the team have read all of the report as it stood on Nov 15 at about 4:35 AM, Propositions 10 and 11 and Appendix D included (a statement of the team; earlier versions of these files marked some proofs ‡, read by AI checking sessions only: the mark is withdrawn). Notation: since round 22 the report writes the base-p digits of §14–§16 as n = n̂p + n₀ and j = ĵp + j₀; rows below that still write n = ap + b, j = cp + d, C_d, G_a, B_{s,c} mean the same objects (a = n̂, b = n₀, c = ĵ, d = j₀). Section numbers are those of the report
as restructured on Nov 15 (Part I = §2–§11, Part II = §12–§16, §17 status, §18 sources and event work,
§19 limitations, §20 AI use; Appendix A notes on the sources, B Lean statements, C status table, D the
recurrence from one identity).
Numbered statements share one counter: Lemmas 1–5, 7, 9 and Propositions 6, 8, 10, 11 are in Part I;
Proposition 12 (row identity), Lemma 13 (rows 0 and 1), Propositions 14 (column identity), 15
((DAVID)), 16 ((PADÉ)) in §12; Lemma 17, Propositions 18, 20, Lemma 19 in §14; Lemma 21, Propositions
22, 23 in §15; Lemma 24, Propositions 25, 26 and, in the application, Lemma 27, Propositions 28–31 in §16; Lemma 32 (the recurrence from one identity,
Zudilin's eq. (6)) in Appendix D. The plain text `proof/zeta3.md` keeps the section
numbering of an earlier state: its §1–§10 are the report's §1–§10, its old §11.4–§11.5 are the
report's §12 and its old §11.6 is §13; it has nothing of §14–§16. Rows for statements that the
restructured report no longer contains are in the short section at the end of the first table.

Statuses: `proved` (a full proof is written in the report), `computed` (script and range), `lean` (a
declaration of the project `lean/` that passes `scripts/lean_check.py`; the check covers the 206
declarations of `lean/CLAIMED.txt`, and the report's Appendix B prints the 35 that the report relies
on, each with every difference from the text; only those 35 appear below), `cited` (exact reference,
and whether the source was read), `heuristic` (an explanation, not proved and not used). Who has read the proofs: report §17. Nothing here is called new: the
theorem is Apéry's (1979); the staircase and its two relations are in §§2–3 of Nesterenko's paper of
1996, the two identities of §7 in his paper of 2009, and the relations in Rajkumar's of 2012 (§18 and
Appendix A of the report); the report lists what it did not find in the sources it checked and does
not call those statements new (§18). The derivations of Part I were done by two members of the team,
alternating, one of them for most of the derivations, working alongside AI models (an orchestration of Claude Opus 5.5, GPT 6.1 sol, Kimi K3.1, DeepSeek V4.1 Flash 1017 and Mistral Large 4 in the interactive sessions, with no record of which model handled which request; Claude Code for the computations and the wording); the organisation of
§1–§10 is in large part their work, and a member of the team understands all of it. Members of the team
have read all of the report as it stood on Nov 15 at about 4:35 AM (report §17).

**What Lean supports** (the paragraph "Lean." of the report's §17, and no more). The check passed on
the 206 declarations of `lean/CLAIMED.txt` when the submission was built; Appendix B prints the 35 that
the report relies on. They support Lemma 1, the rules for ρₙ, the identities (ROW), (MIX-id), the
certificate identity (that of Lemma 32, with the two forms of s) and the three identities of §13 away
from the poles; for the integers uₙ and
U(n,m), the relations (R) and (MIX), (A) by the elimination of §8, Lemma 9 and the limit of uₙ₊₁/uₙ;
Apéry's ζ(2) recurrence for its integers; the Wronskian steps for abstract solutions; that Mathlib's
ζ(3) is Σ 1/k³; Lemma 19; the bound Eₙ ≤ n^{√(2n)}; for
abstract rationals, the step from (11) to (12) of §14; for abstract sequences, the last step of the
proof of §14, with every property of Ball's series as a hypothesis (`Zeta3.BallAsm.ball_zeta3`);
Lemma 21 modulo p for the integers aⱼ(n); and Proposition 22 in one step for p = 2, 3, 5. Lean supports
nothing about zₙ, Z, V or Z₂ (vₙ is defined by its formula, nothing more): the relations for these
numbers, Lemma 7, Proposition 8 and the readings of Lemma 3 are not formalised. The theorem of §10 is
in Lean only as the conditional statement `Zeta3.irrational_zeta3_of_lemmas`, with Lemma 2(ii),
Proposition 8 and Hanson's bound as hypotheses, and that of §14 only as `Zeta3.BallAsm.ball_zeta3`,
with Lemma 17(iii), Proposition 20, Ball's estimate and Hanson's bound as hypotheses. Nothing about Tₙ
or Proposition 18, and nothing of §16, is in Lean. No Lean proof of the irrationality of ζ(3) or of
ζ(2) is claimed. A complete formal proof of the irrationality of ζ(3), along Apéry's route, is that of
Mahboubi and Sibut-Pinote (2021); our Lean project is not one (report §17, Appendices A and B).

Script locations (report, Appendix C): `check/` (Part I, §12), `check/zeta2/` (§13),
`ball-series/check_ball_series.py` (§14; "block k" is a block of that script), `check/research/`
(§15–§16: `check_lucas_section.py`, `check_br_section.py`; a name in brackets such as [thm] is a block
of the script), `check/prior/` (comparisons with the literature), each with the output of its last run.
"Exactly" means in rational arithmetic, "k digits" a floating-point comparison.

| Statement | Status (where) | Computed (script, range) | Lean (Appendix B) |
|---|---|---|---|
| Lemma 1 (the criterion) | proved (§2); Lean | — | `Zeta3.criterion` |
| ρₙ unique up to scale; (3.2); rules (a), (b) | proved (§3); computed; Lean for the rules | symbolically, n ≤ 5 or 6 (`check/identities_check.py`) | `Zeta3.rho_succ`, `Zeta3.rho_shift` |
| The candidates of §4: the sums 0.80, 0.45; Σₖ(−1)ᵏaₖ(n) = (−1)ⁿ; the sum of ρ₁³ | proved for the coefficients (§4); computed for the sizes | exactly, and by direct summation to 20 (ρₙ″) and 15 (ρ₁³) digits; the sizes do not prove that the sums fail to decay | — |
| Lemma 2; z₁ = 5ζ(3) − 6 | proved (§5); computed | dₙ³vₙ ∈ ℤ for n ≤ 14; uₙ ≤ uₙ₊₁ for n ≤ 40; zₙ = uₙζ(3) − vₙ to 20 digits, n ≤ 4 | — |
| The cancellation in z₃ | computed (§6.1; not used) | to 15 digits (`check/identities_check.py`) | — |
| Lemma 3 (Pol = 0, Val = ½F′(0)) | proved (§6.3); computed | on examples, exactly at the poles and to 20 digits | — |
| The staircase table and its four checks | computed (§7.1) | every entry, to the digits printed | — |
| Lemma 4: (SQ-id) and (SQ) | proved (§7.3); computed; Lean for (ROW) at m = n (that its right side is that of (SQ-id) is not formalised) | (SQ-id) symbolically, n ≤ 6; (SQ) exactly for u and the rational parts, n ≤ 13 | `Zeta3.row_identity` at m = n |
| Lemma 5: (MIX-id) and (MIX); z_{½} = ζ(3) − 1 | proved (§7.4); computed; Lean for (MIX-id), and (MIX) for u | as for Lemma 4 | `Zeta3.six_identity`; `Zeta3.tableU_mix` (by telescoping in k, not by reading (MIX-id) at the poles) |
| Proposition 6: (A) for uₙ and zₙ | proved (§8); computed; Lean for u | exactly for u (n ≤ 40) and the rational parts (n ≤ 13) | `Zeta3.apery_of_row_and_six`, `Zeta3.aperyU_recurrence_via_table`; nothing for z |
| Lemma 7 (crude bound) | proved (§9); computed | \|zₙ\| ≤ 1 for n ≤ 14 | — |
| Proposition 8; w₂; the partial sums | proved (§9); computed; Lean for steps | k³wₖ = 6 exactly, k ≤ 14; the bound, n ≤ 14 | `Zeta3.wronskian_step`, `Zeta3.wronskian_const`, `Zeta3.series_partial` (abstract sequences; not w₁ = 6, the limit, the bound) |
| Lemma 9: uₙ₊₁ ≥ 30uₙ for n ≥ 15 | proved (§9); computed; Lean | 15 ≤ n ≤ 40 | `Zeta3.aperyU_growth_uncond` |
| lcm(1,…,n) < 3ⁿ; log dₙ = n + o(n) | cited (§5, §10): Hanson 1972, Theorem 1, read; Rosser–Schoenfeld 1962, Theorem 11, read in a scan; Lean for the bound dₙ < 3ⁿ, n ≥ 1 (a truncated form of Hanson's argument and a kernel check for n ≤ 1849; the file was written by one AI session and reviewed by members of the team afterwards) | the bound for n ≤ 500 | `Zeta3.Hanson.lcm_Icc_lt_three_pow`, `Zeta3.Hanson.lcm_Icc_lt_three_pow_real` (the second is hypothesis H4 of the conditional theorem, which is not restated without it) |
| The theorem (Apéry): ζ(3) is irrational | proved, given the cited bound (§10); Lean: conditional | — | `Zeta3.irrational_zeta3_of_lemmas` (Lemma 2(ii), Proposition 8 and Hanson's bound are hypotheses), `Zeta3.riemannZeta_three_eq_tsum` |
| uₙ₊₁/uₙ → (1+√2)⁴ | Lean (§10); not proved in the report, not used | — | `Zeta3.aperyU_ratio_tendsto` |
| The certificate in three pieces; B(n,k); the comparison with Zudilin and van der Poorten | proved (§11); computed; cited (Zudilin, eq. (5); van der Poorten, §8; both read); Lean for the identity | symbolically in n; B(n,k) for n ≤ 12 | `Zeta3.certificate`, `Zeta3.certificate_s` |
| The recurrence from one identity (Lemma 32, Zudilin's eq. (6)); the derivation of s by hand; the comparison of the two routes; the single identity for ζ(2) | proved (App. D; the lemma and the derivation); Lean for the identity; computed; cited (Zudilin, eq. (6); van der Poorten, §§8–9; Nesterenko 2009, Lemma 2) | `check/direct_check.py`: all displayed identities symbolically in n and t; the lemma and (A) for u, v exactly for n ≤ 6; the ζ(2) identity symbolically and for n ≤ 6 (computed only, no proof printed) | `Zeta3.certificate`, `Zeta3.certificate_s` (the identity for t ≠ −n, −(n+1) over any field, and the two forms of s; not the passage to (A)) |
| Proposition 10 (the functions F are forced) | proved (§11); computed | symbolically, n ≤ 4 | — |
| Proposition 11 (a count: a three-term relation exists, is unique up to a factor and is (A)) | proved (§11); computed | n ≤ 5 (`check/prior/count_check.py`); the shorter uniqueness proof (rank 2 from two cases of Lemma 5) written and re-verified by one AI session in the final selection | — |
| "What 6 means" | heuristic (§11) | the peak of aₖ(800) at k/n = 0.7075 (`check/numbers_check.py`) | — |
| Proposition 12 (row identity (ROW)) and (R) | proved (§12); computed; Lean for (ROW), and (R) for U | (ROW) for n ≤ 5, m ≤ 3; (R) exactly for U (n, m ≤ 10) and V (n, m ≤ 8) | `Zeta3.row_identity`; `Zeta3.tableU_row` (by telescoping in k) |
| Lemma 13 (rows 0 and 1) | proved (§12); computed | Z(n,0) exactly, n ≤ 14; the boundary term, m ≤ 12 | — |
| Proposition 14 (column identity (COL)) | proved (§12); computed | (COL) for n, l ≤ 4; the relation for U and V, n, l ≤ 6 | — |
| Proposition 15 ((DAVID)): the table is David's matrix field | proved (§12.3); computed; cited (David, version 3, read) | exactly for n, m ≤ 6 (`check/prior/david_allnm_check.py`) | — |
| Proposition 16 ((PADÉ)): the table is the table of Prévost's Padé approximants | proved (§12.3), for the polynomials as quoted from Prévost by Fischler; computed; cited (Prévost not read, through Fischler, p. 8) | exactly for n, m ≤ 6 (`check/prior/prevost_allnm_check.py`) | — |
| Lemma 3′; the failure of ρₙ²; rules (a′), (b′); Z₂ = U₂ζ(2) − V₂; U₂(n,n), Z₂(1,1) | proved (§13.1); computed | rules for m ≤ 8; Z₂(n,m) to 25 digits, n, m ≤ 6 (`check/zeta2/tables.py`); the lower bound 1/(8N), n ≤ 8 (`check/zeta2/plainsquare.py`) | — |
| The ζ(2) table is David's ζ(2) field, and Rajkumar's after a sign correction | computed; cited (§13.1): David, Example 19, read; Rajkumar, §4, read | exactly for 0 ≤ n, m ≤ 12 (`check/prior/david_zeta2_allnm.py`); n, m ≤ 5 (`check/prior/rajkumar_check.py`) | — |
| The three identities and relations of §13.2; Apéry's ζ(2) recurrence | proved (§13.2); computed; Lean (identities; recurrence for u*ₙ); the recurrence cited (van der Poorten, p. 195, read) | symbolically and for n, m ≤ 8; the recurrence for n ≤ 39 (integers), n ≤ 11 (rational parts) | `Zeta3.zeta2_row`, `Zeta3.zeta2_diag`, `Zeta3.zeta2_third`, `Zeta3.zeta2B_recurrence`; nothing for Z₂ |
| ζ(2) is irrational | proved, given the cited bound (§13.3); computed | dₙ²rₙ ∈ ℤ, n ≤ 12; sign and crude bound, n ≤ 30; k²w*ₖ = 5(−1)^{k−1} exactly, k ≤ 40 (`check/zeta2/irrationality.py`) | — |
| Lemma 17 (Ball's series: partial fractions, crude denominators); the values for n = 1 | proved (§14.1); known (Ball, through Zudilin, p. 7); computed | exactly for n ≤ 40 (blocks 1–3); the series for n = 1, 30 digits | — |
| Ball's estimate (5); 𝒰ₙ = 2uₙ, 𝒱ₙ = 2vₙ (not used); e⁴θ > 1 | cited (§14): Zudilin, Lemmas 4, 7, read; Ball–Rivoal read in the authors' version (Lemmes 1, 3, 5); computed | the estimate for n ≤ 40, 400 digits (block 8); 𝒰ₙ = 2uₙ, 𝒱ₙ = 2vₙ, n ≤ 40 (block 3); e⁴θ = 1.607 (block 9) | — |
| C_d is a coefficient of T_b (not used); E₁, E₂, E₈ | computed (§14.1) | 1 ≤ b ≤ 40 (block 4); block 6 | — |
| Proposition 18 (the congruence for Ball's series) | proved (§14.2); computed | exactly at the 176 pairs (n,p), n ≤ 40, √(2n) < p ≤ n (block 5) | — |
| Lemma 19 (antisymmetry); the example b = 2 | proved (§14.2); computed; Lean | b ≤ 40 (block 4); b = 2 (block 7) | `Zeta3.BallTop.ballTop_antisymm`, `Zeta3.BallTop.ballTop_sum` |
| Proposition 20 (the saving; Eₙ𝒰ₙ ∈ ℤ, Eₙdₙ³𝒱ₙ ∈ ℤ) | proved (§14.2); computed; Lean, second part, abstract | the 176 pairs (block 5); Eₙ ≤ n^{√(2n)}, n ≤ 1000 (block 6) | `Zeta3.BallDen.ball_corrected` (Lemma 17(iii) and (11) as hypotheses), `Zeta3.BallDen.ballE_le` |
| The theorem by Ball's series | proved, given the cited facts (§14.5); Lean: conditional | — | `Zeta3.BallAsm.ball_zeta3`, `Zeta3.BallAsm.ball_assembly` (abstract sequences; Lemma 17(iii), (5), (12) and Hanson's bound are hypotheses) |
| The remark of §14.6: at a prime of (ball:hyp) not dividing some C_{j₀} (j₀ ≤ n₀) a single term of 𝒱ₙ has valuation −4; for p ≤ n < 2p, p ≠ 5 the whole contribution of one pole has valuation −4 | proved (§14.6); computed | the 176 pairs (n, p) with n ≤ 40, exactly; the exception p = 5, n = 6, 7 (pole contributions of valuation ≥ −3) is computed only (`check/pole_sums_check.py`) | — |
| (2 log 2 − 1)n = 0.386…n against 0.4745…n | heuristic (§14.6; not used) | 0.4745 computed (block 9); the estimate 0.386n is not proved and not computed | — |
| Remark of §15 (a scheme with two states): Proposition 22 put in the form of the generalized Lucas congruences of Henningsen and Straub, after a normalisation depending on the number of digits | proved (§15); cited (Henningsen–Straub, read in the arXiv version) | a reformulation of Proposition 22 | — |
| Lemma 21; Gessel's congruence | proved (§15); computed; cited (Gessel not read, through Straub, Rowland–Yassawi–Krattenthaler, Malik–Straub); Lean mod p | p ≤ 11, n < min(p³, 160) ([fact] of `check_lucas_section.py`); Gessel's, p ≤ n ≤ 600 | `Zeta3.LucasCoeff.lucas_aCoeff_of_lt`, `Zeta3.LucasCoeff.lucas_aCoeff_dvd` (for aⱼ(n); not Υ) |
| Proposition 22 (the Lucas congruence for vₙ); its examples | proved (§15); computed; Lean, p ≤ 5; the case n = p cited | all primes p ≤ 600, p ≤ n ≤ 600 ([thm], [ex]); n = p, p ≥ 5: Elsner 2008, Theorem 3, read | `Zeta3.LucasV.lucas_v_two`, `Zeta3.LucasV.lucas_v_three`, `Zeta3.LucasV.lucas_v_five` (one step) |
| Proposition 23 (consequences for the denominators of vₙ); ν₅(v₆) = −2 | proved (§15); computed | (a), (c) for n ≤ 600; (b) for pᵏ ≤ 600 ([cons]); ν₅(v₆) ([ex]); (b) proves a fact stated in Fischler–Rivoal 2017, §4 | — |
| Lemma 24; (23), (24) of §16 | proved (§16); known (Krattenthaler–Rivoal, §2; Rivoal, Acta Arith. 2002); computed | [sym], [C], [form] of `check_br_section.py` | — |
| Proposition 25 (the congruence for the Ball–Rivoal family) | proved (§16); computed | two AI checking sessions; 7 pairs (μ, r), n ≤ 8 to 24, 17240 coefficients ([cong]) | — |
| Proposition 26 (the denominators of the family, up to E*ₙ) | proved (§16); computed | (c) weaker than Krattenthaler–Rivoal, Théorème 1; [crude], [sav], [fin], [sharp] | — |
| Lemma 27, Propositions 28, 29 (§16, the application: symmetry and the derived linear forms; the congruence for the larger family with numerator factors to a power β; the denominators of the derived forms, up to E*ₙ) | proved (§16); computed | exactly, 15 sets of parameters (μ, β, r, ℓ), n ≤ 8 to 14, all primes p ≤ 2n+3 with n < p² ([sym], [cong], [triv], [den] of `check/application/check_derived.py`) | — |
| Proposition 30 (Rivoal's series: all coefficients integral after multiplying by E*ₙ dₙ^{μ+1}) | proved (§16); computed; cited | weaker by the factor E*ₙ than a case of Krattenthaler–Rivoal, Théorème 1; Rivoal's shape, μ = 8, …, 20, n ≤ 10 to 14; the series against the linear form at 260 digits, n ≤ 8; Rivoal (Acta Arith. 103), Lemmes 1 and 2, read in the arXiv version | — |
| Proposition 31 (one of ζ(5), …, ζ(19) is irrational: first proved by Zudilin, Mat. Zametki 70 (2001), not read; reproved by Krattenthaler and Rivoal from their denominators theorem) | proved from a hypothesis that is not proved (the estimate (33) of the report for μ = 18); cited; computed | the theorem is Krattenthaler–Rivoal, Théorème 7 i) (arXiv version 4, read), where the estimate is sketched; Rivoal's Lemme 5 proves it for μ = 20 only; floating point, 50 digits: saddle value −19.2612 for μ = 18, Rivoal's printed values reproduced for μ = 20 (`check/application/saddle_a18.py`) | — |
| Comparisons with the literature | proved, computed or cited (Appendix A; Part II) | each note says which, with the proof, the range or the reference; for each computed comparison, the statement checked, the range and the script (output: the file of the same name ending in `.out`) are in the table at the end of App. A; scripts in `check/prior/`: second table | — |

### No longer in the report (kept in `proof/zeta3.md`)

Removed from the report when it was shortened on Nov 15. They remain in the plain text and in the
earlier rows of `changes.md` as history; the report claims none of them, and the status given is the
last one they had.

| Statement | Last status | Now |
|---|---|---|
| The table of constants (old §11.1) | explanations of where each number comes from; computed | not in the report |
| The half-step Wronskian −1/(n+1)³; the case n = 0 of Lemma 4 (old §11.3, remarks "The 6 in the series" and "Why Lemma 3 carries the term ½F′(0)") | proved; computed (n ≤ 5) | not in the report (the staircase table itself is now in §7.1; v₁ = 6 is in the remark "What 6 means"; the boundary term −1 at n = 0 is in Lemma 13) |
| Old Proposition 12 (growth rates: uₙ₊₁/uₙ → (1+√2)⁴, zₙ₊₁/zₙ → (1+√2)⁻⁴, the half-step ratios → 3 + 2√2) | proved (AI-checked only); computed (`check/growth_rates.py`); Lean for three of the limits | the report keeps one sentence in §10 on the limit of uₙ₊₁/uₙ, Lean only, not proved and not used (row above) |
| "Why the two 6's agree" (r₂ + 1/r₁ = 6) | heuristic (`check/two_sixes.py`) | not in the report; §11 says that no proof explains why the two 6's agree |
| zₙ is half of Beukers' double integral; ρₙ as a Legendre transform (remark of §3.4 of the plain text) | not proved, not used; cited (secondary: Nesterenko 1996, p. 866); computed (2zₙ to 25 digits, n ≤ 4, `check/prior/beukers_vdp.py`) | not in the report |
| Z(n,m) = Σₖaₖ(n)aₖ(m)(ζ(3) − c_{n,k}) for m ≤ n, with van der Poorten's array | proved (consequence of (PADÉ); AI-checked only); computed m ≤ n ≤ 6 | not in the report |
| Q₀ = 0 and deg Qₙ = 2n − 2 for n ≥ 1 (Prévost's Qₙ) | proved; computed 1 ≤ n ≤ 8 (`check/prior/prevost_degree_check.py`) | not in the report (§12.3 keeps that R_{k,j}, hence Qₙ, is a polynomial) |
| The log 2 identity and its recurrence (old §11.6) | proved (AI-checked only); computed; Lean | not in the report |
| In the ζ(2) section: the weights forced for S₂ and G₂; G₂ the only function of its shape; p(t) = t the only numerator of S₂ | proved (AI-checked only); computed (`check/zeta2/uniqueness.py`, `uniqueness_s2.py`) | not in the report |
| Old Proposition 17 ((DAVID-2)): the ζ(2) table is David's ζ(2) field for all n, m ≥ 0; the case n = 0 of the ζ(2) row identity; column 0 | proved in the plain text (AI-checked only); computed; Lean for the Q half | the report claims only the computation for 0 ≤ n, m ≤ 12 (row above) |
| Comparisons of the old Appendix A: Rhin–Viola's integral; the Wilson and continuous Hahn recurrences; Gutnik's reproof; Ramanujan's entry; the transposed field of conservative matrix fields | computed in stated ranges or cited at second hand; not proved | not in the report |

The other declarations of `lean/CLAIMED.txt` (171 of the 206), among them those that earlier versions
of this table named for Lemma 2(i), (SQ), (COL), the Q halves of (DAVID) and (DAVID-2), the half-step
limits and the log 2 recurrence, are in the project and pass the same check; no claim of the report
rests on them alone (report, Appendix B).


## Comparisons with the literature, and the statements around the proof

Locations are those of the report; "App. A" is its Appendix A (notes on the sources). In the report's
bibliography a dagger marks the sources that were not read. "Not found" and "known" are about the
sources listed at the end of App. A and in the notes of `refs/` (which include the research loop's
notes on the sources of §14–§16), not about the literature.

| Claim | Where | Status | Evidence |
|---|---|---|---|
| The theorem and (A) are Apéry's; (A) stated without proof (p. 13); van der Poorten §8 reports its verification by Cohen and Zagier with B(n,k); our Proposition 8 is van der Poorten §5, eq. (7), with the crude bound of Lemma 7 written out | §1.1, App. A | cited (both read) | `refs/` |
| Zudilin's sₙ(t) and B(n,k) are one polynomial; the certificate identity of §11 is his (6); Lemma 2(ii) follows his Lemma 1 (Nesterenko's construction); his Lemma 3 is our Val, his footnote on p. 6 reads (6) at the poles (our Pol) | §1, §11, App. A | cited (read) | `refs/zudilin-0202159.md` |
| ρₙ² and the series of its derivative are Nesterenko's (1996, §1, Lemma 1); the approach initiated by Gutnik | §1, App. A | cited (Nesterenko read in the Russian original; Gutnik not read, described after Nesterenko and Fischler, p. 10) | `refs/` |
| The staircase and its two relations are in Nesterenko 1996, §§2–3: his r₂ₙ are 2z along the staircase; his recurrences (13), with the interleaved forms eliminated, are (MIX) and (SQ) (Lemma 6, (19), p. 879); he states, without displaying the elimination, that they give Apéry's recurrence (p. 875); no identity is read at the poles | §1, §7.1, App. A | computed (the first 40 partial quotients); cited (read: the Russian original) | `check/prior/nesterenko1996_cf_check.py`; `refs/nesterenko1996-cf-gutnik.md`, `refs/nesterenko-quotes-nov15.md` |
| Nesterenko 2009: his dense sequence is the staircase (checked n ≤ 9); our transcription of his (11) is (MIX-id) at u = v = n+1 and (SQ-id) at (u,v) = (n,n+1) (symbolically, n ≤ 5); for general u, v his Q is, up to sign, the function C of (COL); he does not read the identity at the poles, and (A) does not occur | §1, §7, App. A | computed; cited (read: the Russian original) | `check/prior/nesterenko2009_check.py`; `refs/nesterenko-2009.md`, `refs/nesterenko-quotes-nov15.md` |
| Rajkumar's tables q, p (built from f(i,j) = i³ + 2i²j + 2ij² + j³ and g(i,j) = f(i,−j)) are U and Uζ(3) − Z; his (9) is (R), his (6) is (MIX) and (COL); the construction is Apéry's (1981, not read) | §1, §12, App. A | computed exactly for 0 ≤ i, j ≤ 6; for all i, j by the argument of Proposition 15 (App. A); cited (read) | `check/prior/rajkumar_check.py`; `refs/rajkumar-1212.5881.md` |
| David's matrix field is our table (Proposition 15); Step 1 of his Theorem 40 contains (MIX) implicitly; the cubic as 6f(n,n+1) − (n+1)³ − n³; so the arrangement of §12 and §§7–8 (table, row relation, diagonal relation, the cubic as 6 × bracket − (n³ + (n+1)³)) is in his paper, the first three already in Rajkumar's; our proof of Proposition 6 follows his Step 1 closely | §12, App. A | cited (version 3 read); Proposition 15 proved; the matrices of §12.3 copied from Example 16 and Definition 26, the order of the factors checked against Remark 27 | `refs/david-2303.09318.md` |
| Cohen's integer array is (n! l!)³U(n,l), whose diagonal step is (MIX), reading the place of the factor r(n+1,l) in his column step as a misprint (printed u(n,l+1) = r(n+1,l)u(n+1,l) + u(n,l); read u(n,l+1) = u(n+1,l) + r(n+1,l)u(n,l), the order of his §2); he does not display the 6 | App. A | computed (0 ≤ n, l ≤ 6); cited (read); rests on our reading of one misprint (§19) | `check/prior/col_check.py` (output `col_check.out`); `check/prior/cohen_walks.py` (all residuals 0; no output file); `refs/row-six-search.md` |
| Prévost's polynomials as quoted by Fischler, §1.2, p. 8 (the passage quoted verbatim in §12.3); Proposition 16 is proved for the polynomials of that quotation; Fischler uses the diagonal only | §12.3, App. A | cited (Prévost not read; Fischler read); Proposition 16 proved | `check/prior/prevost_allnm_check.py` |
| The ζ(2) table: Rajkumar's (§4, with g corrected to i² − ij + ½j²) are the transposes of ours (n, m ≤ 5); David's ζ(2) field (Example 19, item 2 with C = 0; Example 25; matrices in the form of his Theorem 23 printed in App. A, with the values of U₂, V₂, Q, P for n, m ≤ 3) is ours up to the stated factors (0 ≤ n, m ≤ 12); neither writes the diagonal relation with 5 or Apéry's ζ(2) recurrence; Cohen §4.2; Zudilin 2003, eq. (13) at α = 0; van der Poorten §9 | §13, App. A | computed; cited (read) | `check/prior/rajkumar_check.py`, `check/prior/david_zeta2_allnm.py`; `refs/zeta2-transfer-search.md` |
| lcm(1,…,n) < 3ⁿ (Hanson, Theorem 1; elementary proof ending with checks against tables); log dₙ = n + o(n) (Rosser–Schoenfeld 1962, Theorem 11, p. 71); their Theorem 12, ψ(x) < 1.03883x, hence dₙ < 2.83ⁿ (not used) | §5, §10, §19, App. A | cited (Hanson read; Rosser–Schoenfeld pp. 64–72 read from a scan, not the proofs) | `check/prior/rosser_schoenfeld.py`; `refs/rosser-schoenfeld-1962.md` |
| The principle behind the count of Proposition 11 (Sister Celine Fasenmyer; Wilf–Zeilberger; Mohammed–Zeilberger 2005; reduction-based creative telescoping, Huang) | §11, App. A | cited (Fasenmyer and Wilf–Zeilberger not read, described after A = B, Theorem 4.4.1; Mohammed–Zeilberger read as a preprint) | `refs/` |
| The binomial sum for U is entry A143007 of the OEIS | §12 | cited (opened) | `refs/row-six-search-2.md` |
| Ball's series, its crude denominators and its estimate are Ball's, as reported by Zudilin (Lemma 4; p. 7) | §14, §18 | cited (Zudilin read; Ball–Rivoal 2001 read in the authors' version) | `ball-series/result.md`; `refs/zudilin-0202159-p7.md` |
| The sharp inclusions 𝒰ₙ ∈ ℤ, dₙ³𝒱ₙ ∈ ℤ are known through Apéry's recurrence (Zudilin, Lemma 7) and, without Apéry's series, through an identity of Andrews (Krattenthaler–Rivoal, Théorème 1), which also gives the sharp denominators of the Ball–Rivoal family; Zudilin's note records Rivoal's question (p. 7). Our §14 and §16 give weaker inclusions (by Eₙ, E*ₙ) | §1.3, §14, §16, §18, §19 | cited (read) | `refs/kr-0311114v1-2003.md`, `refs/kr-andrews-identity-2003.md`, `refs/krattenthaler-rivoal-memoir.md` |
| Gessel's congruence u_{ap+b} ≡ u_a u_b (mod p) | §1.3, §15 | cited (Gessel 1982 not read; known through Straub 2023, Rowland–Yassawi–Krattenthaler, Malik–Straub 2016) | `refs/gessel-1982.md`, `refs/straub-2023-gessel-lucas.md`, `refs/ryk-2020-lucas-p2.md`, `refs/malik-straub-2016-A133370.md` |
| The case n = p of Proposition 22 (p³vₚ ≡ 6 mod p) follows for p ≥ 5 from Elsner's Theorem 3 | §1.3, §15, §18, §19 | cited (Elsner 2008 read; missed by the first two searches) | `refs/elsner-2008-prime-detecting.md` |
| The exponent 3 of dₙ³ cannot be lowered at any prime p ≥ 5, stated as known by Fischler and Rivoal (2017, §4); Proposition 23(b) proves it | §1.3, §15 | cited (read); proved | `refs/fischler-rivoal-2017.md` |
| Termwise large-prime lemmas: Zudilin 2004, Lemmas 17–19; Krattenthaler–Rivoal, Lemme 8; Lai 2024 (arXiv:2407.14236 v3), Lemma 4.3, whose proof is "essentially the same as (part of) the proof of" Zudilin's Lemma 19; each bounds each partial-fraction coefficient separately, while Proposition 20 rests on a cancellation between poles (remark of §14.6) | §14.6, §19, App. A | cited (Lai read: §4) | `refs/lai-2407.14236.md`, `refs/prior-art-cycle1-ball-series-2.md` |
| A complete formal proof of the irrationality of ζ(3) along Apéry's route exists (Mahboubi–Sibut-Pinote, LMCS 2021; its §3 uses aₙ ∈ ℤ and 2ℓₙ³bₙ ∈ ℤ, where Lemma 2(ii) has dₙ³vₙ ∈ ℤ); our Lean project is not one | §17, App. A, App. B | cited (read: §3) | `refs/mahboubi-sibut-pinote-2021.md` |
| Not found in the sources checked (§18.1), in two groups. (a) Statements of substance: Proposition 18 and the use of the antisymmetry C_{n₀−j₀} = −C_{j₀} to save a power of p; Proposition 22 beyond the case n = p, and Proposition 23(a); Proposition 25 and the use of the antisymmetry of the top coefficients for the denominators of the Ball–Rivoal family. (b) Extensions of known material, and presentation: (ROW) for m ≠ n (its relation (R) is Rajkumar's (9)); the proofs that David's table and the Padé table are the table of §12 for all n, m (each matches two starting values of a known recurrence); for ζ(2), the three identities of §13 and the derivation of Apéry's ζ(2) recurrence from them (table and relations known in matrix form); in Part I, the reading of the two identities of §7 at the poles and at the integers by one lemma (Lemma 3), the elimination of the half-steps written out in this setting, with the cubic as 6cₙ − (n³ + (n+1)³), and the certificate as the sum of three pieces, the way F_sq, F_mix are found, Proposition 10 and the count of Proposition 11 for ρₙ², and the computation of the certificate by hand in App. D | §18 | not found in the sources checked; not called new. The searches were incomplete; zbMATH was used only in the third and MathSciNet only in the fourth (Nov 15, with a team member's library access, together with MathDB; titles and reviews only; `refs/prior-art-nov15-mathscinet.md`), which also found nothing and read the review of Gessel 1982 (MR0660381). Part I had five rounds of search (the earlier ones missed Rajkumar, Nesterenko 2009 and §§2–3 of Nesterenko 1996); for §14 two independent searches opened nineteen sources (in these two, MathOverflow, Ball–Rivoal 2001 and the 2009 journal version of Zudilin's note could not be consulted); for §15 two searches and two passes for the congruences (Elsner's theorem missed by the first two searches; Gessel's paper and two works in preparation cited by Bachmann could not be opened); for §16 one search aimed at the family, besides those for §14 and §15. A third search (Nov 15) used the records and reviews of zbMATH Open, MathOverflow, the authors' version of Ball–Rivoal (read: denominators bounded coefficient by coefficient, Lemme 5; no congruence modulo a prime), Zudilin's survey, the Lucas property of Adamczewski–Bell–Delaygue and Delaygue (not an instance: vₙ is not p-integral and Proposition 22 relates two sequences) and recent preprints; outcome unchanged. in the third search MathSciNet and Google Scholar not used; the full texts of Gessel 1982, of the papers of Mimura and of Chowla–Cowles–Cowles, of Coster's thesis and of the 2009 journal version of Zudilin's note remained out of reach | `refs/` (search notes with queries; the third search: `refs/prior-art-nov15-part2.md`), `ball-series/result.md` |
| Sources opened, and sources not opened (Apéry 1981, Prévost, Batut–Olivier, Gutnik, Beukers, Berndt, Rosser–Schoenfeld 1975, Fasenmyer, Wilf–Zeilberger, the 1985 memoir of Askey and Wilson; for Part II, Gessel 1982) | App. A, §18, bibliography | cited | every source is marked read or not read (a dagger in the bibliography), and the credits are repeated at the point of use; notes with quotations in `refs/` |
