# Prior art, cycle 1, ball-rivoal pass 1 (Nov 14, 23:16–23:30, 14-minute budget)

> Update, Nov 15: this note predates the third search of Nov 15; Ball–Rivoal 2001 was not opened in it. The authors' version (Rivoal's home page, 17 pp.) was read in the third search, Lemmes 1, 3 and 5 (denominators bounded coefficient by coefficient; no congruence modulo a prime); see `refs/prior-art-nov15-part2.md`.

Target: `work/ball-rivoal/THREAD.md` — (L) digit congruence p^{s−i}A_{i,cp+d} ≡ C_d^{(b)}B_{i,c} (mod p)
for p ≤ n < p²; (Sym) C_{b−d} = −C_d; (Sav) v_p(Q_i) ≥ −(s−1−i) for √n < p ≤ n; (Fin) E_n D_n^{s−1−i}Q_i ∈ ℤ.

## Verdicts

- **Statement (L)+(Sym)+(Sav): not found in the sources checked.** Not proof of novelty. Closest:
  Krattenthaler–Rivoal arXiv:math/0311114v1 §11, §13 (Lemma 13: extra p-adic gain at primes p < n
  with {n/p} ∈ [2/3,1), via the Andrews-type multiple sum and Legendre valuations of "bricks");
  Rivoal, Acta Arith. 2002, proof of Lemma 1 (the symmetry c_{l,n−j} = ±c_{l,j} at level n, used only
  to kill even zeta values; Lemma 2 crude d_n^{a−l}). What differs: no source reduces partial-fraction
  coefficients mod p to levels a and b (n = ap+b), and none gets the saving from antisymmetry of the
  level-b top coefficients.
- **Consequence (Fin): variation (weaker form) of a known theorem.** The sharp statement (no E_n) is
  Rivoal's Denominators Conjecture, proved by Krattenthaler–Rivoal, Mem. AMS 186 (2007), Théorème 1
  (already recorded, `krattenthaler-rivoal-memoir.md`); stated as conjecture in Rivoal, RIMS
  Kôkyûroku 1511 (2006) §3, with "Claim 3" (§2.6: "d_n^{A−1} seems to be a denominator for the p_{j,n}").
  Ours is weaker (factor E_n = e^{O(√n log n)}) but by a different, elementary route. Must be
  presented as "a new elementary proof of a weakened form of KR's theorem", never as new in content.

## Sources (this pass)
Opened: Rivoal RIMS 2006 survey (`rivoal-rims-2006-denominators-survey.md`); Rivoal Acta Arith 2002
(`rivoal-2002-acta-zeta21.md`); Rivoal CRAS 2000 (`rivoal-cras-2000.md`); KR arXiv v1
(`kr-0311114v1-2003.md`); Zudilin JTNB 2003 (`zudilin-jtnb-2003-service.md`, OCR, formulas partly lost);
Sprang 1802.09410 (`sprang-1802.09410.md`); Zudilin thesis 1312.6919, intro only
(`zudilin-thesis-1312.6919.md`); FSZ 2019, grepped (`fsz-2019-many-odd-zeta.md`); Straub
arXiv:2511.01174 "Partial Lucas-type congruences" (abstract and intro: constant terms of Laurent
polynomial powers, not partial fractions — no overlap); Suman arXiv:2609.22316 (math.GM, abstract: no overlap);
Hessami Pilehrood arXiv:1004.0578 (abstract: Euler-constant denominators, no overlap).
Not reachable / not verified: Ball–Rivoal Invent. 2001 (HAL no file; homepage PDF text layer unreadable);
KR v2/v3; Nesterenko's "denominator theorem" ([Ne3] in Zudilin JTNB 2003, "in preparation 2002",
not located — may be Nesterenko 2009 Mat. Zametki, already known to the project); Krattenthaler–
Rivoal–Zudilin J. Inst. Math. Jussieu 2006 (q-analogue); Zudilin Izv. 2002 and Uspekhi 2001;
Lai–Yu Compositio 2020 and Lai 2024–25 beyond the existing note; Delaygue–Rivoal–Roques Mem. AMS,
Beukers–Vlasenko, Adamczewski–Bell–Delaygue (not opened; by scope they treat Taylor coefficients /
mirror maps, not partial fractions — unverified); Nesterenko 2016 Catalan; MathSciNet, zbMATH, MathOverflow.

## Queries
Web: Ball Rivoal denominator conjecture elementary proof p-adic very-well-poised partial fraction;
Lai Yu denominator conjecture; Rivoal "conjecture des dénominateurs" RIMS 1511; Lucas-type congruence
partial fraction coefficients n = ap+b; "denominator conjecture" elementary large primes antisymmetry;
Russian: знаменатели линейных форм дзета вполне уравновешенные ряды гипотеза Ривоаля p-адическая;
Nesterenko "Arithmetic properties of values ... generalized hypergeometric functions"; congruence
mod p partial fraction "p-adic digits" Lucas Pochhammer; elementary denominators "one power" d_n
symmetry primes √n..n Wilson. arXiv API: abs:"denominator conjecture"; au:zudilin AND ti:well.
HAL API: Rivoal zeta papers. Text greps as listed in each note.
