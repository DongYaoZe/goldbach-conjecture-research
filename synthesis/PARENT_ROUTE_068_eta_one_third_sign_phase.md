# Parent Route 068 鈥?the eta>1/3 sign phase: rough composites become favorable, boundary crossings become the only parity source

Date: 2026-08-29

Status: **promoted structural reduction after independent hostile audits G119/G120/G121/G123. The rough-composite sign phase begins at eta=1/3 inclusive. The stronger claim that all remaining negativity is confined to smooth-core crossings is refuted. No Goldbach closure.**

## 1. Setup

Take a fixed-power admissible cutoff

\[
\alpha=N^\eta,
\qquad \frac13\le\eta<\frac12.
\]

G97/G98 independently verify the complete fixed-power Route006 infrastructure in this range: low side, triangular mean, and repaired high-`k` wedge all retain arbitrary logarithmic accuracy.

For squarefree complements, the parent full-centered kernel has the candidate form

\[
E_m(\alpha)
=W_{\rm high,\alpha}(m)+\mathfrak S(N)\mu(m)
\]

up to the already-audited negligible bookkeeping. G119 and G120 independently hostile-audited this full-centered formula, including the complete off-divisor mean and negligible nonprimitive correction. G121 then independently audited the eta-sign consequence.

## 2. Exact rough-composite sign

Suppose `m<N` is squarefree composite and

\[
P^-(m)>\alpha=N^\eta.
\]

If `Omega(m)>=3`, then

\[
m>\alpha^3=N^{3\eta}\ge N,
\]

a contradiction. Therefore every such composite is necessarily a semiprime:

\[
\boxed{P^-(m)>N^\eta,\quad m<N,\quad m\text{ composite},\quad\eta\ge1/3
\Longrightarrow \Omega(m)=2.}
\]

Hence

\[
\mu(m)=+1.
\]

The only low divisor is 1, so

\[
W_{\rm low}=W_{\rm high}=0.
\]

Consequently, under the full-centered kernel formula,

\[
\boxed{E_m(\alpha)=+\mathfrak S(N)+o(1)}
\]

pointwise on the entire alpha-rough composite sector. This sector cannot contribute to the large negative counterexample witness and may be discarded in a lower bound.

This is qualitatively different from a subpower cutoff: with `alpha=N^{o(1)}`, rough complements can have arbitrarily many prime factors and retain both M枚bius signs.

## 3. Where negative parity can now live

Every negative composite contribution must lie in

\[
P^-(m)\le\alpha.
\]

Thus the parity obstruction is forced onto complements containing at least one explicit prime factor `p<=N^eta`.

For a semiprime `m=pq` with `p<=q`, the full physical coefficient is explicit:

- if `pq<=alpha`, then every divisor is low, so `W_high=0` and the centered coefficient is `+S(N)`;
- if `p<=alpha<q`, then `W_high=-log p`, so the centered coefficient is
  \[
  S(N)-\log p;
  \]
- if `p,q<=alpha<pq`, then the only high divisor is `pq`, so the centered coefficient is
  \[
  S(N)-\log(pq).
  \]

Thus even the first nonrough semiprime layer is sign-indefinite and is usually negative when its small-core logarithm exceeds the singular-series coefficient.

For `Omega(m)=3`, `mu(m)=-1`, so the singular-series part itself is negative. In the unique-small-prime case

\[
m=pr,\qquad p\le\alpha<P^-(r),
\]

where `r` is necessarily either prime or semiprime, the physical coefficient is `W_high=-log p` and the full centered coefficient is

\[
-\log p-\mathfrak S(N)\mu(r).
\]

Hence the eta>1/3 trick does not remove the nonrough parity layers; it only makes the rough sector favorable.

## 4. Smooth-core formulation

Let

\[
a=a_\alpha(m):=\prod_{\substack{q\mid m\\q\le\alpha}}q
\]

be the complete squarefree `alpha`-smooth prime-factor core, and put `m=ar` with `P^-(r)>alpha`.

For `eta>1/3`, the rough remainder satisfies

\[
\Omega(r)\le2.
\]

If `a<=alpha`, then every low divisor involving no rough prime is exactly a divisor of `a`, while every divisor involving a prime of `r` is high. Therefore

\[
W_{\rm low}(m)
=-\sum_{d|a}\mu(d)\log d
=\Lambda(a).
\]

Consequently:

- `a=1`: rough composite sector, favorable as above;
- `a=p` prime: `W_high=-log p`, the unique-small-prime boundary;
- `a` squarefree composite with `a<=alpha`: `W_high=0`; only the parity term `S(N)mu(a)mu(r)` remains.

However this does **not** localize all negative centered mass to derivative/boundary crossings. G121 gives exact primitive examples with a squarefree composite core `a<=alpha`, `Lambda(a)=0`, hence `W_high=0`, but `S(N)mu(a)mu(r)<0`. The safe conclusion is only that all negative mass is **nonrough** (`a>1`), not that it has `a>alpha` or `W_high!=0`.

If `a>alpha`, the low divisors form only a truncated portion of the Boolean divisor lattice of `a`; Route062's small-prime boundary identities apply, but the whole-core product can have fixed-power size and no support-negligibility follows automatically for eta>1/3.

## 5. New tradeoff

The advantage of `eta>1/3` is sign-theoretic:

\[
\text{all rough composites are positive centered mass.}
\]

The disadvantage is geometric. G108's simple low-`k` boundary support bound is

\[
m\ll \alpha^2\sqrt N\,\mathrm{polylog}(N)
=N^{1/2+2\eta+o(1)},
\]

which is power-negligible only for `eta<1/4`. Thus the regime that makes rough parity sign-definite lies on the opposite side of the regime where all small-prime boundary packets become trivial by support.

This creates a real phase tradeoff:

- `eta<1/4`: boundary support is cheap, but alpha-rough complements can have at least 4 prime factors and both M枚bius signs;
- `1/4<eta<=1/3`: rough complements have at most 3 prime factors, so the only negative rough parity is `Omega=3`;
- `eta>=1/3`: rough composite sector is entirely positive, but the remaining whole nonrough sector is not support-small.

A successful architecture must exploit one side of this tradeoff rather than optimizing only coefficient size.

## 6. Next questions

1. Can the eta>=1/3 **whole nonrough sector** be bounded from below sharply enough using Chen/Wu switching or a parity-sensitive signed sieve, while retaining or judiciously using the favorable rough semiprime sector?
2. Is there a one-sided exact weight on the smooth core `a` that preserves enough of the positive `S(N)mu(m)` contribution to beat the Route010 counterexample margin without encountering the linear-sieve parity lower-bound zero?
3. Is an intermediate eta just below 1/3 preferable because only rough `Omega=3` is negative and can perhaps be treated by the already-developed reciprocal/Omega3 machinery?

## 7. Classification

- rough composite has `Omega=2` for eta>=1/3: **proved exact; endpoint included by strict roughness**;
- rough-composite physical high coefficient is zero: **proved exact**;
- rough-composite full centered coefficient is positive `+S(N)+o(1)`: **independently audited by G119/G120/G121**;
- all counterexample negative mass is thereby localized to the broader nonrough sector `P^-(m)<=alpha`: **audited modulo negligible bookkeeping**;
- `a<=alpha` smooth-core formula `W_low=Lambda(a)`: **proved exact**;
- eta>1/3 closes all remaining sectors: **false / not claimed**;
- boundary support is automatically negligible in this eta range: **false**;
- Goldbach conjecture: **open**.

## Bottom line

The fixed-power hyperbola has a previously underused sign phase at `eta>1/3`: every alpha-rough squarefree composite is forced to be a semiprime, hence has positive M枚bius sign. If the full-centered Route064 formula survives audit, the entire rough-composite part of the counterexample discrepancy is favorable and may be dropped from a lower bound. The unresolved parity then lives only on explicit small-prime/smooth-core crossings. The cost is that these boundary crossings are no longer support-negligible, so the next question is a one-sided Chen/Wu/beta-sieve estimate for those crossings, not another root-semiprime distribution theorem.
