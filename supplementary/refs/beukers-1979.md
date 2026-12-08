# Beukers 1979

**Status: NOT OPENED.** No verbatim quotation from the paper is possible. What was tried (cycle 3):
- the publisher: https://londmathsoc.onlinelibrary.wiley.com/doi/pdf/10.1112/blms/11.3.268 and
  `/doi/pdfdirect/...` returned 403 (Cloudflare challenge). http://doi.wiley.com/10.1112/blms/11.3.268
  returned 403.
- the reprint in *Pi: A Source Book* (Springer), chapter DOI 10.1007/978-1-4757-2736-4_48: the
  publisher's page redirects to a login. Not opened.
- the author's publication page at Utrecht (webspace.science.uu.nl/~beuke106/): this paper is not
  listed there.
- web searches for an open copy found only expositions (a blog series, lecture notes in French, a
  master's thesis), and a bibliography page that links to an unauthorised copy, which was not used.
  Expositions are not a substitute for the paper and were not used as quotations.
- Cycle 1 had already found Wiley and zbMATH returning 403 (`known-proofs.md`, §3).

**Citation** (bibliographic data verified in cycle 1 against Zudilin's reference [Be] and the Wikipedia
reference list, both opened). F. Beukers, "A note on the irrationality of ζ(2) and ζ(3)", *Bulletin of the
London Mathematical Society* 11 (3) (1979), 268–272, DOI 10.1112/blms/11.3.268.

## What the lead asked for, and what can be said

| Item asked | Verbatim from Beukers? | What is available instead |
|---|---|---|
| His definition of Pₙ(x) | no (not opened) | Nesterenko 1996, p. 866 (opened, `nesterenko-1996.md`) writes Beukers' polynomials as Qₙ(x) = (1/n!)(d/dx)ⁿ(xⁿ(1−x)ⁿ) |
| His integral with −log(xy)/(1−xy)·Pₙ(x)Pₙ(y) | no | Nesterenko, p. 866: J = ∫₀¹∫₀¹ −ln(xy)/(1−xy) Qₙ(x)Qₙ(y) dx dy = 2(uₙζ(3) − vₙ) |
| What he proves it equals, (Aₙ + Bₙζ(3))/dₙ³ | no | Wikipedia (secondary, paraphrase, cycle 1) |
| His bound | no | not verified |
| His bound on dₙ and its source | no | not verified |

## Checks (COMPUTED; script `check_beukers_vdp.py` and its `.out` in the work directory of this cycle)

- (1/n!)(d/dx)ⁿ[xⁿ(1−x)ⁿ] = Σ_k (−1)ᵏC(n,k)C(n+k,k)xᵏ = Lₙ(x) exactly, n = 0..5 (sympy). So the
  polynomial Nesterenko attributes to Beukers is the text's Lₙ, with no sign. (The usual
  shifted Legendre polynomial is (−1)ⁿLₙ. The sign cancels in Lₙ(x)Lₙ(y).)
- Iₙ = ∫∫ −log(xy)/(1−xy)·Lₙ(x)Lₙ(y) dx dy, computed exactly term by term from
  ∫∫ −log(xy)/(1−xy) xʳyˢ = Σ_{k≥0}[1/((k+r+1)²(k+s+1)) + 1/((k+r+1)(k+s+1)²)], agrees with
  2zₙ = 2(uₙζ(3) − vₙ) to 25 digits for n = 0, 1, 2, 3, 4. For n = 1, an independent 2D quadrature
  gives 0.0205690315959429 = 10ζ(3) − 12 = 2(5ζ(3) − 6) (15 digits).
- So "zₙ is half of" this integral is right, with factor 2 and sign +, for n ≤ 4. That it is Beukers'
  integral, in his normalisation, rests on Nesterenko's description, not on Beukers' paper.

## Sentences of the text that rest on this source

- §9: "zₙ is half of Beukers' double integral ∫∫ −log(xy)/(1−xy)·Lₙ(x)Lₙ(y)dxdy (so stated by
  Nesterenko 1996, p. 866; checked here numerically for n = 1 only)." The identity is supported
  (Nesterenko, opened; computed n ≤ 4). That this is Beukers' own integral and normalisation is
  supported only at second hand. "checked here numerically for n = 1 only" can become "for n ≤ 4".
- §11: "Beukers' integrals: … (*not opened*). The remark in §9 rests on Nesterenko, p. 866, who writes
  Beukers' integral as 2(uₙζ(3) − vₙ)." This is accurate as worded and should stay "not opened".
