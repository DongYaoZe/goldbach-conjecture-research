# G287 RESULT — localization/no-free-lunch hardness certificate

Date: 2026-08-30  
Durable child: `goldbach-g287-260830`  
Logical session: `s_01da52aef7e1b159bf9348eb`  
Session run: `r_25fb41fa8ced0addf725d5cf`

## Verdict

**Negative certificate.** The Route118 selector coefficient has an exact support gap

\[
\boxed{c_R(1)=1,\qquad c_R(q)=0\ (2\le q\le R),}
\]
so `q=1` is an algebraic atom separated from every nonzero correction by the whole interval `(1,R]`. Consequently any proposed theorem that is stable under ordinary smooth/dyadic/Mellin localization in `q` automatically contains the singleton `q=1` theorem. There is no localization loss.

Applied after the actual-modulus Type-I deletion, that atom is the fixed-target two-sign core

\[
\boxed{
T_1^{>}(N)=
\sum_{\substack{dk+y=N\\y>R\\d>N^{1/2}(\log N)^{-B}}}
\mu(d)\mu(y)\log k.
}
\]

If the theorem is also stable under sufficiently fine `k` localization, the fixed `k=2` slice is

\[
\boxed{
-(\log2)
\sum_{\substack{N^{1/2}(\log N)^{-B}<d<N/2-R/2}}
\mu(d)\mu(N/2-d)1_{N/2-d\ {m odd}},
}
\]
a parity-restricted fixed-target additive two-Möbius correlation requiring `o(N/log N)` for every sufficiently large even `N`.

Separately, Route117's transformed residual has a genuine fixed `m=2` survivor

\[
\boxed{
U_2(N)=
-\sum_{Q_*<x<(N-R)/2}
F_{Q_0/2}(x)\mu(N-2x),
}
\]
where

\[
F_{Q_0/2}(x)=\sum_{d|x,\ d>Q_0/2}\mu(d)\log(x/d).
\]
Thus any theorem stable under localization in that transformed `m` variable must also handle a maximally unbalanced reflected Möbius/high-divisor-prime-detector correlation. A “balanced Type-II only” interface does not cover the certified residual.

This does **not** rule out a theorem for the one fixed signed selector aggregate itself. The no-go applies to theorem classes whose localization/norm promises let one extract the atom or fixed slices.

## Averaging source

**None over the Goldbach target.** `N` remains fixed throughout.

The only sums are internal averages over `q,d,k,b,m` (or `x`). The obstruction survives precisely because localization can freeze `q=1`, then possibly `k=2` or transformed `m=2`, while `N` is still fixed. No theorem-facing average over `N`, additive shift, or target family appears.

On selector-retained shares `y` with

\[
s_R(y)\le R
\]
(and in particular on every `R`-rough share `P^-(y)>R`), every nonzero `q>1` correction vanishes termwise at that same share. Therefore the q>R band cannot provide same-share averaging/cancellation there; any successful use of the fixed signed aggregate must exploit cancellation across **different additive shares**.

## Fixed-N audit

The no-free-lunch statements are exact at each fixed even `N`.

1. **q atom.** If a multiplier class contains a function `w_R` with
   \[
   w_R(1)=1,\qquad w_R(q)=0\ (q>R),
   \]
   then, because `c_R(q)=0` on `2<=q<=R`,
   \[
   \sum_q c_R(q)w_R(q)T_q=T_1
   \]
   identically. A standard scaled smooth cutoff supplies such a multiplier.
2. **rough retained shares.** If `s_R(y)<=R`, a nonzero `q>1` with `q|y` would force `rad(q)|s_R(y)` and `rad(q)>R`, contradiction. Hence q-correction is absent termwise on the hard retained support.
3. **fixed k=2.** After q=1 localization there is still no target averaging; the theorem must cancel `mu(d)mu(N/2-d)` pointwise in `N`.
4. **fixed transformed m=2.** The post-BV Route117 survivor permits `m=2` with `bd` large, so fixed `N` remains fatal even in the highly unbalanced sector.

The certificate therefore identifies a theorem-interface issue rather than a failure of a particular proof technique: localization stability itself silently upgrades the claimed theorem to a fixed-target correlation theorem.

## Quantitative ledger

Let

\[
L=\log N,\qquad
R=\exp((\log\log(3N))^3),
\]

\[
Q=N^{1/2}L^{-B},
\qquad
Q_A=R\exp(C_A\log(2R)\log L)
=\exp(O_A((\log\log N)^4))=N^{o(1)}.
\]

The Route118 q-support after tail deletion is contained in

\[
\{1\}\cup(R,Q_A].
\]

Project coefficient bounds are

\[
\sum_q\frac{|c_R(q)|}{q}\ll(\log R)^2,
\qquad
\sum_q\frac{|c_R(q)|\tau(q)}q\ll(\log R)^4,
\]
but these do not suppress the atom because `c_R(1)=1`.

The required closure scale is

\[
\boxed{o(N/L).}
\]

For the fixed `k=2` slice the summation length is `asymp N`; termwise absolute values give `O(N)`, and raw Cauchy gives the same `O(N)` scale. They miss `o(N/L)` by a full logarithm.

For q-norm statements, writing `A_q=c_R(q)T_q`:

- `sup_q|A_q|<=E`, `sum_q|A_q|<=E`, or `(sum_q|A_q|^2)^{1/2}<=E` each imply `|T_1|<=E` with **no loss**;
- a dyadic q theorem valid at the block `1<=q<2` is exactly the q=1 theorem;
- a smooth/Mellin-localizer theorem containing the support-gap atomizer extracts q=1 with **no loss**;
- a normalized `L^p` average over `M` q-values only implies
  \[
  |T_1|\le M^{1/p}E.
  \]
  With only the crude `M<=Q_A`, the extraction factor is at most `N^{o(1)}` but is not known to be polylogarithmic. Hence a normalized full-band `L^2` theorem can be genuinely weaker if it does **not** also promise localization stability.

For the transformed `m=2` countertest, set

\[
Q_0=N^{1/2}L^{-B_0},\qquad
Q_*=N^{1/2}L^{-B_*(A)}.
\]
Then

\[
U_2(N)=
-\sum_{Q_*<x<(N-R)/2}F_{Q_0/2}(x)\mu(N-2x),
\]
with `x` ranging to order `N`; no balance condition forces `m` to grow.

## Primary-source ledger

**No external theorem is actually used in the G287 proof.** The certificate is algebraic and rests only on exact identities already recorded in the project sources listed below. Therefore there is no external theorem/page/uniformity hypothesis to import or verify for this result.

Project sources independently read:

- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md` — exact q=1/two-Möbius residual after the previously certified collar;
- `synthesis/PARENT_ROUTE_116_centered_nonboundary_prime_selector_candidate.md` — reduction to `$P_R(N)=(\Lambda\oplus\nu_R)(N)$`;
- `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md` — transformed residual and explicit survival of highly unbalanced sectors, including `m=2`;
- `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md` — exact `nu_R=c_R*mu`, `c_R(q)=0` for `2<=q<=R`, q-tail scale, and actual-modulus Type-I survivor;
- `synthesis/PARENT_ROUTE_120_selector_zero_moment_but_first_log_moment_revives.md` — smooth-test/Mellin guardrail;
- `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md` — same-share selector projection and q=1 identification;
- `synthesis/PARENT_ROUTE_122_quantitative_polynomial_uniformity_near_miss.md` — confirms that currently mapped polynomial-Möbius technology averages a common shift rather than supplying this fixed-target theorem.

Finite pure-Python checks corroborated the selector identity, the fixed-k parity transform, and the transformed `m=2` regrouping. They are not used as infinite proof inputs.

## Reusable statement

### Atomic localization barrier lemma

Let `S={1}\cup S_+` with `S_+\subset(R,\infty)`, let `c_1=1`, and let `T_q` be arbitrary. Suppose a theorem class `W` satisfies

\[
\left|\sum_{q\in S}c_qw(q)T_q\right|\le E(N)
\qquad(w\in W).
\]

If the linear span of `W` contains the atom `1_{q=1}` on `S` with coefficient `ell^1` norm at most `C`, then

\[
\boxed{|T_1|\le C E(N).}
\]

For the Route118 support, an ordinary single smooth support-gap cutoff gives `C=1`. Hence any `o(N/log N)` theorem uniform under such q localization already proves the q=1 fixed-target hard slice.

If, in addition, the theorem is stable under a multiplier class in `k` that spans `1_{k=2}` with bounded norm, it also proves

\[
\boxed{
\sum_{Q<d<N/2-R/2}
\mu(d)\mu(N/2-d)1_{N/2-d\ {m odd}}
=o(N/\log N)
}
\]
for every sufficiently large even `N`.

Likewise, any theorem for the Route117 transformed survivor that is stable under singleton localization in the factor variable `m` must prove the fixed `m=2` bound `U_2(N)=o(N/log N)` above.

### Sharp theorem-class classification

The following promises are therefore **hardness-preserving / no-free-lunch** at the desired scale:

- per-modulus bounds including q=1;
- unnormalized q-`L^1` or q-`L^2` bounds at `o(N/log N)`;
- q-dyadic statements valid down to the singleton block `[1,2)`;
- smooth q-localizer estimates uniform under standard scaled cutoffs;
- Mellin multiplier estimates strong enough to reconstruct such compact smooth cutoffs;
- q-localized estimates plus fine k-localization down to `k=2`;
- transformed residual estimates plus m-localization down to `m=2`.

The following are **not** ruled out by this certificate:

- one theorem for the single fixed signed `c_R` aggregate with no localization-uniformity promise;
- q>R-only theorems, provided q=1 is handled by a genuinely new coupled mechanism;
- global cross-share cancellation between q=1 retained shares and q>R excluded shares;
- normalized q-`L^2` statements whose atom-extraction loss is not controlled and which are not localization-stable.

This is the strongest reusable no-go: **ordinary localization stability is not a harmless convenience here; because of the selector support gap it is equivalent to accepting the isolated q=1 hard slice.**

## Goldbach

**OPEN.** No closure is claimed.


