# Parent Route 072 — physical alpha-invariance for fixed-power hyperbolae and the grouping target

Date: 2026-08-29

Status: **promoted and independently hostile-audited by G133. The whole physical high-divisor scalar is arbitrary-log invariant across any fixed pair of fixed-power cutoffs below 1/2; compact-uniformity holds away from eta=0 and eta=1/2. The cancellation is not sectorwise. No Goldbach closure.**

## 1. Setup

Let
\[
\alpha_i=N^{\eta_i},\qquad 0<\eta_1<\eta_2<\frac12,
\]
with fixed exponents. Let `P(alpha)` denote the complete squarefree physical high-divisor sum, with the same proper-prime-power and nonprimitive conventions as Routes006/064/G119/G120.

The exact physical difference is the divisor annulus
\[
T_{12}=P(\alpha_2)-P(\alpha_1)
=
\sum_{\alpha_1<d\le\alpha_2}
\mu(d)\log d
\sum_{k<N/d}\mu^2(dk)\Lambda(N-dk),
\tag{1.1}
\]
up to the common audited bookkeeping.

This is an exact physical identity. The exact **centered** cutoff difference has in addition the off-divisor mean shell identified by G130/G119/G120.

## 2. Low-k annulus is power-small for every eta2<1/2

Choose
\[
K_0=\sqrt N(\log N)^R
\]
with `R` large enough for the repaired fixed-power Route011 theorem at both cutoffs.

If `k<K_0` and `d<=alpha_2`, then
\[
m=dk<N^{1/2+\eta_2}(\log N)^R.
\]
Since `eta_2<1/2` is fixed, this is `N^{1-c}` up to polylogarithms for some `c>0`. Counting incidences and restoring all fixed divisor/log weights therefore gives
\[
T_{12}^{k<K_0}=O_A(N/\log^A N)
\]
for every fixed `A`.

This generalizes G130's sharper `N^{5/6+o(1)}` bound at `eta_2=1/3`.

## 3. High-k annulus is a difference of legal whole physical Route011 blocks

Partition `k>=K_0` into common dyadic blocks `I_H`. For each block,
\[
T_{12,H}=P_H(\alpha_2)-P_H(\alpha_1).
\]
The G44/G97/G98/G108 repaired Route011 proof controls the **whole original physical block** for every fixed `0<eta<1/2`; it does not require the annulus to be factor-restricted. Asking for spare logarithms and summing `O(log N)` blocks yields
\[
T_{12}^{k\ge K_0}=O_A(N/\log^A N).
\]
Hence, for every fixed `0<eta_1<eta_2<1/2`,
\[
\boxed{
P(N^{\eta_2})-P(N^{\eta_1})
=O_{A,\eta_1,\eta_2}(N/\log^A N)
}
\tag{3.1}
\]
for every fixed `A`. G133 independently audited this statement, including the unequal top cutoffs and partial top blocks.

The strongest uniform version certified by the same inputs is: for each fixed `delta>0`, uniformly on
\[
\delta\le\eta_1<\eta_2\le\frac12-\delta,
\]
\[
\boxed{
P(N^{\eta_2})-P(N^{\eta_1})
=O_{A,\delta}(N/\log^A N).
}
\tag{3.2}
\]
No lower bound on `eta_2-eta_1` is required. Uniformity as `eta_1->0` or `eta_2->1/2` is not supplied by the audited coefficient/support estimates.

This proof is independent of the tautological identity `P(alpha2)-P(alpha1)=-(S1(alpha2)-S1(alpha1))`: it uses only annulus support below the root threshold and legal whole-block prime distribution above it.

## 4. Centered alpha-invariance is even stronger bookkeeping-wise

The fixed-power mean theorem gives
\[
M_\triangle(N;N^{\eta_i})
=-\mathfrak S(N)C_\mu(N)+O_A(N/\log^A N),
\]
so (3.1) immediately reproduces
\[
\mathcal E_\triangle(N;N^{\eta_2})
-
\mathcal E_\triangle(N;N^{\eta_1})
=O_A(N/\log^A N),
\]
including the already-audited nonprimitive correction.

Thus both the physical scalar and the centered scalar are essentially independent of the fixed-power cutoff. What changes violently with eta is only their **factor/Omega decomposition**.

## 5. Consequence: there is already a large hidden cross-sector cancellation

G121/G123/G128/G129/G130 exhibit individual cells whose coefficient changes by a fixed multiple of `log N` when eta moves, or remains permanently negative:

- rough positive semiprimes can become negative nonrough semiprimes;
- rough negative Omega3 cells can acquire an additional negative derivative;
- positive rough Omega4 cells can also become derivative-negative;
- the G123 one-small-factor semiprime can remain unchanged under the transport;
- convex mixtures retain invariant semiprime and pure-parity Omega3 families.

Yet (3.1) says the sum of **all** physical changes is arbitrary-log small. Therefore cancellations between these factor geometries are not optional heuristics; they are forced by an independently proved analytic identity.

This gives a methodological no-go:

> Any architecture that isolates these factor/Omega sectors and takes absolute values before their natural whole-block recombination destroys a cancellation already known to be of order much larger than the final `N/log N` reserve.

G118's order-N transition subboxes are a concrete witness of the size of the cancellation being lost.

## 6. The new grouping problem

The useful target is no longer “bound each bad sector.” It is:

> Find a grouping/coarsening of the exact Route006 physical/centered cells which is fine enough for a modern theorem to apply, but coarse enough to preserve the fixed-power alpha-annulus cancellation of (3.1) and the Mobius signs exposed by Routes069/070.

A legal grouping should satisfy all three conditions.

1. **Whole-mean compatibility:** it must not introduce a factor-restricted recentering.
2. **Pre-Cauchy sign retention:** least-prime/Mobius signs must remain before the first large Cauchy or positivity step.
3. **Analytic theorem interface:** after grouping, the object should fit a known or narrowly extensible Type-II/dispersion/circle estimate.

Route070's special `q=pc` coefficient is one candidate grouping. A cutoff-annulus grouping is another. Sectorwise Chen/Wu weights are not: their source proofs use positivity and erase exactly the signs needed here.

## 7. Scope

Physical alpha-invariance does not prove Goldbach and does not make any individual semiprime/Omega3 cell small. It explains why sharp-cutoff optimization, convex smoothing, and naive sector excision cannot by themselves improve the global scalar: they are different decompositions of an object whose whole physical value is already rigid to arbitrary logarithmic accuracy.

The next theorem should therefore target a **coarse signed packet**, not an isolated factor geometry.

Goldbach remains open.
