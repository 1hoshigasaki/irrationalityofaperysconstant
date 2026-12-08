# Blanco Gómez, three Zenodo notes on Apéry numbers (Oct–Nov 2026)

All by Roberto Blanco Gómez (independent researcher), Zenodo, opened via the Zenodo API
(metadata + PDFs). Linked from OEIS A005259 (comments of Oct 19 and Oct 28, 2026).

1. *Cubic sums of Apéry numbers and a conjecture of Z.-W. Sun: the whole tower from Apéry's
   recurrence*, Zenodo 10.5281/zenodo.23519883 (2026-10-21). OPENED (PDF). Theorem 3, eq. (5),
   "(Beukers [2]; Coster [6]). Let p ≥ 5 be a prime and m, r ≥ 1. Then A_{mp^r} ≡ A_{mp^{r−1}}
   (mod p^{3r}) and A_{mp^r−1} ≡ A_{mp^{r−1}−1} (mod p^{3r})"; the first "conjectured in [CCC] and
   proved for r = 1 by Gessel and Mimura, was proved in general by Coster". Uses both to get
   A_{pn} − A_{pn−1} ≡ A_n − A_{n−1} (mod p^{3(1+v_p(n))}) — i.e. the pair (u_{n−1}, u_n) at n = pm is
   congruent to the pair at m: the homogeneous half of (T) in vector form. Nothing on vₙ.
2. *Apéry numbers at mp^r: a proof of two conjectures of Z.-H. Sun*, 10.5281/zenodo.23463827
   (2026-10-19), metadata read: next p-adic digits of A(mp^r) − A(mp^{r−1}). Integers only.
3. *p-adic analyticity of the Apéry, Franel and Domb numbers along the towers mp^r*,
   10.5281/zenodo.23928953 (2026-11-03, v2). OPENED (PDF, §1, §6.4–6.5 read). Theorem B: "Frobenius
   structure" V(py) = Θ(y)V(y) for the moment vector V = (A₀, A₁, A₂) (moments in the summation
   variable k), Θ(0) = [[1,0,p³I₂],[0,p,0],[0,0,p³]], det Θ = p⁴; Cor. 6.9: V(y+1) = R(y)V(y) and
   "Θ(y) = P(py)Θ₀P(y)⁻¹" with P(y) = R(y−1)⋯R(0) ∈ SL₃(Q). p. 4: Apéry's second solution b(n) and the
   Casoratian A(n−1)b(n) − A(n)b(n−1) = 6/n³ are mentioned as the model; Remark 6.7: "The functional ℓ_V
   is a transversal analogue of Apéry's second solution b(n)". **No congruence for b(n).** Closest in
   spirit to (T) (a Frobenius matrix intertwined with the one-step transfer matrix, Casoratian giving
   the determinant), but on a 3-dim module of moments of the integer sequence, in the summation
   direction, with eigenvalues 1, p, p³.
   It cites H. Zheng, arXiv:2609.23355 (opened, abstract + grep): a "cancelled digit-transfer operator"
   in the summation variable for a two-step supercongruence of an integer Apéry-like sequence; no
   second solution.
