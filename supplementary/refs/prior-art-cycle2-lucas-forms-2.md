# Prior-art search, cycle 2: "lucas-forms" (idea #11), pass 2 (independent)

> Update, Nov 15: this note predates the third search of Nov 15; Ball–Rivoal 2001 was not opened in it. The authors' version (Rivoal's home page, 17 pp.) was read in the third search, Lemmes 1, 3 and 5 (denominators bounded coefficient by coefficient; no congruence modulo a prime); see `refs/prior-art-nov15-part2.md`.

Searcher: prior-art subagent. Clock: start Sat Nov 14 23:49:51 PST; checks 23:51:31, 23:53:39, 23:56:31,
23:58:14, 23:59:49, 00:00:44, 00:02:10; end time at the bottom. Pass 1 (`prior-art-cycle2-lucas-forms-1.md`)
and the cycle-1 passes were read first; their sources are not repeated except where reread for a quote.

## Statements
(G) Lucas congruence for block-built linear forms: for n = ap+b, j = cp+d,
(pX)^s R_n(−j+pX) ≡ C_d(b)·X^s R♭_a(X−c) (mod p); consequences p^{s+D}Q_n ≡ S(b)Q♭_a,
p^{s+D−i}c_i(n) ≡ S(b)c♭_i(a) (mod p); special cases p³v_{ap+b} ≡ u_b v_a (Apéry), ζ(2), log 2
(p·w_{ap+b} ≡ D_b w_a), and Ball/Ball–Rivoal (S(b) = 0 ⇒ one power of p saved for p ≤ n < p²).
(H) First-order defect for Ball's T_n: Σ_{d≤b} C^{(p+b)}_{p+d} ≡ p·U_b (mod p²), and the level-(p n′+b)
generalisation with factor U_b/2.

## Verdicts
- **NEW FIND, affects (G)'s special cases and cycle 1's v_n claim: Elsner, J. Integer Seq. 11 (2008),
  Art. 08.5.1, Theorems 3, 4, 5** (`elsner-2008-prime-detecting.md`). With d_n = n!³(a·a_n + (b−5a)/6·b_n)
  he proves d_p ≡ 5a − b (mod p); at n = p this is **p³b_p ≡ 6 = u_0·v_1 (mod p)**, the one-digit case
  n = p ((a,b) = (1,0)) of p³v_{ap+b} ≡ u_b v_a; Theorem 5 gives p·w_p ≡ 2 = D_0·w_1 for log 2 and
  Theorem 4 the ζ(2) analogue. Checked numerically here for p = 5, 7, 11, 13. So the special cases of
  (G) are a **variation (digit-general extension) of Elsner's prime case**; Elsner must be cited.
- **(G) in general: not found in the sources checked** beyond that. This is not proof of novelty (MathSciNet/zbMATH unreachable;
  Ball–Rivoal 2001 and Gessel 1982 still not opened). No opened source states a mod-p congruence that
  factors the partial-fraction coefficients, ζ-coefficients or rational part of a linear form at level
  ap+b into a level-b factor times a level-a quantity. Every arithmetic statement found about such
  forms is a valuation bound (Legendre/floor-function counts, bricks, integer-valued polynomials), or —
  in one place, KR §15 — a mod-p reduction for primes p > n.
  * Consequence "one power of p saved for p ≤ n < p²" for Ball–Rivoal-type forms: **known in stronger
    form** — Krattenthaler–Rivoal, Mem. AMS 186 (2007), Théorème 1 (sharp denominators d_n^{A−l−1} at
    every prime), see `krattenthaler-rivoal-memoir.md`. Must be presented as a new elementary route to a
    weaker form of a known theorem, never as new content.
  * Special cases: Lucas for u_n is Gessel 1982 Thm 1 (cited via Caruso–Fürnsinn–Vargas-Montoya–Zudilin
    and Straub); Lucas for central Delannoy numbers D_n is Razpet 1990 / Sved–Clarke 1990 (double Lucas:
    Razpet, Discrete Math. 248 (2002)), via Meštrović's survey. The companions (Apéry's v_n, the log 2
    rational parts w_n = 2W_{n−1}(3), Christoffel's polynomial part of Q_n) have no congruence in OEIS
    (A059415, A059416, A257045 raw entries read: only the recurrence; the w_n numerators
    2, 9, 131, 445, 34997, 62307 and d_n w_n = 2, 18, 262, 2670, 69994, 373842 are not in OEIS).
- **(H): not found in the sources checked** (same caveat). Nearest structural analogue: the mod-p²
  extension of Lucas, A(pn+k) ≡ (A(k) + pn·A′(k))A(n) (mod p²) (Gessel 1982 Thm 4 as reported by
  RYK 2021 Thm 8 and Straub 2023), where a derivative-type companion appears at first order in p, as U_b
  does in (H). Different object (integer sequence and its formal derivative vs. partial sums of
  top partial-fraction coefficients).

## Would a specialist call (G) routine?
Probably yes for the *method*, not obviously for the *statement*. Reasons, with the passages:
1. KR memoir §15, proof of Théorème 3 ii) (pp. 59–62 of arXiv v4), already reduces the termwise
   expression for v_n modulo p and uses the symmetry j → n−j to cancel, for primes n < p ≤ 3n/2:
   "(R1) On peut à volonté multiplier ou diviser l'expression (15.4) par des nombres qui sont premiers avec
   p … (R2) On peut à volonté remplacer un nombre x par un nombre y dans (15.4) si v_p(x−y) ≥ 1 …" and
   "les sommes partielles Σ_{j=0}^{p−n−1} et Σ_{j=2n−p}^{n} sont égales, ce que l'on peut vérifier en faisant
   la substitution j → n − j". (G)'s S(b) = 0 step is the same idea at primes p ≤ n. But KR call even this
   case "extrêmement spéciaux" (Remarque, p. 64) and needed Bailey's transformation for it — so they did
   not regard such mod-p improvements as automatic.
2. Lucas-with-harmonic-numbers reductions are standard in the mirror-map literature: KR, "On the
   integrality of the Taylor coefficients of mirror maps" (arXiv:0709.1432), Lemma 5 (eq. (3.5)):
   "B_N(a+pj)(H_{Lj+⌊La/p⌋} − H_{Lj}) ∈ p (M_N/Θ_L) Z_p" for 0 ≤ a < p.
3. The recurrence-substitution proof of RYK 2021 Thm 8 (see `ryk-2020-lucas-p2.md`) and the generalized
   (multi-state) Lucas framework of Henningsen–Straub 2021 (p. 3: "an order k version of the Lucas
   congruences if its values modulo p can be encoded by a linear p-scheme with k states") make the Apéry
   case p³v_{ap+b} ≡ u_b v_a look like a two-state Lucas congruence obtainable by known methods.
Recommended wording: "an elementary Lucas-type congruence for the whole linear form; we did not find it
stated in the literature; its ingredients (Lucas' theorem, harmonic-number reductions, the symmetry
t ↦ −n−t) are standard and its denominator consequence is weaker than Krattenthaler–Rivoal's Théorème 1".

## Sources opened this pass (new or reread for quotes)
0. **Elsner, "On Prime-Detecting Sequences From Apéry's Recurrence Formulae for ζ(3) and ζ(2)", J. Integer
   Sequences 11 (2008), Art. 08.5.1**, Theorems 3–5 (pp. 4–6), proof at primes §2 Case 2 (pp. 8–10):
   "for p ∈ P, d_p ≡ 5a − b (mod p). Moreover, d_n = n!³ Σ_k C(n,k)²C(n+k,k)²(a + (b−5a)/6 · c_{n,k})".
   Termwise mod-p reduction with Lucas-type binomial facts (22)–(25). Only n = p; no digits, no
   ζ-coefficients, no general family. Found via a web search on "d_n^3 b_n" (title does not say
   "congruence" — another "unrelated title" case).
1. **Krattenthaler–Rivoal, Mem. AMS 186 (2007), arXiv:math/0311114v4** — reread: §3 Théorèmes 1–6 (pp.
   12–14), Lemme 8 (p. 38, Φ_n | C(n+j,n)C(2n−j,n)), Lemme 13 (p. 43, Φ̃_n^{−1}d_n^H ∂^H R_5/H! ∈ Z), §15
   (pp. 58–65). Only "mod p" in the whole memoir is in §15 ((15.9)–(15.11), primes n < p ≤ 3n/2, Ball/
   ζ(4)-type A = 4 forms). No level-(ap+b) factorisation; everything else is valuation.
2. **Beukers, "Irrationality proofs using modular forms", Astérisque 147–148 (1987) 271–283** (numdam):
   Prop. 1.1 and denominator statements only (`beukers-1987-asterisque.md`).
3. **Zagier, "Integral solutions of Apéry-like recurrence equations" (2009)**, §6: second solutions v_n,
   generating function f·(Eichler integral); no congruence for v_n (`zagier-2009-apery-like.md`).
4. **Henningsen–Straub, arXiv:2111.08641** (`henningsen-straub-2021.md`): generalized Lucas = multi-state
   p-schemes, integer sequences only.
5. **Meštrović, arXiv:1409.3820** (`mestrovic-2014-lucas-survey.md`): Delannoy Lucas (Razpet; Sved–
   Clarke); p-Lucas for rational sequences; nothing on companions.
6. **Caruso–Fürnsinn–Vargas-Montoya–Zudilin (2025)** (`caruso-ffvz-2025-apery-galois.md`): integer series.
7. **Beukers–Vlasenko Dwork crystals III (2105.14841), 2412.13313, 2302.09603** (`dwork-crystals-iii.md`):
   no hit.
8. **Vargas-Montoya 2103.15192; Beukers–Tsai–Ye 2408.16616** (grepped): integer Lucas only.
9. **Zudilin**: arXiv math/0104249 (Izv. 2002; only Π_n = ∏p^{ν_p} valuation, lines "ν_p = min ord_p");
   math/0402386 (Almkvist–Zudilin, Kummer supercongruences for integer A(n), C(n)); 1802.08856 (survey;
   no hit); math/0008237 (no hit).
10. **Rivoal–Zudilin, arXiv:1803.03160** (`rivoal-zudilin-2018-note-odd-zeta.md`): ρ(n/p, m/p) valuation
    for p > 2√n; points to the "denominators conjecture" [KR].
11. **Zlobin, arXiv:math/0511245** (`zlobin-2005-coefficients.md`): integer-valued-polynomial method.
12. **Nesterenko, "On Catalan's constant", Trudy MIAN 292 (2016) 159–176** (mathnet PDF, Russian), §3
    «Оценки знаменателей»: Lemma 1 with φ(x,y) = [2x]−[x]+[y]−[2y]−[x−y] and ν_p counts (p. 163–164),
    Feldman's lemma; no congruence. (Catalan is outside the class of (G) anyway.)
13. **Hessami Pilehrood, arXiv:1004.0578** (Russian; digamma denominators conjecture): no congruence.
14. **Calegari–Dimitrov–Tang 2408.15403; Fischler–Sprang–Zudilin 1803.08905** (grepped; FSZ Lemma 2,
    p. 5: "d_n^{s+1−i} a_{i,k} ∈ Z" and a valuation argument for ρ_{0,j}); **Straub 1401.0854, Osburn–Sahu–
    Straub 1312.2195** (grepped: integer sequences); **Dupont 1601.00950** (grepped: no arithmetic of
    this kind).
15. **Nesterenko, «Некоторые замечания о ζ(3)», Mat. Zametki 59 (1996) 865–880**, §§2–3 (pp. 872–880,
    mathnet PDF rendered as images; earlier note read only pp. 865–871): §2 Meijer G-function
    contiguous relations (Lemmas 4–5), recurrences (13) and the continued fraction of Theorem 2; §3
    explicit binomial representations of g_n and fourth-order recurrences (Lemma 6, (15)–(20)). No
    congruence, no prime-by-prime argument.
16. **OEIS raw entries** A059415, A059416, A257045, A005258, A143007, A352653, A001850 (formula/comment
    lines grepped): no congruence for any rational companion.

## Not opened (routes tried)
- Ball–Rivoal, Invent. Math. 146 (2001): arXiv (absent), Springer (paywall), Semantic Scholar and OpenAlex
  (closed, no repository copy), HAL (no file) — `ball-rivoal-2001.md`.
- Gessel, JNT 14 (1982): OpenAlex lists a "bronze" ScienceDirect PDF, but the fetch returned HTTP 403;
  CORE behind a challenge page.
- Beukers, "Another congruence for the Apéry numbers", JNT 25 (1987) 201–210: not tried beyond the OEIS
  link (ScienceDirect, same 403 pattern); integer sequence by its title and OEIS context.
- Chan–Cooper–Sica: not opened (OpenAlex search did not identify the Apéry-related item; integer
  Apéry-like sequences by every secondary description).
- Rivoal's thesis: not reopened (earlier note: "No large-prime or congruence argument").
- mathnet.ru's own search engine: the query page returned no results to a non-JS client; Russian items
  were reached through web search and direct mathnet PDF links instead.
- Boyd 1994 (harmonic numbers p-adically): no open copy.

## Queries (this pass)
arXiv API: au:Rivoal (all titles), au:Zudilin (chronological, 70 titles), au:Vlasenko,
ti:"Lucas congruences using modular forms", au:Vargas_Montoya, abs:"Lucas" AND abs:"zeta(3)",
abs:Apery AND abs:"rational approximations" AND abs:congruence, abs:"Apery" AND abs:"second solution",
abs:"Delannoy" AND abs:"log 2". Web: Ball–Rivoal title + pdf; "congruence for Apéry's second sequence
b_n … b_{np}"; "Apéry rational sequence b_n p-adic valuation denominators Lucas harmonic"; "Lucas
congruence for the second (non-integral) solution of the Apéry recurrence"; "Legendre function second
kind Q_n polynomial part congruence … Christoffel"; "Lucas-type congruence linear forms zeta values
partial fraction"; site:mathnet.ru «линейные формы дзета знаменатели коэффициентов сравнения простой
модуль»; «сравнения» «числа Апери» рациональные приближения «по модулю p»; «теорема Люка» линейные формы
дзета-значения коэффициенты знаменатели; Zlobin «Свойства коэффициентов некоторых линейных форм от
обобщенных полилогарифмов»; Нестеренко «О постоянной Каталана». OEIS: id:A001850/A059415/A059416/
A257045/A005258/A143007/A352653; seq: 2,9,131,445,34997,62307; 2,18,262,2670,69994,373842; 1,9,131,445;
131,445,34997; 445/2; "Elsner Apery". Later web queries: "Wilson-type congruence Apéry numbers b_p
(p!)^3"; "prime-detecting sequences Apéry recurrence Elsner generalization"; works citing Elsner 2008
(OpenAlex: one, Soria Lorente 2020, NNTDM — abstract read, no congruence); "Padé approximants logarithm
numerator polynomials congruence modulo p Lucas"; "Ball's series very-well-poised partial fraction
coefficients congruence modulo p^2"; "JIS/Integers Apéry ζ(2) numerators congruence". Computation (mpmath, this pass): w_n for n ≤ 8 from ∫₀¹xⁿ(1−x)ⁿ/(1+x)ⁿ⁺¹dx.

End of pass: Sun Nov 15 00:09 PST 2026 (about 19–20 minutes of wall-clock time; the last ten minutes went
to Elsner 2008 and its citations, Nesterenko 1996 §§2–3 and the remaining unopened items, whose routes
were all exhausted).
