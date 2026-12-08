#!/usr/bin/env python3
"""Floating-point companion to Rivoal, Acta Arith. 103 (2002), Section 3, for general even a.

Rivoal's proof of his Lemme 5 is written for a = 20.  Its inputs that depend on a are numerical:
  w(z)  = (a+3) z log z - (a+3)(z+1) log(z+1) + 3(1-z) log(1-z) + 3(z+2) log(z+2) + i pi z,
  w'(z) = (a+3) log z - (a+3) log(z+1) + 3 log(z+2) - 3 log(1-z) + i pi,
  (1) w' has one zero z0 = x0 + i y0 with 0 < Re z0 < 1;  w''(z0) = |w''(z0)| e^{i alpha0} != 0;
  (2) cos(alpha0 + 2 theta) < 0 for theta = +-pi/2;
  (3) on the line Re z = x0, f(y) = d/dy Re w(x0+iy) vanishes only at y = y0 (admissibility);
  (4) v0 = Im w(z0) is not an integer multiple of pi.
Then limsup |S_n(1)|^(1/n) = exp(Re w(z0)).

This script recomputes (1)-(4) for a = 20 (to compare with the numbers printed by Rivoal) and for
a = 18, 16, and compares exp(Re w(z0)) with |S_{n,a}(1)|^(1/n) computed directly from the series.
Everything here is floating point (mpmath, 50 digits); it is evidence, not a proof.
"""
import mpmath as mp

mp.mp.dps = 50


def w(z, a):
    return ((a + 3) * z * mp.log(z) - (a + 3) * (z + 1) * mp.log(z + 1)
            + 3 * (1 - z) * mp.log(1 - z) + 3 * (z + 2) * mp.log(z + 2) + 1j * mp.pi * z)


def w1(z, a):
    return (a + 3) * mp.log(z) - (a + 3) * mp.log(z + 1) + 3 * mp.log(z + 2) - 3 * mp.log(1 - z) + 1j * mp.pi


def w2(z, a):
    return (a + 3) / z - (a + 3) / (z + 1) + 3 / (z + 2) + 3 / (1 - z)


def f(y, x0, a):
    """d/dy Re w(x0 + i y) = -Im w'(x0 + i y)."""
    return -mp.im(w1(mp.mpc(x0, y), a))


def zeros_in_strip(a):
    """Zeros of w' with 0 < Re z < 1, found from a grid of starting points."""
    found = []
    for xs in [mp.mpf(k) / 20 for k in range(1, 20)] + [mp.mpf("0.99"), mp.mpf("0.999")]:
        for ys in [mp.mpf(k) / 10 for k in range(-20, 21)] + [mp.mpf("-0.01"), mp.mpf("0.01")]:
            try:
                z = mp.findroot(lambda t: w1(t, a), mp.mpc(xs, ys), tol=1e-35)
            except (ValueError, ZeroDivisionError):
                continue
            if 0 < mp.re(z) < 1 and abs(w1(z, a)) < 1e-30 and all(abs(z - u) > 1e-20 for u in found):
                found.append(z)
    return found


def S_direct(n, a):
    """S_{n,a}(1) = n!^(a-6) sum_{k>n} (1/2) R''(k), R = (k+n/2)(k-n)_n^3 (k+n+1)_n^3/(k)_{n+1}^a."""
    lognf = (a - 6) * mp.loggamma(n + 1)
    S = mp.mpf(0)
    k = n + 1
    big = mp.mpf(0)
    while True:
        t = mp.mpf(k)
        logR = lognf + mp.log(t + mp.mpf(n) / 2)
        L1 = 1 / (t + mp.mpf(n) / 2)
        L2 = -1 / (t + mp.mpf(n) / 2) ** 2
        for i in range(1, n + 1):
            for u in (t - i, t + n + i):
                logR += 3 * mp.log(u)
                L1 += 3 / u
                L2 -= 3 / u ** 2
        for i in range(n + 1):
            u = t + i
            logR -= a * mp.log(u)
            L1 -= a / u
            L2 += a / u ** 2
        term = mp.exp(logR) * (L1 ** 2 + L2) / 2
        S += term
        big = max(big, abs(term))
        if k > 3 * n + 20 and abs(term) < big * mp.mpf(10) ** (-45):
            break
        k += 1
    return S


def main():
    for a in (20, 18, 16):
        print(f"===== a = {a} =====")
        zs = zeros_in_strip(a)
        print("zeros of w' found in 0 < Re z < 1:", [mp.nstr(z, 12) for z in zs])
        z0 = zs[0]
        x0, y0 = mp.re(z0), mp.im(z0)
        w0 = w(z0, a)
        s2 = w2(z0, a)
        alpha0 = mp.arg(s2)
        print("z0      =", mp.nstr(z0, 13))
        print("w(z0)   =", mp.nstr(w0, 13))
        print("w''(z0) =", mp.nstr(abs(s2), 13), "* exp(i *", mp.nstr(alpha0, 13), ")")
        print("cos(alpha0 + 2 theta), theta = +-pi/2:", mp.nstr(mp.cos(alpha0 + mp.pi), 8))
        print("Im w(z0) / pi =", mp.nstr(mp.im(w0) / mp.pi, 13))
        # admissibility: sign changes of f on the line Re z = x0
        ys = ([mp.mpf(k) / 10 for k in range(-2000, -20)] + [mp.mpf(k) / 2000 for k in range(-4000, 4001)]
              + [mp.mpf(k) / 10 for k in range(21, 2001)])
        changes = []
        prev = f(ys[0], x0, a)
        for y in ys[1:]:
            cur = f(y, x0, a)
            if (prev > 0) != (cur > 0):
                changes.append(y)
            prev = cur
        print("f(-200), f(200) =", mp.nstr(f(-200, x0, a), 8), mp.nstr(f(200, x0, a), 8),
              " (limits 2 pi and -4 pi)")
        print("sign changes of f on Re z = x0 (|y| <= 2: step 1/2000; 2 < |y| <= 200: step 1/10):",
              [mp.nstr(y, 6) for y in changes], " y0 =", mp.nstr(y0, 8))
        # maximum of Re w on the line
        mx = max(mp.re(w(mp.mpc(x0, y), a)) for y in ys)
        print("max of Re w on the grid of the line:", mp.nstr(mx, 12), " Re w(z0) =", mp.nstr(mp.re(w0), 12))
        print(f"Re w(z0) + {a + 2} (trivial denominators d_n^{a + 2}) =", mp.nstr(mp.re(w0) + a + 2, 8))
        print(f"Re w(z0) + {a + 1} (one power saved)              =", mp.nstr(mp.re(w0) + a + 1, 8))
        print("direct series:  n, S_n(1), log|S_n(1)|/n, and the prediction")
        print("   Re w(z0) - (a/2 + 3/2) log(n)/n   [our count of the powers of n in Stirling's formula;")
        print("   the arXiv version of Rivoal's Lemme 5 prints n^(11/2) for a = 20; a power of n does not")
        print("   change the limit of the n-th root]")
        for n in (10, 20, 40, 60, 80, 100, 120, 140, 160):
            S = S_direct(n, a)
            pred = mp.re(w0) - (mp.mpf(a) / 2 + mp.mpf(3) / 2) * mp.log(n) / n
            print(f"   {n:4d}  {mp.nstr(S, 8):>18}  {mp.nstr(mp.log(abs(S)) / n, 9):>12}  {mp.nstr(pred, 9):>12}",
                  flush=True)


if __name__ == "__main__":
    main()
