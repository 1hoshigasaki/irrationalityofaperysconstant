# G. Bhatnagar and K. Rajkumar, "The method of telescoping continued fractions" (arXiv:2609.07092)

**Citation.** Gaurav Bhatnagar and Krishnan Rajkumar, *The method of telescoping continued fractions*,
arXiv:2609.07092v1 [math.NT], 7 Sep 2026. Opened: the arXiv PDF, p. 2 and Appendix A (p. 18 read from the
page image). Used here only as a secondary source for Ramanujan's Entry 32(iii). Their reference [2] is
B. C. Berndt, *Ramanujan's Notebooks, Part II*, Springer, 1989. **Berndt not opened.**

**p. 2:** "we recover a continued fraction of Ramanujan [2, Chapter 12, Entry 32 (iii)], which played an
important role in Apéry's proof of the irrationality of ζ(3)".
**(A.7), headed "Ramanujan [2, Chapter 12, Entry 32 (iii)]":**
Σ_{k≥0} 1/(x+k+1/2)³ ⇝ (1/2)/(x²+1/4 +) (−1/12)/(x²+5/4 +) (−16/15)/(x²+13/4 +) (−729/140)/(x²+25/4 +)
(−1024/63)/(x²+41/4 +) (−15625/396)/(x²+61/4 +) ⋯
(partial numerators −n⁶/(4(2n−1)(2n+1)), partial denominators x² + (2n²+2n+1)/4).

**Relation to the text.** With x = m + 1/2: n²+n+1+2m(m+1) = 2[x² + (2n²+2n+1)/4], so the row coefficient of
(5.4) is 2(2n+1)·[x² + (2n²+2n+1)/4]. The equivalence transformation with factors 1/(2(2n+1)) takes the
continued fraction with partial denominators n³+(n+1)³+2m(m+1)(2n+1) and partial numerators −n⁶ (the
fraction whose numerators and denominators satisfy (5.4) after division by (n!)³) to (A.7) at x = m+1/2.
Numerically (A.7) at x = m+1/2 equals ζ(3) − H_m^{(3)} (m = 1, 2, 5 to 30 digits; m = 0 converges slowly;
`check/prior/entry32.py`). So, *as quoted by this secondary source*, the row family (5.4) is
the recurrence of Ramanujan's Entry 32(iii) at half-integer x. The statement in Berndt itself was not seen.
