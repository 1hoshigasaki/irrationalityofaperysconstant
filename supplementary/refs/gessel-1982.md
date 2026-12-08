# Gessel 1982, "Some congruences for Apéry numbers"

**Citation.** I. Gessel, "Some congruences for Apéry numbers", J. Number Theory 14 (1982), no. 3,
362–368. DOI 10.1016/0022-314X(82)90071-3 (Crossref; note the PII is 0022314X82900713, not ...715).
Elsevier open archive ("Under an Elsevier user license, open archive", per the archived article page).

> Update, Nov 15: the full text is still not read. In the fourth search its MathSciNet review (MR0660381, reviewer B. Sagan) was read in full; it states Theorem 1 (the Lucas congruence for a_n modulo p), Theorem 3 (a_{pn} ≡ a_n mod p³ for p > 3, and the cases p = 2, 3) and the congruence a_{k+np} ≡ (a_k + p n b_k) a_n (mod p²) with b_n = 2 Σ_k C(n,k)² C(n+k,k)² (H_{n+k} − H_{n−k}), and mentions no congruence for v_n; see `refs/prior-art-nov15-mathscinet.md`.

**Status: NOT OPENED (full text).** Routes tried on 2026-11-14 (prior-art cycle 1, lucas-v pass 2):
- sciencedirect.com `/pii/0022314X82900713/pdf`, `/pdfft?md5=a12bf48e95bdb7d57c2f5281a56e7b96&pid=1-s2.0-0022314X82900713-main.pdf`
  (md5 taken from the archived page's metadata): HTTP 403 by curl and by the fetch tool.
- api.elsevier.com text view: needs an API key (401).
- Wayback Machine: only the abstract page (snapshot 2024-04-16) is archived; PDF not archived; CDX
  service offline.
- core.ac.uk, scholar.archive.org, people.brandeis.edu (Gessel's homepage): bot challenge pages;
  the fetch tool reports a TLS certificate error for the Brandeis page (certificate checks were not
  bypassed).
- Semantic Scholar API: rate-limited (429). OpenAlex: OA status "bronze", only the ScienceDirect URL,
  `any_repository_has_fulltext: false`.
- Rutgers Combo20 directory (which hosts Beukers 1985) has no copy.

**Abstract (opened, archived page):** "Congruences for the Apéry numbers are proved which generalize
the results and conjectures of Chowla, J. Cowles, and M. Cowles."

## What secondary sources say it contains (all opened)
1. Malik–Straub, arXiv:1508.00297 (Res. Number Theory 2016), p. 1–2: "It was shown by I. Gessel
   [Ges82, Theorem 1] that, for any prime p, these numbers satisfy the Lucas congruences A(n) ≡
   A(n0)A(n1)···A(nr) (mod p)"; "conjectured by S. Chowla, J. Cowles and M. Cowles [CCC80] and
   subsequently proven by I. Gessel [Ges82] that A(n) ≡ 1 (n even), 5 (n odd) mod 8"; "their values
   modulo 9 are characterized by an extension of the Lucas congruences [Ges82]"; Remark 3.2 "it is
   shown in [Ges82] ... that the Lucas congruences modulo 3 ... extend to hold modulo 9"; the mod 3
   periodicity (47) "first conjectured in [CCC80] and then proven in [Ges82]"; Rowland–Yassawi answer
   "a question of Gessel" (periodicity mod 16).
2. Rowland–Yassawi–Krattenthaler, arXiv:2005.04801, §1 and §3: "Gessel [6] proved three theorems on
   congruences for A(n)": Lucas mod p [6, Theorem 1]; A(pn) mod p^3 for p ≥ 5 with variants for p = 2, 3
   [6, Theorem 3]; mod p^2 extension A(d+pn) ≡ (A(d) + pnA'(d))A(n) with A'(n) = 2Σ C(n,k)^2C(n+k,k)^2
   (H_{n+k} − H_{n−k}) [6, Theorem 4]; and "Gessel remarks that if A(n) can be extended to a
   differentiable function A(x) ... satisf[ying] Recurrence (1), then A'(n) = dA/dx|_{x=n}".
3. Straub, arXiv:2301.12248 (Monatsh. Math. 2023): "Gessel showed [Ges82, Theorem 1]" Lucas; "The case
   r = 1 of these [supercongruences A(p^r n) ≡ A(p^{r−1}n) mod p^{3r}] had previously been observed by
   Gessel [Ges82]"; "As recorded by Gessel [Ges82]" the formula for A'(n); proof of Theorem 1.3 "by
   extending the proof of Gessel [Ges82], who proved the congruences (6)" [Ges82, Theorem 4].
4. Delaygue, arXiv:1310.4131 (Compositio 2018): "Gessel proved in [16] that A1 satisfies the p-Lucas
   property for all prime numbers p".
5. Beukers 1985 (JNT 21, opened, p. 141): CCC's conjectures "were proved subsequently by Radoux [10]
   (partly), Gessel [6], and Mimura [8]".

**Overlap with the v_n statement.** None of the five descriptions mentions Apéry's second (rational)
sequence, d_n^3·b_n, or denominators; every description concerns the integer sequence A(n) = u_n and
its formal derivative A'(n) (the log-solution of the homogeneous equation). This does not exclude a
remark in the paper itself; the full text remains unverified.
