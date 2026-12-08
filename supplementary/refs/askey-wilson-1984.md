# R. Askey and J. A. Wilson, "A recurrence relation generalizing those of Apéry" (1984)

**Citation.** Richard Askey and J. A. Wilson, *A recurrence relation generalizing those of Apéry*,
J. Austral. Math. Soc. (Series A) 36 (1984), 267–278 (received 4 November 1982).
doi:10.1017/S1446788700024691. Opened: the Cambridge Core PDF (12 pp.); formulas (17)–(24) read from the
page image of p. 271, the coefficient formulas on pp. 272–273 only from noisy extracted text.

**Content.** Abstract: "A three term recurrence relation is found for [g_n, eq. (19)] when a + d = b + c.
This includes the recurrence relations of Apéry associated with ζ(3), ζ(2) and log 2 as special or
limiting cases." Eq. (19): g_n = Σ_k C(n,k) C(n+a+d, k+d) C(n+k+b+e, k+e) C(n+k+c+f, k+f); (21)–(22): up to
binomial factors g_n is the balanced ₄F₃(−n, −n−a, n+b+e+1, n+c+f+1; d+1, e+1, f+1; 1) =: F_n; (23): a
recurrence A_nF_{n+1} + B_nF_n + C_nF_{n−1} = 0, obtained from Wilson's contiguous relations for balanced
₄F₃; A_n, B_n, C_n given explicitly on pp. 272–273.

**Relation to the text.** U(n,m) = Σ_k C(n,k)C(n+k,k)C(m,k)C(m+k,k) is the balanced
₄F₃(−n, n+1, −m, m+1; 1,1,1; 1). With m = n + j and (a,b,c,d,e,f) = (j,0,j,0,0,0) (balanced since a+d = b+c),
(19) is U(n, n+j). So for every fixed offset j Askey–Wilson give a three-term recurrence for n ↦ U(n,n+j)
(j = 0: Apéry). That is a recurrence along lines parallel to the diagonal. It is neither the row relation
(5.4) (m fixed) nor the diagonal relation (5.5), and the paper does not treat m as a second variable or
relate neighbouring lines. I did not check that their (23) at these parameters reproduces the
recurrence for U(n,n+j) (the coefficients in the extracted text are too garbled to use).
