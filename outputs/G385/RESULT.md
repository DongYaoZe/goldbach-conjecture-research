# G385 RESULT — exact theorem-good prime selector upgrades tagged components to anatomy deletion

Status: **PROVED SELECTOR / INTERFACE LEMMA. Route149-dependent anatomy consequences are conditional on Route149's separate component certification. Goldbach OPEN.**

## Main conclusion

Yes. There is a legal exact weighted selector that assigns an entire squarefree `u`-fiber to theorem-good prime divisors without introducing forbidden outer-prime dependence into the Fouvry--Shparlinski Lemma-2.4 residual coefficient.

Let `G` be any deterministic union of theorem-good prime cells and, for squarefree `u>1`, set

\[
\Omega_G(u)=\#\{p\mid u:p\in G\}.
\]

Define

\[
\boxed{
\lambda_p(u)=
\begin{cases}
\displaystyle \frac{1_G(p)}{\Omega_G(u)},&\Omega_G(u)>0,\\[6pt]
\displaystyle \frac1{\omega(u)},&\Omega_G(u)=0,
\end{cases}
\qquad p\mid u.
}
\tag{385.1}
\]

Then

\[
\boxed{\sum_{p\mid u}\lambda_p(u)=1.}
\tag{385.2}
\]

Since on squarefree support

\[
\kappa(u)=-2\kappa(u/p)\qquad(p\mid u),
\]

we have the exact selected peel

\[
\boxed{
\kappa(u)=-2\sum_{p\mid u}\lambda_p(u)\kappa(u/p).
}
\tag{385.3}
\]

This replaces the all-prime logarithmic identity when anatomy selection is desired.

## Exact Fouvry--Shparlinski interface

I independently checked Fouvry--Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150 (2011), Lemma 2.4, printed pp.294--295. Their double sum is

\[
\mathfrak S(a,q,\beta,L,M,(M_\ell))
=
\sum_{\ell\le L\atop(\ell,q)=1}
\left|
\sum_{m\le M_\ell\atop(m,q)=1}
\beta_m e_q(a\bar\ell\bar m)
\right|,
\]

where `(beta_m)` is one arbitrary complex sequence independent of the outer variable `ell`; only `||beta||_infty` enters the bound. The source allows `1<=M_ell<=M` and assumes `L,M<=q`.

Primary PDF SHA-256:

`DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`.

Now take a theorem-good outer prime `p in G` and write `u=pr`. Because `u` is squarefree,

\[
\Omega_G(u)=1+\Omega_G(r),
\]

so (385.1) becomes

\[
\boxed{
\lambda_p(pr)=\frac1{1+\Omega_G(r)}.
}
\tag{385.4}
\]

Hence the residual coefficient is exactly

\[
\boxed{
\beta_r^{(G)}
=\mu^2(r)\frac{\kappa(r)}{1+\Omega_G(r)},
}
\tag{385.5}
\]

which has **no dependence on the outer prime `p`**, the modulus `q`, or the Poisson frequency. Also

\[
|\beta_r^{(G)}|\le |\kappa(r)|\le\tau(r)=r^{o(1)},
\]

so it fits Lemma 2.4's exact coefficient class.

On the no-good branch `Omega_G(u)=0`, the fallback gives

\[
\lambda_p(pr)=\frac{1_{\Omega_G(r)=0}}{1+\omega(r)},
\]

which is likewise a one-variable residual coefficient. Thus (385.1) is a global partition of unity, not merely a partial good-sector definition.

## The squarefree `p|r` coupling is harmless

The exact reindexing has `p\nmid r`. To use Lemma 2.4, enlarge to all squarefree `r` and subtract `p|r`. In one cell `p~P`, `r~R`, the diagonal has only `O(RN^{o(1)})` pairs; restoring `q~Q` costs

\[
Q R N^{o(1)}.
\]

At the Route149 root `Q=N^{1/2}`, `R=N^{\beta-\tau}`, and every Route149-good cell has `R<Q` by fixed margin. Therefore this is a fixed-power error. At the lowest integrated threshold

\[
\tau=3\beta-3/2,
\]

its exponent is

\[
\frac12+\beta-\tau=2-2\beta<1
\]

for every fixed `beta>1/2`.

## Component-to-anatomy theorem

Let `G` be a union of `O(log N)` dyadic prime cells. Suppose each tagged-prime cell has a fixed-power estimate uniform for every residual coefficient `c_r` with `|c_r|<=N^{o(1)}`. Then the **entire squarefree anatomy**

\[
\boxed{\Omega_G(u)>0}
\]

is deleted with fixed power: use (385.5) in each cell, sum the logarithmically many cells, and add the power-saving `p|r` diagonal.

Thus the presence of one theorem-good prime divisor really does suffice; hard small tags of the same `u` receive selector weight zero.

For Baker/Route143 cells the reweighting is also legal because those arguments restore the residual family absolutely, so division by `1+Omega_G(r)` can only improve their bounds.

## Consequence for Route149

Route149's candidate good prime scales are

\[
I_1(\beta)=(3\beta-3/2,\,2-3\beta),
\]

\[
I_2(\beta)=(4\beta-2,\,3/2-2\beta),
\]

for `1/2<beta<7/12`, with fixed boundary margins.

Therefore, **if Route149 survives its own separate hostile weight/interface audits**, G385 upgrades it from a tagged-component statement to:

\[
\boxed{
\text{every squarefree }u\asymp N^\beta\text{ containing a prime }p=N^{\tau+o(1)}
\text{ with }\tau\in I_1\cup I_2
\text{ is deleted as a whole }u\text{-fiber}.}
\]

For `1/2<beta<4/7`, the union is the single interval

\[
(a,b)=(3\beta-3/2,\,3/2-2\beta),
\qquad a+b=\beta.
\]

Hence the Route149-only no-good remainder has, away from theorem-boundary collars, one of exactly two shapes:

1. all prime factors of `u` are at most `N^a`;
2. `u=pr` with a unique prime `p>=N^b` and `r<=N^a`.

Indeed `2b>beta` in this range and `beta-b=a`.

## Integrated current H5 anatomy map

Combine the selector with Route150's tagged-scale union of Route149 candidate plus certified Baker/Route143 components. Put

\[
a=3\beta-3/2,
\qquad
b=3/2-2\beta,
\qquad
c=12\beta-6.
\]

All statements retain fixed positive margins from theorem boundaries.

### `10/19<beta<15/28`

Route150's component map covers every `tau>a`. G385 upgrades this to

\[
\boxed{
P^+(u)\le N^{a+\varepsilon}
}
\]

for every surviving primitive squarefree `u`, for any fixed theorem margin `\varepsilon>0` after the corresponding boundary collar is reserved.

Thus, conditional on Route149, the only primitive squarefree anatomy left in this beta range is the **very-small-prime smooth core**.

At the old BC wall,

\[
\beta=10/19,\qquad a=3/38.
\]

### `15/28<beta<13/24`

The tagged survivor scales are

\[
\tau\le a
\]

and

\[
b\le\tau\le c.
\]

After G385's selector, every surviving `u` has all prime factors in those survivor sets. Since

\[
2b-\beta=3-5\beta>0,
\]

there is at most one middle-collar prime. If present, its residual product has exponent at most

\[
\beta-b=a.
\]

So the remaining primitive squarefree anatomy is exactly, up to fixed boundary collars:

\[
\boxed{
\text{all-small core}
\quad\text{or}\quad
u=pr,\;
N^b\lesssim p\lesssim N^c,\;
r\lesssim N^a.}
\]

At `beta=15/28`, `b=c=3/7`; at the strict Route149/Route143 endpoint `beta=13/24`, `a=1/8`, `b=5/12`, `c=1/2`. No endpoint theorem is claimed.

## Requested selector tests

- **Largest prime:** raw selector gives `1_{P^+(r)<p}`, so the residual coefficient depends on outer `p`; direct Lemma-2.4 insertion is illegal. Interlacing-prime incidence matrices are triangular of growing rank, ruling out a cheap exact finite discrete tensorization.
- **First crossing:** same moving-threshold problem; exact interlacing matrices again have growing rank.
- **Log partition:** piecewise-constant weights on dyadic cells are directly legal. General positive weights tensorize exactly via
  \[
  \frac{w(p)}{w(p)+W(r)}
  =\int_0^\infty w(p)e^{-tw(p)}e^{-tW(r)}dt.
  \]
  In particular
  \[
  \frac{\log p}{\log p+\log r}
  =\int_0^\infty (\log p)p^{-t}r^{-t}dt.
  \]
- **Randomized/tensorizable:** choosing uniformly among good divisors has probability exactly (385.1); exponential races give the general weighted selector above. The deterministic expectation weights are exact, so no probabilistic error is introduced.

## Reproducibility

`outputs/G385/check_selector.py` verifies exactly:

- the partition of unity and selected kappa identity for 3041 squarefree `u<5000`;
- formula (385.4) and the no-good fallback;
- full-rank raw largest/first-crossing incidence matrices;
- all quoted Route149/Route150 rational boundaries;
- the diagonal power inequality.

It exits with `all exact checks passed`.

## Scope guardrail

This result solves the **component-to-anatomy selector obstruction** on the primitive squarefree peel. It does **not** independently certify Route149's still-separate exact-weight theorem mapping, and it does not solve nonprimitive, nonreduced, squarepart, `u=1`, or the final all-small core. Goldbach remains OPEN.
