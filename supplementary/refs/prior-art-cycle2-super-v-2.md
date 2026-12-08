# Prior-art search, cycle 2: "super-v" (idea #12), pass 2 (independent)

Searcher: prior-art subagent, 2026-11-14 23:52 – 2026-11-15 00:13 PST by `date` (checkpoints recorded:
23:52:21 start, 23:53:41, 23:58:35, 00:00:48, 00:02:40, 00:05:51, 00:07:54, 00:10:52, 00:11:22; budget 30 min). Pass 1
(`prior-art-cycle2-super-v-1.md`) and its source notes were read first; its sources are not repeated
except Bachmann, which was re-read in full as instructed.

## Statements
(S) p³v_{pm} ≡ v_m, p³v_{pm−1} ≡ v_{m−1} (mod p³), p ≥ 5, 1 ≤ m < p; tower form p^{3(L+1)}v_{pn} ≡ p^{3L}v_n
(mod p^{3(1+v_p(n))}). (S′) p³v_{ap+b} ≡ u_b v_a (mod p); p³v_p ≡ 6 (mod p). (T) block-of-p transfer matrix
≡ diag(1,p³)-conjugate of the one-step matrix at t (mod p³), carried to all solutions by the Casoratian.

Side computation by this searcher (exact rationals, /tmp/pa2_vq.py, not kept; COMPUTED, 7 ≤ p ≤ 61):
v_{p−1} ≡ 0 (mod p²) and p³v_p ≡ 6 (mod p²) for every such p; v_{p−1}/p² has no constant ratio to
B_{p−3} mod p. So for Apéry's own pair the naive "finite Apéry limit" (v_{p−1}/u_{p−1} mod p)_p is 0 in 𝒜,
unlike AESZ #28 where it is (2/21)Z(3).

## Verdicts
- **(S): not found in the sources checked.** No opened source states a congruence for Apéry's vₙ (or any
  non-integral solution of Apéry's recurrence) at indices pm modulo p², p³ or a tower. Closest:
  (i) Kimoto–Wakayama, Kyushu J. Math. 60 (2006), Thm 6.2, eq. (6.6), p. 12: "J̃₃(p^r)p^{3r} ≡
  J̃₃(p^{r−1})p^{3(r−1)} (mod p^r)" — same p³-weighted shape for the rational part of another
  Apéry-like family, n = p^r only, modulus p^r (see `kimoto-2009-higher-apery-like.md`); (ii) Bachmann
  arXiv:2609.18271, p. 12: "This gives p³C_p ≡ 1 (mod p)" — other recurrence (AESZ #28), index p only,
  modulus p. This pass agrees with pass 1.
- **(S′): at (a,b) = (1,0) a variation of Bachmann's p³C_p ≡ 1 (mod p)**, by the same argument (Casoratian
  at n = p − 1 times p³; for Apéry it is immediate since u_{p−1} ≡ 1, v_{p−1} ≡ 0 mod p). It must be cited
  as the Apéry analogue of Bachmann §3.3, not as new. **Unresolved risk:** Tasaka's talk abstract
  (Hawai'i, 19 March 2026) announces "the mod p behavior of their p-th terms … as well as the Apéry
  sequence", and his NCTS abstract (24 April 2026) asks when x ∈ 𝒜 equals "(a_p mod p)_p" for a
  P-recursive (a_n) and promises to "discuss Apéry limits within the context of the poor man's adèle
  ring". Only abstracts exist; p³v_p ≡ 6 (mod p) (or (S′) at (1,0) in the form (p³v_p mod p)_p = 6 ∈ 𝒜)
  may have been stated in these talks or in J. Sun's announced paper. The write-up should cite both
  talks for the theme. General digits (a,b): not found (as in the lucas-v passes).
- **(T): not found as stated; variation** of Beukers 1985 Thm 1 + Coster (homogeneous half, in paired
  form in Blanco Gómez, Zenodo 23519883) and of transfer/Frobenius-operator ideas in Blanco Gómez
  (Zenodo 23928953, Thm B, Cor. 6.9; moments, summation direction), Zheng arXiv:2609.23355 ("cancelled
  digit-transfer operator", integer sequence, Casoratian of an auxiliary recurrence) and Au
  arXiv:2610.17240 (U_p on tⁿg = Aₙg + D³hₙ). No source applies a block transfer matrix to a second
  solution.

## Sources opened this pass (notes in this directory)
`tasaka-2026-talks.md` (Hawai'i abstracts PDF; NCTS abstract via the site's API; Kindai page; OWR 7/2026);
`bachmann-2609.18271.md` (pass-2 addendum: v1 and homepage version, §1, §3 in full);
`zhsun-2026-three-term-recurrences.md` (arXiv 2609.29910, 2608.13192, 2607.12330, 2609.28098);
`rosen-2017-mhs-algebra.md` (1608.06864 §3.2); `hessami-pilehrood-tauraso-apery-type-series.md`
(1108.1893, 1110.4013, 1806.00846); `zheng-2609.23355.md`; `luca-zudilin-2025-poor-man.md` (+2507.14773,
2604.09714, 2607.27774). Grepped, no overlap: Golyshev 0908.1458; Golyshev–Kerr–Sasaki 2009.14762;
Candelas–de la Ossa–van Straten 2104.07816; Beukers–Vlasenko 2105.14841, 2302.09603; van Straten
1704.00164; Kedlaya 1912.13073 (hypergeometric only); Yang 0709.1968; Z.-W. Sun 0911.5665 (Apéry
section: sums of A_k only) and 1111.4988; Osburn–Straub–Zudilin 1701.04098; Cohen–Zudilin 2501.10090;
Bortolotto–Oliveira 2605.00673; González Layja 2601.16232; Ce Xu 2512.18121; OEIS A059415, A059416 (no comments; last edit 2016), A005259 (rev. #357,
Nov 10 2026; history read back to Oct 28: nothing on bₙ); Straub talk list 2025–26.

## Not opened
Tasaka's slides/recordings (none found; abstracts only); J. Sun, "Apéry-like sequences and the poor man's adèle ring" (in
preparation, nothing online); Sato–Tasaka (in preparation); Kaneko–Zagier "Finite multiple zeta values"
(to appear; no PDF found); Gessel 1982 (ScienceDirect 403 again); Coster's thesis; Almkvist–van
Straten–Zudilin (not on arXiv); Zagier ECM 2016 chapter (EMS paywall; pass-1 note relied on). CNKI not
reachable; Chinese and Russian web searches returned nothing on the second sequence.

## Queries
Web: Tasaka "finite Apéry limit"; "poor man's adèle ring" Apéry-like Sun; Tasaka "P-recursive sequences"
poor man's Adele; "Meeting in the Middle" Hawaii 2026 abstracts; Kaneko Zagier finite MZV Apéry;
Sun 2026 Apéry-like finite analogue B_{p−3} second solution; "b_{pn}"/"p^3 b_p" Apéry congruence;
"Apéry limit" "mod p" "p-th term"; p-adic limit Apéry second solution Frobenius inhomogeneous; transfer
matrix supercongruence recurrence; MathOverflow Apéry b_n; Straub/Zudilin Apéry limits p-adic slides;
Russian «числа Апери сравнения … вторая последовательность»; Chinese «Apéry数 同余 第二个序列».
arXiv API: all:Apery (by date); abs:"poor man's"; abs:"Apery-like"; abs:"finite multiple zeta" AND
recurrence; au:Tasaka; ti:"Apery limits". OpenAlex: "finite Apéry limit". Semantic Scholar: citations of
2609.18271 (none). OEIS: 6,351,62531; id:A059415/A059416/A005259; history of A005259; refs to A059415.
