# Parent Route 087 — fixed-small-factor Möbius–Möbius diagnostic inside the symmetric coordinate

Date: 2026-08-29

Status: **exact diagnostic / cellwise no-go warning; not a theorem that the isolated slice is large. Route086 audits pending.**

Route086 gives the exact global coordinate
\[
T_N=r_\Lambda(N)+\mathfrak S(N)C_\mu(N)
=\sum_{ab+cd=N}\mu(a)\mu(c)\log b\,G_N(d),
\]
where `G_N(1)=mathfrak S(N)` and `G_N(d)=log d` for `d>1`.

For every even `N` divisible by `2`, the literal subpacket `b=d=2` is
\[
\boxed{
T_{2,2}(N)
=(\log2)^2
\sum_{a+c=N/2}\mu(a)\mu(c).
}
\tag{1}
]
This is an exact fixed-target additive Möbius–Möbius convolution. There is no quotient-prime selector, no semiprime modulus, and no root-endpoint large-sieve issue left.

The point of (1) is diagnostic. Current complete-Möbius Davenport bounds give arbitrary fixed logarithmic savings for each one-variable Fourier polynomial, but a separated `L^infty x L^1` or `L^2 x L^2` insertion does not provide pointwise `o(N/log N)` for the convolution. Known Chowla/Möbius-correlation results commonly average shifts/targets or use logarithmic averaging and therefore cannot automatically be applied to the prescribed target `N/2`.

Consequently any Route086 architecture that first localizes `b,d` and then requires every localized box to be `o(N/log N)` has already reduced to an unproved pointwise Möbius binary-correlation statement on the fixed-small-factor box.

This does **not** prove that `T_{2,2}(N)` is large, or that it cannot cancel against other `b,d` sectors. Route075/076/083/085 already warn that sectorwise estimates can be strictly stronger than the true coupled requirement. The proper inference is:

> The only plausible value of Route086 is a theorem that keeps sufficiently broad `b,d` families coupled until after an analytic step. It cannot be sold as a route that makes every four-variable factor cell easy.

A hostile audit should therefore test whether published shifted-convolution theorems naturally sum over the relevant `b,d` families before Cauchy, or whether they effectively isolate a coefficient sequence and recreate this binary Möbius obstacle.

Goldbach remains open.
