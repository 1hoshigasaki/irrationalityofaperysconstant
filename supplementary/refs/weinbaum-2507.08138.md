# Weinbaum, Leibtag, Kalisch, Shalyt, Kaminer, "On Conservative Matrix Fields: Continuous Asymptotics and Arithmetic", arXiv:2507.08138

**Citation.** Shachar Weinbaum, Elyasheev Leibtag, Rotem Kalisch, Michael Shalyt, Ido Kaminer, *On
Conservative Matrix Fields: Continuous Asymptotics and Arithmetic*, arXiv:2507.08138 [math.NT], v2
15 Jul 2026 (version read). https://arxiv.org/abs/2507.08138. Opened: full text (pdftotext), Nov 14 2026.
No journal reference seen.

## Passages (quoted from the extracted text, §4, p. 15)

- **Definition 16.** A CMF is "balanced if the entries of each generator Mᵢ of M, as well as those of its
  inverse Mᵢ⁻¹, have nonpositive degree."
- **Proposition 4.1.** "Let M be a balanced CMF of dimension d and rank r over Q. Then, for all directions
  v in some open subset of P^{d−1}, the matrices M_{eᵢ}(x + nv) satisfy entrywise
  M_{eᵢ}(x + nv) = Nᵢ(v) + C/n + O(n⁻²) (n → ∞) for some Nᵢ(v) ∈ GL_r(R). Moreover,
  Nᵢ(v)Nⱼ(v) = Nⱼ(v)Nᵢ(v) ∀ 1 ≤ i, j ≤ d." Proof (last step): "(2) gives
  M_{eᵢ}(x + nv)M_{eⱼ}(x + nv + eᵢ) = M_{eⱼ}(x + nv)M_{eᵢ}(x + nv + eⱼ), and taking the limit as n → ∞ yields
  Nᵢ(v)Nⱼ(v) = Nⱼ(v)Nᵢ(v)."
- **Corollary 4.2.** "the trajectory matrix T_{x,v}(n) has the following entrywise asymptotic expansion:
  T_{x,v}(n) = ∏ᵢ Nᵢ(v)^{vᵢ} + C/n + O(n⁻²)".
- Proposition 4.5 uses that the Nᵢ(v) commute to diagonalise them simultaneously.
- Example 3.4: a CMF from Beukers' ζ(2) integral (five parameters); no two-index table U₂, no (COL₂).

## Overlap with row2-commute P4f

P4f (limits of the row and column steps along the diagonal commute, by passing to the limit in the
path-independence identity; the limit of the full diagonal step is their product) is Proposition 4.1 and
Corollary 4.2 with d = 2, v = (1,1), in a general setting. (Our step matrices are normalised so that
entries have degree 0, i.e. "balanced"; the diagonal direction is in the open set for these fields since
the limits exist and are invertible — our check, not theirs.) Not in the paper: the observation that a
matrix commuting with a companion matrix is determined by its first row, and its use to show that the
limit column step equals the limit row step (ζ(3)) or (I + X∞)/2 (ζ(2)).
