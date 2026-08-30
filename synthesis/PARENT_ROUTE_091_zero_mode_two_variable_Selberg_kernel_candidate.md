# Parent Route 091 — Route088 zero modes form a two-variable Selberg kernel with exact Goldbach singular-series residue

Date: 2026-08-29

Status: **hostile-certified by G170 and G171, with a shell-vs-cumulative bookkeeping correction.** The exact two-variable Perron kernel has residue \(\mathfrak S(N)\) and the complete cumulative zero mode is \(\mathfrak S(N)N+O_A(N/\log^A N)\). However complete smooth high-high shells have no cumulative Perron poles and their zero modes are themselves \(O_A(N/\log^A N)\). Thus the certified Route088 root shells are removable as whole boxes; the unique Goldbach major belongs to the completed cumulative partition and must not be double-counted against Route085. No Goldbach closure.

## 1. Exact cumulative zero-mode kernel

For positive real `X,Y`, define
\[
K_N(X,Y)
:=
\sum_{\substack{a\le X,\ c\le Y\\(a,c)\mid N}}
\frac{\mu(a)\mu(c)}{[a,c]}
\log\frac Xa\log\frac Yc.
\tag{1.1}
\]
Because
\[
\frac{(a,c)}{ac}=\frac1{[a,c]},
\]
this is exactly the arithmetic coefficient produced by the Route088 Poisson zero mode after changing from the dense variable `d` to the product coordinate `y=cd`.

Indeed, for fixed `a,c`, with `g=(a,c)` and `g|N`, the zero mode is
\[
\frac ga\int
\log\frac{N-cd}{a}\log d\,dd.
\]
Put `y=cd`; then `dd=dy/c`, so
\[
\frac ga\,dd=\frac g{ac}\,dy=\frac{dy}{[a,c]}.
\]
The positivity constraints `b=(N-y)/a>=1`, `d=y/c>=1` give `a<=N-y`, `c<=y`. Thus, before separating the discrete `d=1` atom / sharp endpoints,
\[
\boxed{
M_0^{\rm full}(N)
=
\int_0^N K_N(N-y,y)\,dy
}
\tag{1.2}
\]
for the complete continuous zero-mode normalization. A smooth partition of unity yields the corresponding weighted version exactly.

Equation (1.2) is a main-term identity, not an estimate.

## 2. Double Dirichlet series

The two logarithmic cutoff factors have Perron/Mellin representation with `1/s^2` and `1/t^2`. The relevant Dirichlet series is
\[
F_N(s,t)
:=
\sum_{\substack{a,c\ge1\\(a,c)\mid N}}
\frac{\mu(a)\mu(c)}{[a,c]a^s c^t}.
\tag{2.1}
\]
The Möbius support makes each local exponent `0` or `1`.

### `p not| N`

The state `(p|a,p|c)` is forbidden by `(a,c)|N`. Therefore
\[
F_{N,p}(s,t)
=1-p^{-1-s}-p^{-1-t}.
\tag{2.2}
\]

### `p|N`

All four squarefree local states are allowed. The double-divisible state has `[p,p]=p` and sign `mu(p)^2=1`, so
\[
F_{N,p}(s,t)
=1-p^{-1-s}-p^{-1-t}+p^{-1-s-t}.
\tag{2.3}
\]

Factor
\[
F_N(s,t)
=\zeta(1+s)^{-1}\zeta(1+t)^{-1}H_N(s,t).
\tag{2.4}
\]
For `p not|N`,
\[
H_{N,p}(s,t)
=\frac{1-p^{-1-s}-p^{-1-t}}
{(1-p^{-1-s})(1-p^{-1-t})};
\tag{2.5}
\]
for `p|N`,
\[
H_{N,p}(s,t)
=\frac{1-p^{-1-s}-p^{-1-t}+p^{-1-s-t}}
{(1-p^{-1-s})(1-p^{-1-t})}.
\tag{2.6}
\]
Away from the finitely many target primes, the local correction is `1+O(p^{-2+O(|s|+|t|)})`, so `H_N` is analytic in a fixed neighborhood of `(0,0)` after the standard target-prime poly-loglog bookkeeping.

## 3. Exact residue constant

At the origin, for `p not|N`,
\[
H_{N,p}(0,0)
=\frac{1-2/p}{(1-1/p)^2}
=1-\frac1{(p-1)^2}.
\tag{3.1}
\]
For `p|N`,
\[
H_{N,p}(0,0)
=\frac{1-1/p}{(1-1/p)^2}
=\frac p{p-1}.
\tag{3.2}
\]
Since `N` is even, the `p=2` factor is `2`. Relative to the generic odd-prime factor, changing an odd `p|N` multiplies by
\[
\frac{p/(p-1)}{p(p-2)/(p-1)^2}
=\frac{p-1}{p-2}.
\tag{3.3}
\]
Hence exactly
\[
\boxed{
H_N(0,0)
=2\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
\prod_{\substack{p|N\\p>2}}\frac{p-1}{p-2}
=\mathfrak S(N).
}
\tag{3.4}
\]
This is the standard binary Goldbach singular series.

## 4. Double residue mechanism

Near `(0,0)`,
\[
\zeta(1+s)^{-1}=s+O(s^2),
\qquad
\zeta(1+t)^{-1}=t+O(t^2),
\]
so
\[
F_N(s,t)=st\,\mathfrak S(N)+O(|s|^2|t|+|s||t|^2)
\tag{4.1}
\]
with target-dependent derivatives controlled by the same finite-prime-product technology used repeatedly in G106/G154.

The double Perron representation is formally
\[
K_N(X,Y)
=\frac1{(2\pi i)^2}
\int\!\!\int
F_N(s,t)\frac{X^sY^t}{s^2t^2}\,ds\,dt.
\tag{4.2}
\]
Therefore the double residue at `(0,0)` is exactly
\[
\boxed{\mathfrak S(N).}
\tag{4.3}
\]
The parent candidate analytic statement is that uniformly for `log X,log Y asy log N`,
\[
\boxed{
K_N(X,Y)=\mathfrak S(N)+O_A((\log N)^{-A})
}
\tag{4.4}
\]
for every fixed `A`, and likewise for the smooth weighted/Mellin variants needed by Route088.

This should follow by shifting the two contours through standard zero-free rectangles one at a time, using the analytic `H_N(s,t)` bounds; but G170/G171 must verify all truncation and mixed-derivative terms rather than importing a one-variable lemma mechanically.

## 5. Archimedean main

If (4.4) holds on a fixed-share interior `epsilon N<=y<=(1-epsilon)N`, then
\[
\int_{\epsilon N}^{(1-\epsilon)N}K_N(N-y,y)\,dy
=\mathfrak S(N)(1-2\epsilon)N
+O_A(NL^{-A}).
\tag{5.1}
\]
A complete smooth partition of the `y` interval should sum its archimedean masses to `N`, while the small endpoint collars are handled by the exact boundary / low-factor infrastructure. Thus the predicted complete zero-mode main is
\[
\boxed{\mathfrak S(N)N.}
\tag{5.2}
\]
matching the ordinary Goldbach major in Route085/G151.

The statement is deliberately not yet promoted because:

- `d=1` is a discrete exceptional atom in Route086 and not part of a macroscopic `log d` smooth box;
- additive endpoints can violate the fixed-share BC conductor even though their zero mode may still be evaluable;
- a partial set of factor boxes has only a partial archimedean main and may not be deleted independently unless its partition weight is tracked exactly;
- the smooth weighted version of (4.4) and all mixed contour errors need an explicit proof.

## 6. Relation to older project material

G21 already records the exact CRT expansion
\[
r_\Lambda(N)
=\sum_{a,c}\mu(a)\mu(c)\log a\log c\,C_N(a,c),
\]
where solvability is `(a,c)|N` and the density is `N/[a,c]`. Route091 is the continuous/log-quotient version naturally generated by the symmetric convolution and Poisson zero mode.

G28 records the same lcm kernel in Selberg/GPY quadratic weights. The present point is not that a positive Selberg weight solves parity; it is that the **signed local zero mode** produced by Route088 has exactly the classical two-point Selberg correlation Euler product, whose residue is the known Goldbach singular series.

Thus Route091 does not break parity by itself. Its role is bookkeeping: it may certify that Route088's newly controlled off-zero root boxes carry exactly the correct piece of the already-known global major rather than an untracked new main.

## 7. Consequence if G170/G171 pass

If the two-variable contour and partition bookkeeping are certified, Route088 can be upgraded from

> “root boxes have small off-zero discrepancy but retained unknown local mains”

to

> “root boxes have explicitly singular-series-weighted local mains plus a fixed-power off-zero error, and the complete partition of those mains recombines into the unique Route085 ordinary-Goldbach major.”

The remaining analytic obstruction would then genuinely move to the uncovered transition/endpoints/high-high off-diagonal plus the `d=1` centered atom, rather than hidden main-term ambiguity.

Goldbach remains open.
