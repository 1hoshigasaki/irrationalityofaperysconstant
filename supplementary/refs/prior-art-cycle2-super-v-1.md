# Prior-art search, cycle 2: "super-v" (idea #12), pass 1

Searcher: prior-art subagent, 2026-11-14, 23:39–23:52 PST by `date` (budget 30 min). Earlier passes
(lucas-v-1, lucas-v-2, lucas-forms-1) not repeated; their sources are taken as read.

## Statements searched
(S) p³v_{pm} ≡ v_m (mod p³), p ≥ 5, 1 ≤ m < p; tower p^{3r}v_{mp^r} ≡ p^{3(r−1)}v_{mp^{r−1}} (mod p^{3r});
equivalently p³v_{pm}/u_{pm} ≡ v_m/u_m (mod p³). Sanity check by this searcher: exact arithmetic,
p ∈ {5, 7, 11, 13}, m < p, pm ≤ 300: 32 cases, 0 failures (script /tmp, not kept; COMPUTED).
(T) block-of-p transfer matrix of Apéry's recurrence ≡ diag(1,p³)-conjugate of the one-step matrix at
m (mod p³), equivalent to Beukers + Coster, extended to all solutions by the Wronskian 6/k³.
(4) shortcut via vₙ/uₙ = 6Σ_{k≤n} 1/(k³u_ku_{k−1}) for primes dividing no Apéry number.

## Verdicts
- **(S): not found in the sources checked.** No opened source states any congruence modulo a power of p
  for Apéry's vₙ at indices pm (or p^r m), proved or conjectured. Closest: Kimoto–Wakayama 2006 Thm 6.2
  (p^{3r}-weighted tower for the rational part J̃₃ of another family, modulus p^r only; see
  `kimoto-2009-higher-apery-like.md`); Bachmann 2026 (p³C_p ≡ 1 mod p for the rational solution of
  AESZ #28; `bachmann-2609.18271.md`); Au 2026 (congruences for the ζ(3)-coefficient only, "not pursued"
  further; `au-2610.17240.md`).
- **(T): not found as stated; variation of known "Frobenius structure" constructions.** The homogeneous
  content (pair (u_{pm−1}, u_{pm}) ≡ (u_{m−1}, u_m) mod p^{3(1+v_p(m))}) is Beukers 1985 + Coster, and is
  written in exactly this paired form by Blanco Gómez (Zenodo 23519883, 2026, via A_{pn} − A_{pn−1}).
  A "Frobenius structure" Θ(y) = P(py)Θ₀P(y)⁻¹ intertwined with a transfer matrix R(y) and a Casoratian
  determinant is in Blanco Gómez (Zenodo 23928953, Nov 2026, Thm B, Cor. 6.9) — but on the moments of
  uₙ in the summation variable, eigenvalues 1, p, p³, with Apéry's second solution only as an analogy
  (Remark 6.7). Differential-equation Frobenius structures (Beukers–Vlasenko 2302.09603, Dwork crystals
  I–III) are for the homogeneous Picard–Fuchs equation. No source applies a block transfer-matrix
  congruence to the inhomogeneous/rational solution vₙ.
- **(4) shortcut: not found in the sources checked.** The set of primes is OEIS **A133370** (known,
  Deléham 2007; Malik–Straub 2016 §6, Table 4 row (γ), Conjecture 6.3 density e^{−1/2}; infinitude open,
  question of Rowland–Yassawi). No source derives congruences for vₙ from the series and the
  supercongruences of uₙ.

## Pinned hypotheses (both opened)
- **Beukers**, J. Number Theory 21 (1985) 141–155, **Theorem 1, p. 142** (scan opened,
  https://sites.math.rutgers.edu/~zeilberg/Combo20/projects/beukers85.pdf): "Let m, r ∈ N and p > 3
  prime. Then u_{mp^r−1} ≡ u_{mp^{r−1}−1} (mod p^{3r}), a_{mp^r−1} ≡ a_{mp^{r−1}−1} (mod p^{3r})."
  (Theorem 2: same mod p^r for every prime.)
- **Coster**: thesis (Leiden 1988) not opened. Coster, "Supercongruences", p-adic Analysis (Trento
  1989), LNM 1454 (1990) 194–204, **Theorem 4, p. 198** (opened, OCR partly garbled): "Let p ≥ 5 be a
  prime. Then for any m, r ∈ Z_{≥1} we have w(mp^r) ≡ w(mp^{r−1}) mod p^{3r}" for w(n) = Σ C(n,k)^A
  C(n+k,k)^B ε^k under conditions including A ≥ 2, B ≥ 1 (Apéry: A = B = 2, ε = 1); proof "see [12,
  pp. 49–55]" (the thesis). Legible secondary statements: Straub, Algebra Number Theory 8 (2014),
  arXiv:1401.0854v2, **eq. (2), p. 1**: "for all primes p ⩾ 5 and all positive integers r,
  A(p^r m) ≡ A(p^{r−1} m) (mod p^{3r})", p. 2: "the general case has been proved by M. Coster [Cos88]",
  and **eq. (3)** for Beukers' A(p^r m − 1), "again valid for all primes p ⩾ 5 and all positive integers
  r"; Blanco Gómez, Zenodo 23519883, **Theorem 3, eq. (5)**: "Let p ≥ 5 be a prime and m, r ≥ 1".
  Note: Straub's eq. (2) quantifies r and p explicitly; m is implicitly a positive integer (Remark 1.3
  extends to negative m).

## Sources opened this pass
Au arXiv:2610.17240 (whole paper grepped, §1.4, §2.1, §3.1, §7 read); Beukers 1985 (pp. 141–143);
Straub arXiv:1401.0854 (pp. 1–2, grep Coster); Osburn–Sahu–Straub arXiv:1312.2195 (grep: Coster proved
cases A, D, (γ); homogeneous only); Coster LNM 1454 (CWI PDF); Bachmann arXiv:2609.18271 (§1, §3);
Blanco Gómez Zenodo 23519883, 23928953 (PDFs), 23463827 (metadata); Zheng arXiv:2609.23355 (abstract,
grep); Beukers–Vlasenko arXiv:2302.09603 (§1), Dwork crystals III arXiv:2105.14841 (grep), Beukers
arXiv:2403.03301 (grep); Chamberland–Straub "Apéry limits: experiments and proofs" (grep: no p-adic
statement); Shvets arXiv:2604.14219 (grep: no congruence); Malik–Straub arXiv:1508.00297 (§6); OEIS
A133370, A005259 (comments, including Blanco Gómez Oct 2026: still u only).

## Not opened
Coster's thesis (no online copy); Gessel 1982 (as before); Tasaka's talk "FAN of recurrent sequences"
(Hawaii, March 2026) and J. Sun "Apéry-like sequences and the poor man's adèle ring" (in preparation) —
**these two are the most likely places for a mod-p statement on Apéry's own v_{p−1}, v_p; a later pass
should look for them**; Kedlaya "Frobenius structures on hypergeometric equations"; Candelas–de la
Ossa–van Straten; Almkvist–van Straten–Zudilin; Yang 0709.1968; Chan–Cooper–Sica; Gorodetsky (grepped in
an earlier pass only). mathnet.ru: direct query returned an empty result page (encoding); Russian web
search returned nothing relevant.

## Queries
Web: "p-adic" "Apéry limit" second solution supercongruence; Tasaka FAN finite Apéry limit B_{p−3};
Dwork crystals III; second solution/companion/Wronskian supercongruence p^{3r}; transfer matrix / block
of p steps Apéry mod p³; Σ1/(k³A_kA_{k−1}) congruence; p-adic analogue Apéry limits Frobenius ζ_p(3)
rational solution; "p³b_p"/"b_{pn}" Apéry second sequence; McIntosh Lucas generalisation; Coster thesis
pdf; Russian «суперсравнения числа Апери вторая последовательность»; p-adic convergence b_{p^n}/a_{p^n}.
arXiv API (abs:/all:): "second solution" AND congruence; Apery AND "second solution"; "Frobenius" AND
recurrence AND supercongruence; "Apery limit(s)" (3 hits: Yang 0709.1968, 2109.05359, 2604.14219);
"Wronskian" AND congruence; companion AND Apery; inhomogeneous AND Apery; "finite Apery".
Zenodo API: Apery supercongruence; Apery zeta(3) congruence; Apery second sequence; Apery recurrence
transfer matrix. OEIS: 2,3,7,13,23,29,43,47,53,67,71,79,83,89 (→ A133370).
