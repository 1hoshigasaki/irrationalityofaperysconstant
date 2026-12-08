# R. Koekoek and R. F. Swarttouw, the Askey scheme (report, 1996)

**Citation.** Roelof Koekoek and René F. Swarttouw, *The Askey-scheme of hypergeometric orthogonal
polynomials and its q-analogue*, report (Delft), February 20, 1996, arXiv:math/9602214. Opened: the
arXiv PDF, §1.1 (Wilson). (The same formulas are in Koekoek, Lesky, Swarttouw, *Hypergeometric
Orthogonal Polynomials and Their q-Analogues*, Springer 2010, Ch. 9. Not opened. DLMF §18.26 gives the
definitions (18.26.1) and (18.26.3) and refers to that book for recurrences.)

**§1.1, (1.1.1):** W_n(x²; a,b,c,d) = (a+b)_n(a+c)_n(a+d)_n · ₄F₃(−n, n+a+b+c+d−1, a+ix, a−ix; a+b, a+c, a+d; 1).
**(1.1.4), recurrence:** −(a²+x²)W̃_n(x²) = A_nW̃_{n+1}(x²) − (A_n+C_n)W̃_n(x²) + C_nW̃_{n−1}(x²), with W̃_n the
₄F₃ above, A_n = (n+a+b+c+d−1)(n+a+b)(n+a+c)(n+a+d)/((2n+a+b+c+d−1)(2n+a+b+c+d)),
C_n = n(n+b+c−1)(n+b+d−1)(n+c+d−1)/((2n+a+b+c+d−2)(2n+a+b+c+d−1)). (The minus signs are lost in the
extracted text; the signs above are the standard ones, and the check below confirms them.)

**Relation to the text.** With a = b = c = d = 1/2 and ix = m + 1/2 (so a+ix = m+1, a−ix = −m and
a²+x² = −m(m+1)): W̃_n = ₄F₃(−n, n+1, −m, m+1; 1,1,1; 1) = U(n,m), A_n = (n+1)³/(2(2n+1)) and
C_n = n³/(2(2n+1)). Multiplying (1.1.4) by 2(2n+1) gives exactly
(n+1)³U(n+1,m) + n³U(n−1,m) = [n³+(n+1)³+2m(m+1)(2n+1)]U(n,m), which is (5.4) for f = U. Checked exactly for
0 ≤ m < 8, 1 ≤ n < 10 (`check/prior/wilson.py`). So (5.4) for U is the three-term recurrence
of the Wilson polynomials (equivalently, formally, the Racah polynomials with α = β = γ = δ = 0) at a
special argument. That Z satisfies the same recurrence is not in this source.
