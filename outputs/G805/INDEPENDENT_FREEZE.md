# G805 independent pre-comparison freeze

Date: 2026-09-01

## Status and blindness note

This file freezes the G805 derivation **before opening any sibling RESULT/TRACE that contains the competing decomposition**. A broad workspace keyword search performed earlier did expose, in snippets, the facts that a sibling baseline uses a coefficient of the shape `4(2-a-log(a-1))` and that a refined sibling target reaches near `a=1.768`. Therefore this run is **not strictly blind** in the strongest epistemic sense. No sibling decomposition, proof, cell partition, or derivation of that coefficient was read or used below. The independent route frozen here deliberately uses only the classical level-1/2 prime-distribution interface and obtains the different, weaker coefficient

\[
K_{\rm BV}(a)=8\bigl(2-a-\log(a-1)\bigr).
\]

The purpose of this freeze is to make the later comparison auditable despite the accidental snippet-level contamination.

## Fixed target and object

Fix one sufficiently large **adversarial even integer** `N`. For `1<a<2`, define

\[
B_a(N):=\#\{(p,r,q):\ p,r,q\text{ prime},\ N=p+rq,\ r\le q,\ r>q^{a-1}\}.
\]

The ordering `r<=q` is canonical for a semiprime and gives one-count bookkeeping in the target set. Put

\[
b=a-1\in(0,1),\qquad t_0=\frac{b}{1+b}=\frac{a-1}{a},\qquad R_0=N^{t_0}.
\]

From `r>q^b` we get `q<r^{1/b}`; from positivity of `p=N-rq` we get `q<N/r`. Hence every target triple satisfies

\[
q<\min(r^{1/b},N/r),\qquad r\le N^{1/2},
\]

and the two upper bounds cross exactly at `r=R_0`.

## Independent sieve lemma used

For a prime `r` with `r\nmid N`, let `X` be a fixed positive power of `N`, and consider prime `q<=X` for which

\[
p=N-rq
\]

is also prime. Apply the standard one-dimensional linear **upper** sieve to the sequence

\[
\mathcal A_r(X)=\{N-rq:q\le X,\ q\text{ prime}\},
\]

sieving only by odd primes `ell` with `ell\nmid Nr`.

For squarefree `d` made of these sieve primes,

\[
|\mathcal A_{r,d}(X)|=\pi(X;d,N\bar r),
\]

and the residue is reduced. Thus the classical Bombieri--Vinogradov theorem, with its maximum over reduced residue classes, supplies the remainder control uniformly in the fixed adversarial `N` and in `r`:

\[
\sum_{d\le X^{1/2}/(\log X)^B}
\max_{(c,d)=1}\left|\pi(X;d,c)-\frac{\operatorname{Li}(X)}{\varphi(d)}\right|
\ll_A \frac{X}{(\log X)^A}.
\]

Take

\[
D=X^{1/2}(\log X)^{-B},\qquad z=D^{1/2},\qquad s=\frac{\log D}{\log z}=2.
\]

The linear sieve has `F(2)=e^gamma`. Its local product here is

\[
V_{N,r}(z)=\prod_{\substack{2<\ell<z\\ \ell\nmid Nr}}
\left(1-\frac1{\ell-1}\right).
\]

Using Mertens and

\[
\frac{\ell-2}{\ell-1}
=\left(1-\frac1\ell\right)
 \left(1-\frac1{(\ell-1)^2}\right),
\]

we obtain the uniform upper asymptotic

\[
V_{N,r}(z)\le
\frac{2e^{-\gamma}}{\log z}\,C(N)\frac{r-1}{r-2}(1+o(1)),
\]

where

\[
C(N)=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)
\prod_{\substack{\ell\mid N\\\ell>2}}\frac{\ell-1}{\ell-2}.
\]

Primes dividing `N` but exceeding `z` only make the full `C(N)` larger, so the displayed inequality is safe for an upper bound.

The only mismatch between “prime `p`” and a sifted survivor is when the prime value `p` itself is below `z`. Across the original canonical bad-semiprime set, all representations with `p<Z`, where `Z` dominates all relevant `z`, are at most `pi(Z)`: for a fixed `p`, the integer `N-p` has at most one canonical factorization `rq` into two primes with `r<=q`. In the ranges below one may take `Z=N^{1/(4a)+o(1)}`, so this is `o(N/log^2 N)`.

Consequently, uniformly in the power-sized ranges used below,

\[
\#\{q\le X:q\text{ prime},\ N-rq\text{ prime}\}
\le (8+o(1))C(N)\frac{r-1}{r-2}\frac{X}{(\log X)^2}
+E_r(X),
\]

where the Bombieri--Vinogradov remainder satisfies, after choosing `A` arbitrarily large,

\[
\sum_r E_r(X_r)=o\left(C(N)\frac{N}{(\log N)^2}\right)
\]

for both `r`-ranges below. (Since `C(N)` is bounded below by the positive twin-prime product, an absolute `o(N/log^2 N)` error is sufficient.)

If `r|N`, then `N-rq` is divisible by `r`; if it is prime it must equal `r`. Thus each such `r` contributes at most one target triple, and all `r|N` contribute `O(omega(N))`, negligible.

## Branch I: `r<=R_0`

Here the bad inequality itself gives

\[
q<r^{1/b}.
\]

First remove `r<=N^eta`, with any fixed `0<eta<t_0`; choosing `eta` sufficiently small gives, even after discarding the condition that `p` is prime,

\[
\sum_{r\le N^\eta\atop r\text{ prime}}\pi(r^{1/b})
\ll N^{\eta(1+1/b)}=o(N/\log^2N).
\]

On `N^eta<r<=R_0`, apply the preceding sieve lemma with `X_r=r^{1/b}`. Its main terms satisfy

\[
\sum_{N^\eta<r\le R_0\atop r\text{ prime}}
\frac{r^{1/b}}{(\log r^{1/b})^2}
\ll \frac{R_0^{1+1/b}}{(\log N)^3}
=\frac{N}{(\log N)^3},
\]

by partial summation/PNT, because `R_0^{1+1/b}=N`. The correction `(r-1)/(r-2)=1+O(1/r)` is harmless. Hence the entire first branch contributes

\[
B_a^{(I)}(N)=o\left(C(N)\frac{N}{(\log N)^2}\right).
\]

This is why the main coefficient comes only from the second branch.

## Branch II: `R_0<r<=N^{1/2}`

Here

\[
N/r<r^{1/b},
\]

so positivity gives the active upper bound `q<N/r`. For an upper bound we now drop `q>=r`; this enlarges the set but preserves the target one-count before enlargement. Put `X_r=N/r`. The sieve lemma yields

\[
B_a^{(II)}(N)
\le (8+o(1))C(N)N
\sum_{R_0<r\le N^{1/2}\atop r\text{ prime}}
\frac1r\frac1{(\log(N/r))^2}
+o\left(C(N)\frac{N}{\log^2N}\right).
\]

The factor `(r-1)/(r-2)` has been replaced by `1`; its excess contributes only a lower-order term because it is `1+O(1/r)` and `r>=R_0=N^{t_0}`.

By PNT/partial summation, with `r=N^t`,

\[
\sum_{R_0<r\le N^{1/2}\atop r\text{ prime}}
\frac1{r(\log(N/r))^2}
=\frac{1+o(1)}{(\log N)^2}
\int_{t_0}^{1/2}\frac{dt}{t(1-t)^2}.
\]

An antiderivative is

\[
\log\frac{t}{1-t}+\frac1{1-t}.
\]

At `t=1/2` it equals `2`. At `t=t_0=b/(1+b)` it equals `log b+1+b=log(a-1)+a`. Therefore

\[
\int_{t_0}^{1/2}\frac{dt}{t(1-t)^2}
=2-a-\log(a-1).
\]

## Frozen independent coefficient

Combining the two branches gives, for every fixed `1<a<2`,

\[
\boxed{
B_a(N)\le
\left(8(2-a-\log(a-1))+o(1)\right)
C(N)\frac{N}{(\log N)^2}
}
\]

uniformly for the fixed adversarial even target `N` as `N->infinity`.

Thus

\[
K_{\rm BV}(a)=8(2-a-\log(a-1)).
\]

Diagnostic arithmetic (not used as a proof):

- `K_BV(1.9)=1.6428841252626118`, leaving margin `0.32991587473738826` below `1.9728`.
- The equation `K_BV(a)=1.9728` has root `a=1.880577423557391...`; hence this independent route beats `1.9728` for every fixed `a>1.880577423557391...`.

No claim near `a=1.768` is made by this route. It intentionally stops at the classical Bombieri--Vinogradov / standard linear-sieve interface.

## Provenance pending final audit

The formulas used above were independently checked against the current Li--Liu manuscript `arXiv:2606.05224v2`, which states the standard linear sieve in Lemma 2.3 and the Bombieri--Vinogradov estimate in (1.11); the local Goldbach product normalization agrees with its equation (1.3). The final RESULT will record primary-source/current-status checks and comparison provenance. No result of Li--Liu about existence of `(1+1.9)` is used in the derivation.

Goldbach remains OPEN.
