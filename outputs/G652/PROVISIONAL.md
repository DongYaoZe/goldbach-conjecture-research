# G652 PROVISIONAL — blind derivation of the affine two-prime singular-series obstruction

Date: 2026-08-31
Durable child: `goldbach-g652-260831`
Logical session: `s_197049e48dd89b72b6367962`

## Blindness status

This provisional was derived **before reading** `outputs/G646`, Route307, Route310, or any synthesis known to be derived from them. Inputs used were the research protocol, `tasks/G652.md`, hostile-certified Routes262/291/293, and the earlier G617/G628 statements already promoted into those routes.

## Provisional verdict

**PROVED local-density algebra / STRUCTURAL NO-GO for a coefficient-blind positive local-sieve refinement / no physical lower bound / Goldbach OPEN.**

The physical nonzero prime-residual equality equation is

\[
h_2r_1p_1-h_1r_2p_2=kn,
\qquad 0<|k|\ll 1,
\qquad n\asymp P\text{ prime},
\]

with residual primes `r_i~R` and giant primes `p_i~G`. Put

\[
g=(h_2r_1,h_1r_2).
\]

Route262 gives `g|k`; after division define

\[
A=\frac{h_2r_1}{g},\qquad
B=\frac{h_1r_2}{g},\qquad
C=\frac{k}{g}n.
\]

On nonempty support,

\[
\boxed{(A,B)=1},\qquad \boxed{(AB,C)=1},
\]

and the giant primes satisfy

\[
\boxed{Ap_1-Bp_2=C.}\tag{1}
\]

Choose one integral solution `(u,v)` of `Au-Bv=C`. Every integral solution is

\[
\boxed{p_1(t)=u+Bt,\qquad p_2(t)=v+At.}\tag{2}
\]

Thus the giant-prime packet is a classical pair of primitive affine linear forms with determinant/resultant

\[
A u-Bv=C.
\]

### Exact local forbidden-residue count

For a prime `ell`, let

\[
\nu(\ell)=\#\{t\bmod\ell:\ell\mid p_1(t)p_2(t)\}.
\]

Then

\[
\boxed{
\nu(\ell)=
\begin{cases}
1,&\ell\mid ABC,\\
2,&\ell\nmid ABC.
\end{cases}}
\tag{3}
\]

Proof:

- If `ell|A`, then `ell∤B` and `ell∤C`. The first form has one root because its slope `B` is nonzero. The second form is constant modulo `ell`; from `Au-Bv=C` one gets `-Bv=C (mod ell)`, so `v` is nonzero and the second form has no root. Hence `nu=1`. The case `ell|B` is symmetric.
- If `ell∤AB`, both forms have one root. Their roots coincide exactly when
  \[
  A u-Bv=C\equiv0\pmod\ell,
  \]
  i.e. exactly when `ell|C`. Hence `nu=1` for `ell|C`, otherwise `nu=2`.

Because the actual giant primes are odd, equation (1) also forces the parity admissibility automatically: if `A,B` are both odd then `C` is even, while if one of `A,B` is even then `2|AB`. Thus

\[
\boxed{2\mid ABC}
\]

on every populated giant-prime cell; the forbidden residue count at `2` is one, never two.

### Exact singular series

The standard two-linear-form singular Euler product is therefore

\[
\boxed{
\mathfrak S(A,B,C)
=\prod_\ell
\frac{1-\nu(\ell)/\ell}{(1-1/\ell)^2}.}
\tag{4}
\]

Let

\[
C_2:=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right).
\]

Using (3) and `2|ABC`,

\[
\boxed{
\mathfrak S(A,B,C)
=2C_2
\prod_{\substack{\ell\mid ABC\\\ell>2}}
\frac{\ell-1}{\ell-2}.}
\tag{5}
\]

This is an exact Euler-product identity for the local density; it is **not** an asymptotic theorem for the physical count.

The product is at most an iterated-logarithmic/local-divisor factor on the project ranges and contains no new fixed power of `1/log N`. Refining a dimension-two positive sieve by computing its local factors can therefore refine constants/singular factors, but it cannot create a third independent prime-density logarithm.

## Comparison with two possible uniform baselines

There are two useful normalizations, and neither produces an automatic fixed logarithm.

### Flat two-prime baseline

Relative to the completely flat density `1/(log G)^2`, the local multiplier is simply `S(A,B,C)`. It is order one (up to local divisor factors), not `L^{-delta}`.

### Product of the two individual affine-prime marginals

Each primitive affine form separately has the usual progression-density multiplier

\[
\mathfrak S_1=\frac{B}{\phi(B)},\qquad
\mathfrak S_2=\frac{A}{\phi(A)}
\]

(with only the radical relevant). Thus the exact local covariance ratio is

\[
\boxed{
\mathfrak R(A,B,C)
:=\frac{\mathfrak S(A,B,C)}{(A/\phi(A))(B/\phi(B))}.}
\tag{6}
\]

Prime by prime:

\[
\mathfrak R_\ell=
\begin{cases}
1,&\ell\mid AB,\\
\ell/(\ell-1),&\ell\mid C,\ \ell\nmid AB,\\
\ell(\ell-2)/(\ell-1)^2,&\ell\nmid ABC.
\end{cases}
\tag{7}
\]

At `ell=2`, the factor is `1` when `2|AB`, and `2` when `A,B` are odd (then `2|C`). Consequently `R-1` is generally an **order-one signed local covariance**, not a quantity forced to tend to zero.

The sign can vary with small-prime anatomy. Diagnostic truncated Euler products give, for example,

- `(A,B,C)=(202,103,107)`: `R≈0.6666`, so `R-1<0`;
- `(A,B,C)=(101,103,214)`: `R≈1.3332`, so `R-1>0`.

These finite products only diagnose the exact Euler-product formula. They are not physical lower bounds and do not prove a Hardy--Littlewood asymptotic.

The important structural fact is that principal/uniform centering removes the independent product prediction, but **does not algebraically annihilate the affine local singular factor**. A remaining main term proportional to `R-1` is exactly what a Hardy--Littlewood-type refinement would naturally reveal rather than suppress.

## Why coefficient-blind positive refinement does not furnish the missing log

At one fixed residual/material cell, a positive Selberg/Hardy--Littlewood analysis acts on the cardinality of solutions of (1). Its local dimension is two. Equations (3)--(7) show that all small-prime information is exhausted by an order-one singular factor. There is no additional local primality condition whose density is `1/log N`.

Therefore a method that is **coefficient-blind and positive after the physical signs/root numbers have been erased** cannot obtain the required fifth logarithm merely by sharpening the local sieve or replacing a rough singular-factor upper bound with the exact singular series. Any genuine extra `L^{-delta}` would have to come from a different mechanism: centered covariance cancellation, signed/root-number cancellation across cells, or a new distribution theorem beyond local-density refinement.

This is a structural no-free-log statement, not an impossibility theorem saying every conceivable positive theorem must fail.

## Physical coefficient guardrail

Let the exact inherited fixed-target material coefficient on a cell be denoted schematically by

\[
\Omega_{\rm phys}(N;n,k,h_1,h_2,r_1,r_2),
\]

including the actual smooth `c_h/Gamma` factors, Möbius/kappa bookkeeping where still present, and normalized root-number phase. G652 never replaces this coefficient by `+1` when making a statement about the physical packet.

If a future source-legal affine prime-pair asymptotic were available uniformly in the growing coefficients, the centered cell main would schematically be

\[
\Omega_{\rm phys}\,
(\mathfrak R(A,B,C)-1)
\times\frac{\text{parameter length}\times(A/\phi(A))(B/\phi(B))}{(\log G)^2},
\]

plus an error. Since `Omega_phys` is signed/complex in the inherited packet, the existence of an order-one local factor is **not a positive lower bound for the full U1 energy or physical Goldbach contribution**. Cross-cell cancellation may still occur, and exploiting it is precisely outside a coefficient-blind positive sieve.

## Blind provisional classification

| Claim | provisional status |
|---|---|
| affine parameterization (2) | **proved_lemma** |
| local count `nu(ell)=1_{ell|ABC}+2*1_{ell∤ABC}` | **proved_lemma** |
| parity gives `2|ABC` on populated prime cells | **proved_lemma** |
| singular series formula (5) | **proved_lemma (Euler-product algebra)** |
| marginal-normalized ratio (6)--(7) | **proved_lemma** |
| principal/uniform centering kills the local singular correction identically | **NO** |
| local correction supplies a new fixed `1/log N` | **NO** |
| coefficient-blind positive local-sieve refinement automatically gives the missing fixed logarithm | **NO in this architecture** |
| order-one local covariance is a physical positive lower bound | **NO / forbidden inference** |
| signed/root-number weighted singular-series cancellation across cells | **OPEN theorem direction** |
| whole U1 equality | **OPEN** |
| Goldbach | **OPEN** |

This file is now to be frozen before opening the forbidden comparison sources.
