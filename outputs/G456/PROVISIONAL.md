# G456 PROVISIONAL — blind conductor-lift derivation before G443/G453/Routes192/195

Date: 2026-08-30
Status: blind provisional; Goldbach OPEN.

## Blindness fence

Before this file was frozen I read only:
- `tasks/G456.md` and `00_RESEARCH_PROTOCOL.md`;
- `synthesis/PARENT_ROUTE_171_hostile_certified_H4_reduced_E_collar.md`;
- `synthesis/PARENT_ROUTE_183_hostile_certified_H4_residual_n_full_pre_sqrt_map.md`;
- primary Montgomery–Vaughan large-sieve material;
- primary Ford zero-free-region material for `zeta(s)`.

I did **not** read `outputs/G443`, `outputs/G453`, `synthesis/PARENT_ROUTE_192*`, or `synthesis/PARENT_ROUTE_195*` before freezing this provisional.

## 1. Normalized H4 packet

Route183 gives
\[
Ek+A_0nJu=C,
\qquad
X\asymp V/(HJ),
\qquad
Y\asymp N/(gAV),
\qquad
XY\asymp N/(gAHJ),
\]
with exact sign factorization containing
\[
\mu(E)\mu(n)\mu(u),
\]
and the reduced congruence
\[
nu\equiv a\pmod E,
\qquad (a,E)=1,
\]
after absorbing the fixed invertible factors `A_0J`. The remaining finite-prime exclusions are absorbed into a fixed outer integer `B=N^{O(1)}`.

The local theorem-facing object is therefore a smooth dyadic `E`-family of the shape
\[
\mathcal C_Z
=
\sum_{E\asymp Z}\mu(E)w_E
\sum_{u\asymp X}\mu(u)w_u
\sum_{n\asymp Y}\mu(n)w_n
1_{nu\equiv a\ (E)}1_{(nu,B)=1},
\]
with `E` squarefree on nonzero sign support and bounded smooth/tensor weights inherited from the H4 packet.

## 2. Exact character decomposition and conductor lift

Since the congruence is reduced,
\[
1_{nu\equiv a\ (E)}
=
\frac1{\phi(E)}\sum_{\chi\bmod E}\overline\chi(a)\chi(n)\chi(u).
\]
Write the conductor of `chi` as `r`, and
\[
E=rs,\qquad (r,s)=1.
\]
Because `E` is squarefree, every character modulo `E` is induced uniquely from a primitive `chi* (mod r)`, with
\[
\chi(m)=\chi^*(m)1_{(m,s)=1}.
\]
Also
\[
\frac{\mu(E)}{\phi(E)}
=
\frac{\mu(r)}{\phi(r)}\frac{\mu(s)}{\phi(s)}.
\]
The phase `\bar\chi(a)` reduces to `\bar\chi^*(a mod r)` and is independent of the lift `s`.

Thus the decisive imprimitive family is genuinely weighted by the signed lift factor
\[
\boxed{\mu(s)/\phi(s)}.
\]
There is no factor equal to the number of lifts.

## 3. Primitive large-sieve normalization

The primary primitive-character large sieve has the normalization
\[
\sum_{r\le R}\frac r{\phi(r)}\sum_{\chi\bmod r}^{*}
\left|\sum_{m\sim L}a_m\chi(m)\right|^2
\ll (L+R^2)\sum_{m\sim L}|a_m|^2.
\]
For a dyadic conductor block `r~R`, our coefficient is `1/phi(r)`, hence exactly one factor `1/R` converts it to the source weight `r/phi(r)`.

For each fixed lift `s`, Cauchy plus the primitive large sieve therefore gives
\[
\sum_{r\asymp R}\frac1{\phi(r)}\sum_{\chi}^{*}|U_{\chi,s}N_{\chi,s}|
\ll
\frac{\sqrt{XY(X+R^2)(Y+R^2)}}{R}N^{o(1)}.
\tag{P1}
\]
The coprimality factors `1_{(u,s)=1}`, `1_{(n,s)=1}` only reduce the `L^2` norms.

The lift family may now be restored absolutely because on a dyadic interval
\[
\sum_{s\asymp S}\frac{\mu^2(s)}{\phi(s)}=N^{o(1)}.
\]
Hence (P1) remains the correct large-conductor block after all lifts are restored.

Relative to the natural local size `XY`,
\[
\frac{(P1)}{XY}
\ll N^{o(1)}
\left(
\frac1R+\frac1{\sqrt X}+\frac1{\sqrt Y}+\frac R{\sqrt{XY}}
\right).
\tag{P2}
\]
Therefore every fixed final logarithmic saving follows uniformly on medium/large conductor blocks whenever
\[
R\ge (\log N)^{C_1},
\quad X,Y\ge (\log N)^{C_2},
\quad
R\le \sqrt{XY}(\log N)^{-C_3}.
\tag{P3}
\]
This identifies the **joint square root** `sqrt(XY)` as the true large-sieve ceiling. The factor `1/R` is essential; omitting the source weight `r/phi(r)` would give the wrong normalization.

## 4. Small conductor blocks: exact `mu(s)/phi(s)` Dirichlet series

For `r` below a sufficiently large power of `log N`, do not estimate the lifts absolutely. Interchange the `s`-sum with `u,n`. For fixed `r,u,n` and fixed outer finite-prime factor `B`, the lift sum is a smooth dyadic version of
\[
A_K(S)=\sum_{s\asymp S\atop(s,K)=1}\frac{\mu(s)}{\phi(s)}W(s/S),
\qquad K=runB.
\]
Its exact Dirichlet series is
\[
F_K(z)
=
\sum_{(s,K)=1}\frac{\mu(s)}{\phi(s)s^z}
=
\prod_{p\nmid K}
\left(1-\frac{p^{-z}}{p-1}\right).
\tag{P4}
\]
Factoring the zeta function,
\[
\boxed{F_K(z)=\zeta(1+z)^{-1}H_K(z)},
\tag{P5}
\]
where
\[
H_K(z)=
\prod_{p\nmid K}
\frac{1-p^{-z}/(p-1)}{1-p^{-1-z}}
\prod_{p\mid K}(1-p^{-1-z})^{-1}.
\tag{P6}
\]
For `Re z` in the small zero-free strip used below, the first Euler product is absolutely convergent after its `1/p` term is removed by `zeta(1+z)^{-1}`; the primes dividing `K` cost at most polylogarithmic/subpower Euler mass uniformly for `K=N^{O(1)}`. The prime `2` causes no pole: if `2\nmid K`, its numerator merely gives an additional zero at `z=0`; if `2|K`, its missing factor is absorbed into the finite Euler product.

Ford's primary zero-free region for `zeta` gives in particular a de-la-Vallee-Poussin strip
\[
\zeta(1+z)\ne0
\quad\text{for}\quad
\Re z\ge -c/\log(|\Im z|+3)
\]
(with a stronger Vinogradov–Korobov region available). Mellin inversion and the usual truncated contour shift therefore yield, uniformly in `K=N^{O(1)}`,
\[
\boxed{
A_K(S)\ll_A (\log N)^{-A}
}
\tag{P7}
\]
provided
\[
\boxed{
S\ge \exp(C_A(\log\log(3N))^2).
}
\tag{P8}
\]
The exponent `2` in the lower threshold is exactly the one obtained by taking a classical zero-free shift and demanding arbitrary powers of `log N`; the stronger VK strip only improves it.

Thus all primitive conductors
\[
r\le(\log N)^{C_1}
\]
are harmless whenever the lift length `S=Z/r` satisfies (P8). The primitive character count contributes only powers of `log N` in this range.

## 5. Exact new corridor and lower-length conditions

Route183 already deletes the residual-square-root range
\[
E\le Y^{1/2}(\log N)^{-C}.
\]
Consider the new corridor above it. Since `Z~E` and small conductors have `r<=log^{C_1}N`, the lift length there obeys
\[
S=Z/r\gg \frac{\sqrt Y}{(\log N)^{O(1)}}.
\]
Therefore the small-conductor argument (P7) is available throughout the new corridor once
\[
\boxed{
Y\ge \exp(C_A(\log\log(3N))^2).
}
\tag{P9}
\]

For the medium/large conductor argument (P2), arbitrary-log saving also requires the short side not be too short. A sharp sufficient condition is
\[
\boxed{X\ge(\log N)^{C_A},}
\tag{P10}
\]
with (P9) already much stronger than the analogous requirement on `Y`. A convenient symmetric sufficient condition is
\[
\min(X,Y)\ge\exp(C_A(\log\log(3N))^2).
\]

Under (P9)--(P10), the blind derivation gives the fixed-margin conductor-lift corridor
\[
\boxed{
Y^{1/2}(\log N)^{-C_0}
< E
\le
(XY)^{1/2}(\log N)^{-C_A},
}
\tag{P11}
\]
with arbitrary final logarithmic saving. Combined with Route183 below the lower endpoint, this yields the unified deletion
\[
\boxed{
E\le (XY)^{1/2}(\log N)^{-C_A}
}
\]
for these sufficiently long `X,Y` packets.

In physical H4 variables,
\[
\boxed{
(XY)^{1/2}
\asymp
\left(\frac{N}{gAHJ}\right)^{1/2}.
}
\tag{P12}
\]
So this is genuinely a joint-square-root extension, larger than the Route183 residual root `sqrt Y` by the factor `sqrt X`.

## 6. Full H4 restoration

Both conductor regimes sum the complete `E` family internally:
- small conductors sum the signed lift `s` inside (P7);
- medium/large conductors sum primitive conductors with the source large sieve and restore lifts with `sum 1/phi(s)=N^{o(1)}`.

Therefore there is **no extra `#E`, `#r`, or `#s` restoration factor** after the local estimate. The local normalized mass is
\[
XY\asymp N/(gAHJ).
\]
The remaining outer `g,A,H,J`/semigroup restoration is exactly the already hostile-certified Route183 reciprocal-Euler ledger. By requesting spare logarithmic powers locally, the complete H4 family is therefore
\[
O_S(N(\log N)^{-S}).
\]
No average over the adversarial target `N` is introduced.

## 7. Blind provisional classification

**PASS with explicit lower-length guards.**

The conductor decomposition does extend the residual-square-root H4 deletion to the joint square-root frontier, with fixed logarithmic margin:
\[
E\le\sqrt{XY}(\log N)^{-C_S}
\]
on packets satisfying at least `X>=log^{C_S}N` and `Y>=exp(C_S(loglog N)^2)`; the symmetric subpower lower-length condition on both variables is a clean sufficient corollary.

The points most likely to invalidate a careless version are:
1. forgetting the factor `1/R` when converting `1/phi(r)` to the primitive-large-sieve weight `r/phi(r)`;
2. restoring small-conductor lifts absolutely instead of using the signed `mu(s)/phi(s)` series;
3. dropping the `(s,K)=1` Euler factors in (P4)--(P6);
4. claiming the joint-root corridor when `X` is too short or when `Y` is below the zero-free lift threshold;
5. multiplying by a second `#E` after the conductor/lift family has already been summed.

This is provisional until compared, after freeze, with G443/G453 and Routes192/195.

Goldbach remains OPEN.
