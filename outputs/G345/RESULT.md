# G345 RESULT — hostile duplicate of pivotal-prime Route127 continuation

## Verdict

**Negative certificate; no new positive region beyond Route127's actual-modulus Möbius-BV wedge is certified.**

The pivotal-prime factorization is exact and removes the derivative `q=1` atom, but it does **not** turn the post-Route127 Type-II survivor into a clean rough-Möbius correlation to which Route082 may be inserted as a black box.

The exact obstruction is algebraic. Once the physical slope cutoff and the Route127 `q`-dependent Type-II gate are restored, the smooth divisor convolution that produces

\[
r_R(z)=\mu(z)1_{P^-(z)>R}
\]

is truncated in a way depending on the pivotal core and on `d`. The surviving coefficient is instead a truncated smooth-divisor transform. A finite exact checker gives explicit examples where the full rough coefficient is zero but the Type-II survivor coefficient is nonzero.

Nothing in pivotal support forces `(d,q)>1`, so the coprime actual-modulus frontier survives. Fixed-`k` localization still exposes fixed-target two-Möbius atoms. Standard separated Fourier norms lose either a power of `N` or a super-polylogarithmic pivotal-family factor.

Thus H4 remains the one exact signed derivative Type-II aggregate. Goldbach remains **OPEN**.

## Exact starting point

With

\[
R=\exp((\log\log(3N))^3),\qquad L=\log N,
\]

Route127 leaves, up to arbitrary-logarithmic error,

\[
\boxed{
\mathcal T_\partial(N)=
\sum_{q\in\mathcal Q_\partial}c_R(q)\log q
\sum_{dk+qm=N\atop d/(d,q)>\sqrt{N/q}(\log(N/q))^{-B}}
\mu(d)\mu(m)\log k,
}
\tag{G345.1}
\]

where

\[
\mathcal Q_\partial=
\{q:R<q\le Q_\partial,\ P^+(q)\le R,\ \operatorname{rad}(q)>R\},
\qquad Q_\partial=N^{o(1)}.
\tag{G345.2}
\]

The derivative has no `q=1` atom because `log 1=0`, and `c_R(q)=0` for `2<=q<=R`.

The hostile-certified pivotal anatomy is

\[
r_R=h_R*\mu=\mu(\cdot)1_{P^-(\cdot)>R},
\qquad
c_R\log=\beta_R*h_R,
\tag{G345.3}
\]

with

\[
\boxed{
\beta_R=
\sum_{p\le R}(\log p)(P_p*\eta_{p,R}),
\qquad
\eta_{p,R}(v)=\mu(v)1_{R/p<v\le R}1_{(v,p)=1}.
}
\tag{G345.4}
\]

Hence the full, unfiltered derivative coefficient satisfies

\[
D_R=\beta_R*r_R.
\tag{G345.5}
\]

## Reusable lemma — truncated pivotal reassembly

Let `W(q,d)` be any physical-slope/d-variable weight and truncate to `q<=Q`. Define

\[
\mathcal T_W(N):=
\sum_{q\le Q}c_R(q)\log q
\sum_{dk+qm=N}W(q,d)\mu(d)\mu(m)\log k.
\]

Then finite rearrangement gives

\[
\boxed{
\mathcal T_W(N)
=
\sum_a\beta_R(a)
\sum_{dk+az=N}\mu(d)\log k\,K_{a,d,Q}(z),
}
\tag{G345.6}
\]

where

\[
\boxed{
K_{a,d,Q}(z)=
\sum_{hm=z\atop P^+(h)\le R,\ ah\le Q}
W(ah,d)\mu(m).
}
\tag{G345.7}
\]

This identity is exact.

If `Q=infinity` and `W=1`, the complete smooth-divisor family is present and

\[
K_{a,d,\infty}(z)
=\sum_{hm=z\atop P^+(h)\le R}\mu(m)
=r_R(z).
\tag{G345.8}
\]

Consequently the **full derivative before the q-dependent deletion** genuinely reassembles as

\[
\boxed{
\mathcal B_1(N)
=
\sum_a\beta_R(a)
\sum_{z<N/a}r_R(z)\Lambda(N-az).
}
\tag{G345.9}
\]

But finite `Q` alone gives only

\[
K_{a,Q}(z)=
\sum_{h\mid z\atop P^+(h)\le R,\ h\le Q/a}\mu(z/h),
\tag{G345.10}
\]
which need not equal `r_R(z)`.

For Route127 specifically,

\[
W(q,d)=
1_{d/(d,q)>\sqrt{N/q}(\log(N/q))^{-B}},
\tag{G345.11}
\]
so `K_{a,d,Q}` is additionally `d`-dependent. The cancellation `h_R*mu=r_R` is therefore not preserved by the survivor.

### Finite exact witness

`CHECKER.py` verifies the identity (G345.6)--(G345.7) on finite ranges and gives a transparent Type-II diagnostic. With

\[
R=5,\quad a=6,\quad z=2,\quad Q=12,\quad N=1200,\quad d=11
\]

and `B=0` only to make the threshold visible, the full coefficient is

\[
r_R(2)=0.
\]

The smooth divisors are `h=1,2`. The Type-II gate removes `q=6` but keeps `q=12`:

\[
11\le\sqrt{1200/6},
\qquad
11>\sqrt{1200/12}.
\]

Thus the survivor kernel equals `+1`, not zero. This is an exact counterexample to the shortcut “replace the post-BV pivotal cofactor by `r_R`.”

## Nonuniqueness ledger

The physical derivative slope coefficient has the raw pivotal representation

\[
\boxed{
 c_R(q)\log q=
 \sum_{p^evh=q\atop
 p\le R,\ R/p<v\le R,\ (p,v)=1,\ P^+(h)\le R}
 (\log p)\mu(v).
}
\tag{G345.12}
\]

It is not a disjoint parametrization. The smooth completion `h` may contain primes already present in `p^e v`, several `e` can contribute, and several pivotal primes can contribute to the same physical `q`.

Two finite diagnostics from `CHECKER.py`:

- `R=5,q=12`: three raw representations recombine exactly to `c_R(12)log12=-log12`.
- `R=7,q=3750`: there are 14 raw representations and genuine signed overlap; the sum of raw absolute log weights is about `2.56455` times the absolute physical coefficient.

Therefore an absolute theorem whose averaging variable is the physical slope/modulus `q` may not be applied separately to raw `(p,e,v,h)` representations and then triangle-summed. The coefficient must first be regrouped to `c_R(q)log q` unless a new theorem explicitly preserves the raw signs.

## Coprime and fixed-k audit

The pivotal anatomy factors `q`; it imposes no relation forcing `d` to share a divisor with `q`.

In the coprime sector `(d,q)=1`, the Route127 survivor remains

\[
\boxed{
d>\sqrt{N/q}(\log(N/q))^{-B}.}
\tag{G345.13}
\]

Thus the actual modulus is `d`, precisely where the certified square-root Möbius-BV input has stopped. No further Type-I range follows from pivotal support alone.

The checker gives an algebraically possible coprime fixed-`k` survivor:

\[
R=5,\quad q=6,\quad N=28,\quad d=11,\quad k=2,\quad m=1,
\]
with `c_R(6)=-1`, `(d,q)=1`, `2d+qm=N`, and `d>sqrt(N/q)` in the `B=0` diagnostic.

Localizing to `k=2` gives the fixed-target aggregate

\[
(\log2)
\sum_qc_R(q)\log q
\sum_{2d+qm=N}\mu(d)\mu(m)(\cdots).
\tag{G345.14}
\]

Further ordinary localization in `q`, `p`, or `v` exposes fixed-slope two-Möbius atoms. Hence a future theorem for H4 should not be assumed stable under these localizers.

## Pivotal-prime family-count ledger

There are at most `pi(R)<=R` pivotal-prime indices. Since

\[
R=\exp((\log\log N)^3),
\]

a proof that handles this family only through the **trivial cardinality envelope** gets a factor as large as `R` under triangle, or `sqrt(R)` after a crude Cauchy step. Both grow faster than every fixed power of `log N`, so that bookkeeping cannot be paid by a fixed-log saving. This is a failure of that crude upper-bound implementation, not a lower bound asserting that every pivotal family is actually that large.

This is not, by itself, a no-go for the pivotal strategy. If reciprocal geometry is preserved, the full boundary coefficient has mild harmonic mass. From (G345.4), crudely

\[
\boxed{
\sum_a\frac{|\beta_R(a)|}{a}
\ll (\log R)^3.
}
\tag{G345.15}
\]

Thus the real family-count guardrail is:

> preserve reciprocal physical-variable weights before summing the pivotal family; do not replace them by raw cardinality.

## Rough-cofactor Fourier ledger

Route082 supplies a hostile-certified project lemma for the **full** rough sequence on macroscopic ranges:

\[
\sup_\theta
\left|
\sum_{z\le X}r_R(z)e(z\theta)
\right|
\ll_A XL^{-A}.
\tag{G345.16}
\]

This theorem does not apply directly to the truncated kernel (G345.7).

Even for the full pre-deletion form (G345.9), standard separated Fourier norms do not close the fixed target. For

\[
T_a(N)=\sum_{z<N/a}r_R(z)\Lambda(N-az),
\]

`L^infinity` for the rough factor and Parseval/Cauchy for the prime factor give

\[
|T_a(N)|
\ll_A \frac{N^{3/2}}{aL^{A-1}}.
\tag{G345.17}
\]

Using (G345.15), the pivotal sum remains

\[
\ll_A N^{3/2}L^{1-A}(\log R)^3,
\tag{G345.18}
\]
which misses the required derivative scale `o(N)` by the power `N^{1/2}`.

Direct `L^2-L^2` gives only

\[
|T_a(N)|\ll \frac{NL}{\sqrt a},
\tag{G345.19}
\]
while the absolute pivotal `1/sqrt(a)` family has crude size `R` times polylogarithms. This is again unusable with fixed logarithmic savings.

These calculations reject these **separated norm insertions** only. They do not rule out a genuinely joint signed fixed-`N` theorem for (G345.1).

## Pivotal prime as an averaging variable

For the most favorable exponent `e=1`, opening the pivotal core produces equations of shape

\[
dk+pvh m=N.
\tag{G345.20}
\]

But `p<=R=N^{o(1)}`. After the remaining variables are fixed, `p` is determined up to at most one candidate; conversely its available range is far shorter than the square-root-scale modulus in the live coprime Type-II region. This does not generate a standard long prime-in-AP family. For `e>=2`, the dependence is through a prime power.

No new prime-variable AP/reciprocal deletion is therefore certified.

## Primary-source ledger

The only external analytic theorem relevant to the certified baseline is:

M. Ram Murty and Akshaa Vatwani, **“A remark on a conjecture of Chowla”**, *J. Ramanujan Math. Soc.* 33 (2018), 111--123, **Proposition 3**, journal p.115 / primary PDF p.5.

For every fixed `A>0`, some `B=B(A)>0` satisfies

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|
\sum_{n\le y\atop n\equiv a\pmod q}\mu(n)
\right|
\ll_A x(\log x)^{-A}.
\tag{G345.21}
\]

Audited interface:

- averaging variable: modulus `q`;
- all residue classes are permitted; no coprimality restriction on the residue;
- maximal in the endpoint `y`;
- coefficient exactly ordinary Möbius;
- square-root modulus range with logarithmic retreat.

Route127 legally attaches this theorem only after converting the fixed-N equation to a single Möbius progression of actual modulus `d/(d,q)`. G345 finds no further legal attachment created by pivotal anatomy.

The withdrawn Dong--Robles--Zeindler arXiv:2601.00292 v1 was not used.

## Reusable statement

### G345-A — pivotal roughness is not stable under physical-q survivor gates

Let `c_R log=beta_R*h_R`, `r_R=h_R*mu`, and let `W(q,d)` be any q-dependent gate. Then the gated derivative aggregate reassembles with coefficient

\[
K_{a,d,Q}(z)
=
\sum_{hm=z\atop P^+(h)\le R,\ ah\le Q}W(ah,d)\mu(m).
\]

Only when the complete smooth-divisor family is present (`Q=infinity`, `W=1`) does this collapse to `r_R(z)`. In particular, the Route127 Type-II gate is not convolution-compatible with `h_R*mu=r_R`.

Therefore a theorem for the full rough Möbius sequence cannot be transferred to the post-Route127 survivor without a new theorem controlling the truncated kernel `K_{a,d,Q}`.

This is an exact theorem-interface obstruction, not a lower bound for the derivative aggregate.

## Checker

`outputs/G345/CHECKER.py` verifies the formal pivotal coefficient identity, truncated reassembly, overlap examples, finite-q mismatch, Type-II gating mismatch, and a coprime fixed-`k` atom. All checks passed.

## Goldbach

**OPEN.** G345 does not improve Route127's proven deletion range and does not prove the derivative remainder small.