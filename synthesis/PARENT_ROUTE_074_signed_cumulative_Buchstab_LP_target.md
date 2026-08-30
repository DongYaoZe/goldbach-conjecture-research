# Parent Route 074 — signed cumulative Buchstab LP target

Date: 2026-08-29

Status: **new proof architecture target; not proved.**

At alpha=N^(1/3), write each squarefree composite complement uniquely as `m=a r`, with all prime factors of the smooth core `a` at most alpha and `P^-(r)>alpha`. G128 gives `Omega(r)<=2` and exact bulk coefficient

\[
C(a,r)=B_\alpha(a)+\mathfrak S(N)\mu(a)\mu(r)+o(1).
\]

Existing Chen/Wu certificates fail because they introduce positivity before the Route006 sign is attached. Route073 shows how logarithmic small-factor weights can instead be encoded by Stieltjes transforms of **nonnegative cumulative state counts**.

The proposed finite/integral LP therefore has as variables cumulative counts for Buchstab states `(a-type, Omega(r), least-prime threshold)`, all nonnegative. Constraints may use only:

1. exact Buchstab conservation/decomposition identities;
2. source-valid upper/lower sieve inequalities with their original sign;
3. source-valid distribution inequalities before any sign-changing Route006 coefficient is inserted;
4. exact Route064 full-mean normalization.

The objective is the exact Route006 centered packet written as endpoint terms plus Stieltjes integrals of those cumulative state variables. The desired certificate is

\[
\boxed{\mathcal P_{1/3}(N)>-(e^\gamma-\delta)N/\log N}
\]

for some fixed delta>0, uniformly in every sufficiently large even N.

A dual feasible configuration violating this target would be a rigorous no-go for all proofs using only the encoded current inequalities. A primal certificate would be a genuine new proof step.

G139 is tasked with the constructive primal search; G140 with the hostile/dual search; G142 with numerical constant feasibility. Until one of these produces a source-complete certificate, Route074 is only a sharply specified architecture.
