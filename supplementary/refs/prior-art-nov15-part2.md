# Prior-art search, Nov 15 2026 (third search): §14, §15, §16 of the report

Searcher: prior-art subagent, Sun Nov 15 2026, about 01:55–02:25 PST. The earlier notes in
`zeta3/research/refs/` (prior-art-cycle1-*, prior-art-cycle2-*, krattenthaler-rivoal-memoir.md,
zudilin-arith-linear-forms-2004.md, gessel-1982.md, ball-rivoal-2001.md, elsner-2008-prime-detecting.md
and the rest) and `research/results/ball-series/result.md` were read first; their sources are not
repeated except where reopened for a quotation. The report was not edited.

## Statements checked

- **(S14)** Prop. `ball:prop-local`: for √(2n) < p ≤ n, n = ap+b, j = cp+d,
  p^{4−s} A_{s,cp+d} ≡ C_d B_{s,c} (mod p) (0 if d > b); with C_{b−d} = −C_d this saves one power of p,
  giving E_n U_n, E_n d_n^3 V_n ∈ Z, E_n ≤ n^{√(2n)}.
- **(S15)** Prop. `lucas:thm`: p^{3k} v_n ≡ u_b · p^{3k−3} v_a (mod p), n = ap+b, p^k ≤ n < p^{k+1}
  (case n = p: Elsner 2008, Thm 3).
- **(S16)** Prop. `br:cong`: the same congruence for the Ball–Rivoal (very-well-poised) family, and the
  use of the antisymmetry of the top coefficients for its denominators.

## Verdicts

| Statement | Verdict |
|---|---|
| S14 | **NOT FOUND** (not proof of novelty) |
| S15 | **FOUND IN PART** — only n = p, Elsner 2008 Thm 3 (already credited); nothing new found |
| S16 | **NOT FOUND** (not proof of novelty) |

No source in this search contradicts the report's present wording.

## Sources that remain unreachable

- **MathSciNet** (subscription; not tried by other routes). **Google Scholar** (not used: bot wall).
- **Gessel, J. Number Theory 14 (1982) 362–368**, full text. zbMATH Zbl 0482.10003 has **no review**,
  only keywords ("congruences for Apery numbers") and MSC 11A07, 11B37. OpenAlex/Semantic Scholar
  list only the ScienceDirect PDF; a retry of that URL was refused by this session's permission
  system, so it was not fetched. MathOverflow 168608 (answer by O. Gorodetsky) restates Thms 1 and 4
  (Lucas for A_n; A_{pn+k} ≡ A_n(A_k + pn b_k) mod p² with b_0 = 0, b_1 = 12 — the derivative
  sequence, not Apéry's v_n, since v_1 = 6).
- **Mimura, J. Number Theory 16 (1983) 138–146** (Zbl 0504.10007): record only, no review.
- **Chowla–Cowles–Cowles, J. Number Theory 12 (1980) 188–190**: zbMATH review read (Zbl 0428.10008):
  a_n odd, a_{5n+1} ≡ a_{5n+3} ≡ 0 (mod 5), a_p ≡ 5 (mod p²). Integers only. Full text not opened.
- **Coster's thesis (Leiden 1988)**: not available; only the zbMATH review of his survey
  "Supercongruences", LNM 1454 (1990) 194–204 (Zbl 0715.11071): integer sequences (binomials, Apéry
  numbers a_n, u_n, Legendre polynomials). Nothing on rational companions.
- **Zudilin, journal version of math/0202159**: identified as "Apéry's theorem. Thirty years after",
  Int. J. Math. Comput. Sci. 4 (2009), no. 1, 9–19 (arXiv journal-ref; zbMATH 1223.11089; MR 2598496
  per Zudilin's publication list). Not opened: journal site ijmcs.future-in-tech.net returns 403, the
  Wayback Machine was offline, and Zudilin's home page links only `PS/apery.pdf`, which is the 2002
  e-print (6 pp., "E-print math.NT/0202159, 17 February 2002"). zbMATH review (German) says only that
  the note combines Rivoal, Gutnik, Nesterenko and Ball, the author's contribution being creative
  telescoping.
- **Kimoto, Ryukyu Math. J. 29 (2016) 1–31** (Zbl 1361.11054), "Generalized Apéry-like numbers arising
  from the non-commutative harmonic oscillator": summary says "we consider the 'rational part' of the
  generalized Apéry-like numbers. We discuss several kinds of congruence relations among them, which
  are regarded as an analog of the ones among Apéry numbers." Full text not on arXiv, not opened.
  Different family (NcHO, Heun-type), the arXiv precursor 0901.0658 was read earlier (Prop. 8.2:
  only n = p^r).

## Sources opened in this search (new routes)

### zbMATH Open (API `api.zbmath.org/v1/document/_search`, reviews read in full)
Queries: `ti:"Some congruences for Apery numbers"`; `ti:Apery & ti:Lucas`;
`Apery & congruence & (second | rational | companion)`; `ti:Apery & ti:numbers & py:1980-1990`;
`au:Zudilin & ti:Apery`; `au:Krattenthaler & au:Rivoal`; `au:Zudilin & ti:elementary`;
`ai:ball.keith-m & ai:rivoal.tanguy`; `au:Coster & ti:supercongruences`;
`(ab:"rational part" | ab:"second sequence") & ab:Apery`; `Lucas congruences rational sequences`;
`Lucas property & hypergeometric & congruences`; `ti:"arithmetical properties of Apery numbers"`;
`au:Adamczewski & au:Delaygue`.
Reviews read (all about integer sequences unless said): CCC 1980 (above); Beukers JNT 21 (1985)
(a_{mp^r−1} ≡ a_{mp^{r−1}−1} mod p^{3r}); Beukers JNT 25 (1987) (modular-form congruence for a_n);
Zbl 0535.10009 (Fibonacci Q. 22 (1984): an integral solution of Apéry's recurrence is a multiple of
a_n — the only item about another solution, and it is about integrality, not congruences);
Van Hamme 1986; Ishikawa 1990; Radoux, JCAM 64 (1995) (Lucas-type for a_n mod p^r, base p^r);
Yeung 1996; Kimoto–Wakayama 2006, 2023; Kimoto 2016 (above); Osburn–Straub–Zudilin 2018;
Hessami Pilehrood 2012 (two papers); Vargas-Montoya TAMS 377 (2024) (Lucas-type for MUM G-functions
with coefficients reducible mod p); ABD 2019; Ball–Rivoal 2001 (Zbl 1058.11051: no arithmetic
detail); KR memoir (Zbl 1113.11039); Rivoal JTNB 15 (2003) (survey); Zudilin 2009 (above);
Zudilin SIGMA 14 (2018). **None mentions a congruence for v_n, for a rational part at general n, or
for partial-fraction coefficients of a well-poised series.**

### Ball–Rivoal, authors' version (NEW: previously "not opened")
K. Ball, T. Rivoal, "Irrationalité d'une infinité de valeurs de la fonction zêta aux entiers
impairs", Invent. Math. 146 (2001) 193–207. Read in the authors' version linked from Rivoal's
publication list, https://rivoal.perso.math.cnrs.fr/articles/zetaimp.pdf (17 pp., includes the
referee acknowledgement, so it is the accepted text; page numbers below are those of this PDF, not
the journal's). The PDF has Type-3 fonts (no text layer); pages were read as images.
- p. 3–4: S_n(z) = n!^{a−2r} Σ_{k≥0} (k−rn+1)_{rn}(k+n+2)_{rn}/(k+1)^a_{n+1} z^{−k}, 1 ≤ r < a/2;
  R_n(t) = n!^{a−2r}(t−rn+1)_{rn}(t+n+2)_{rn}/(t+1)^a_{n+1}. **No very-well-poised factor (2t+n)**;
  the odd-zeta property comes from a odd, n even.
- p. 5, Lemme 1: S_n(1) = P_{0,n}(1) + Σ_{l=2}^a P_{l,n}(1)ζ(l); "si (n+1)a + l est impair, alors
  P_{l,n}(1) = 0." p. 6, proof: Φ_{n,n−j}(n−x) = (−1)^{na}Φ_{n,j}(x), hence verbatim
  "c_{l,n−j,n} = (−1)^{a−l}(−1)^{an} c_{l,j,n}, ce qui implique la relation
  P_{l,n}(1) = (−1)^{(n+1)a+l} P_{l,n}(1)." — **a symmetry of all coefficients over the integers**
  (analogue of the report's Lemma `ball:lem-form`(ii) / `br:form`(a)), used for the vanishing of
  even zeta values; **not a congruence and not used for denominators**.
- p. 8–10, Lemme 3: lim |S_n(1)|^{1/n} = φ_{r,a}; "Deuxième démonstration" (p. 9–10): M_n = max
  term, (cn)^{−a} M_n ≤ S_n(1) ≤ M_n, then Stirling. (This is the proof Zudilin cites for Ball's
  estimate.)
- p. 11–13, Lemme 5, verbatim: "On pose d_n = ppcm(1, 2, …, n). Alors pour l ∈ {0,…,a}
  d_n^{a−l} P_{l,n}(z) ∈ Z[z]." Proof: R_n(t)(t+j+1)^a = ∏F_l · ∏G_l · H^{a−2r} with
  F_l = (t−nl+1)_n(t+j+1)/(t+1)_{n+1}, etc.; integer partial-fraction coefficients
  f_{p,l} = (−1)^{n−p}C(nl+p,n)C(n,p), g_{p,l}, h_p = (−1)^pC(n,p); d_n^λ(D_λF_l)|_{t=−j−1} ∈ Z;
  Leibniz. **Term-by-term; no prime-by-prime refinement, no congruence modulo p.**
- No "mod", no "Lucas", no discussion of primes in (√n, n].

### Zudilin, "Arithmetic hypergeometric series", Russian Math. Surveys 66:2 (2011) 369–420
Authors' version https://www.math.ru.nl/~wzudilin/PS/ahs-eng.pdf (text layer, 3047 lines grepped
for Ball, Lucas, "(mod", denominator, elementary, p-adic, ord). §1.1 eq. (24) gives Ball's series and
mentions its coincidence with Gutnik–Nesterenko (23); KR's Andrews-transformation proof is cited
(line ~771). **No congruence for coefficients of Ball's series or for v_n.**

### MathOverflow (Stack Exchange API, site=mathoverflow)
Queries: "Apery congruence", "Apery denominator", "Apery Lucas", "Ball series zeta(3)",
"Apery numbers mod p", "denominators conjecture zeta", "Lucas congruence rational",
"very-well-poised zeta", "irrationality zeta(3)", "Apery's proof", "Apery b_n",
"linear forms zeta values denominators", "Beukers integral zeta(3)", "lcm(1,...,n)^3".
Threads read: 168608 (Gessel Thm 4 restated; integer A_n), 138238 (Apéry-like B_n mod 3; Mimura),
331466 (alternative proofs of F_n = 2z_n in Zudilin's note; no answer bodies about arithmetic),
357723, 26137 (Wolstenholme-type supercongruences). **Nothing on v_n, Ball's coefficients or
Rivoal's question.**

### Lucas-property frameworks
- **Adamczewski–Bell–Delaygue**, arXiv:1603.04187v1 (Ann. Sci. ÉNS (4) 52 (2019) 515–559),
  Definition 3.8 (p. 9 of v1), verbatim: "We say that the family (a(n))_{n∈N^d} with values in K^d
  satisfies the p^k-Lucas property with respect to S if for all maximal ideal p in S, (a(n)) takes
  values in R_p and a(v + mp^k) ≡ a(v)a(m) mod pR_p, for all v in {0,…,p^k−1}^d and m in N^d."
  Prop. 3.9: f ∈ L_d(R,S) iff a(0) = 1 and the p^k-Lucas property holds, i.e.
  f(x) ≡ A(x) f(x^{p^k}) mod pR_p[[x]] with A a polynomial of degree < p^k.
- **Delaygue**, arXiv:1310.4131v2 (Compositio 154 (2018)), (1.4): "If A = (A(n)) is a Z_p-valued
  family, then we say that A satisfies the p-Lucas property if and only if … A(v + np) ≡ A(v)A(n)
  mod pZ_p."
- **Vargas-Montoya**, TAMS 377 (2024) (zbMATH review): f ∈ 1 + zQ[[z]] reducible mod p, solution of
  a Fuchsian operator with all exponents 0 at z = 0.
- **Straub**, arXiv:2511.01174 "Partial Lucas-type congruences" (abstract + grep): constant terms of
  Laurent polynomials, integers.
- What they give and do not give for v_n: all require **one p-integral sequence** (or a series in
  R_p[[z]]) and **the same sequence on both sides**. v_n is not p-integral for n ≥ p, its
  normalisation p^{3k(n)} depends on the number of digits, and S15 relates v to u
  (p^{3k}v_{ap+b} ≡ u_b · p^{3k−3}v_a). The generating function Σv_nz^n satisfies an inhomogeneous
  equation, not one with a strong Frobenius structure. So **these frameworks do not contain S15 as
  stated**; they do give (and Gessel proved) the Lucas property of u_n, which S15 uses only through
  the factor u_b. S15 could perhaps be rephrased as a two-state "linear p-scheme" (Henningsen–Straub,
  already noted in `prior-art-cycle2-lucas-forms-2.md`) for the F_p-valued sequence
  w_n = p^{3k(n)}v_n mod p, but no source states this.

### Other papers opened or grepped in this search
- KR memoir arXiv:math/0311114v4 re-grepped: "mod p" occurs only in (15.9)–(15.11) (§15, primes
  p = n+q with n < p ≤ 3n/2): "C(n,j) ≡ (−1)^j C(q+j−1,j) (mod p), (15.9) C(n+j,n) ≡ (−1)^j C(q−1,j)
  (mod p), (15.10)". No "Lucas", no "antisym".
- Zudilin JTNB 2004, arXiv:math/0206176v1 re-grepped: no "mod p", no "Lucas"; only ord_p lower
  bounds (Lemmas 17–18) and the symmetry B_{jk} = (−1)^j B_{j,h0−k} (line 1842; p. 33).
- Citing works of Zudilin math/0202159 (Semantic Scholar list, 23 items, titles scanned; opened and
  grepped: L. Long arXiv:1812.07560; Soria-Lorente–Berres arXiv:1806.05988): no Ball-coefficient
  congruence, no answer to Rivoal's question.
- Fischler–Lai–Sprang–Zudilin arXiv:2611.16156 (Nov 2026) and Fischler–Sprang–Zudilin
  arXiv:1803.08905: no congruences (grep "mod", "Lucas", "congruen").
- Leibtag et al., "New Directions in Irrationality", arXiv:2610.27799: no Lucas/congruence content.
- arXiv API searches: au:Zudilin AND ti:hypergeometric; au:Dauguet; au:Marcovecchio;
  au:Fischler AND ti:zeta; abs:"denominators conjecture"; abs:"very-well-poised" AND
  abs:denominators; abs:Lucas AND abs:Apery AND abs:rational (empty). Abstract read: Varchenko–Zudilin
  arXiv:2107.08548 (Dwork congruences for integer constant terms; not relevant).
- OpenAlex keyword searches (6 queries: Lucas/second solution, Apéry second kind, denominators p-adic,
  Lucas property rational, very-well-poised denominators, harmonic congruences): titles scanned,
  nothing relevant beyond items already read.
- Web searches (3): no hit.

## Answers to the specific questions

(a) **KR §§11–15 and Zudilin JTNB 2004 contain no congruence of the form
"coefficient at j = cp+d ≡ (digit factor)·(coefficient of the smaller series at c)"**, and neither
uses an antisymmetry of top coefficients modulo p. Closest: KR §15, (15.9)–(15.11), a reduction mod
p of the binomials in an explicit formula for v_n, for primes p > n (reflection n ≡ −q, not a base-p
digit split), followed by the symmetry j → n−j and a vanishing identity at level q (Lemme 16);
Zudilin Lemma 17 (p. 27): "ord_p R^{(j)}(−k) ≥ −j + ⌊(k−b)/p⌋ − ⌊(k−a)/p⌋ − ⌊(a−b)/p⌋" (digit
dependence only through floor functions, a valuation bound per coefficient). Ball–Rivoal's own
symmetry (p. 6) is the integral symmetry c_{l,n−j,n} = ±c_{l,j,n}.

(b) **No paper found that proves a Lucas-type congruence for the second solution / rational
companion of Apéry's recurrence beyond the prime case** (Elsner, n = p). The only nearby statements:
Gessel's mod p² refinement with the derivative sequence (via MO 168608, RYK, Straub — not v_n);
Kimoto–Wakayama 2006 Thm 6.2 and Kimoto 2016 (rational part of another family; n = p^r in the part
read; Kimoto 2016 full text not opened).

(c) ABD Def. 3.8 and Delaygue (1.4): see above. They give Lucas congruences for p-integral
sequences with a(v+mp) ≡ a(v)a(m) (u_n among them); they do not cover v_n, which is not p-integral
and whose congruence mixes v with u.

## Corrections the report may want (not made)

- `\bibitem{BallRivoal}` says "(Not read; cited through \cite{Zudilin}.)" and §14 (line ~1605),
  §20 Limitations (line ~2557), the status table (line ~3179) and §18.1 say it was not read. It has
  now been read in the authors' version (Lemmes 1, 3, 5). Ball's estimate itself (with the factor
  2t+n, for Ball's ζ(3) series) is still taken from Zudilin's Lemma 4, which Zudilin proves in full
  in his note (2002 e-print, p. 3–4: "Lemma 4 (cf. [BR, the second proof of Lemma 3]) … Proof. Since
  R̃_n(t) = 0 for t = 1, …, n …"). Ball–Rivoal's Lemma 3 is for their series S_n(1), which has no
  factor (2t+n), so "cf." points to the method (bound the series by its largest term, then
  Stirling), not to the same statement. The report's "Zudilin … refers to the second proof of
  Lemma 3 of Ball and Rivoal, which we have not read" can become "… which follows the second proof
  of Lemma 3 of Ball and Rivoal (bound the series by its largest term)".
- The report's description "in essence the series with which Ball and Rivoal proved…" (§16) is
  accurate: their series has no (2t+n) factor and uses a odd, n even.

## Ready-to-paste LaTeX

### (i) Paragraph for §18.1 (after "… \cite{BallRivoal} was not opened.")

```latex
A third search, on November~15, used routes the first two had not: the records and reviews of
zbMATH Open (for the papers of Chowla, Cowles and Cowles, Gessel, Mimura, Beukers, Radoux, Coster,
Kimoto and Wakayama, Ball and Rivoal, Krattenthaler and Rivoal, Zudilin, and Adamczewski, Bell and
Delaygue, and keyword searches), MathOverflow through its public search interface, the authors'
version of \cite{BallRivoal} posted on Rivoal's home page, Zudilin's survey \cite{ZudilinAHS}, the
definitions of the Lucas property in \cite{ABD} and \cite{Delaygue}, and recent preprints on
denominators of linear forms in zeta values. In \cite{BallRivoal} the denominators are bounded
coefficient by coefficient (Lemme~5, by Leibniz's rule on products of simple fractions), and the
only symmetry used is the exact symmetry of the coefficients under $j\mapsto n-j$, which makes the
even zeta values vanish (proof of Lemme~1); there is no congruence modulo a prime. The Lucas
property of \cite{ABD,Delaygue} is a congruence $a(v+mp)\equiv a(v)a(m)\pmod p$ for one sequence of
$p$-integral numbers; the $v_n$ are not $p$-integral, and Proposition~\ref{lucas:thm} relates two
sequences, so it is not an instance of that framework as stated. The outcome is unchanged for the
three statements of Part~II in the list above: we did not find the congruence of
Proposition~\ref{ball:prop-local} or the use of $C_{b-d}=-C_d$; we found Proposition~\ref{lucas:thm}
only in Elsner's case $n=p$ \cite{Elsner08}; and we did not find Proposition~\ref{br:cong}.
MathSciNet and Google Scholar were not used, and the full texts of \cite{Gessel82}, of the papers of
Mimura and of Chowla, Cowles and Cowles, of Coster's thesis and of the 2009 journal version of
\cite{Zudilin} remained out of reach; for these we have the zbMATH records and the descriptions in
\cite{StraubGL,RYK,MalikStraub}, all of which concern the integers $u_n$ and their derivative in
$n$, not $v_n$.
```

If this paragraph is added, the earlier sentences of §18.1 that say MathOverflow and
\cite{BallRivoal} "could not be consulted" / "was not opened", and "MathSciNet and zbMATH were not
reachable for any of them", should say "for the first two searches".

### (ii) Credit sentences

No statement was FOUND. S15's FOUND-IN-PART case (n = p, Elsner Thm 3) is already credited in
§15 and §18.1; no new credit sentence is needed. Optional, for §14 at line ~1605:

```latex
Zudilin proves it in his note and points to the second proof of Lemma~3 of Ball and Rivoal
\cite{BallRivoal}, which bounds their series (without the factor $2t+n$) by its largest term.
```

Bibitems (new or revised):

```latex
\bibitem{BallRivoal} $^\dagger$K. Ball and T. Rivoal, \emph{Irrationalit\'e d'une infinit\'e de valeurs
de la fonction z\^eta aux entiers impairs}, Invent. Math. \textbf{146} (2001), 193--207. (Read in the
authors' version on T.~Rivoal's home page, 17~pp.: Lemmes~1, 3 and~5.)
\bibitem{Zudilin} W. Zudilin, \emph{An elementary proof of Ap\'ery's theorem}, e-print
arXiv:math/0202159 (2002); published as \emph{Ap\'ery's theorem. Thirty years after}, Int. J. Math.
Comput. Sci. \textbf{4} (2009), 9--19 (journal version not read).
\bibitem{ZudilinAHS} W. Zudilin, \emph{Arithmetic hypergeometric series}, Russian Math. Surveys
\textbf{66} (2011), 369--420.
\bibitem{ABD} B. Adamczewski, J.~P. Bell and \'E. Delaygue, \emph{Algebraic independence of
$G$-functions and congruences ``\`a la Lucas''}, Ann. Sci. \'Ec. Norm. Sup\'er. (4) \textbf{52}
(2019), 515--559; e-print arXiv:1603.04187 (Definition~3.8).
\bibitem{Delaygue} \'E. Delaygue, \emph{Arithmetic properties of Ap\'ery-like numbers}, Compos. Math.
\textbf{154} (2018), 249--274; e-print arXiv:1310.4131.
```
(Delaygue's citation checked on zbMATH, Zbl 1441.11033: Compos. Math. 154, No. 2, 249–274 (2018). ABD's checked on zbMATH, Zbl 1450.11075.)
