# Parent Route 025 — joint regrouping / balanced-semiprime obstruction

Date: 2026-08-29

Status: **proved theorem-interface obstruction, independently hostile-audited by G53.**

This route repairs an important quantifier issue exposed by G52.  Route022's function `Tmax(nu)` maximizes not only over MainProp slot assignments but also over semiprime factor proportions.  Therefore `Tmax(2/5)>1/2` does **not** imply that a fixed balanced semiprime box is admissible after regrouping a pure fivefold Heath–Brown block.

## 1. Joint witness

Consider the legal pure `j=5` Heath–Brown dyadic block

\[
m_1=\cdots=m_5=1,\qquad n_1,\ldots,n_5\asymp x^{1/5}.
\]

Pair it with a balanced squarefree semiprime modulus box

\[
d=pr,\qquad p,r\asymp x^{T/2},\qquad T>1/2
\]

in the Goldbach-size-residue case `rho=1`.

Any nonempty product of the five positive-length original `n_i` has exponent in

\[
\{1/5,2/5,3/5,4/5,1\}.
\]

The MainProp condition `N^2Q_2Q_3^2<x^{1-o(1)}` already implies `nu<1/2`; hence the only possible Type-II exponents obtainable from direct subproduct regrouping are

\[
\boxed{\nu=1/5\ \text{or}\ \nu=2/5.}
\]

## 2. `nu=1/5`

Route020, hostile-audited by G50, proves that for `rho=1` no direct squarefree-semiprime slot assignment has total modulus exponent `T>1/2`, for any factor ratio.  Hence the balanced box is excluded.

## 3. `nu=2/5`: factor ratio must also be tracked

Set the zero-epsilon boundary `T=1/2`, write the smaller prime exponent as

\[
a\le b,\qquad a+b=1/2,
\]

and enumerate all nine maps of the two prime factors into the three MainProp slots (allowing both factors in the same slot).  With `theta=7/32`, the MainProp closure is

\[
u_1\le\nu,
\]
\[
2\nu+u_2+2u_3\le1,
\]
\[
7/32+\nu+u_1+5u_2+2u_3\le2,
\]
\[
(7/16)(\nu+u_3-u_2)+\nu+u_1+5u_2+2u_3\le2.
\]

Exact rational enumeration gives

\[
\boxed{\text{feasible at }\nu=2/5,T=1/2\iff 1/10\le a\le1/5.}
\]

The principal feasible assignment is the smaller factor in `Q2` and the larger in `Q1`: then

\[
u_1=b=1/2-a\le2/5\iff a\ge1/10,
\]

while condition B gives

\[
a\le1/5.
\]

The remaining inequalities are weaker on this interval.  The `Q3,Q1` permutation contributes only the endpoint `a=1/10`; all other assignments add no points.

In particular the balanced point

\[
\boxed{a=b=1/4}
\]

fails every one of the nine assignments already in the zero-epsilon closure.  Since the actual theorem has strict negative epsilon margins, the same failure persists uniformly in a fixed neighbourhood of the balanced point and for `T>1/2` sufficiently close to `1/2`.

## 4. Consequence

Therefore the pure fivefold block plus a balanced beyond-square-root semiprime modulus is a genuine **joint** obstruction to the architecture

> fix a Heath–Brown `j`-layer, regroup arbitrary original integer variables into a single MainProp `N` variable, then directly assign the two original modulus primes to MainProp slots.

Neither `nu=1/5` nor `nu=2/5` can treat this joint box.

This repairs the over-optimistic reading of G52's `Tmax(2/5)=477/800`: that number is attained only after optimizing the semiprime factor proportions.  It does not apply to balanced `p,r`.

## 5. What this does **not** prove

This is still not a Goldbach obstruction theorem.  In particular it does not exclude:

1. cancellation between different Heath–Brown `j`-layers (Route023 proves such cancellation is real);
2. a theorem acting before the modulus is assigned to `Q1,Q2,Q3`;
3. a new weighted DoubleDivisor theorem allowing grouped distinguished variables;
4. a semiprime-specific large sieve / character-moment theorem;
5. moving part of the modulus into a genuinely new analytic variable rather than a MainProp slot.

It does show that ordinary within-layer regrouping alone does not remove the balanced-semiprime core.

## 6. Reproducibility

`outputs/PARENT/route025_joint_regrouping_semiprime_probe.py` enumerates all nine slot assignments with exact rational arithmetic and verifies the interval `[1/10,1/5]`, including failure of the balanced point at `nu=1/5` and `nu=2/5`.

Classification:
- joint `j=5` / balanced-semiprime MainProp mismatch: **candidate proved theorem-interface lemma**;
- universal obstruction to cross-`j` or new semiprime methods: **not claimed**;
- Goldbach conjecture: **open**.


## 7. Independent hostile audit

G53 independently enumerated all original-variable subproducts/complement orientations, all nine semiprime slot assignments, source epsilon losses, Fundamental, DoubleDivisor, Maynard triple-divisor, and N/M swaps. It verified the `[1/10,1/5]` zero-slack interval, the open epsilon-shrunken interval, and an explicit open near-balanced `T>1/2` box with fixed exponent margins. No direct theorem-interface loophole was found. G53 also confirms the scope limitation: cross-j cancellation, further Buchstab/factor decomposition, weighted DoubleDivisor, and pre-MainProp transformations remain outside this obstruction.
