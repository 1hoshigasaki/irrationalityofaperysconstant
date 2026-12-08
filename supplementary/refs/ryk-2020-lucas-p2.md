# Rowland–Yassawi–Krattenthaler, "Lucas congruences for the Apéry numbers modulo p^2"

Citation: Eric Rowland, Reem Yassawi, Christian Krattenthaler, *Lucas congruences for the Apéry numbers
modulo p^2*, Integers 21 (2021) A20 (as listed on Krattenthaler's page; not verified here);
arXiv:2005.04801. Opened (arXiv PDF).

Content: Taylor coefficients of the Apéry function A(x) = Σ C(x,k)^2C(x+k,k)^2 are Z-combinations of
MZVs (Theorem 1, p. 2: a2 = ζ(2), a3 = 2ζ(3), ...); A(pn) ≡ A(n), A(pn+p−1) ≡ A(n) mod p^3; digit sets
for Lucas mod p^2. Theorem 8 (p. 10): "The denominator of A'(d) is not divisible by p. Moreover, for all
n ∈ Z, A(d+pn) ≡ (A(d) + pnA'(d))A(n) mod p^2." Proof (p. 10): substitute d+pn into the recurrence,
compare with the differentiated recurrence, induct on d using r_0(d) = d^3 ≢ 0 mod p — the standard
"recurrence method" (Gessel's).

Overlap with the v_n congruence: method only. The rational companion here is A'(n) (derivative, log
solution), not v_n. A proof of p^3 v_{ap+b} ≡ u_b v_a by the same recurrence substitution is plausible
(the recurrence at n = ap+b has leading coefficient (ap+b+1)^3, which vanishes mod p at b = p−1 — the
place where a carry into the next digit has to be handled), so the result would be "a known method
applied to the second solution".
