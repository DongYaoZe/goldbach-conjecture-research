# G344 TRACE — pivotal-prime averaging attack on Route127 derivative Type-II

Date: 2026-08-30
Durable child: `goldbach-g344-260830`
Logical session: `s_d31dd1b28d3a2c24099c7b27`
Run: `r_dd2e6ce57ebc91f0647168a6`

## Protocol / task reads

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G344.md` before substantive work. G344 is not designated as an independent duplicate, so the task does not prohibit reading the hostile-certified source children behind Route127. No Lean/lake and no push.

Current synthesis read independently:

- `PARENT_ROUTE_123_actual_selector_first_log_moment_boundaryization_candidate.md`
- `PARENT_ROUTE_127_derivative_actual_modulus_TypeI_deletion_candidate.md`
- `PARENT_ROUTE_130_pinned_selector_divisor_deformation_no_go.md`
- `PARENT_ROUTE_132_withdrawn_DRZ_v1_guardrail.md`
- `PARENT_ROUTE_136_wave3_live_obstruction_map.md`
- `PARENT_ROUTE_138_prePoisson_Maynard_loglift_factorable_H5_candidate.md`

Exact source children read because directly relevant and not prohibited:

- `outputs/G295/RESULT.md`, SHA256 `f782990cc2737d41c8caf3034ba816de6b9e6fa4610528f9d52f75da00f74e29`.
- `outputs/G293/RESULT.md`, SHA256 `2a92b8ac88f2add506ee52217d3b88b5228db1d6fa34bb9cec6a11df5be4952f`.

The withdrawn Dong–Robles–Zeindler v1 theorem is explicitly excluded by the task and Route132 and is not used.

## Certified starting algebra

Use G295's exact definitions

\[
r_R(z)=\mu(z)1_{P^-(z)>R},\qquad
P_p(n)=1_{n=p^e,e\ge1},
\]
\[
\eta_{p,R}(v)=\mu(v)1_{R/p<v\le R}1_{(v,p)=1}.
\]

Then

\[
D_R=\sum_{p\le R}(\log p)(P_p*\eta_{p,R}*r_R)
\]
coefficientwise, equivalently

\[
D_R(y)=\sum_{p^e v z=y\atop p\le R,\ e\ge1,\ R/p<v\le R,\ (v,p)=1,\ P^-(z)>R}
(\log p)\mu(v)\mu(z).
\]

Also

\[
c_R\log=\beta_R*h_R,
\quad
\beta_R=\sum_{p\le R}(\log p)(P_p*\eta_{p,R}),
\]
so a physical derivative slope has representation

\[
q=p^e v h,
\quad P^+(h)\le R.
\]
The representation is not unique because `h` can overlap primes already in `p^e v`; therefore ordinary absolute theorems must either regroup to physical q or pay the representation ledger explicitly.

Route127 leaves

\[
\mathcal T_\partial(N)=
\sum_{q\in\mathcal Q_\partial}c_R(q)\log q
\sum_{dk+qm=N\atop d/(d,q)>\sqrt{N/q}L^{-B}}
\mu(d)\mu(m)\log k.
\]
Expanding `c_R log=beta_R*h_R` gives the one exact representation aggregate

\[
\sum_{p,e,v,h}\!(\log p)\mu(v)
\sum_{dk+p^evhm=N}^{\mathrm{Route127\ survivor}}
\mu(d)\mu(m)\log k.
\]
No q- or k-localization is introduced.

## Representation multiplicity audit

For a fixed small boundary fiber, the pivotal-prime multiplicity is intrinsically small and is not a hidden cancellation reservoir.

- If the small part is squarefree `S`, every contributing pivotal p satisfies `S/p<=R<S`, and its coefficient is `(log p)mu(S/p)=-(log p)mu(S)`: all pivots have the same sign.
- If exactly one small prime is repeated, only that repeated prime can contribute.
- If at least two small primes are repeated, the boundary coefficient vanishes.
- Hence the weighted pivotal multiplicity is at most
  \[
  \sum_{p\mid s_R(y)}\log p\le\log s_R(y)\le2\log R.
  \]

For absolute outer-family bookkeeping before regrouping, the reciprocal pivotal representation mass obeys

\[
\sum_{p\le R}\sum_{e\ge1}\sum_{v\le R}
\frac{(\log p)|\mu(v)|\tau(p^ev)}{p^ev}
\ll (\log R)^3,
\]
using `sum_e(e+1)/p^e=O(1/p)`, `sum_{p<=R}log p/p=O(log R)`, and `sum_{v<=R}|mu(v)|tau(v)/v=O((log R)^2)`. The collar only decreases this mass.

## Primary-source theorem audit

### Murty–Vatwani / Siebert–Wolke Möbius BV

Rechecked the primary journal PDF of M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111–123. Proposition 3, printed p.115, is the all-residue maximal Möbius BV statement already used by Route127:

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{n\le y,\ n\equiv a(q)}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\]

It averages the actual progression modulus, includes nonprimitive residue classes, and is maximal in the endpoint. This is exactly Route127's square-root wedge and gives no direct extension of the survivor.

The same paper, printed p.114, explicitly records the classical small-modulus estimate

\[
\sum_{n\le x,\ n\equiv a(q)}\mu(n)
=O(xe^{-c\sqrt{\log x}})
\]
for `q<=(log x)^A`, all a, with c independent of q. For G344's new positive sector below only the modulus-one case is needed, so no Dirichlet-L exceptional-zero issue enters.

As a modern primary zero-free source, Mossinghoff–Trudgian–Yang, *Explicit zero-free regions for the Riemann zeta-function*, Research in Number Theory 10 (2024), Theorem 1.3 gives the classical zero-free region `sigma >= 1-1/(5.558691 log|t|)` for `|t|>=2`. Standard Perron displacement at height `exp(sqrt(log x))` gives the weaker but sufficient modulus-one consequence

\[
M(x):=\sum_{n\le x}\mu(n)\ll x e^{-c\sqrt{\log x}}.
\]
No target average is involved.

### Granville–Shao multiplicative-function BV

Freshly checked A. Granville and X. Shao, *When does the Bombieri–Vinogradov Theorem hold for a given multiplicative function?*, arXiv:1706.05710 / Forum Math. Sigma 2018.

Their class C consists of multiplicative f with `|Lambda_f(n)|<=Lambda(n)`. Theorem 2.1, printed pp.3–4, is explicitly uniform for an f whose definition may depend on the ambient x and gives BV to `sqrt(x)/(log x)^B`, under a prime-restriction BV hypothesis and a strong pointwise SW hypothesis.

The full rough Möbius coefficient

\[
r_R(n)=\mu(n)1_{P^-(n)>R}
\]
is multiplicative and lies in C: its Euler factor is 1 at p<=R and `1-p^{-s}` at p>R, so `Lambda_{r_R}(p^j)` is 0 for p<=R and `-log p` for p>R.

This initially looks promising, but the Route127 survivor destroys the needed multiplicativity. See the exact projector obstruction below.

Also checked Granville–Shao, *Bombieri–Vinogradov for multiplicative functions, and beyond the x^{1/2}-barrier*, arXiv:1703.06865. Theorem 1.8, printed p.8, reaches `Q<=x^{20/39-delta}` and allows a common integer `a` with `1<=|a|<<Q`; it is not a max-over-residues theorem. In the G344 rough-cofactor congruence `a_0 z ≡ N/g (mod D)`, solving for z produces the class `(N/g) a_0^{-1} (mod D)`, which varies with D. Replacing z by `a_0 z` would make the coefficient `r_R(w/a_0)1_{a_0|w}`, outside the multiplicative class C. Moreover the general-f conclusion of Theorem 1.8 is only `x/(log x)^{1-epsilon}`, which cannot absorb the inherited `log k<=L` at the G344 `o(N)` scale. The arbitrary-log Theorem 1.9 applies instead to functions supported on small-prime-smooth integers, whereas `r_R` is R-rough-supported. Thus the beyond-root theorem does not attach for two independent reasons.

## Exact projector obstruction for the rough cofactor

Write a pivotal boundary factor as

\[
a=p^ev,
\quad R/p<v\le R,
\]
and expand the smooth completion `q=ah`, `P^+(h)<=R`. Fix a,d and recombine `z=hm`. In the *full* derivative aggregate,

\[
\sum_{hm=z}h_R(h)\mu(m)=r_R(z).
\]

Inside Route127's Type-II survivor the coefficient instead becomes

\[
F_{a,d,N}(z):=
\sum_{hm=z\atop P^+(h)\le R}
\mu(m)
1_{\ d/(d,ah)>\sqrt{N/(ah)}L^{-B}}.
\]

This depends on `a,d,N`, is not multiplicative, and is not Granville–Shao's `r_R`.

There is a sharper no-overlap statement. If `P^-(z)>R`, then the only R-smooth divisor h of z is h=1, so

\[
F_{a,d,N}(z)=
\mu(z)1_{\ d/(d,a)>\sqrt{N/a}L^{-B}}.
\]

A direct square-root BV theorem for the full rough coefficient at length `X=N/a` is applicable only for modulus

\[
d/(d,a)\lesssim\sqrt{N/a}L^{-B'}.
\]
Thus the h=1 rough fiber is absent precisely in the Route127 range where square-root BV can apply, while whenever that rough fiber survives, its modulus is already outside the square-root range. This is an exact theorem-interface obstruction, not merely a weak exponent.

The `20/39` Granville–Shao theorem does not repair this: it requires one common residue parameter across the modulus family (rather than a max over classes), while the G344 class contains the modulus-dependent inverse of `a_0`; and its general-f saving is only `log^{1-epsilon}`, too weak to pay the outer `log k` factor. The arbitrary-log beyond-root statement in the same paper is for smooth-supported f, not the rough-supported `r_R`.

## New complementary-variable observation

The short pivotal collar v can sometimes be averaged in a direction unavailable to Route127. Put

\[
q=p^evh.
\]
Consider the Route127 survivor sub-sector

1. `P^-(d)>R` (d is R-rough), hence `(d,q)=1` because q is R-smooth;
2. `d|m`;
3. `v>=R^{1/2}`.

Because both `mu(d)` and `mu(m)` are nonzero, write `m=dn` with `(d,n)=1`; then exactly

\[
\mu(d)\mu(m)=\mu(d)\mu(dn)=\mu(n).
\]
The equation becomes

\[
d(k+qn)=N,
\]
so every nonempty term automatically has `d|N`, and after division

\[
k+p^ehnv=N/d.
\]

For fixed `(p,e,h,d,n)`, the collar variable v now runs over an ordinary interval (with the Route127 survivor adding only another lower endpoint), and `log k` is monotone with total variation O(L). There is no progression modulus at all. This creates genuine long Mertens cancellation in v while the original Route127 actual modulus is d itself and is, by the survivor condition, above its square-root BV range.

Dyadically let `v~V` with `V>=R^{1/2}`. The restriction `(v,p)=1` is handled exactly from

\[
M_p(X):=\sum_{n\le X,p\nmid n}\mu(n)
=M(X)+M_p(X/p),
\]
which follows by splitting the ordinary Mertens sum into p-divisible/non-p-divisible terms. Iterating until the remaining length is `<=V^{1/2}` gives uniformly

\[
M_p(X)\ll V e^{-c'\sqrt{\log V}}+V^{1/2}\log V
\]
for endpoints `X~V`. Therefore a weighted v-block costs

\[
\ll L V\varepsilon_R,
\quad
\varepsilon_R:=e^{-c\sqrt{\log R}}+R^{-1/4}\log R.
\]

Positivity gives `n<<N/(dp^ehV)`. Hence one fixed `(p,e,h,d,V)` block is

\[
\ll N L\varepsilon_R\frac{\log p}{d p^e h}.
\]

Restore all families:

- `sum_e p^{-e}=1/(p-1)`;
- `sum_{p<=R}log p/p << log R`;
- at most `O(log R)` dyadic v-blocks;
- `sum_{P^+(h)<=R}1/h=prod_{ell<=R}(1-1/ell)^{-1}<<log R`;
- d is an R-rough divisor of fixed N, and
  \[
  \sum_{d|N,P^-(d)>R}1/d
  \le \exp\!\left(\frac{\log N}{R\log R}\right)=1+o(1).
  \]

Thus this representation sub-sector is

\[
\ll N L\varepsilon_R(\log R)^3.
\]
Since `log R=(loglog(3N))^3`, the exponential `e^{-c sqrt(log R)}` and the `R^{-1/4}` term beat every fixed power of `L=log N`. Consequently for every fixed A,

\[
\boxed{\mathcal T_{\partial,\mathrm{rough}\ d|m,\ v\ge\sqrt R}(N)
\ll_A N L^{-A}.}
\]

This is a genuine deletion *inside* the Route127 Type-II survivor: here `(d,q)=1`, so Route127's actual modulus is d and is already beyond its BV threshold; the new cancellation comes from the pivotal collar v after the exact diagonal divisibility `d|m` is used.

## Why the complementary deletion does not automatically extend

Let `g=(d,m)` and write `d=gD`, `m=gn`. Under `P^-(d)>R`, the complementary v-progression modulus is D. Since all prime factors of D exceed R, there is a sharp dichotomy:

- D=1 is exactly the new `d|m` sector above;
- if D>1, then D>R, while the entire collar has v<=R, so each residue class modulo D contains at most one collar point.

Therefore there is no nontrivial v-average to which Möbius BV or a small-modulus zero-free estimate can attach once `d\nmid m`. This is an exact obstruction, and it explains why the new deletion is a diagonal divisibility sector rather than a new open polygon.

## Pivotal-prime p averaging audit

For fixed boundary fiber, pivotal p-terms have the same sign in the squarefree case and are unique in the one-repeated-prime case. Thus p is not itself a signed cancellation family.

On the complementary small-v side (`v<sqrt R`) one has p>sqrt R. Averaging p as a prime variable would produce an arithmetic-progression principal term rather than a zero-mean estimate; the surviving signs remain in mu(v), mu(m), mu(d). Moreover the full p^e family must be retained. The e>=2 reciprocal mass is small for p>sqrt R, but the e=1 prime principal term is not shown to cancel in the one exact derivative aggregate. Hence no legal prime-variable theorem presently deletes the complementary small-v sector.

## Current verdict checkpoint

G344 has found one genuine new Route127-survivor deletion: the R-rough `d|m`, large-collar `v>=sqrt R` representation sector is arbitrary-log negligible by long Mertens cancellation in v. The first exact obstruction to extending the same mechanism is `D=d/(d,m)>1 => D>R`, which leaves at most one v per residue class. The full rough-cofactor BV route is independently blocked by the Route127 Type-II projector, and beyond-root Granville–Shao has the wrong fixed-residue quantifier for adversarial N.

Goldbach remains OPEN.
