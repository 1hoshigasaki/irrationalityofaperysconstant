# Nesterenko's continued fraction (1996, Theorem 2), Gutnik's elementary proof (2010), and the staircase

Written Nov 14 (prior-art check requested after a reviewer suspected an omission). Supersedes the line
"Theorem 2, eq. (4) (p. 868): a new continued fraction for 2ζ(3). This is not relevant to the text" in
`refs/nesterenko-1996.md`: **it is relevant**. §§2–3 of the 1996 paper (pp. 872–880), which that note had
not read, contain the staircase and its two relations (SQ), (MIX), in Meijer-G language.

Script: `check/prior/nesterenko1996_cf_check.py` (output `.out` next to it), run with
`cd compute && uv run python ../zeta3/check/prior/nesterenko1996_cf_check.py`.
Range: the first 40 partial quotients of (4); the staircase from ρ₀² to ρ₉²; Apéry and the p. 877 formulas up to k = 10.
ALL PASS, apart from the expected failure of the printed initial value (see "Misprint" below).

---

## 1. Nesterenko 1996

**Citation.** Ю. В. Нестеренко, «Некоторые замечания о ζ(3)», Матем. заметки 59:6 (1996), 865–880,
DOI 10.4213/mzm1785 (received 29.11.1995). English translation: Yu. V. Nesterenko, "A few remarks on
ζ(3)", Math. Notes 59:6 (1996), 625–636, DOI 10.1007/BF02307212. Data from https://www.mathnet.ru/eng/mzm1785 (opened).
English abstract (Math-Net.Ru): "A new proof of the irrationality of the number ζ(3) is proposed. A new
decomposition of this number into a continued fraction is found. Recurrence relations are proved for
some sequences of Meyer's G-functions …"

**Opened:** the Russian original, all 16 pages (pp. 865–880). I read pp. 868 and 872–880 in full as page
images from the Math-Net.Ru PDF (`getFT.phtml?jrnid=mzm&paperid=1785&what=fullt`). The English translation
was not opened (the Springer page refuses automated access). Translations below are ours. Formulas are copied.

### Theorem 2, eq. (4), p. 868 (verbatim formulas)

"Справедливо следующее разложение в непрерывную дробь" ("The following continued fraction expansion holds"):

    2ζ(3) = 2 + 1/|2 + 2/|4 + 1/|3 + 4/|2 + 2/|4 + 6/|6 + 4/|5 + 9/|4 + 6/|6 + 12/|8 + 9/|7 + 16/|6 + ···   (4)

"where the numerators a_n, n ≥ 2, and the denominators b_n, n ≥ 1, are given by"

    b_{4k+1} = 2k+2,  a_{4k+1} = k(k+1);
    b_{4k+2} = 2k+4,  a_{4k+2} = (k+1)(k+2);
    b_{4k+3} = 2k+3,  a_{4k+3} = (k+1)²;
    b_{4k+4} = 2k+2,  a_{4k+4} = (k+2)².

So 2ζ(3) = b₀ + a₁/(b₁ + a₂/(b₂ + …)) with b₀ = 2, a₁ = 1. The script checks that the printed partial quotients agree with these formulas, n ≤ 12.
"Уменьшенные вдвое подходящие дроби для (4) с номерами n = 4k−2 дают все множество подходящих дробей
непрерывной дроби Апери для ζ(3)." ("The convergents of (4) with indices n = 4k−2, halved, give the whole
set of convergents of Apéry's continued fraction for ζ(3).") Also on p. 868: in §2 he actually constructs a continued fraction for a family of numbers that depends on two
parameters α, β, and α = β = 0 gives Theorem 2. §3 gives explicit formulas for the denominators and a
fourth-order recurrence that degenerates at z = 1 into the recurrences of (4).

### §2, pp. 872–875: how it is proved

- G(a,b,c,d | z) = (1/2πi)∫_L Γ(−s)⁴ Γ(1−a+s)Γ(1−b+s)/(Γ(c−s)Γ(d−s)) z^s ds, a case of G^{4,2}_{4,4} (Meijer).
  It satisfies [z(δ−a)(δ−b)(δ−c)(δ−d) − δ⁴]y = 0 for G(a+1,b+1,c+1,d+1), δ = z d/dz (8), and the shift rules (9).
- **Lemma 4(2)** (p. 872): if a+b+c+d = 0, then
  a³δG(a+1,b+1,c+1,d) + bc(d−a)G(a,b+1,c+1,d) + d³δG(a,b+1,c+1,d+1) = (z−1)(d−a)G(a,b,c,d).
  The proof (p. 873) chooses λ, μ, ν with **λδ(δ−d) + μ(δ−a)(δ−d) + νδ(δ−a) = δ⁴ − (δ−a)(δ−b)(δ−c)(δ−d)** (11)
  and applies it to G(a+1,b+1,c+1,d+1). This is the same device as identity (11) of Nesterenko 2009, Lemma 2.
- **Definition, p. 873:** α₀ = α, α₁ = β, α_{n+2} = α_n + 1, and
  r_{2n} = G(−α_{n+1}, −α_{n+2}, α_{n+1}+1, α_{n+2}+1 | 1),
  r_{2n+1} = α²_{n+3}/(α_{n+2}α_{n+4}) · δG(−α_{n+1}, −α_{n+2}, α_{n+1}+2, α_{n+2}+1 | 1).
  **Lemma 5:** α²_{n+3}r_{2n+2} = 2α_{n+2}α_{n+4}r_{2n+1} + α²_{n+3}r_{2n}, and
  α_{n+4}r_{2n+1} = (α_{n+2}+α_{n+3})r_{2n} + α_{n+1}r_{2n−1}.
- **Proof of Theorem 2 (p. 874):** α₀ = α₁ = 0, so α_n = [n/2]. The recurrences become (13):
  2r₁ = 2r₀ + r₋₁; (k+2)r_{4k+1} = (2k+2)r_{4k} + k r_{4k−1}; (k+1)r_{4k+2} = (2k+4)r_{4k+1} + (k+1)r_{4k};
  (k+2)r_{4k+3} = (2k+3)r_{4k+2} + (k+1)r_{4k+1}; (k+2)r_{4k+4} = (2k+2)r_{4k+3} + (k+2)r_{4k+2}.
  The printed initial values are "r₋₁ = −1, r₀ = 2ζ(3) − 1", with g₋₁ = 0, g₀ = 1, h₋₁ = 1, h₀ = 1 and
  r_n = g_n·2ζ(3) − h_n (14). After an equivalence transformation this gives (4).
- **p. 875:** "Подобно (7) при целых положительных a и b справедливо представление
  G(−a,−b,a+1,b+1 | 1) = (1/2πi)∫_L (π/sin πz)² R_{a,b}(z) dz, где R_{a,b}(z) = z⁻² ∏_{k=1}^{a}(z+k)/(z−k) · ∏_{k=1}^{b}(z+k)/(z−k)",
  with L the line Re z = −1. Under z = −t, R_{a,b} becomes t⁻²∏(t−k)/(t+k)·∏(t−k)/(t+k) = (−1)^{a+b}ρ_aρ_b(t).
  These are **the products ρ_aρ_b of the text**, the same functions as R_{u,v} in Nesterenko 2009.
  Convergence is shown by Poincaré's theorem (limit equation x² − 2x − 1 = 0).
  "С помощью (13) легко выписать рекуррентное уравнение, которым связаны члены последовательности r_{4n−2},
  n ≥ 1, и проверить, что оно в точности совпадает с уравнением (2)." ("Using (13) one easily writes down
  the recurrence that connects the terms r_{4n−2}, n ≥ 1, and checks that it coincides exactly with
  equation (2)" [Apéry's recurrence].) Hence g_{4n−2} = u_n, h_{4n−2} = 2v_n. **The elimination is stated, not displayed.**

### §3, pp. 876–880

- p. 877: explicit formulas
  g_{4k} = Σ_{i=0}^{k} C(k+i,i)C(k+1+i,i)C(k,i)C(k+1,i);  g_{4k−1} = Σ_{i=1}^{k} C(k+i,i)²C(k+1,i)C(k−1,i−1);
  g_{4k−2} = Σ C(k+i,i)²C(k,i)² (= u_k);  g_{4k−3} = Σ C(k+i,i−1)C(k−1+i,i)C(k,i)².
  **g_{4k} is the binomial formula for the half-step denominators u(ρ_{k+1}ρ_k)** (1, 13, 253, 5741, …).
- pp. 877–879: f_n(z) = G(−α_{n+1}, −α_{n+2}, α_{n+1}+1, α_{n+2}+1 | z) (the staircase as functions of z)
  satisfies a fourth-order recurrence (17) zf_n = x₀f_{n−2} − x₁f_{n−1} + x₂f_n − x₃f_{n+1} + x₄f_{n+2}, from the
  polynomial identity (15). The limit equation is (t−1)⁴ − 16zt² = 0, and at z = 1 it is (t+1)²(t²−6t+1) = 0.
- **p. 879:** "Последовательность f_n(1) удовлетворяет рекуррентному уравнению второго порядка. Его можно
  получить из рекуррентных уравнений леммы 5 или непосредственно с помощью тождества следующей леммы."
  ("The sequence f_n(1) satisfies a recurrence of second order. It can be obtained from the recurrences of
  Lemma 5, or directly from the identity of the following lemma.")
  **Lemma 6:** if a+b+c+d = 0, then
  d⁴/(b−d)·G(a,b,c+1,d+1) + (bd³/(b−d) + ca³/(a−c) + bc(a−d))·G(a,b+1,c+1,d) + a⁴/(a−c)·G(a+1,b+1,c,d) = (z−1)(a−d)G(a,b,c,d) (18).
  It is proved from λ(δ−a)(δ−b) + μ(δ−a)(δ−d) + ν(δ−c)(δ−d) = δ⁴ − (δ−a)(δ−b)(δ−c)(δ−d), applied to G(a+1,b+1,c+1,d+1).
  With a = −α_{n+2}, b = −α_{n+3}, c = α_{n+2}, d = α_{n+3} this gives
  α³_{n+3}f_{n+1}(z) − (α³_{n+3} + 2α²_{n+3}α_{n+2} + 2α_{n+3}α²_{n+2} + α³_{n+2})f_n(z) + α³_{n+2}f_{n−1}(z)
     = 2(z−1)(α_{n+2}+α_{n+3})G(−α_{n+2}, −α_{n+3}, α_{n+2}, α_{n+3} | z)   (19)
  and, at z = 1, **"the required recurrence"**
  **α³_{n+3}r_{2n+2} − (α³_{n+3} + 2α²_{n+3}α_{n+2} + 2α_{n+3}α²_{n+2} + α³_{n+2})r_{2n} + α³_{n+2}r_{2n−2} = 0.**
  p. 880: "Его предельное характеристическое уравнение имеет вид t² − 6t + 1 = 0." ("Its limiting characteristic equation is t² − 6t + 1 = 0.")
- p. 880: writing (19) at n−1, n, n+1 and combining the three gives "another derivation of identity (17)".
- References: Apéry 1979, Cohen 1978, van der Poorten 1979, Reyssat, Beukers 1979, Hata 1990, Gutnik 1979/1983,
  Luke, Beukers 1981, Sorokin 1994, Jones–Thron, Gelfond. He gives no attribution for Lemmas 4–6.

### Comparison with the text (`nesterenko1996_cf_check.py`; exact arithmetic)

- **Misprint.** With the printed r₀ = 2ζ(3) − 1 (h₀ = 1), h_n/g_n is **not** the convergent of (4). With
  r₀ = 2ζ(3) − 2 (h₀ = 2) it is, for every n ≤ 40, and this agrees with P₀/Q₀ = 2/1 and with 2Z(1,0) = 2ζ(3) − 2 of
  Nesterenko 2009. The value "2ζ(3) − 1" is copied unchanged in the Lafon–Levie notes (below). Whether the English translation corrects it was not checked.
- **The convergents of (4), as h_n/g_n (all g_n are integers):**
  n = 0…16: g = 1, 1, 5, 8, 13, 20, 73, 135, 253, 447, 1445, 2864, 5741, 10904, 33001, 68125, 142001.
  (Convergents P_n/Q_n: 2/1, 5/2, 24/10, 77/32, 250/104, 1154/480, 8424/3504, … They equal h_n/g_n.)
- **Even index = the staircase, exactly.** g_{2n} = u and h_{2n} = 2v at staircase position n+1, i.e.
  g₀, g₂, g₄, g₆, … = u(ρ₁ρ₀), u(ρ₁²), u(ρ₂ρ₁), u(ρ₂²), … = 1, 5, 13, 73, 253, 1445, 5741, 33001, 142001, …, and
  h₀, h₂, h₄, … = 2v = 2, 12, 125/4, 351/2, 32845/54, 62531/18, …. So r_{2n} = 2z along the staircase
  (checked for n ≤ 17). The first staircase term ρ₀² (u = 1, v = 0) sits before the fraction starts.
- **Odd index:** g_{2n+1} = 1, 8, 20, 135, 447, 2864, 10904, 68125, … are not staircase numbers. They are not
  u(ρ_aρ_b) for any a, b ≤ 5 (table computed). They are values of δG with shifted parameters (r_{2n+1} above).
  So the convergent sequence of (4) is **twice as dense as the staircase**, and the staircase is its even-index subsequence.
  The halved convergents of index 4k−2 are Apéry's v_k/u_k (Nesterenko's statement, checked k ≤ 10).
- **Contraction to even index = (SQ) and (MIX).** The unique relation r_{2n+2} = A r_{2n} + B r_{2n−2}
  forced by (13) is, for every n ≤ 18, exactly the printed p. 879 recurrence. At whole steps j it is
  (SQ): (j+1)³y_{j+½} + j³y_{j−½} = (2j+1)(3j²+3j+1)y_j. Indeed α_{n+3} = j+1 and α_{n+2} = j give
  coefficient (j+1)³ + 2(j+1)²j + 2(j+1)j² + j³ = (2j+1)(3j²+3j+1). At half steps it is (MIX): α_{n+3} = α_{n+2} = j+1,
  so the coefficient is 6(j+1)³. **No renormalisation is needed** (the 2 in h = 2v is a common factor).
- His (19) for general z, with the right side 2(z−1)(α+α′)G(−α, −α′, α, α′ | z), is the Mellin–Barnes form of
  the identity of Nesterenko 2009, Lemma 2 (9)/(11). In 2009 the right side is 2(u+v)(z−1)W(z) with Q(s+1) − Q(s).
  In 1996 the identity is applied to G-functions and read at z = 1. It is **not read at the poles of ρ** (no Pol), and the integers u are obtained from
  the recurrences (13) and from hypergeometric sums (§3).

**Verdict (question 1): KNOWN.** The staircase forms (as values r_{2n} of G-functions, equal to contour
integrals of (π/sin πz)²·ρ_aρ_b) and their interleaved recurrence, which is (SQ) and (MIX), are in Nesterenko
1996: p. 879 (Lemma 6, (19) and the display after it), and in the contracted form of (13), p. 874.
The continued fraction (4) refines the staircase by one more interleaved linear form between each two staircase terms.
The binomial formula for the half-step u is on p. 877. Eliminating down to Apéry's recurrence (2) is stated on p. 875, from
(13), with no computation shown. Not in 1996: the identities as rational-function identities with an explicit telescoping
F, their reading at the poles, the split 34n³+51n²+27n+5 = 6(2n+1)(3n²+3n+1) − (n³+(n+1)³) (not displayed), and the certificate.

---

## 2. Gutnik 2010

**Citation.** L. A. Gutnik, "Elementary proof of Yu. V. Nesterenko expansion of the number zeta(3) in
continued fraction", Advances in Difference Equations 2010, Article ID 143521, 11 pp., DOI 10.1155/2010/143521
(received 12 Aug 2009). **Opened: full text** (10-page PDF from the EMIS mirror
ftp.gwdg.de/pub/misc/EMIS/journals/HOA/ADE/Volume2010/143521.pdf). The same proof is §1 of L. A. Gutnik, "On the number ζ(3)",
arXiv:0902.4732 (v3, 6 Sep 2009), opened (§0–§1 read; §§2–7 prove his own Theorem A, other continued fractions, not read).

**Abstract (as printed):** "Yu. V. Nesterenko has proved that [2]ζ(3) = b₀ + a₁|/|b₁ + ··· … His proof is based
on some properties of hypergeometric functions. We give here an elementary direct proof of this result."
(The PDF text drops the factor 2 in the abstract. Eq. (1.10) has 2ζ(3).)

**What and how.** He proves the equivalent fraction ζ(3) = 1 + 1/|4 + 4/|4 + 1/|3 + 4/|2 + … (2.1)
**by 2×2 matrices only.** The product of four consecutive companion matrices of the fraction,
B_k = A_{4k−3}A_{4k−4}A_{4k−5}A_{4k−6} (2.30), is conjugated by explicit matrices H_k (2.33) into the companion
matrix of Apéry's continued fraction: A^∨_{k−1}H_{k−1} = H_kB_k (2.40). By induction U^∨_k = H_kU^∧_{4k−2} (2.41), so
P^∧_{4k−2} = (2k+1)(k!)⁴v_k and Q^∧_{4k−2} = (2k+1)(k!)⁴u_k (2.45). The intermediate convergents are then squeezed between
Apéry's, using the determinant formula (2.23) and the known growth of u_k, v_k and of ζ(3) − v_k/u_k (2.46)–(2.48)
(taken as "well known"). This gives convergence, and a Leibniz-type alternating series gives monotonicity (2.53)–(2.55).
**It contains no rational function ρ_n, no staircase (no two-step contraction: he contracts by four steps
at once), no (SQ), no (MIX), no telescoping identity, and no linear forms.** It assumes Apéry's
recurrence and his asymptotics. References: Nesterenko 1996, Apéry 1981, Perron, and unrelated Adv. Difference Equ. papers.

**Verdict (question 2):** an elementary verification of (4) **from** Apéry's continued fraction by
matrix algebra. It has nothing in common with the text's method.

---

## 3. Other sources

- **W. Zudilin, "Arithmetic of linear forms involving odd zeta values", arXiv:math/0206176 (2002)** (journal data not checked here) (opened; = \cite{Zudilin2} of the report), §1: "By the way of a study of
  Gutnik's approach, Yu. V. Nesterenko [Ne1] proposed a new proof of Apéry's theorem and discovered a new
  continuous fraction expansion for ζ(3)." This is a mention only. There is no derivation.
- **W. Zudilin, "An Apéry-like difference equation for Catalan's constant", Electron. J. Combin. 10 (2003) R14 (per the journal URL combinatorics.org/ojs/index.php/eljc/article/view/v10i1r14),
  arXiv:math/0201024** (opened, text searched): no mention of Nesterenko or of his continued fraction.
- **H. Cohen and W. Zudilin, "Variations on a theme of Apéry", arXiv:2501.10090** (opened, text searched): cites
  Nesterenko 1996 only for analytic continuation (p. 9, "see also [13]"). Nothing on (4).
- **C. Krattenthaler and T. Rivoal, Mem. AMS 186 (2007), arXiv:math/0311114** and **S. Fischler, Sém. Bourbaki
  exp. 910, arXiv:math/0303066** (opened, text searched): no mention of Nesterenko's continued fraction.
- **G. Lafon and J. Levie, "Quelques preuves de l'irrationnalité de ζ(3)"**, exposé de maîtrise under S. Fischler,
  undated, https://www.normalesup.org/~glafon/maths/expose_maitrise.pdf (opened). §3.3 "Les équations limites de
  Nesterenko", Proposition 5, restates (4) and the recurrences (13), copying r₀ = 2ζ(3) − 1. It mis-transcribes r_{2n} with
  α_{n+1}+2. Quote: "en calculant la relation de récurrence entre les r_{4n−2} on retrouve exactement celle d'Apéry
  … On a donc déduit les relations d'Apéry d'autres relations de récurrence un peu moins 'magiques'." These are student notes.
  The derivation is not elementary (it uses G-functions).
- **A. Soria Lorente, "Nesterenko-like rational function, useful to prove the Apéry's theorem", Notes Number
  Theory Discrete Math. 20:2 (2014) 79–91** (opened, intro read): restates (4) (with a misprint, b_{4k} = 2k,
  a_{4k} = (k+1)²) and then studies a different rational function, giving a different continued fraction. Not compared further.
- Not found: any source that derives (4), or the p. 879 recurrence, from rational-function telescoping
  identities, or that reads them at the poles. Queries: "Gutnik Nesterenko continued fraction zeta(3) elementary";
  "expansion of the number zeta(3) in continued fraction"; "Nesterenko continued fraction 2ζ(3) Zudilin Catalan";
  "Nesterenko continued fraction 2ζ(3) proof interleaved Apéry convergents" (extended). This is not proof that no such source exists.
  Gutnik, arXiv:1307.1125 ("An expansion of zeta(3) in continued fraction with parameter", 2013) was found and **not opened**.
