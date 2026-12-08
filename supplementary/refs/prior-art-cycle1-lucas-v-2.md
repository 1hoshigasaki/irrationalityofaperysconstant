# Prior-art search, cycle 1: Lucas congruence for Apéry's second sequence v_n (pass 2)

Searcher: prior-art subagent (second, independent pass), 2026-11-14, 22:59–23:13 PST (budget 28 min).
Pass 1: `prior-art-cycle1-lucas-v-1.md`. Its queries were not repeated.

## Statement searched
For p prime, 0 ≤ a, b < p: p^3 v_{ap+b} ≡ u_b v_a (mod p) in Z_(p); several digits p^{3k}v_n ≡
(∏_{i<k} u_{n_i}) v_{n_k}; corollaries v_p(v_n) = −3k iff p ∤ ∏u_{n_i}·num(v_{n_k}); v_p(v_{p^k}) = −3k
(p ≥ 5); d_n^3 v_n even for n ≥ 2; ζ(2) analogue p^2 r_{ap+b} ≡ u*_b r_a. Tools: v_n = Σ_j C(n,j)^2C(n+j,j)^2
[H_j^{(3)} + (2H_j − H_{n+j} − H_{n−j})H_j^{(2)}] and a Lucas congruence for ρ_n(t) at each pole.

## Verdict
**Not found in the sources checked** (this pass agrees with pass 1). No opened source states any
congruence for v_n (or d_n^3 v_n) in digit/Lucas form, the exact-valuation criterion, the evenness of
d_n^3 v_n, or the ζ(2) analogue. This is not proof of novelty: Gessel 1982 still could not be opened, and
MathSciNet/zbMATH are unreachable.

Two partial overlaps a referee would point to:
1. **Sharpness of the exponent 3 is stated as known.** Fischler–Rivoal, Kyushu J. Math. 71 (2017)
   287–298 (arXiv:1606.00706, §4, p. 12 of arXiv v1), on Apéry's second sequence: "D^3_{n+b_0}C^{n+1}b̂_n
   ∈ Z ... In this case, this is sharp as it is known that the exponent 3 can not be improved; moreover we
   can take b_0 = 0 and C = 1." No proof or reference given. So v_p(v_{p^k}) = −3k is a proof of a
   fact the literature calls known; it must be cited as such, not claimed as new. The evenness of
   d_n^3 v_n (i.e. C = 1 is not optimal at p = 2) is not in this paper.
2. **The classical denominator is 2d_n^3** (Cohen 1978, Prop. 3: "a_n ∈ Z, 2d_n^3 b_n ∈ Z"; Reyssat 1979;
   Mahboubi–Sibut-Pinote 2021, §3: "2ℓ_n^3 b_n ∈ Z"; Mingarelli 2013 "e_n = 2·lcm^3, [Cohen]"), and the
   later literature has d_n^3 v_n ∈ Z (Fischler–Rivoal; Krattenthaler–Rivoal §2.1 with b_n = 2v_n; Ball's
   b_n = v_n). The KR/Rivoal phrase "a_n and b_n/2" was checked: it is d_n^3 v_n ∈ Z, not evenness (see
   the addendum in `krattenthaler-rivoal-memoir.md`). No source found saying d_n^3 v_n ∈ 2Z.

Nearest results for the main congruence remain pass 1's: Gessel's Lucas and mod-p^2 congruences for u_n
and u'_n (integer/homogeneous); Kimoto–Wakayama's p^{3r} congruence for the rational part J̃_3 (other
family, n = p^r only). Pass 2 checked the Kimoto–Wakayama follow-ups: Long–Osburn–Swisher
(arXiv:1404.4723, J̃_2 only), Kimoto–Wakayama 2019 (arXiv:1905.01775), Wang–Wang 2025
(arXiv:2506.18287): none has a Lucas/digit congruence for J̃_3 or for Apéry's v_n. The harmonic-number
step p^s H^{(s)}_{cp+d} ≡ H^{(s)}_c is the classical Eswarathasan–Levine decomposition H_{pn+k} =
H*_{pn+k} + H_n/p (Discrete Math. 91 (1991) 249–257; Boyd, Exp. Math. 3 (1994) 287–302; known from
secondary descriptions only, not opened) and should be cited.

## Gessel 1982 (job 1)
**Not opened.** Routes: ScienceDirect /pdf and /pdfft with the md5 token from the archived page (403,
curl and fetch tool); Elsevier API (key needed); Wayback (abstract page only; CDX offline); core.ac.uk,
scholar.archive.org, Gessel's Brandeis page (bot challenges); Semantic Scholar (429); OpenAlex (no
repository copy); Rutgers Combo20 directory (no copy). Abstract (archived page): "Congruences for the
Apéry numbers are proved which generalize the results and conjectures of Chowla, J. Cowles, and M.
Cowles." Five independent secondary descriptions (Malik–Straub 2016; Rowland–Yassawi–Krattenthaler
2021; Straub 2023; Delaygue 2018; Beukers 1985), all opened, list: Thm 1 Lucas mod p; mod 8 (A(n) ≡ 5^n)
and mod 3/9; Thm 3 A(pn) ≡ A(n) mod p^3 (p ≥ 5); Thm 4 the mod-p^2 extension with A'(n); a remark on a
differentiable interpolation. None mentions the second sequence, d_n^3, or denominators. Details and
quotes: `gessel-1982.md`.

## Sources
Opened (notes): Beukers JNT 21 (1985), full text (`beukers-1985.md`, only u_n and a_n); Fischler–Rivoal
2017 (`fischler-rivoal-2017.md`); Cohen 1978 and Reyssat 1979 (`cohen-1978.md`); Mahboubi–Sibut-Pinote
2021 (`mahboubi-sibut-pinote-2021.md`); Calegari arXiv:math/0408214 (`calegari-2005.md`, 2-adic
analogues only); Osburn–Straub–Zudilin AIF 2018 (`osburn-straub-zudilin-2018.md`, truncated sums at
(p−1)/2 only); Z.-W. Sun arXiv:0911.5665, Z.-H. Sun arXiv:2409.06544, Mingarelli arXiv:1302.5299
(`zwsun-open-conjectures.md`); KR memoir §2.1 re-read (addendum). Opened, no overlap, no note: Hessami
Pilehrood–Hessami Pilehrood arXiv:1004.0578 (Euler-constant denominators conjecture) and arXiv:1108.1893
(truncated Apéry-type series); Long–Osburn–Swisher arXiv:1404.4723; Kimoto–Wakayama arXiv:1905.01775;
Wang–Wang arXiv:2506.18287; Malik–Straub, RYK, Straub 2023, Delaygue (grepped for Gessel only).
MathOverflow (direct search pages: "Apery denominator", "Apery lcm", "Apery p-adic valuation", "Apery
congruence zeta(3) numerator", "Lucas congruence harmonic numbers", "Lucas theorem rational function
partial fractions", "Apery second solution p-adic"): nothing relevant (MO 357723 is on d_n asymptotics).
math.stackexchange search: one van der Poorten exposition question, no denominators discussion.

Not opened: Gessel 1982; Chowla–Cowles–Cowles JNT 12 (1980); Cowles 1980; Mimura JNT 16 (1983); Beukers
JNT 25 (1987) (all ScienceDirect; Beukers 1985's and Malik–Straub's descriptions say CCC/Mimura concern
u_n only); Radoux 1980 and 1995; Allouche 1997 (JCAM); McIntosh, Amer. Math. Monthly 99 (1992);
Granville's survey; Kimoto, Ryukyu Math. J. 29 (2016) (503); Liu, Colloq. Math. 160 (abstract snippet
only); Beukers–Vlasenko Dwork crystals I–III (pass 1 grepped 2302.09603 only); Vargas-Montoya, Trans.
AMS 2023 (abstract only: Lucas-type congruences for D-finite power series mod p).

## Queries (web search)
Gessel title + core.ac.uk; Gessel 1982 theorem mod 8 summary; denominator Apéry b_n lcm^3 exact "2d_n^3";
d_n^3 b_n even / 2-adic valuation; Russian: "числа Апери сравнения по модулю простого вторая
последовательность знаменатели"; Chinese: "Apéry数 同余 第二个序列 有理数 ζ(3) 逼近 分子 模p";
Kimoto–Wakayama rational part p^{3r} analogue; Long–Osburn–Swisher; Calegari; Beukers–Vlasenko Dwork
crystals inhomogeneous; Dwork/Lucas congruences inhomogeneous Picard–Fuchs (extended mode); harmonic
Lucas H_{np+k}; Boyd/Eswarathasan–Levine; Apéry b_n harmonic representation H_{n±k}; p^3 b_{pn}
congruence; Cohen 1978 seminar. Plus OpenAlex list of the 79 works citing Gessel 1982 (titles screened;
none about the rational sequence).
