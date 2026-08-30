# PARENT_ROUTE_149 — direct Fouvry–Shparlinski Lemma 2.4 signed-residual component candidate

Date: 2026-08-30
Status: **STRONG CANDIDATE COMPONENT; dedicated hostile duplication pending. Goldbach OPEN.**

## Candidate statement

At the primitive squarefree Route139/146 root
\[
Q=A=N^{1/2},\qquad PR=M=N^\beta,\qquad P=N^\tau,\qquad R=N^{\beta-\tau},
\]
keep the residual coefficient `kappa(r)` inside the inner variable of Fouvry--Shparlinski 2011 Lemma 2.4, take the peeled-prime variable as the outer variable, and only then enlarge the prime set to all integers. Combining Lemma 2.4 with the modulus-average Cayley energy Lemma 2.3 gives the two fixed-power windows
\[
\boxed{3\beta-3/2<\tau<2-3\beta}
\]
and
\[
\boxed{4\beta-2<\tau<3/2-2\beta}.
\]
Thus the candidate union is
\[
\boxed{
\tau\in(3\beta-3/2,\,2-3\beta)
\cup(4\beta-2,\,3/2-2\beta),
\qquad 1/2<\beta<7/12,
}
\]
with fixed positive distance from every boundary.

For `1/2<beta<4/7` the two intervals overlap and the union is simply
\[
\boxed{3\beta-3/2<\tau<3/2-2\beta.}
\]
At the old BC wall
\[
\beta=10/19:\qquad 3/38<\tau<17/38,
\]
and at `beta=13/24`
\[
1/8<\tau<5/12.
\]

## Main-thread primary-source check

The primary source states, for `L,M<=q`,
\[
S(a,q,\gamma,L,M,(M_\ell))
\ll \|\gamma\|_\infty q^\varepsilon
\min\{q^{1/8}L^{1/2}M^{1/2}J_L(q)^{1/8}J_M(q)^{1/8},
q^{1/4}L^{3/4}J_M(q)^{1/4},
q^{1/4}M^{3/4}J_L(q)^{1/4}\}.
\]
Lemma 2.3 gives
\[
\sum_{q\sim Q}J_K(q)\ll (K^2Q+K^4)K^\varepsilon.
\]
The third Lemma-2.4 branch gives published Corollary 2.6
\[
Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4},
\]
while the second branch gives, by the same Hölder step,
\[
Q^{5/4}L^{3/4}M^{1/2}+QL^{3/4}M.
\]
Putting `L=P`, `M=R` and comparing with the Route125 root target `N=Q^2` yields exactly the four inequalities above. The source allows arbitrary complex inner coefficients controlled by sup norm, and `|kappa(r)|<=r^epsilon` on squarefree support.

## Promotion blockers

The algebra and primary Lemma interface have been independently rechecked by the parent. Before promotion, hostile duplicates must still certify:

1. the exact Route125 smooth/tensor weight can be reduced to the source's fixed inner coefficient / variable-cutoff class with only `Q^{o(1)}` loss;
2. no hidden q-, frequency-, gcd-, or outer-prime dependence enters the residual coefficient;
3. all material Poisson frequencies restore with the exact prefactor cancellation;
4. `p|r`, primitive-numerator restrictions, and all dyadic family counts are harmless;
5. component coverage is not misreported as anatomy deletion, especially in the all-small prime-factor sector.

Nonprimitive, nonreduced, squarepart, and `u=1` layers remain outside this candidate.

**Goldbach remains OPEN.**
