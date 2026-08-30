# G453 RESULT — signed conductor-lift corridor beyond the Route183 residual square root

Date: 2026-08-30
Status: **POSITIVE NORMALIZED H4 DELETION + SHARP NEXT BARRIER. Goldbach OPEN.**
Blindness: completed without reading unfinished `outputs/G443` or any G434 scratch.

## Starting point

Only hostile-certified Route183 was used. Its normalized H4 core is
\[
Ek+A_0nJu=C,
\qquad
X\asymp V/(HJ),\quad Y\asymp N/(gAV),\quad XY\asymp N/(gAHJ),
\]
with retained sign
\[
\mu(E)\mu(n)\mu(u)
\]
(up to fixed outer signs, and with `mu(u)` only where the packet carries it). Route183 leaves live
\[
E>\max\{X,Y^{1/2}L^{-C_0}\},\qquad L=\log N.
\]

## Exact conductor identity

Since `mu(E)` forces `E` squarefree, write `E=rs`, where `r` is the primitive conductor of a character modulo `E` and `s=E/r` is its lift quotient. Then
\[
\mu(E)=\mu(r)\mu(s),
\]
and a lifted character is
\[
\chi(m)=\chi^*(m)1_{(m,s)=1}.
\]
Because the Route183 residue is reduced, the target phase depends only on `chi*`, not on `s`. Thus the imprimitive repetitions carry a genuine surviving sign `mu(s)`.

For a dyadic conductor block `r~Q`, fixed lift `s`, the Bombieri–Davenport / Montgomery–Vaughan primitive character large sieve gives
\[
B(Q)
\ll L^{C_1}\frac{\sqrt{XY(Q^2+X)(Q^2+Y)}}{Q},
\]
hence
\[
\boxed{
\frac{B(Q)}{XY}
\ll L^{C_1}
\left(\frac1Q+\frac1{\sqrt X}+\frac1{\sqrt Y}+\frac{Q}{\sqrt{XY}}\right).}
\tag{1}
\]
Also `sum_{s~S}1/phi(s)<<1`.

## New positive theorem

For small conductors `r<=L^D`, interchange the lift sum first. It becomes a smooth weighted sum
\[
\sum_{\substack{s\sim S\\(s,M)=1}}\frac{\mu(s)}{\varphi(s)}F(s/S).
\]
Its Dirichlet series factors as
\[
\prod_{p\nmid M}\left(1-\frac{p^{-z}}{p-1}\right)
=\zeta(1+z)^{-1}G_M(z),
\]
with `G_M` uniformly polylogarithmic for `M<=N^{O(1)}`. The Vinogradov–Korobov zero-free region therefore gives arbitrary log saving whenever
\[
S\ge \exp((\log\log N)^2).
\]
This kills every `r<=L^D` lift family.

For `Q>=L^D`, discard lift signs and use (1). Choosing `D` sufficiently large gives the following normalized theorem:

\[
\boxed{
\mathcal C(R;X,Y)\ll_A XYL^{-A}}
\]
for every `A`, provided
\[
\boxed{
X,Y\ge L^{2D},\qquad
R\le\sqrt{XY}L^{-D},\qquad
R/L^D\ge\exp((\log L)^2).}
\tag{2}
\]

Intersecting (2) with Route183 yields a **new beyond-residual-square-root deletion**
\[
\boxed{
\max\{X,Y^{1/2}L^{-C_0}\}<E=R
\le \sqrt{XY}L^{-D}.}
\tag{3}
\]
All additional losses are logarithmic, so Route183's existing outer restoration `XY~N/(gAHJ)` transfers the arbitrary-log core saving to the corresponding H4 packet.

On fixed-power scales
\[
X=N^x,\quad Y=N^y,\quad E=N^\rho,
\]
(3) is
\[
\boxed{\max\{x,y/2\}<\rho<(x+y)/2.}
\tag{4}
\]
This interval is nonempty exactly when `0<x<y`; its width is `x/2` if `x<=y/2`, and `(y-x)/2` if `y/2<x<y`. Thus the signed-conductor method genuinely enters the Route183 live side whenever the normalized H4 block has fixed-power short-long separation `X<Y`.

**Scope guard:** Route183 does not restate every older H4 occupancy inequality. The parent should intersect (3)/(4) with any additional inherited occupancy guards before drawing a global polygon.

## Exact next obstruction

The architecture stops at `E~sqrt(XY)`. The primitive sector `s=1` is
\[
\mathcal P(R)=
\sum_{r\sim R}\frac{\mu(r)}{\varphi(r)}
\sum_{\chi\bmod r}^{*}\chi(\bar a)U_r(\chi)N_r(\chi).
\]
The same primitive large sieve gives, in the live large-`R` range,
\[
\boxed{|\mathcal P(R)|\ll L^{O(1)}R\sqrt{XY}.}
\]
Therefore for `R>sqrt(XY)` the missing factor is exactly
\[
\boxed{R/\sqrt{XY}.}
\]
The lift sign cannot help here because `s=1`.

A further extension requires a genuinely new signed varying-modulus theorem, equivalently
\[
\boxed{
\sum_{r\sim R}\frac{\mu(r)}{\varphi(r)}
\sum_{\chi\bmod r}^{*}\chi(\bar a)U_r(\chi)N_r(\chi)
\ll_A XYL^{-A},}
\]
or the direct two-Mobius product-congruence form
\[
\boxed{
\sum_{r\sim R}\mu(r)
\sum_{u\sim X}\alpha_u
\sum_{n\sim Y}\mu(n)\beta_n
W(r,n,u)1_{nu\equiv a\ (r)}
\ll_A XYL^{-A}.}
\]
At exponent `rho>(x+y)/2`, it must save `N^{rho-(x+y)/2}` beyond generic large-sieve energy.

## Primary sources

- E. Bombieri and H. Davenport, *On the Large Sieve Method* (1969), DOI `10.1007/978-1-4615-4819-5_1`.
- H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134, DOI `10.1112/S0025579300004708`.
- J. Friedlander and H. Iwaniec, *On the Bombieri–Davenport large sieve inequalities*, Rend. Lincei Mat. Appl. 36 (2025), 485–499, DOI `10.4171/RLM/1079`.
- I. M. Vinogradov, *A new estimate of the function zeta(1+it)*, Izv. Akad. Nauk SSSR Ser. Mat. 22 (1958), 161–164.
- N. M. Korobov, *On zeros of the zeta(s) function*, Dokl. Akad. Nauk SSSR 118 (1958), 431–432; and *Estimates of trigonometric sums and their applications*, Uspekhi Mat. Nauk 13:4(82) (1958), 185–192.

No Lean/lake. No push. Goldbach remains OPEN.
