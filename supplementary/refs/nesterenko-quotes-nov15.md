# Verbatim support for the report's descriptions of Nesterenko 1996 / 2009, and the PNT citation

Written Nov 14–15 (late) for an auditor's two unverified descriptions. Report not edited.
Translations from the Russian are ours. Page numbers are those of the Russian originals.

## Copies opened in this session

- **Nesterenko 2009, Russian original**, Math-Net.Ru full-text PDF
  `https://www.mathnet.ru/php/getFT.phtml?jrnid=vmumm&paperid=886&what=fullt&option_lang=rus`
  (8 PDF pages = journal pp. 28–35, plus the end of the preceding and start of the following paper).
  It has a text layer: the whole paper was extracted with `pdftotext -layout` and read in full. The
  printed running heads (page numbers 28–35) were used to assign pages. Words are reliable in the
  extraction, formulas are partly garbled (primes and limits lost); formulas below are from our earlier
  note `refs/nesterenko-2009.md`, which read the same PDF.
- **Nesterenko 1996, Russian original**, Math-Net.Ru full-text PDF
  `https://www.mathnet.ru/php/getFT.phtml?jrnid=mzm&paperid=1785&what=fullt&option_lang=rus`
  (16 pages, pp. 865–880). Type-3 fonts, no usable text layer. Pages 866, 867, 868, 872, 873, 875, 879
  and 880 were rendered as images (`pdftoppm -r 110`) and read by me in this session.
- **English translations: NOT opened.** `link.springer.com` redirects every request (WebFetch and curl)
  to `idp.springer.com/authorize` (cookie wall). No other copy was found. So no English wording and no
  English page numbers are verified.
- **Rosser–Schoenfeld 1962**: page scans pp. 64, 69, 70, 71, 72 at `https://oeis.org/A000720/a000720.html`
  (images `a000720_8102162936_1.jpg` = p. 64, `..._8102163510_1.jpg` = p. 69, `..._810216366_1.jpg` = p. 70,
  `..._810216371_1.jpg` = p. 71, `..._8102163754_1.jpg` = p. 72), viewed by me in this session.

## Bibliographic data verified

- 2009 translation: **Yu. V. Nesterenko, "An elementary proof of the irrationality of ζ(3)", Moscow
  University Mathematics Bulletin 64 (2009), no. 4, 165–171, DOI 10.3103/S0027132209040056.** Verified on
  Crossref (`api.crossref.org`, query result: container "Moscow University Mathematics Bulletin", vol. 64,
  issue 4, pages 165-171, issued 2009-08) and on zbMATH Open (Zbl 1304.11066, record: language English,
  "Russian original", source pages 165-171, DOI link 10.3103/S0027132209040056). Math-Net.Ru record
  vmumm886: Russian original 2009, no. 4, 28–35, received 01.12.2008, MR 2657274 (Math-Net.Ru does not
  list the translation).
- 1996: Mat. Zametki 59:6 (1996), 865–880, DOI 10.4213/mzm1785; Math. Notes 59:6 (1996), 625–636,
  DOI 10.1007/BF02307212 (Math-Net.Ru record mzm1785 and Crossref, both checked this session).

## 1. Nesterenko 2009 (Russian original, text layer read in full this session)

**(a) "one telescoping identity that is verified, not derived" — SUPPORTED.**
- p. 31, proof of Lemma 2: «Как легко проверить, справедливо тождество» — "As is easy to check, the
  following identity holds", followed by (11):
  u³(δ−u)(δ−v) + (u³+2u²v+2uv²+v³)(δ+u)(δ−v) + v³(δ+u)(δ+v) = 2(u+v)(δ⁴ − (δ−u)(δ−v)(δ+u)(δ+v)).
  No derivation of the coefficients is given.
- p. 31: «Пользуясь равенством s⁴T(s) = Q(s + 1) и равенством (10), находим» — "Using the equality
  s⁴T(s) = Q(s+1) and equality (10), we find" [the right side as 2(u+v)Σ ∂/∂s((Q(s+1) − Q(s))z^{−s})] —
  this is the telescoping step.
- p. 31: «Здесь было учтено, что функция Q(s) имеет в точке s = 1 нуль второго порядка.» — "Here we used
  that the function Q(s) has a zero of second order at the point s = 1."
- Nuance: the printed identity is (11), a polynomial identity in the operator δ = z∂/∂z, applied to
  V(z) = Σ ∂/∂s(T(s)z^{−s}). The rational-function form u³R_{u−1,v−1} + … = 2(u+v)[Q(s+1) − Q(s)] in the
  report's Appendix A is our transcription (equivalent: (11) times T(s) with δ ↦ −s, plus s⁴T = Q(s+1));
  it is not displayed in the paper.

**(b) summed over the positive integers only; not read at the poles for the integers — SUPPORTED, with a caveat.**
- pp. 31–32: «Сравнивая в тождестве (9) члены, не зависящие от log z, получаем [Σ_{ν≥1} … = 2(u+v)(z−1)
  Σ_{ν≥1} Q′(ν)z^{−ν}]. Это тождество можно доказать, также сравнивая коэффициенты при одинаковых
  степенях z. Положив в нем z = 1 и пользуясь тем, что Q′(ν) = O(ν^{−2}), получаем» — "Comparing the
  terms of (9) that do not depend on log z, we get […]. This identity can also be proved by comparing the
  coefficients of equal powers of z. Putting z = 1 in it and using Q′(ν) = O(ν^{−2}), we get"
- p. 32, Corollary 3: «При любых целых положительных числах u, v выполняется равенство (12)» — "For any
  positive integers u, v equality (12) holds" [Σ_{ν≥1} R′ sums].
- p. 32, Corollary 4, recurrence (13) for r_n: «Для доказательства достаточно положить u = [(n+1)/2] и
  v = [(n+2)/2] в равенстве (12).» — "For the proof it suffices to put u = [(n+1)/2] and v = [(n+2)/2]
  in (12)."
- Integrality, p. 30, Corollary 1 (a_k ∈ Z, d_n b_k ∈ Z), proof: «Непосредственным вычислением с помощью
  (4) находим» [explicit binomial formulas for a_k, b_k] — "By direct computation with (4) we find".
  **Caveat:** formulas (4) are a_k = R(s)(s+k)²|_{s=−k}, b_k = d/ds(R(s)(s+k)²)|_{s=−k}, i.e. evaluations
  at the poles s = −k of R itself. So the poles are used for integrality; what is true is that **the
  identity (Lemma 2 / (12))** is never evaluated at the poles, and the integers q_n are not shown to
  satisfy (13). The report must say "the identity is not read at the poles", not "nothing is read at
  the poles". (Absence claims rest on reading the full text; there is no sentence to quote.)

**(c) Apéry's recurrence not derived; concludes by a theorem of Poincaré — SUPPORTED, wording to tighten.**
- p. 32, heading and first sentence of §3: «3. Теорема Пуанкаре и оценки. Следующее утверждение есть
  частный случай теоремы Пуанкаре (см. [7, гл. 5, § 5]).» — "3. Poincaré's theorem and estimates. The
  following statement is a special case of Poincaré's theorem (see [7, Ch. 5, §5])." [7] = Gelfond,
  Calculus of finite differences, 1967.
- Lemma 3 (r_{n+1}/r_n → (√2−1)²) is then **proved in full**, pp. 32–34, ending «что завершает
  доказательство леммы 3» (p. 34). So "concludes by a theorem of Poincaré" should read "by a special case
  of a theorem of Poincaré, which he proves (Lemma 3)".
- p. 34: «согласно асимптотическому закону распределения простых чисел, d_n < n^{π(n/2)} < e^{(1+ε)n/2}» —
  "by the asymptotic law of distribution of primes" (his d_n runs over p ≤ n/2).
- Apéry's recurrence: no occurrence. The word «Апери» occurs only three times, all in the abstract and
  introduction (pp. 28–29): abstract "в два раза более плотной, чем в оригинальном доказательстве Апери";
  p. 28 "В 1978 г. Р. Апери [2] удалось доказать иррациональность ζ(3)"; p. 29 «Мы выбираем вдвое более
  плотную последовательность рациональных приближений к ζ(3), чем Апери. Это существенно упрощает
  рассуждения.» ("We choose a sequence of rational approximations to ζ(3) twice as dense as Apéry's. This
  simplifies the argument considerably.") No 34n³+51n²+27n+5, no u_n.

## 2. Nesterenko 1996 (Russian original, page images read this session)

All three report claims SUPPORTED. One caveat on the coefficients (below).
- p. 867: «Ниже (§1) мы предлагаем доказательство теоремы 1, инициированное работой Л. А. Гутника [7], и
  затем (§2) доказываем следующую ниже теорему 2, где дается новое разложение ζ(3) в непрерывную дробь.» —
  "Below (§1) we propose a proof of Theorem 1, initiated by the work of L. A. Gutnik [7], and then (§2)
  prove Theorem 2 below, which gives a new expansion of ζ(3) into a continued fraction."
- p. 868, Theorem 2: «Справедливо следующее разложение в непрерывную дробь 2ζ(3) = 2 + 1/|2 + 2/|4 + …
  (4)»; «Уменьшенные вдвое подходящие дроби для (4) с номерами n = 4k−2 дают все множество подходящих
  дробей непрерывной дроби Апери для ζ(3).» — "The convergents of (4) with indices n = 4k−2, halved, give
  the whole set of convergents of Apéry's continued fraction for ζ(3)."
- p. 872, §2 title «Рекуррентные соотношения и доказательство теоремы 2» ("Recurrence relations and the
  proof of Theorem 2"); G(a,b,c,d|z) is «очень специальным случаем … так называемых G-функций Мейера (см.
  [8])» ("a very special case of the so-called Meijer G-functions"); «Функция G(a+1,b+1,c+1,d+1)
  удовлетворяет дифференциальному уравнению [z(δ−a)(δ−b)(δ−c)(δ−d) − δ⁴]y = 0 (8)» and «Кроме того,
  справедливы тождества (9)» [two shift identities].
- p. 873, proof of Lemma 4(2): «Подставляя для этого в (11) последовательно δ = a, δ = 0 и δ = d, находим
  λ = a³/(a−d), μ = −bc, ν = d³/(d−a). Применим теперь обе части тождества (11) к функции
  G(a+1,b+1,c+1,d+1 | z) и воспользуемся равенствами (8) и (9). Тогда получится нужное соотношение.» —
  "Substituting for this δ = a, δ = 0 and δ = d in turn into (11), we find λ = …, μ = −bc, ν = …. Now apply
  both sides of (11) to G(a+1,b+1,c+1,d+1 | z) and use (8) and (9). This gives the required relation."
  **Caveat:** here the coefficients (the cubes) are *derived*, by evaluating the operator identity at
  δ = a, 0, d — from the differential operator, not from the series. The report's motivation ("None of the
  three derives the cubes or the 6 from the series") stays literally true, but must not suggest that in
  1996 the coefficients are unexplained.
- p. 875: «С помощью (13) легко выписать рекуррентное уравнение, которым связаны члены последовательности
  r_{4n−2}, n ⩾ 1, и проверить, что оно в точности совпадает с уравнением (2).» — "Using (13) it is easy to
  write down the recurrence relating the terms of the sequence r_{4n−2}, n ≥ 1, and to check that it
  coincides exactly with equation (2)." Then: «Учитывая, что две последовательности g_n и h_n
  удовлетворяют уравнениям (13), заключаем, что каждая из последовательностей g_{4n−2} и h_{4n−2} также
  удовлетворяет уравнению (2).» No computation is displayed. Equation (2), p. 866, is
  (n+1)³u_{n+1} − (34n³+51n²+27n+5)u_n + n³u_{n−1} = 0.
- p. 875: «Заметим, что с помощью теоремы Пуанкаре (см. [12, гл. 5, § 5]) получаются оценки g_n = O(μ^n),
  r_n = O(λ^n)…».
- p. 879: «Последовательность f_n(1) удовлетворяет рекуррентному уравнению второго порядка. Его можно
  получить из рекуррентных уравнений леммы 5 или непосредственно с помощью тождества следующей леммы.»
  Lemma 6, proof: «Определим неизвестные λ, μ, ν так, что λ(δ−a)(δ−b) + μ(δ−a)(δ−d) + ν(δ−c)(δ−d) =
  δ⁴ − (δ−a)(δ−b)(δ−c)(δ−d). Применяя затем это тождество к G(a+1,b+1,c+1,d+1), получим (18).» After (19):
  «Подставим z = 1 в последнее равенство. В результате получится искомое рекуррентное уравнение».

## 3. lcm(1,…,n) = e^{n+o(n)}

- **Rosser–Schoenfeld 1962, p. 71, Theorem 11 (seen on the scan this session):** "Let
  R = 515/(√546 − √322)² and ε(x) = (log x)^{1/2} exp{−√((log x)/R)}. Then we have
  (3.33) {1 − ε(x)}x < ϑ(x) ≤ ψ(x) for 2 ≤ x, (3.34) ϑ(x) ≤ ψ(x) < {1 + ε(x)}x for 1 ≤ x.
  An approximate value for R is R = 17.51631." Since ε(x) → 0, ψ(x) = x + o(x).
- p. 64 (seen): ψ(x) is "the logarithm of the least common multiple of all positive integers ≤ x". Hence
  log lcm(1,…,n) = ψ(n) = n + o(n).
- p. 70 (seen), Theorem 4: x(1 − 1/(2 log x)) < ϑ(x) for 563 ≤ x; ϑ(x) < x(1 + 1/(2 log x)) for 1 < x.
- RS Theorem 11 is a quantitative prime number theorem (its proof, in the later sections, was not read).
- Textbooks (Apostol, Introduction to Analytic Number Theory, Thm 4.4; Hardy–Wright, ch. XXII): **not
  verified.** archive.org copies are lending-only (401 on full text, search-inside "Item not available");
  no other copy reached. The theorem numbers are from memory only and should not be printed.
- Pages 69, 70, 72 are newly read; the report's \bibitem{RS} says "Opened in part: pp. 64–68 and 71".
