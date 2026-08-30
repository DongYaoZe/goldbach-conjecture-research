# G92 RESULT — Route056 price is cheap for the polylog-balanced core, but not for the full canonical U7 factor strip

Date: 2026-08-29  
Durable child: `goldbach-g92-260829`  
Logical session: `s_d3bdbea9021d756a2309d08a`

**Status: mixed hostile verdict. Route056's exact composite-sector excision algebra is correct. The literal polylog-balanced quarter–quarter–half `Omega=3` core has low-side price**

\[
\boxed{
S_{1,B_{\rm bal}}(N)
\ll_L
\frac{N(\log\log N)^4}{\log^2N}
+N^{1/2+o(1)}
=o(N/\log N),
}
\]

**so that narrow core is safely excisable against the Route008 global reserve. But the same statement is false for the full exact Wu/U7 canonical residual-prime strip: a fixed positive-width internal factor-scale substrip already has**

\[
\boxed{
S_{1,B}(N)\ge c\frac N{\log N}
}
\]

**for infinitely many even `N`, with an explicit eventual choice such as `c=10^{-6}` from the construction below. Thus the phrase “entire canonical Omega=3 root sector” must be quantified. It is valid for the polylog-balanced core, not for the full U7 fixed-power-width strip. Goldbach remains open.**

No Lean/lake command was run. No push was performed. All G92 research-file writes are under `outputs/G92/`.

---

## 1. The Route056 algebra survives

Let

\[
\alpha=\frac{\sqrt N}{(\log N)^L}
\]

with fixed `L`, and let

\[
m=p_1p_2p_3,
\qquad p_1<p_2<p_3,
\]

be squarefree with

\[
p_1,p_2<\alpha,
\qquad p_1p_2>\alpha,
\qquad p_3>\alpha.
\tag{1.1}
\]

The only nontrivial low divisors are `p1,p2`. Hence Route006's exact low-divisor coefficient is

\[
\begin{aligned}
W_{\rm low}(m)
&=-\sum_{d\mid m,\ d\le\alpha}\mu(d)\log d\\
&=\log p_1+\log p_2\\
&=\boxed{\log(p_1p_2)}.
\end{aligned}
\tag{1.2}
\]

For squarefree composite `m`,

\[
-\sum_{d\mid m}\mu(d)\log d=\Lambda(m)=0,
\]

so the complete high-divisor coefficient is exactly

\[
W_{\rm high}(m)=-\log(p_1p_2).
\tag{1.3}
\]

This agrees with Route053/G70/G80: the mutual-high pair gives

\[
\log\frac{p_3}{p_1p_2},
\]

and the low-complement high terms give `-log p3`, totaling (1.3).

Therefore, for any selected composite family `B`, Route056 may delete its complete physical low/high contribution exactly, at the price

\[
\boxed{
S_{1,B}(N)
=
\sum_{\substack{p_1p_2p_3\in B}}
\log(p_1p_2)\,\Lambda(N-p_1p_2p_3).
}
\tag{1.4}
\]

The G92 issue is purely quantitative: is (1.4) `o(N/log N)` uniformly?

---

## 2. Exact two-linear-form local factor

Fix

\[
A=p_1p_2,
\qquad t=p_3.
\]

On the primitive proper-prime sector `(A,N)=1`, the required forms are

\[
t,\qquad N-At.
\]

For

\[
F_A(t)=t(N-At),
\]

let `rho(ell)` be the number of roots modulo the prime `ell`. Since `N` is even and the canonical primes are odd for large `N`,

\[
\rho(2)=1.
\]

For odd `ell`:

\[
\rho(\ell)=
\begin{cases}
2,&\ell\nmid AN,\\
1,&\ell\mid AN.
\end{cases}
\tag{2.1}
\]

Indeed, away from `A`, the roots are `t=0` and `t=N A^{-1}`; they merge precisely when `ell|N`. If `ell|A` and `(A,N)=1`, the second form never vanishes modulo `ell`, leaving only `t=0`.

Thus the standard dimension-two Selberg/Brun singular series is

\[
\boxed{
\mathfrak S(A,N)
=2C_2
\prod_{\substack{\ell\mid AN\\\ell>2}}
\frac{\ell-1}{\ell-2},
}
\tag{2.2}
\]

where

\[
C_2=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right).
\]

With the parent normalization

\[
\mathfrak S(N)
=2C_2
\prod_{\substack{\ell\mid N\\\ell>2}}
\frac{\ell-1}{\ell-2},
\]

we get, on `(A,N)=1`,

\[
\boxed{
\mathfrak S(A,N)
=
\mathfrak S(N)
\prod_{p\mid A}\frac{p-1}{p-2}.
}
\tag{2.3}
\]

For every canonical range relevant here `p1,p2>=N^g` with fixed `g>0`, so

\[
\prod_{p\mid A}\frac{p-1}{p-2}=1+o(1).
\tag{2.4}
\]

This answers the suggested “average the local factors over `A`” loophole: there is essentially nothing useful to average. The `A`-dependence is `1+o(1)`, while the `N`-dependent Goldbach singular factor remains common to the entire family.

Uniformly,

\[
\mathfrak S(N)\ll\log\log(3N),
\tag{2.5}
\]

by the usual primorial/divisor-budget Mertens estimate.

For a fixed interval `J` of length at most `P_3`, the standard upper sieve therefore gives

\[
\#\{t\in J:t\in\mathbb P,\ N-At\in\mathbb P\}
\ll
\mathfrak S(A,N)
\frac{P_3}{(\log P_3)^2}.
\tag{2.6}
\]

This is exactly the same local sieve mechanism as Route035/G57. The difference between `Omega=4` and `Omega=3` is the number and scale-volume of the remaining explicit prime factors, not the local sieve dimension.

---

## 3. Positive result: the literal polylog-balanced core is cheap

Now impose the genuinely narrow condition

\[
p_1,p_2=N^{1/4}(\log N)^{O_L(1)},
\qquad
p_3=N^{1/2}(\log N)^{O_L(1)},
\tag{3.1}
\]

with exact order, product cutoff, (1.1), and squarefreeness retained.

Partition each variable into ratio-2 boxes

\[
p_i\in(P_i,2P_i].
\]

Because every interval in (3.1) has only polylogarithmic multiplicative width, there are

\[
O_L(\log\log N)
\]

boxes for each prime and hence at most

\[
O_L((\log\log N)^3)
\tag{3.2}
\]

three-variable boxes. This is an honest polylog-shell count; it is not true for a fixed-width exponent strip, as Section 6 shows.

### 3.1 One box, proper-prime primitive part

Fix `p1,p2` and apply (2.6) to `p3`. Dropping ordering or enlarging the exact product-truncated `p3` interval can only enlarge the nonnegative upper bound.

In this shell,

\[
\log P_1,\log P_2\asymp\frac14\log N,
\qquad
\log P_3\asymp\frac12\log N.
\]

The two physical logarithmic weights satisfy

\[
\log(p_1p_2)\ll\log N,
\qquad
\Lambda(N-Ap_3)\le\log N.
\tag{3.3}
\]

The elementary/PNT upper bound for each quarter-prime box is

\[
\#\{p_i\in(P_i,2P_i]\}\ll P_i/\log N.
\tag{3.4}
\]

Combining (2.6), (3.3), and (3.4), one box contributes

\[
\begin{aligned}
S_{1,B}^{\rm pp}(\text{box})
&\ll
\mathfrak S(N)
\frac{P_1P_2P_3}{\log^2N}\\
&\ll
\boxed{
\mathfrak S(N)\frac{N}{\log^2N}
},
\end{aligned}
\tag{3.5}
\]

where the exact product cutoff only decreases the sum and an intersecting enlarged box has product `O(N)`.

Using (2.5) and (3.2),

\[
\boxed{
S_{1,B_{\rm bal}}^{\rm pp}(N)
\ll_L
\frac{N(\log\log N)^4}{\log^2N}.
}
\tag{3.6}
\]

The exponent `4` is deliberately crude; no optimization is needed.

### 3.2 Reflected proper prime powers

Suppose `(A,N)=1` and

\[
N-Ap_3=\ell^e,
\qquad e\ge2.
\]

Then `ell<=sqrt N` and

\[
\ell^e\equiv N\pmod A.
\tag{3.7}
\]

Since `A=p1p2` is squarefree and `N` is a unit modulo `A`, CRT gives at most

\[
\gcd(e,p_1-1)\gcd(e,p_2-1)\le e^2
\tag{3.8}
\]

unit roots modulo `A`.

In the polylog root shell,

\[
A\ge\frac{\sqrt N}{(\log N)^{O_L(1)}},
\]

so `ell<=sqrt N` contains only polylogarithmically many representatives of each root class. Summing `e<=log_2N`, the two quarter-prime variables, and both logarithmic weights gives

\[
\boxed{S_{1,B}^{\rm prime\ power}=N^{1/2+o(1)}.}
\tag{3.9}
\]

This is power-negligible relative to `N/log N`.

### 3.3 The sector `(A,N)>1`

If `p1|N` or `p2|N`, then every positive reflected value `N-Ap3` is divisible by that shared large prime. Nonzero von Mangoldt weight therefore forces the reflected value to be a power of that same prime. If both distinct factors of `A` divide `N`, a positive reflected value divisible by both has zero von Mangoldt weight.

An integer `N` has only `O_L(1)` prime divisors in a quarter-root shell, and only `O_L(1)` exponents can occur for their powers below `N`. For a fixed shared factor/exponent and the other factor, the equation determines `p3`. Hence this entire nonprimitive sector is

\[
\boxed{N^{1/2+o(1)}}
\tag{3.10}
\]

or better after the weights.

Combining (3.6), (3.9), and (3.10),

\[
\boxed{
S_{1,B_{\rm bal}}(N)
\ll_L
\frac{N(\log\log N)^4}{\log^2N}
+N^{1/2+o(1)}.
}
\tag{3.11}
\]

Therefore

\[
\boxed{S_{1,B_{\rm bal}}(N)=o(N/\log N)}
\tag{3.12}
\]

uniformly over all even `N`.

This verifies the quantified polylog-balanced statement later recorded in Route057.

---

## 4. Fully quantified comparison with the Route008 margin for the narrow core

Route008 supplies an absolute `c_8>0` such that, for every sufficiently large even `N`,

\[
M_8(N)
:=
\mathfrak S(N)(1-\mathcal A(N))N
\ge c_8\frac N{\log N}.
\tag{4.1}
\]

From (3.11),

\[
\frac{S_{1,B_{\rm bal}}(N)}{M_8(N)}
\ll_L
\frac{(\log\log N)^4}{c_8\log N}
+N^{-1/2+o(1)}\log N.
\tag{4.2}
\]

The right side tends to zero. Thus there is `N_0(L,c_8)` such that for all even `N>=N_0`,

\[
\boxed{
S_{1,B_{\rm bal}}(N)
\le\frac{c_8}{2}\frac N{\log N}
\le\frac12 M_8(N).
}
\tag{4.3}
\]

So excising the entire selected polylog-balanced core leaves at least half of the proven universal Route008 reserve. No sharp Route010 decimal constant is needed for this global operation.

---

## 5. The hostile issue: the exact Wu/U7 canonical range is wider

The phrase `p1,p2=N^(1/4+o(1))` must not be silently substituted for the exact Wu/Li ordered-factor range if the intended sector is the full canonical U7 residual-prime branch.

Wu's primary definition of `Upsilon_7` has

\[
N^{1/2-3\kappa_1}\le p_1<p_2<(N/p_1)^{1/2}.
\tag{5.1}
\]

For Li's parameters used throughout G54/G78/G79,

\[
\kappa_1=1/11.49,
\qquad
\boxed{
g:=\frac12-\frac3{11.49}=0.2389033942558747\ldots .}
\tag{5.2}
\]

When the product `A=p1p2` is root-sized, write

\[
p_1=N^{u+o(1)},
\qquad
p_2=N^{1/2-u+o(1)}.
\]

The ordered least-factor exponent can range through the fixed interval

\[
g\le u<1/4.
\tag{5.3}
\]

Its prime-pair scale measure is

\[
\frac{du}{u(1/2-u)}.
\]

Therefore the exact internal factor volume is

\[
\boxed{
J_0
=
\int_g^{1/4}\frac{du}{u(1/2-u)}
=2\log\frac{1/2-g}{g}
=0.17766242741323085\ldots>0.
}
\tag{5.4}
\]

This is the decisive loss. A fixed root-sized `A` interval contains

\[
\asymp J_0\frac{\sqrt N}{\log N}
\tag{5.5}
\]

ordered canonical semiprime factorizations after integrating the internal scale, rather than `sqrt(N)/log^2N`.

In dyadic language there are `Theta(log N)` internal factor-split cells. In smooth-partition language there may be fewer formal pieces, but the integral (5.4) remains: the logarithm is arithmetic scale volume, not a bookkeeping artifact.

Applying the same two-form upper sieve and restoring the two physical logarithmic weights now yields only

\[
\boxed{
S_{1,B_{\rm full}}(N)
\ll
\mathfrak S(N)\frac N{\log N}
}
\tag{5.6}
\]

up to harmless root-shell polylogarithms. This already fails to prove the desired little-o. The next section shows the endpoint is genuine.

---

## 6. A PNT averaging obstruction at the full-strip scale

A positive upper-sieve endpoint by itself could merely be weak. To refute the proposed uniform little-o, vary the target as in Route054/G80 but now exploit a **fixed positive-width internal factor strip**.

Let `X->infinity` and write

\[
Q=\sqrt X.
\]

Choose primes satisfying

\[
X^{0.241}\le p_1\le X^{0.249},
\tag{6.1}
\]

\[
0.40Q<p_1p_2<0.41Q,
\tag{6.2}
\]

\[
0.50Q<p_3<0.51Q,
\tag{6.3}
\]

\[
X<q<1.01X,
\tag{6.4}
\]

and define

\[
\boxed{N=p_1p_2p_3+q.}
\tag{6.5}
\]

### 6.1 Exact support checks

For sufficiently large `X`:

1. all four primes are odd, so `N` is even;
2. because `0.249<1/4`, `p1<p2` by a power margin;
3. `p2<p3` by a much larger power margin;
4. `0.241>g`, so `p1>N^g` eventually, even after the fixed ratio between `N` and `X`;
5. Wu's upper condition `p2<(N/p1)^(1/2)` holds by a power margin;
6. the residual prime `p3>p2` satisfies the canonical residual-sieve ordering;
7. `A=p1p2` lies in `[0.40,0.41]sqrt X`, while `p3` lies in `[0.50,0.51]sqrt X`;
8. since `N\asymp X`, both `A` and `p3` exceed `alpha(N)=sqrt N/(log N)^L` eventually;
9. individual `p1,p2` are power-smaller than `alpha(N)`, so the low divisors are exactly `1,p1,p2`;
10. `m=p1p2p3` is squarefree and ordered;
11. `m` lies in `[0.20,0.2091]X` while `q>X`, so `q>m`;
12. therefore `(m,N)=(m,q)=1`, and the reflected value `N-m=q` is a genuine proper prime.

Thus every selected tuple is an exact positive summand of the full canonical Route056 price, with weight

\[
\log(p_1p_2)\log q.
\tag{6.6}
\]

There is no reflected-prime-power or nonprimitive contamination in this lower construction.

### 6.2 Count the internal prime pairs

Set

\[
J
:=
\int_{0.241}^{0.249}\frac{du}{u(1/2-u)}.
\]

Direct evaluation gives

\[
\boxed{J=0.1280621710836133\ldots .}
\tag{6.7}
\]

For each `p1`, condition (6.2) puts `p2` in a fixed-ratio interval of length `0.01Q/p1`. Uniform PNT in these fixed-ratio intervals followed by partial summation over `p1` gives

\[
\#\{(p_1,p_2): (6.1),(6.2)\}
=
(0.01J+o(1))\frac Q{\log X}.
\tag{6.8}
\]

Since

\[
\log(p_1p_2)=\frac12\log X+O(1),
\]

we also have

\[
\sum_{(p_1,p_2)}\log(p_1p_2)
=
(0.005J+o(1))Q.
\tag{6.9}
\]

The PNT gives

\[
\#\{p_3:(6.3)\}
=(0.02+o(1))\frac Q{\log X},
\tag{6.10}
\]

and Chebyshev/PNT in (6.4) gives

\[
\sum_{q}\log q=(0.01+o(1))X.
\tag{6.11}
\]

### 6.3 Reindex by the even target

Every selected tuple contributes (6.6) to `S1,B(N)` for its target (6.5). Therefore

\[
\begin{aligned}
\sum_N S_{1,B}(N)
&\ge
(0.005J+o(1))Q
\cdot
(0.02+o(1))\frac Q{\log X}
\cdot
(0.01+o(1))X\\
&=
\boxed{
(10^{-6}J+o(1))\frac{X^2}{\log X}
}\\
&=
(1.280621710836133\times10^{-7}+o(1))
\frac{X^2}{\log X}.
\end{aligned}
\tag{6.12}
\]

All targets lie in

\[
1.20X<N<1.2191X.
\tag{6.13}
\]

This interval contains at most

\[
(0.00955+o(1))X
\]

even integers. Hence one target satisfies

\[
S_{1,B}(N)
\ge
(1.3409651\times10^{-5}+o(1))
\frac X{\log X}.
\tag{6.14}
\]

Because `N<=1.2191X` and `log N~log X`, this is

\[
S_{1,B}(N)
\ge
(1.0999632\times10^{-5}+o(1))
\frac N{\log N}.
\tag{6.15}
\]

Thus, after allowing ample asymptotic error slack, there is an absolute constant, for example

\[
\boxed{c=10^{-6},}
\]

and infinitely many even `N` such that

\[
\boxed{
S_{1,B}(N)\ge c\frac N{\log N}.
}
\tag{6.16}
\]

Taking `X` along a geometrically separated sequence makes the selected target intervals disjoint, so the resulting `N` are distinct.

This is a rigorous PNT-level obstruction, not a parity conjecture: the target is varied and defined from four independently chosen primes.

Therefore

\[
\boxed{
S_{1,B_{\rm full}}(N)=o(N/\log N)
\quad\text{uniformly over even }N
}
\]

is **false** for every purported full canonical sector that contains this fixed-width U7 substrip.

---

## 7. Why local-factor averaging and smoother boxes cannot rescue the full strip

Two possible loopholes are now closed.

### 7.1 Averaging the local factor over `A`

From (2.3)–(2.4), in the entire U7 range used above,

\[
\mathfrak S(A,N)=\mathfrak S(N)(1+o(1)).
\]

Thus the `A`-average has no oscillatory sign and no density factor capable of recovering `1/log N`. The potentially large part is the common `N` singular series, not the two large primes in `A`.

### 7.2 Replacing dyadic boxes by a smooth partition

The loss is the positive continuous integral (5.4). A smooth partition of unity in

\[
u=\frac{\log p_1}{\log N}
\]

changes neither its size nor its sign. Coarser boxes reduce the formal box count but increase the arithmetic content of each box by exactly the compensating amount. There is no partition-based free logarithm.

---

## 8. Relation to G80/Route054

G80/Route054 proved that a fixed polylog-balanced subbox of the isolated high-side low-complement remainder can have size

\[
\Omega(N/\log^2N)
\]

on infinitely many varying even targets.

There is no contradiction with Section 3. The matching Route056 low-side price in a fixed balanced box also naturally has `N/log^2N` scale, which is one logarithm below the **global** Route008 reserve.

G92's new hostile point is what happens when the internal prime-factor exponent is allowed a fixed positive width. Integrating that scale restores exactly one logarithm and raises the price from

\[
N/\log^2N
\]

to

\[
N/\log N.
\]

Thus Route056 successfully changes the target from G80's impossible `o(N/log^2N)` **only for a narrow selected core**. Extending the deletion over a full fixed-power-width canonical strip spends the entire order of the global reserve.

---

## 9. Exact Route008 budget consequence

The lower construction (6.16) does **not** prove that full-strip excision always destroys the Route008 margin, and it does not say anything special about hypothetical Goldbach counterexamples. Its explicit constant is small and the constructed targets are generic.

What it proves is the precise statement G92 was asked to audit:

> The all-even uniform little-o price theorem cannot justify excision of the full exact canonical U7 strip.

For such a wider sector, one now needs one of the following genuinely stronger inputs:

1. a sharp one-sided constant for `S1,B(N)/(N/log N)` that is uniformly below the Route008/014 support-dependent reserve;
2. a theorem using properties special to hypothetical counterexamples;
3. a different treatment of the unbalanced internal scales, leaving sector excision only for the polylog-balanced core.

Route014 may make some early-support-hole targets affordable, but the dense/primorial-like regime is a real constant-budget problem because the universal Route008 reserve itself is only order `N/log N`.

---

## 10. Disposition of Route056 and Route057

The exact algebraic principle in Route056 is sound. The scope of its analytic application must be corrected as follows.

### Valid statement

For a literal polylog-balanced canonical core

\[
p_1,p_2=N^{1/4}(\log N)^{O_L(1)},
\qquad
p_3=N^{1/2}(\log N)^{O_L(1)},
\]

with exact Route006 cutoff/order/product conditions,

\[
S_{1,B}=O_L\!\left(
\frac{N(\log\log N)^4}{\log^2N}
\right)+N^{1/2+o(1)}
=o(N/\log N).
\]

This is sufficient versus Route008 and independently verifies the quantified core theorem of Route057.

### Invalid overextension

If “canonical root sector” means the full Wu/U7 residual-prime range with

\[
g\le \frac{\log p_1}{\log N}<1/4,
\qquad g=0.238903394\ldots,
\]

then the uniform little-o claim is false by Section 6.

Accordingly, the sentence in Route057 saying that the “whole canonical Omega=3 root sector” may be deleted is safe only if “whole” refers to the **selected polylog-balanced core defined in that route**. It must not be read as the entire U7 factor strip. Route057's later scope caveat correctly makes this distinction.

---

## 11. Hostile classification

| Claim | G92 verdict |
|---|---|
| Route056 fixed-composite low/high cancellation | **proved exact / survives** |
| `Omega=3` low-side coefficient in the stated cutoff pattern | **`+log(p1p2)` exactly** |
| two-form local root counts | **`rho(2)=1`; odd generic `2`; odd divisors of `AN` give `1`** |
| exact primitive local singular factor | **`2C2 prod_{ell|AN,ell>2}(ell-1)/(ell-2)`** |
| averaging over `A=p1p2` supplies a missing logarithm | **refuted; `A` factor is `1+o(1)`** |
| `N`-local factor can be bounded uniformly | **yes, `O(loglog N)`** |
| reflected proper prime powers affect the `N/log N` endpoint | **no; `N^(1/2+o(1))` in the narrow core** |
| `(A,N)>1` affects the endpoint | **no; large-prime-power degeneration is power-negligible** |
| literal polylog quarter–quarter–half core has only `(loglog N)^O(1)` boxes | **yes** |
| price of that polylog core | **`O_L(N(loglog N)^4/log^2N)+N^(1/2+o(1))`** |
| polylog-core price is `o(N/log N)` uniformly | **proved** |
| polylog-core excision is safe versus Route008 | **proved** |
| full exact U7 internal factor strip has only polylog-many effective scales | **refuted** |
| its internal scale integral is nonzero | **`J0=0.1776624274...`** |
| smooth partition removes the scale loss | **refuted** |
| standard upper sieve gives full-strip `o(N/log N)` | **no; only natural `O(mathfrak S(N)N/log N)` scale** |
| full-strip `N/log N` scale is a mere upper-bound artifact | **refuted** |
| infinitely many even targets have a fixed-width U7 substrip price `>=cN/log N` | **proved by PNT averaging** |
| one may take an eventual explicit safe `c=10^-6` in the displayed construction | **yes** |
| full U7 strip can therefore be excised by a uniform little-o budget argument | **refuted** |
| a sharp counterexample-specific/full-strip constant might still work | **open** |
| Goldbach conjecture | **open** |

---

## 12. Primary-source provenance

- J. Wu, **Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2**, *Acta Arithmetica* 131 (2008), 367–387, especially p. 371 for the displayed `Upsilon_7` range and equation (2.3).
- R. C. Vaughan, **Math 571, Chapter 4: The Selberg Sieve** (2025 lecture notes), Goldbach/two-linear-form examples for the standard `rho(p)=2` generic / `rho(p)=1` local-degeneration upper-sieve model.
- The local factor (2.2), exceptional sectors, and the PNT averaging obstruction were rederived in G92 rather than inferred from a quoted constant.

Task-local artifacts:

- `outputs/G92/TRACE.md`
- `outputs/G92/RESULT.md`

## Bottom line

**Route056 has found a useful operation, but its analytic budget is local in factor scale.** The exact composite-sector cancellation lets us erase a selected balanced `Omega=3` core, and the standard two-linear-form upper sieve proves that a literal polylog quarter–quarter–half core costs only

\[
N(\log\log N)^{O(1)}/\log^2N=o(N/\log N),
\]

so that part is genuinely safe against Route008.

**The operation does not extend for free to the full canonical Wu/U7 residual-prime strip.** The least-factor exponent has a fixed positive-width interval, whose prime-pair scale integration restores one logarithm. An explicit varying-target PNT construction then proves that this is real: infinitely many even targets carry `S1,B >= cN/log N` from a fixed-width substrip alone.

The correct parent move is therefore to excise the **polylog-balanced core only**, and treat the remaining unbalanced internal factor scales by a different estimate or an explicit Route014-aware constant comparison. No Goldbach proof follows from the present excision identity.
