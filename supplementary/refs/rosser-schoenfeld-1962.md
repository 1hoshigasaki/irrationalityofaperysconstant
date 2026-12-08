# Rosser and Schoenfeld 1962

**Status: OPENED for pp. 64–68 and 71 (scanned page images), not the proofs.** The publisher's PDF
was not reachable (Project Euclid answered with a bot-protection page). The pages were read as images
from the scan of "some key pages from an ancient annotated photocopy" (pp. 64–72 and 94) hosted by the
OEIS at https://oeis.org/A000720/a000720.html (page 71: https://oeis.org/A000720/a000720_810216371_1.jpg).
The printed running heads and page numbers (64, 65, 66, 67, 68, 71) were checked on the images.
The sections with the proofs (after p. 72) were not available and were not read.

**Citation.** J. Barkley Rosser and Lowell Schoenfeld, "Approximate formulas for some functions of prime
numbers", *Illinois Journal of Mathematics* 6 (1962), 64–94. DOI 10.1215/ijm/1255631807. Received
February 13, 1961 (footnote, p. 64).

## Verbatim

- p. 64, §2: "we denote by π(x), ϑ(x), and ψ(x), respectively, the number of primes ≤ x, the logarithm
  of the product of all primes ≤ x, and the logarithm of the least common multiple of all positive
  integers ≤ x".
- p. 71, **Theorem 12.** "The quotient ψ(x)/x takes its maximum at x = 113, and
  (3.35)  ψ(x) < 1.03883 x  for 0 < x."
- Same page, Theorem 9: "(3.32) ϑ(x) < 1.01624 x for 0 < x."

## What the proof rests on (from pp. 64 and 68; the proof itself was not read)

- p. 68: "More recently, much better bounds have been obtained by using modern computing machinery and
  taking advantage of new information about the zeros of the zeta function. These results will be
  stated in the early part of the present paper, with the proofs being mainly withheld until the later
  sections."
- p. 64, §1: "Three major computations were performed to obtain various of the data listed herein."
- So Theorem 12 belongs to the analytic, zeros-of-zeta and machine-computation part of the subject.
  It is not an elementary result. Which zeros and which tables are used was not checked (the proof
  sections were not opened).

## Checks (COMPUTED; script and output in the work directory of cycle 3 of the prior-art searcher, `rs_check.py`)

- e^{1.03883} = 2.82590876615…, so lcm(1..n) = e^{ψ(n)} < e^{1.03883 n} < 2.8260ⁿ < 2.83ⁿ for every
  n ≥ 1 (Theorem 12 holds for all real x > 0, which includes every integer n ≥ 1).
- max_{1≤n≤20000} log lcm(1..n)/n = 1.03882057761…, attained at n = 113. This agrees with "maximum at
  x = 113". It is a check of a finite range, not a proof.

## Sentences of the text that rest on this source

- §11: "An alternative is ψ(x) < 1.03883x (Rosser and Schoenfeld, Illinois J. Math. 6 (1962), 64–94,
  Theorem 12; *not opened*, quoted by van der Poorten, p. 198), which gives dₙ < 2.83ⁿ."
  - The bound, the theorem number, the range (all x > 0) and the consequence dₙ < 2.83ⁿ are supported
    (p. 71).
  - "not opened" is now out of date: p. 71 was opened, from a scan.
  - "quoted by van der Poorten, p. 198" is inaccurate as worded. Van der Poorten's footnote 5
    (p. 198) gives the same bound but cites the 1975 Rosser–Schoenfeld paper in Math. Comp. 29,
    243–269 (see `known-proofs.md` and `hanson-1972.md`), not the 1962 paper.
