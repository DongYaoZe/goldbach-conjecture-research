# G106 TRACE — hostile contour audit of Route061

Date: 2026-08-29
Durable child: `goldbach-g106-260829`
Logical session: `s_1b07803d3d4fadddeb3a13d0`
Session run: `r_d3cdde8e29821586e58bab9d`

## Scope and constraints

Task: independently audit `synthesis/PARENT_ROUTE_061_subpower_hyperbola_zero_free_extension.md` from the Huang--Li primary TeX, focusing on the sharpened actual-contour estimates for the coefficient Euler products, their derivatives, Perron truncation, the zeta zero-free region, residue constants, the threshold `sqrt(log R) >> loglog N`, and the choice `alpha=exp((loglog N)^3)`.

Hard constraints obeyed: wrote only under `outputs/G106`; no Lean/lake; no push; no destructive git operations.

## Exact inputs

- `00_RESEARCH_PROTOCOL.md`
  SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G106.md`
  SHA-256 `5810B8C8D211F218698B28AF52475CE6AE1C61D10B4877B35AAA4A3AD226DFCD`
- `synthesis/PARENT_ROUTE_061_subpower_hyperbola_zero_free_extension.md`
  SHA-256 `CFB9CB6AFC09FC7CCDCBDD9C0B3B8C0BE4BB4A6B5230A6E946D3D0A6404A766F`
- Huang--Li v2 primary TeX `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`
  SHA-256 `9B9A204484EA053EAC27ECA53FF515075FB6C48BF29F7550711CFB2983F8EE4F`

Primary-source regions read directly:

- source singular-series definition `frakSN` and `A(N)` definition;
- cited Goldston--Yildirim Lemma 1 (`GYlemma`), source lines 193--212;
- Huang--Li Lemma 2 (`serieslemma`), source lines 216--229;
- full Lemma 2 proof, source lines 231--368;
- Huang--Li `S11` use of Lemma 2, especially lines 382--484.

## Source normalization checked

Huang--Li define

`f_N(s)=sum_{(d,N)=1} mu(d) g_N(d)/(phi(d)d^s)`

and factor

`f_N(s)=zeta(1+s)^(-1) h_N(s)`.

Their derivative Dirichlet series is exactly

`f_N'(s)=sum mu(d) log(1/d) g_N(d)/(phi(d)d^s)`.

They use `sigma0=1/log R`, shift to `sigma1=-c0/log T`, and eventually choose

`T=exp(sqrt(c0 log R))`,

hence

`delta:=|sigma1|=sqrt(c0/log R)`.

The source proof's only serious `N`-growth enters through the finite Euler factors at `p|N`; the published statement assumes `log N << log R`, but the proof bounds the whole strip `sigma>=-1/4` much more crudely than the actual contour needs.

## Independent prime-divisor bound

Write `L=log N` and `ell=loglog(3N)`. Assume eventually `delta<=1/4` and `delta*ell<=M` for a fixed constant `M`.

For the small divisors `p|N`, `p<=2L`,

`p^delta <= exp(delta log(2L)) <= exp(O(M))`,

so by Mertens/Chebyshev prime sums

`sum_{p|N,p<=2L} p^(-1+delta) << sum_{p<=2L} 1/p << log log(2L) << log ell`,

and

`sum_{p|N,p<=2L} log p * p^(-1+delta) << sum_{p<=2L} log p/p << log(2L) << ell`.

For the large prime divisors `p>2L`, let their number be `k`. Since their product divides `rad(N)<=N`,

`k log(2L) <= sum_{p|N,p>2L} log p <= L`,

so `k<=L/log(2L)`. Because `x^(-1+delta)` and, for large x, `(log x)x^(-1+delta)` are decreasing,

`sum_{p|N,p>2L} p^(-1+delta)
 <= k(2L)^(-1+delta)
 << L^delta/log L
 = exp(delta log L)/log L
 <<_M 1`,

and

`sum_{p|N,p>2L} (log p)p^(-1+delta)
 <= k log(2L)(2L)^(-1+delta)
 << L^delta
 <<_M 1`.

Therefore

`sum_{p|N} p^(-1+delta) <<_M log ell`,

`sum_{p|N} (log p)p^(-1+delta) <<_M ell`.

This supplies the missing rigorous justification behind Route061 (2.1)--(2.5). The route's small-prime heuristic is correct, but the large prime divisors should be handled explicitly as above rather than silently pretending every divisor prime is `<=2 log N`.

## Generic Euler products checked algebraically

Put `y=p^(-s)`.

For Huang--Li's `h_N`, the generic local factor for `p∤N` is

`G_p(s)=(1-y/p)^(-1)(1-(p-1)y/(p^2-p-1))`.

Exact subtraction gives

`G_p(s)-1 = - y / [p(p^2-p-1)(1-y/p)]`.

On `sigma>=-1/4`, `|y|<=p^(1/4)` and `|1-y/p|>=1-p^(-3/4)`, hence

`G_p(s)-1=O(p^(-11/4))`,

`G_p'(s)=O((log p)p^(-11/4))`,

uniformly in `t`. Thus the generic product and first derivative are uniformly absolutely convergent and bounded. Excluding an arbitrary set of primes dividing `N` does not introduce growth because the total absolute local deviation is summable.

For reconstructed Lemma 1,

`H_N(s)=prod_{p|N}(1-p^(-1-s))^(-1)
         prod_{p∤N}(1-p^(-1-s))^(-1)(1-p^(-s)/(p-1))`.

For `p∤N`, the generic factor `K_p` satisfies exactly

`K_p(s)-1 = - y/[p(p-1)(1-y/p)]`,

so on `sigma>=-1/4`

`K_p(s)-1=O(p^(-7/4))`,

`K_p'(s)=O((log p)p^(-7/4))`.

Because `N` is even, `p=2` belongs to the finite `p|N` product; the generic product starts at odd primes. Hence the claimed generic analyticity and derivative uniformity are valid.

## Finite Euler factors and derivatives

For either `h_N` or `H_N`, the `N`-dependent finite factor is

`P_N(s)=prod_{p|N}(1-p^(-1-s))^(-1)`.

On `sigma>=-delta`, `delta<=1/4`, one has `p^(-1+delta)<=2^(-3/4)<1`. Therefore

`log |P_N(s)| << sum_{p|N} p^(-1+delta) << log ell`,

so

`|P_N(s)| << ell^C`.

Its logarithmic derivative obeys

`|P_N'(s)/P_N(s)|
 << sum_{p|N} (log p)p^(-1+delta)/(1-p^(-1+delta))
 << ell`.

Combining with the generic products gives, after enlarging an absolute exponent `C`,

`|h_N(s)|+|h_N'(s)| << ell^C`,

`|H_N(s)|+|H_N'(s)| << ell^C`,

uniformly on the actual contour whenever `delta*ell=O(1)`.

Since `delta~1/sqrt(log R)`, this is equivalent to a fixed lower bound

`sqrt(log R) >= K ell`

for some fixed `K>0`. This condition is sufficient, not asserted to be sharp.

## Zeta zero-free rectangle: one necessary presentation repair

The source writes separate bounds for `1/zeta` and `zeta'/zeta` for `|t|>=2`, then informally applies them on the full contour. Near `s=0`, `zeta'/zeta(1+s)` itself has the pole `-1/s+O(1)`, so that individual bound must not be used literally at low height.

Use instead

`Z(s)=1/zeta(1+s)`.

Choose the contour constant `c0` strictly inside a standard classical zero-free constant. Then on

`sigma>=-c0/log T`, `|t|<=T`,

`Z` is analytic. For `|t|>=2`, standard zero-free-region estimates give

`Z(s)<<log T`, `Z'(s)<< (log T)^2`.

For `|t|<=2`, `Z(s)=s+O(s^2)` near zero and `Z,Z'` are uniformly bounded on a fixed compact zero-free neighborhood. Hence globally on the rectangle

`|Z(s)|<<log T`, `|Z'(s)|<<(log T)^2`.

Thus

`f_N'(s)=Z(s)h_N'(s)+Z'(s)h_N(s)
 << ell^C (log T)^2`.

This repairs the only real low-height presentation gap. It does not change the exponential contour saving.

## Huang--Li Lemma 2 Perron truncation

The source coefficient satisfies uniformly in `N`

`|a_N(d)| <= |log d|/phi(d) << (log d)^2/d`,

since `g_N(d)<=1`. Their displayed truncated Perron error therefore remains

`E_N << (log R)^3/T`

for `sigma0=1/log R`, `2<=T<=R`; no `N`-dependent loss enters here.

On the shifted vertical line, using the repaired zeta bound,

`integral << ell^C (log T)^C R^(-delta)`.

Horizontal segments are

`<< ell^C (log T)^C/T`,

and the Perron error is polynomial in `log R` times `1/T`.

Taking

`T=exp(sqrt(c0 log R))`

gives both

`1/T = exp(-sqrt(c0 log R))`,

`R^(-delta)=exp(-sqrt(c0 log R))`.

Therefore, for a possibly smaller absolute `c>0`,

`A(N) sum_{d<=R,(d,N)=1} mu(d)log(1/d)g_N(d)/phi(d)
 = S(N) + O((log R)^C ell^C exp(-c sqrt(log R)))`,

provided `sqrt(log R)>=K ell`. This verifies Route061 (3.1) at the claimed level of precision.

## Lemma 2 residue

At zero, `Z(s)=s+O(s^2)`, so

`f_N'(0)=h_N(0)`.

Direct local-factor comparison with Huang--Li's definitions gives

`h_N(0)=S(N)/A(N)`.

Thus `f_N'(s)R^s/s` has residue `S(N)/A(N)`, and multiplication by `A(N)<=1` gives the stated normalized main term. No sign or missing local factor was found.

## Reconstructed Lemma 1 Perron truncation

Let

`b_N(d)=mu(d)/phi(d)` if `(d,N)=1`, else `0`,

`F_N(s)=sum b_N(d)d^(-s)=Z(s)H_N(s)`.

For the unweighted sum, the same standard truncated Perron formula used by Huang--Li gives, with `|b_N(d)|<<log d/d`,

`E_0 << (log R)^2/T`.

For the weighted logarithmic sum, because `sum |b_N(d)|d^(-sigma0)<infinity` for `sigma0>0` and `1/|s|^2` is integrable in `t`, the full Perron identity

`sum_{d<=R} b_N(d)log(R/d)
 = (1/(2pi i)) integral_(sigma0-i∞)^(sigma0+i∞) F_N(s)R^s/s^2 ds`

is absolutely justified. Truncating at height `T` loses at most

`R^sigma0/T * sum |b_N(d)|d^(-sigma0)
 << (log R)^2/T`

for `sigma0=1/log R`.

Thus there is no hidden truncation obstruction in the independent Lemma 1 reconstruction.

## Reconstructed Lemma 1 contour and residues

On the same zero-free rectangle,

`F_N(s)=Z(s)H_N(s) << ell^C log T`.

For the unweighted kernel `1/s`, the vertical integral is at most

`ell^C(log T)^C R^(-delta)`;

for the weighted kernel `1/s^2`, the extra integral factor is at worst `O(1/delta)=O(log T)`, still only a power of `log T`. Horizontal pieces and Perron truncations are polynomial-log times `1/T`.

At zero,

`F_N(s)=s H_N(0)+O(s^2)`.

Direct local-factor evaluation gives, for even `N`,

`H_N(0)=2 prod_{p>2}(1-1/(p-1)^2)
          prod_{p|N,p>2}(p-1)/(p-2)
        = S(N)`.

Therefore

- `F_N(s)R^s/s^2` has residue `S(N)`;
- `F_N(s)R^s/s` is analytic at zero and has no residue.

The reconstructed bounds are consequently

`sum_{d<=R,(d,N)=1} mu(d)/phi(d) log(R/d)
 = S(N)+O((log R)^C ell^C exp(-c sqrt(log R)))`,

`sum_{d<=R,(d,N)=1} mu(d)/phi(d)
 = O((log R)^C ell^C exp(-c sqrt(log R)))`,

under the same `sqrt(log R)>=K ell` condition.

## Threshold audit

There are two distinct threshold statements and they must not be conflated.

1. To keep the `N`-Euler factors polynomial in `ell`, it is enough that
   `sqrt(log R)>=K ell` with fixed `K>0`.
2. To obtain a specified error `O_A((log N)^(-A))`, a sufficiently large constant `K=K(A)` suffices, because the error exponent is
   `-c sqrt(log R)+O(loglog R+log ell)`.
3. To use one fixed function `R(N)` and obtain `O_A((log N)^(-A))` for every fixed `A`, it is sufficient (and for this contour exponential essentially necessary) that
   `sqrt(log R)/ell -> infinity`.

Thus Route061's clean sufficient condition

`log R >= ell^(2+epsilon)`

is correct. So is the more quantitative statement `log R=C_A ell^2` for one requested `A`, with `C_A` chosen large enough. A fixed `C` independent of `A` would not give all logarithmic orders.

## The proposed alpha

With

`alpha=exp(ell^3)`,

`sqrt(log alpha)=ell^(3/2)`,

so

`sqrt(log alpha)/ell=ell^(1/2)->infinity`.

Both sharpened coefficient lemmas therefore have error

`exp(-c ell^(3/2)+O(log ell))`,

which is `O_A(exp(-A ell))=O_A((log N)^(-A))` for every fixed `A`.

This conclusion is simultaneous for Huang--Li Lemma 2 and the independently reconstructed even-N Lemma 1.

## Hostile verdict

No fatal error was found in Route061's coefficient-contour core. The route is stronger than the published hypotheses but is genuinely supported by the source contour once the `p|N` factor is estimated on the actual line rather than the whole `sigma>=-1/4` strip.

Two repairs/clarifications are required for a publishable proof:

1. explicitly prove the product-constraint split for large prime divisors of `N` rather than writing the small-prime domination as self-evident;
2. treat low-height zeta behavior using `Z=1/zeta(1+s)` and `Z'`, or split off a compact region, instead of applying the source's `zeta'/zeta<<log|t|` statement below `|t|=2`.

Neither repair costs more than powers of logarithms.

The audit covers the coefficient lemmas requested by G106. It does not independently certify every later Route061 claim about the full `S1`, triangular mean, Route011 wedge, or Route060 sector closure.
