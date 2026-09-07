# U64 — exact h-numerator injectivity and the effective-modulus large-sieve barrier

Date: 2026-09-07. Status: **proved structural lemma and route obstruction**.

Keep a distinct-giant active pair
\[
q_1=ga\pi_1,qquad q_2=gb\pi_2,qquad (a,b)=1,
\]
with (r_i\asymp R=H^2), (\pi_i\asymp G), and (0<|h_i|\le HN^{o(1)}). Put
\[
C=[q_1,q_2]=gab\pi_1\pi_2,
\qquad E(h_1,h_2)=b\pi_2h_1-a\pi_1h_2,
\qquad A_N=NE.
\]

U62 gives (C\nmid A_N), and its proof in fact gives ((A_N,\pi_1\pi_2)=1). U64 adds two exact consequences.

1. The map
\[
(h_1,h_2)\longmapsto E(h_1,h_2)
\]
is injective on the active box.

2. After removing the target gcd, the effective denominator
\[
C_*:=C/(N,C)
\]
still satisfies
\[
C_*\ge \pi_1\pi_2\asymp G^2>P
\]
throughout (9/16<\beta<7/12), because (G^2/P=N^{3-5\beta+o(1)}\to\infty). Moreover, all determinant numerators (E) in the active box are distinct modulo (C_*).

Thus the h-frequencies are collision-free, but their natural spacing is only (1/C_*), and the standard h-direction large sieve has constant (P+C_*\asymp C_*), not (P). A proof that freezes (n) and invokes only h-frequency spacing therefore cannot produce a power saving. The missing estimate must couple the h family with the varying residual/giant moduli and the (Lambda(n)) variable before this large-sieve bound is applied.

Goldbach remains **OPEN**.

## 1. Injectivity of the determinant numerator

Suppose two active pairs give the same integer (E). With (Delta h_i=h_i-h_i'),
\[
b\pi_2\Delta h_1=a\pi_1\Delta h_2.
\tag{U64.1}
\]
The physical giant-prime exclusion gives
\[
( a\pi_1,b\pi_2)=1.
\]
Therefore (a\pi_1\mid\Delta h_1) and (b\pi_2\mid\Delta h_2). The one-count scale gives (\pi_i\gg R=H^2), hence for sufficiently large (N),
\[
|\Delta h_i|<2H<\pi_i\le a\pi_1, b\pi_2.
\]
Consequently (Delta h_1=Delta h_2=0). This proves injectivity.

The stronger lower bound (\pi_i\gg H^2) is available here because the physical one-count has (\pi_i>r_i\asymp H^2); merely (\pi_i>H) would not by itself suffice for the strict (2H) step.

## 2. No folding after removing the target gcd

Write
\[
D=(N,C),\qquad C_*=C/D,\qquad N_*=N/D.
\]
Then ((N_*,C_*)=1) and
\[
e_C(NE\bar n)=e_{C_*}(N_*E\bar n)
\]
for every unit (n). Since giant primes do not divide (N),
\[
\pi_1\pi_2\mid C_*.
\tag{U64.2}
\]
Also
\[
|E|\ll (R/g)GH=P/g\,N^{o(1)}.
\tag{U64.3}
\]
On the other hand, (U64.2) and the strip inequality give
\[
C_*\ge \pi_1\pi_2\asymp G^2,
\qquad
\frac{G^2}{P}=N^{3-5\beta+o(1)}\ge N^{1/12+o(1)}.
\tag{U64.4}
\]
Hence (C_*>|E-E'|) for all active pairs once (N) is large. Combined with injectivity, this shows that distinct h-pairs remain distinct modulo (C_*).

## 3. Consequence for an h-first large sieve

For fixed (q_1,q_2) and a fixed unit (n), the h-dependent part of the reciprocal phase is
\[
e_{C_*}(N_*E(h_1,h_2)\bar n).
\]
Because (N_*\bar n) is a unit modulo (C_*), the associated frequencies are separated on the circle by at least (1/C_*). The classical additive large-sieve inequality therefore has the schematic form
\[
\sum_{n\asymp P}
\left|\sum_{(h_1,h_2)}u_{h_1,h_2}
 e_{C_*}(N_*E(h_1,h_2)\bar n)\right|^2
\ll (P+C_*)\sum_{h_1,h_2}|u_{h_1,h_2}|^2,
\tag{U64.5}
\]
whenever one replaces the nonlinear (\bar n)-phase by the corresponding separated-frequency large-sieve model. But (U64.4) gives (P+C_*\asymp C_*), so the bound is conductor-sized and supplies no (P/C_*)-type gain.

Equation (U64.5) is used here only as a route audit: it does not assert that the classical additive large sieve directly applies to the reciprocal (\bar n) phase. The rigorous conclusion is the spacing obstruction: any h-only argument based on frequency separation sees (C_*>P), and must pay the full conductor.

## 4. Required successor interface

A successful nonresonant theorem must use at least one ingredient absent from (U64.5):

- joint averaging over (q_1,q_2) before h-Cauchy;
- correlation of the two giant-prime Kloosterman factors with the physical (b_{q,h}(N));
- a spectral/dispersion estimate in which the (n)-variable and h-variable are coupled before the conductor-sized large-sieve constant appears.

The exact U64 target is therefore a fixed-target operator estimate for the nonresonant kernel, not a pointwise h-spacing estimate.

## 5. Status table

| item | status |
|---|---|
| injectivity of ((h_1,h_2)\mapsto E) | **proved** |
| (C_*\ge G^2>P) | **proved** |
| no folding modulo (C_*) | **proved** |
| h-only large-sieve route closing U1 | **ruled out at the spacing level** |
| joint signed covariance theorem | **OPEN** |
| binary Goldbach | **OPEN** |
