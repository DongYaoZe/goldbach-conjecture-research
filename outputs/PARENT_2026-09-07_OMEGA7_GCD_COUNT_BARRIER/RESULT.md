# U69 — Omega=7 residual gcd counting still hits the square-root barrier

Date: 2026-09-07. Status: **proved counting bound and route obstruction**.

Let

$$
\mathcal R_7(R)=\{r\in[R,2R]: r\text{ squarefree},\ \Omega(r)=7\},
$$
with `R=H^2`, and let the physical moduli be `q=r pi`, where the giant prime satisfies `pi~G` and `RG=Q`.

For a threshold `Y<=2R`, the number of ordered residual pairs with a common factor at least `Y` satisfies

$$
\#\{(r_1,r_2)\in\mathcal R_7(R)^2:(r_1,r_2)\ge Y\}
\ll \frac{R^2}{Y}N^{o(1)}.
\tag{U69.1}
$$
In fact, overcounting the Omega and squarefree restrictions, write a common divisor `d` with `Y<=d<=2R`; the number of multiples of `d` in `[R,2R]` is at most `R/d+1`, and

$$
\sum_{d\ge Y}(R/d+1)^2\ll R^2/Y
$$
for `Y<=2R`.

There are at most `G^2` ordered giant-prime pairs per residual pair. Using the trivial hard-prime mass `P`, the coefficient envelope and the full `H^2` h-pair mass gives

$$
|\mathcal C_{g\ge Y}|
\ll P H^2 G^2\frac{R^2}{Y}N^{o(1)}.
$$
The A016 weighted-Cauchy recovery therefore yields

$$
|T_{g\ge Y}|
\ll
\left(\frac P{H^2}|\mathcal C_{g\ge Y}|\right)^{1/2}
\ll \frac{PGR}{\sqrt Y}N^{o(1)}
=\frac{PQ}{\sqrt Y}N^{o(1)}
=\frac{NH}{\sqrt Y}N^{o(1)}.
\tag{U69.2}
$$

Since the physical range has `Y<=2R=2H^2`, this method cannot certify a fixed `H^{-theta}` saving: such a saving would require `Y>=H^(2+2theta)`, outside the physical gcd range. At the largest possible threshold `Y~R`, the bound is only on the `N` scale (up to constants and subpowers).

Thus the Omega=7 factor-count restriction does not repair the gcd-count route. Any further saving must use cancellation in the nonresonant kernel before absolute pair counting.

Goldbach remains **OPEN**.

## 1. Relation to U68

U68 used the exact physical bound `g<=2R` to rule out super-R thresholds. U69 shows that even after inserting the actual residual Omega=7 support, the natural divisor-count estimate remains of `R^2/Y` type and leads to the same square-root barrier. The correction is therefore not an artifact of discarding the factor-count condition.

## 2. Scope

U69 is a route audit, not a lower bound for the arithmetic contribution. It proves only that the specified positive pair-count mechanism cannot reach the required fixed-power saving. It does not rule out a signed theorem that correlates the residual gcd with the giant-prime and h phases.

## 3. Status table

| item | status |
|---|---|
| residual pair count (U69.1) | **proved** |
| A016 consequence (U69.2) | **proved** |
| Omega=7 count-only route closes U1 | **ruled out** |
| nonresonant signed covariance | **OPEN** |
| whole U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |
