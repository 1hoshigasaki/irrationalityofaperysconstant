# Prior art, cycle 1, row2-commute: statements S1–S3 (search 1)

Budget 14 min (23:16–23:30, Nov 14 2026). Statements as in `work/row2-commute/proof.md` P1–P4.
Read first: text of record §11.5–§11.6, §12 (what is already credited: Rajkumar (6),(9), David's ζ(3)
and ζ(2) fields with the diagonal relation as f(k,k)/k³, f(k,k)/k², Cohen §§3–4, Nesterenko 1996/2009).

## Sources

| Source | Status | Note |
|---|---|---|
| David, arXiv:2303.09318 v3 (Thm 17 proof, Thm 23, Ex. 19/25, Thm 40 Step 1) | opened (full text) | `refs/david-2303.09318-thm17.md`; earlier `zeta3/refs/david-2303.09318.md` |
| Rajkumar, arXiv:1212.5881 | local note used (`zeta3/refs/rajkumar-1212.5881.md`, opened earlier); not re-opened | — |
| Weinbaum–Leibtag–Kalisch–Shalyt–Kaminer, arXiv:2507.08138 v2 | opened (full text) | `refs/weinbaum-2507.08138.md` |
| Shvets, arXiv:2604.09723 | opened (grep only) | `refs/shvets-2604.09723.md` |
| Cohen, arXiv:2401.17720 | local notes only (`row-six-search*.md`, §12); not re-opened | — |
| Elimelech et al., arXiv:2308.11829 | not opened this time (cited in §12, App. D.3) | — |
| Horn–Johnson, *Matrix Analysis* (centraliser of a nonderogatory matrix) | not opened | — |
| Apéry 1981 (Bull. CTHS), Batut–Olivier 1979–80 | not opened (no copy) | — |

Web queries: "conservative matrix field trajectory limit matrix commute companion matrix ζ(3) Apéry
arXiv"; ""matrix field" ζ(2) Apéry two-dimensional recurrence "both directions" irrationality diagonal
step product".

## S1 — (COL₂): **known** (in matrix form)

David 2023, Theorem 23 (twisted field M_Y(x,y) = [[f̄(x,y), 1],[b(x), f(x,y)]]) for the ζ(2) field
f = x² + 2xy + 2y², f̄ = x² − 2xy + 2y², b = x⁴ (Example 19 / dual of Example 25; the field §11.6 already
identifies). The first column of W(n,y)M_Y(n,y) = W(n,y+1) reads Q(n−1,y+1) = f̄(n,y)Q(n−1,y) + Q(n,y), and
with Q(n,m+1) = (n!)²(m!)²2ᵐU₂(n,m) this is exactly 2b²T(n,m+1) = a²T(n+1,m) + (a² − 2ab + 2b²)T(n,m)
(COMPUTED: `refs/col2_david_check.py`, 0 ≤ n ≤ 6, 1 ≤ y ≤ 6). David does not write it as a relation
between table entries. Also implicit in Rajkumar's (6) with the corrected g (bottom row of (6), as for
(COL) in ζ(3); local note, item 7). New in P1: only the proof by a telescoping identity of rational
functions (K₂), which belongs with the text's other "read both ways" identities.

## S2 — diagonal relation from row + column: **known in substance (variation in direction/presentation)**

- The identity on which P3/P2 rest — coefficient of the column step's second row = row coefficient +
  column-step self-coefficient at index n+1 — is David's linear condition a(x,y) = f(x,y) − f̄(x+1,y),
  which his **proof of Theorem 17** obtains from "the equality at the bottom left … corners" of
  M_X(x,y)M_Y(x+1,y) = M_Y(x,y)M_X(x,y+1), i.e. "row step then column step = column step then row step".
  On the diagonal f(k,k) = 6k³ and (dual ζ(2) field) 5k². For ζ(2), 5(n+1)² = (2n+3)(2n+1) + [(n+1)² + 1]
  is that condition at x = y = n+1 with â(x,y) = (2y−1)(2x+1) (Example 25) and f̂̄(n+2,n+1) = (n+1)² + 1;
  David does not write this evaluation, nor the words "5 = 4 + 1".
- Rajkumar 2012, Prop. 1: (7) "from the overlap of the two rows of (6)" and (9) "by property (5), the same
  as (7) with i−1 replaced by i": the row relation derived from the column relation and the
  diagonal-type relation, via f(i+1,j) − f(i,j+1) = g(i+1,j+1) − g(i,j) — the converse direction of P3
  (local note; not re-opened).
- Diagonal step as product of an X step and a Y step: **known**, David Thm 40 Step 1
  ("∏ M_X(k−1,k)M_Y(k,k)"), Rajkumar (18), Weinbaum et al. Cor. 4.2 (general trajectories).
- What differs: P3/P2 phrase it as elimination between two table relations, with a reading of the
  constants (6 = leading coefficient of the row coefficient; 5 = 4 + 1). That reading is not found.

## S3 — commutation lemma for "why the two 6's agree": **variation**

- Limits of row and column steps commute (limit of the path-independence identity) and the limit full
  step is their product: **known**, Weinbaum et al. 2507.08138, Proposition 4.1 and Corollary 4.2 (quoted
  in the note).
- "A matrix commuting with a companion matrix is a polynomial in it" (M = pI + qC for 2×2): standard
  linear algebra (centraliser of a nonderogatory/cyclic matrix; e.g. Horn–Johnson, *Matrix Analysis* —
  not opened, location not verified).
- Not found in the sources checked: the use of that lemma to conclude that the limit column step is
  determined by its first row, hence equals the limit row step for ζ(3) and (I + X∞)/2 for ζ(2). Not
  checked: Elimelech et al. 2308.11829 in full, other CMF papers (Raz et al. 2025), Cohen 2024 re-read,
  MathOverflow. "Not found" is not evidence of novelty; the step is a two-line corollary of two known facts.

## Not reached

Ramanujan Machine CMF papers other than the three above; Zudilin's ζ(2) papers for a two-index relation;
MathOverflow; Apéry 1981 / Batut–Olivier (no copy).
