# van der Poorten's array c_{n,k} and the text's table

**Superseded in part:** formula 1 below is proved in the report, §11.5 (PADÉ), for m ≤ n; the words "not proved here" in this note describe the state when it was written.

Source: A. van der Poorten, "A proof that Euler missed …", *Math. Intelligencer* 1 (4) (1979), 195–203,
§§3–4. The source was opened in cycle 1 (`known-proofs.md`, §2). In this cycle it was **not re-opened**. The
definition below is as recorded there and in the lead's task:
c_{n,k} = Σ_{m=1}^{n} 1/m³ + Σ_{m=1}^{k} (−1)^{m−1}/(2m³C(n,m)C(n+m,m)), and aₙ = Σ_k C(n,k)²C(n+k,k)²c_{n,k}.

The text's table (§4) is U(n,m) = Σ_k a_k(n)a_k(m) and Z(n,m) = −½Σ_{t≥1}(ρₙρₘ)′(t). Below,
V(n,m) = U(n,m)ζ(3) − Z(n,m) is the rational part.

**Verdict: related, not the same.** c is not a table of linear forms. It is the array of weights,
one for each k, from which every entry of row n of the table is built.

COMPUTED, 0 ≤ m ≤ n ≤ 4, to 25 digits (script `check_beukers_vdp.py`, part (3), and its `.out`):
1. V(n,m) = Σ_{k=0}^{m} a_k(n)a_k(m)·c_{n,k}, that is, Z(n,m) = Σ_k a_k(n)a_k(m)(ζ(3) − c_{n,k}). True for
   every pair checked. At m = n this is van der Poorten's aₙ = Σ b_{nk}c_{nk} (our vₙ). For m > n,
   the same holds with c_{m,k}, by symmetry.
2. c_{n,k} = V(n,k)/U(n,k) fails for every k ≥ 1. Example: c_{1,1} = 5/4, while V(1,1)/U(1,1) = 6/5.
3. Column k = 0: c_{n,0} = Σ_{j≤n}1/j³ = V(n,0), so ζ(3) − c_{n,0} = Z(n,0) (row 0 of the table).

Formula 1 is not proved here, and it was not found stated in the opened sources in this form.
