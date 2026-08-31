# G573 PROVISIONAL — blind independent primitive-collapse analysis

Status at freeze: **independent derivation before reading G568 or any synthesis derived from G568.**

## 1. Starting identity

From G552, on the completed heavy d=1 H4 packet, with

\[
m=C-Bun,
\qquad g=(Bu,C)=(Bu,m),
\]

the divisor correction is

\[
\sum_{r\mid g}\mu(r)\Lambda\!\left(\frac Cr-\frac{Bu}{r}n\right),
\]
with the separate exact endpoint atom
\[
\mathbf 1_{m\mid Bu}\mu(m)\log m.
\]

Write
\[
Bu=gA,\qquad C=gC_0,\qquad (A,C_0)=1,
\]
and for each divisor r|g set
\[
G=g/r.
\]
Then the r-face is exactly
\[
\mu(r)\Lambda\bigl(G(C_0-An)\bigr).
\tag{P1}
\]

## 2. Exact nonprimitive classification

Suppose r<g, mu(r) != 0, and the von Mangoldt weight in (P1) is nonzero. Then
\[
G(C_0-An)=p^j
\]
for some prime p and j>=1. Since G is a positive divisor of p^j and G>1, necessarily
\[
\boxed{G=g/r=p^a}
\]
for some a>=1. Moreover
\[
\boxed{C_0-An=p^b}
\]
for some b>=0, with the same prime p (b=0 means the residual equals 1).

Thus every nonprimitive r<g face is supported on one fixed prime-power orbit. If g/r is not a prime power, that r-face is identically zero.

This proves the requested implication; it is exact and needs no analytic theorem.

## 3. Structure of the surviving r-values

Because mu(r)!=0, r is squarefree. Write g=prod_p p^{e_p}. If g/r=q^a is a prime power, then every prime p != q dividing g must have exponent e_p=1 and must occur in r. For q itself, r may omit q, giving a=e_q, or include q when e_q>=2, giving a=e_q-1.

Hence there are at most
\[
\boxed{2\omega(g)}
\]
nonprimitive divisors r with mu(r)!=0 and g/r a prime power.

If g is squarefree this sharpens to
\[
\boxed{r=g/p\quad(p\mid g),\qquad g/r=p.}
\]
There is exactly one possible nonprimitive correction face per prime divisor of g.

If g is not squarefree, the primitive r=g coefficient is mu(g)=0, so the macroscopic primitive face is absent entirely. Any surviving divisor correction is then one of the sparse prime-power faces above.

## 4. Absolute mass of the nonprimitive faces

Fix u and an admissible nonprimitive r, and write g/r=p^a. Nonzero terms require
\[
C_0-An=p^b,\qquad b\ge0.
\]
For each b there is at most one n, and b is bounded by O(log C_0/log p). Each nonzero von Mangoldt weight equals log p. Therefore the total absolute Lambda mass for this fixed (u,r) is
\[
\ll \left(1+\frac{\log C_0}{\log p}\right)\log p
\ll \log N.
\]
Summing over all admissible r gives
\[
\boxed{\ll \omega(g)\log N=N^{o(1)}}
\]
for each u. Across u~X this is X N^{o(1)}.

Since the assigned heavy H4 state has macroscopic Y while B,X and hence g<=Bu are subpower, this is negligible compared with the physical XY scale by an arbitrary logarithmic factor (indeed by a fixed power once Y=N^{delta+o(1)} for delta>0).

Thus no r<g face is macroscopic.

## 5. Unique macroscopic primitive face

The only divisor for which G=1 is r=g. It survives exactly when g is squarefree, because its coefficient is mu(g). On a fixed gcd layer (Bu,C)=g, its contribution is
\[
\boxed{
\mu(g)
\sum_{u\asymp X\atop(Bu,C)=g}\mu(u)
\sum_{n\asymp Y}\mu(n)
\Lambda\!\left(\frac Cg-\frac{Bu}{g}n\right)W_{u,n}.
}
\tag{P2}
\]
Set
\[
H=C/g,\qquad A_u=Bu/g.
\]
Then
\[
(A_u,H)=1
\]
exactly, and (P2) is a fixed reflected Möbius-prime correlation
\[
\sum_n\mu(n)\Lambda(H-A_un)
\]
with fixed adversarial target H on each gcd layer and a subpower coefficient A_u.

This is the unique face that can carry a macroscopic prime population. No r<g term can be merged into it without losing the exact prime-power support classification.

## 6. Higher prime powers inside the primitive face

Split the primitive Lambda weight into primes and prime powers p^k with k>=2. The total number/weight of higher prime powers up to size H is bounded elementarily by
\[
\sum_{k\ge2}\sum_{p^k\le H}\log p
\ll H^{1/2}(\log H)^2.
\]
For each such value there is at most one n solving H-A_un=p^k. Therefore, uniformly in u,
\[
\text{higher-prime-power mass}\ll H^{1/2}(\log H)^2.
\]
In the H4 ancestry H=C/g=Y N^{o(1)}, so after the outer u-sum this contributes
\[
\boxed{X Y^{1/2}N^{o(1)}},
\]
which is fixed-power negligible relative to XY on every macroscopic-Y cell. Thus the remaining macroscopic theorem target may be stated using primes, with higher prime powers restored as an elementary error.

## 7. Endpoint atom

The completed projector also contains
\[
\mathbf1_{m\mid Bu}\mu(m)\log m.
\]
On the macroscopic heavy bulk, G552's scale relations give m=kE~C while Bu<=BX=N^{o(1)} and C is macroscopic. Hence m>Bu for sufficiently large N, so the endpoint atom is absent on the present bulk.

This is a size argument specific to the macroscopic heavy state; the exact atom must remain in any boundary formulation where m>Bu is not known.

## 8. Good-arithmetic exceptional-character propagation

Let q0 be Guo/KMT's possible global Landau-Page primitive real conductor and Omega the major-denominator cap. On the good arithmetic branch
\[
\rho_C:=q_0/(q_0,C)>\Omega.
\]
Since g|C, G538's residual-conductor monotonicity gives
\[
\frac{q_0}{(q_0,C)}\mid \frac{q_0}{(q_0,C/g)}.
\]
Therefore
\[
\boxed{q_0/(q_0,C/g)>\Omega.}
\]
So the primitive target H=C/g inherits the no-exceptional arithmetic condition exactly. This removes the exceptional-character main hazard on the good branch, but it does not supply cancellation in (P2).

## 9. Current theorem status of the primitive face

Neither Guo nor KMT proves the fixed-target estimate needed for (P2).

- Guo's theorems concern logarithmically weighted Liouville correlations, with pointwise statements only in specified shift regimes and otherwise shift-window moments/exceptional sets. They are not a theorem for the fixed reflected Möbius-prime correlation sum_n mu(n)Lambda(H-A n) with adversarial H.
- KMT controls variance/deviation of one multiplicative function in arithmetic progressions, after averaging over interval start and/or residue classes and retaining a most-correlated character main. It is not a pointwise fixed-target binary Möbius-prime theorem.
- The good-arithmetic condition only certifies absence of the one exceptional character; it does not change these quantifiers.

Therefore the exact remaining theorem is a new fixed-target reflected Möbius-prime estimate, component-localized as required by G552's ratio-Mellin warning if one wants to return to a single physical (K,Q) H4 cell.

## 10. Blind provisional verdict

**Primitive-collapse component: PASS.**

Proved independently:

1. r<g and Lambda !=0 implies g/r is a prime power, and the residual C0-An is a power of the same prime;
2. all nonprimitive faces have total X N^{o(1)} mass and are negligible on macroscopic Y;
3. if g is nonsquarefree, mu(g)=0 and there is no primitive macroscopic face;
4. if g is squarefree, r=g is the unique macroscopic primitive face;
5. higher prime powers on that face cost X Y^{1/2}N^{o(1)} and are negligible;
6. the endpoint atom vanishes on the macroscopic bulk;
7. Guo/KMT good arithmetic propagates from C to C/g;
8. the remaining face is a fixed adversarial reflected Möbius-prime correlation not covered by the cited current theorems.

Goldbach remains OPEN.
