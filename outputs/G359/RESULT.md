# G359 RESULT — hostile source/interface audit of Route142 principal kappa cancellation

Date: 2026-08-30
Status: **POSITIVE independent source/interface audit, with a factor-multiplicity guardrail. Goldbach remains OPEN.**

## Verdict

The proposed Route142 principal-term mechanism is legal.

The hostile-certified harmonic Möbius lemma G323.A and the G349 smooth tensor interface imply a uniform bound for

\[
K_a(M,t):=
\sum_{(m,a)=1}(\mu*\mu)(m)(m/M)^{it}w(m/M)
\]

for every squarefree `a<=N`, every fixed `J`, every polylogarithmic Mellin frequency `|t|<=(log N)^C`, and every fixed smooth dyadic `w` of the certified derivative complexity:

\[
\boxed{
K_a(M,t)\ll_{J,C,w} M(\log N)^{-J}
}
\tag{359.1}
\]

throughout the Route142 fixed-margin range

\[
M\ge N^{2/5+\delta_0},
\qquad \delta_0>0\text{ fixed}.
\]

In fact `2/5` is not the intrinsic threshold of this lemma. The proof only needs the longer factor after opening `kappa=mu*mu` to exceed G323.A's threshold:

\[
\boxed{
\sqrt M\gg
\exp(C_{J,C_*}(\log\log N)^2).
}
\tag{359.2}
\]

The positive-power `N^{2/5+delta_0}` lower bound is therefore far stronger than needed; it is inherited from the surrounding Maynard/Route138 geometry.

## 1. G323.A legally removes the harmonic weight

G323.A gives, uniformly for every squarefree `q<=N`,

\[
\sum_r\frac{\mu(qr)}rV(r/X)
\ll_J(\log N)^{-J}
\]

whenever

\[
X\ge \exp(C_{J,C_W}(\log\log N)^2)
\]

and the normalized derivatives of `V` lose only fixed powers of `log N`.

For squarefree `q`, `mu(qr)=mu(q)mu(r)1_{(r,q)=1}`. Replacing `V(z)` in G323.A by `zV(z)` gives exactly

\[
\boxed{
\sum_{(r,q)=1}\mu(r)V(r/X)
\ll_J X(\log N)^{-J}.
}
\tag{359.3}
\]

There is no partial-summation gap and no average over `q` or over the Goldbach target.

Primary source behind the cancellation: Lee--Leong, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, arXiv:2208.06141v4, **Theorem 1.1, printed p.1**, which gives `M(x)<<x exp(-c sqrt(log x))` for all sufficiently large `x`. The multiplier Euler products are controlled pointwise by Rosser--Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois J. Math. 6 (1962), **Theorem 15, printed pp.71--72**, giving `n/phi(n)<<loglog(3n)`.

## 2. Exact smooth hyperbola proof of the kappa bound

Open the convolution without factoring `kappa` multiplicatively:

\[
K_a(M,t)
=
\sum_{u,v}\mu(u)\mu(v)
1_{(u,a)=1}1_{(v,a)=1}
(uv/M)^{it}w(uv/M).
\tag{359.4}
\]

The coprimality split is exact because `(uv,a)=1` iff both factors are coprime to `a`. No condition `(u,v)=1` is inserted, so the prime-square contribution `kappa(p^2)=1` is retained.

Choose a fixed smooth `chi` satisfying

\[
\chi(x)+\chi(-x)=1,
\quad
\chi(x)=0\ (x\le-1),
\quad
\chi(x)=1\ (x\ge1),
\]

and insert

\[
1=\chi(\log(v/u))+\chi(\log(u/v)).
\]

In the first region, nonzero support implies `u\ll sqrt(M)`. For fixed `u`, the `v` scale is

\[
X=M/u\gg\sqrt M.
\]

The `v`-weight is a fixed-dyadic smooth function whose derivatives cost only powers of `1+|t|`; hence they are `(log N)^{O(1)}` for polylogarithmic `t`. Apply (359.3) with `q=a` to the long `v` factor, then sum

\[
\sum_{u\ll\sqrt M}\frac1u\ll\log M.
\]

The second hyperbola region is symmetric. Asking G323.A for spare logarithms proves (359.1).

The `q<=N` condition is literal: in the original exact box `ab+mf=N` with positive variables, every live `a<N`; moreover `mu(a)!=0` forces `a` squarefree. The kappa estimate itself does not require `(a,N)=1`.

## 3. Polylog Mellin twists are legal

G349 certifies that after extracting the mandatory one external logarithmic factor, the coupled Route125 weight is smooth on a fixed compact set in logarithmic coordinates and every fixed derivative loses at most `(log N)^{O(1)}`.

Consequently, after `D` integrations by parts, its three-variable Mellin transform has

\[
|\widehat G(t)|
\ll_D (\log N)^{C_D}
\prod_j(1+|t_j|)^{-D}.
\]

For any requested final logarithmic saving, choose a fixed polylog cutoff

\[
|t_j|\le(\log N)^H
\]

with `H,D` large enough. The discarded Mellin `L^1` tail is then an arbitrarily high negative power of `log N`; inside the cube all theorem-facing derivatives are still polylogarithmic. Thus G349's optional power-sized cutoff can legally be replaced by the smaller polylog cutoff required for G323.A.

## 4. Exact Maynard principal factorization

Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250v1, **Definition 1 p.8** and **Proposition 5.3 p.9**, is exactly the primary source audited by G349. Its centered Type-II discrepancy subtracts

\[
\frac{1_{(nm,q)=1}}{\phi(q)}.
\]

The independently inspected local primary archive

`literature/maynard_2006.08250_source.tar`

has SHA-256

`C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0`.

For one G349-separated tensor mode, the reduced-modulus principal term is therefore exactly

\[
P_a=\frac1{\phi(a)}K_a(M,t_m)F_a(F,t_f),
\tag{359.5}
\]

because `(mf,a)=1` iff `(m,a)=(f,a)=1`. The `f` factor is trivially `O(F)`, so

\[
\boxed{
|P_a|\ll_J\frac{MF}{\phi(a)}(\log N)^{-J}.
}
\tag{359.6}
\]

After tensor separation the fixed target `N` can remain in the scalar transform and in the selected residue class, but no `N`-dependent arithmetic coupling survives inside `K_a` or `F_a`.

## 5. The modulus sum costs only loglog N

For one dyadic block `a~A`, Rosser--Schoenfeld gives

\[
\frac1{\phi(a)}
=\frac1a\frac a{\phi(a)}
\ll\frac{\log\log(3N)}A.
\]

Hence

\[
\boxed{
\sum_{a\sim A}\frac1{\phi(a)}
\ll\log\log(3N).
}
\tag{359.7}
\]

This holds for all integers and therefore for any selected squarefree reduced subfamily. With `MF\ll N`, all external logarithmic normalization, tensor, dyadic, and selected-scale costs are absorbed by spare powers in (359.1), yielding

\[
\boxed{
\sum_{a\in\mathcal A}|P_a|
\ll_J N(\log N)^{-J}
}
\tag{359.8}
\]

for any reduced squarefree modulus subfamily `mathcal A` in a dyadic block, **provided each modulus is counted with controlled (in Route138: deterministic, once-only) factorization multiplicity**.

This multiplicity clause is the one guardrail worth adding to Route142. If the same `a` were restored once for every arbitrary factorization `a=q_1q_2`, a raw `tau(a)=N^{o(1)}` loss is not automatically absorbable into arbitrary fixed logarithmic savings. Route138 already avoids this by selecting one dyadic factorization and Maynard Proposition 5.3 already sums its full `q_1,q_2` family.

## 6. Finite checker and scope

A transient exact checker verified

\[
1_{(m,a)=1}\kappa(m)
=
\sum_{uv=m}\mu(u)\mu(v)
1_{(u,a)=1}1_{(v,a)=1}
\]

for `25,000` pairs consisting of every squarefree `a<80` and every `m<=500`: **PASS**. Prime-square layers such as `kappa(4)=1` remained live.

Therefore G359 finds no source or interface obstruction in the Route142 principal-term step. Subject to the deterministic multiplicity guardrail, the parent lemma can be promoted as a certified reduced-principal deletion.

What remains untouched is the reduced nonfactorable **discrepancy/anatomy**, the nonreduced `(a,N)>1` layers where Maynard's primitive-residue theorem does not attach, and theorem-boundary/transition collars. This does not solve the Route125 exterior and does not prove binary Goldbach.

**Goldbach remains OPEN.**
