# G363 RESULT — Fouvry–Shparlinski Theorem 3.3 survives the Route143 primary-source audit

**Status:** blind independent audit completed before reading G355/G361/G362 RESULT/TRACE. The Route143 Fouvry–Shparlinski attachment is **valid as a component theorem**, with two bookkeeping repairs stated below. It is not a whole-box theorem. **Goldbach remains OPEN.**

## 1. Primary theorem: exact source and hypotheses

Primary source independently inspected:

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, **Acta Arithmetica 150.3 (2011), 285–314**, DOI `10.4064/aa150-3-5`.

Cached primary PDF:

`outputs/G355/sources/fouvry_shparlinski_2011.pdf`

SHA-256:

`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`

Printed p.296 defines

\[
S_q(a;x)=
\sum_{\substack{x<p\le2x\\(p,q)=1}}
 e\!\left(\frac{a\bar p}{q}\right),
\]

where `p` is prime and `q>=2` is an integer **not necessarily prime**.

Printed p.301, Theorem 3.3, states for every `epsilon>0`

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\epsilon
\left(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6}\right)Q^\epsilon
}
\tag{1}
\]

uniformly for

\[
\boxed{1\le x\le Q^{3/2}.}
\tag{2}
\]

The proof says one may assume `x>=Q^(3/4)` because the smaller range is trivial; this is not an additional theorem hypothesis.

Thus Route143 correctly identifies all of the decisive theorem-interface features:

- the sum is over **reciprocals of primes**;
- **composite moduli are allowed**;
- the theorem is an **L1 modulus average** `sum_{q~Q}`;
- it has a **maximum over primitive numerators** `(a,q)=1`;
- the prime scale may extend up to `Q^(3/2)`;
- there is no averaging over the fixed Goldbach target `N`.

## 2. Smooth and logarithmic prime weights are legal

The printed theorem is unweighted, while Route139/143 produces a smooth prime dyadic weight and factors such as `log p/log u`.

This is repairable without any new external theorem. Dyadically decompose the cumulative prime sum

\[
T_q(a;t)=\sum_{2\le p\le t,(p,q)=1}e_q(a\bar p).
\]

For `t<=2P`, the largest lower endpoint in the dyadic decomposition is at most `P`. Hence if `P<=Q^(3/2)`, every application of (1) is legal. Summing the geometric powers of the dyadic scales and absorbing logarithms gives the same right side as (1), with `x=P`, for `T_q(a;t)` uniformly on `t<=2P`.

Abel summation therefore yields, for any dyadically smooth weight satisfying

\[
\|w_q\|_\infty+P\|w_q'\|_\infty\ll (\log N)^C,
\]

\[
\sum_{q\sim Q}\max_{(a,q)=1}
\left|
\sum_{p\sim P,(p,q)=1}w_q(p)e_q(a\bar p)
\right|
\ll_\epsilon
N^\epsilon
\left(Q^{13/10}P^{3/5}+Q^{13/12}P^{5/6}\right).
\tag{3}
\]

The Route139 smooth factors and `log p/log(rp)` satisfy these variation bounds; a raw `log p` costs only another logarithm. Therefore smooth/log prime weights do **not** invalidate the attachment.

Status: `proved_lemma` from Theorem 3.3 plus dyadic decomposition and partial summation.

## 3. Exact Route139 normalization

Write

\[
A=N^\alpha,\qquad M=N^\beta.
\]

After the Route125 gcd and cube-free squarepart decomposition,

\[
g=(a,m),\quad a=ga_0,\quad m=gm_0,
\]

\[
g=h g_1,\qquad m_0=h m_1,\qquad m_1=u v^2,\qquad u=rp.
\]

Because `ab+mf=N` and `g|a,m`, one has `g|N`; hence the total `g` family is divisor-supported on the fixed target. Also `h|g`. These layers cost only `N^{o(1)}` rather than full powers `N^delta` or `N^eta`.

Put

\[
g=N^\delta,\quad h=N^\eta,\quad v=N^\nu,\quad r=N^\rho,\quad p=N^\tau.
\]

Then

\[
\boxed{\tau=\beta-\delta-\eta-2\nu-\rho}
\tag{4}
\]

and the reduced modulus is

\[
\boxed{Q=A/g=N^{\alpha-\delta}.}
\tag{5}
\]

For fixed outer variables and one nonzero Poisson frequency `j`, the phase is

\[
e_{a_0}\!\left((N/g)j\overline{hrpv^2}\right)
=e_q(K_q\bar p),
\qquad q=a_0.
\]

The Route125 Poisson prefactor `gN/(AM)` cancels the material-frequency length `AM/(gN)`. Restoring the `r` family costs `N^{rho+o(1)}` because

\[
\sum_{r\sim R}|(\mu*\mu)(r)|\ll R\log R,
\]

and the `v` family costs `N^{nu+o(1)}`.

Consequently the two exact Fouvry–Shparlinski powers are

\[
\boxed{
E_1=\frac{13}{10}(\alpha-\delta)+\frac35\tau+\nu+\rho,
}
\tag{6}
\]

\[
\boxed{
E_2=\frac{13}{12}(\alpha-\delta)+\frac56\tau+\nu+\rho.
}
\tag{7}
\]

Equivalently,

\[
E_1=rac{13}{10}\alpha+\frac35\beta
-\frac{19}{10}\delta-\frac35\eta-\frac15\nu+\frac25\rho,
\tag{8}
\]

\[
E_2=rac{13}{12}\alpha+\frac56\beta
-\frac{23}{12}\delta-\frac56\eta-\frac23\nu+\frac16\rho.
\tag{9}
\]

These are the strongest local dyadic inequalities before specializing to the upper/giant peel.

## 4. Upper/giant peel `P>=Q`

The condition

\[
P\ge Q
\]

means

\[
\tau\ge\alpha-\delta,
\]

hence

\[
\rho\le\beta-\alpha-\eta-2\nu.
\tag{10}
\]

A nonempty giant block therefore forces `beta>=alpha`.

Both (8) and (9) increase with `rho`. Substituting the largest value permitted by (10) gives

\[
E_1\le
\beta+\frac9{10}\alpha
-\frac{19}{10}\delta-\eta-\nu,
\tag{11}
\]

\[
E_2\le
\beta+\frac{11}{12}\alpha
-\frac{23}{12}\delta-\eta-\nu.
\tag{12}
\]

Thus gcd overlap and squarepart powers only improve the estimate, and the primitive squarefree layer is the worst. Since `11/12>9/10`, the binding theorem-range inequality is

\[
\boxed{\beta+\frac{11}{12}\alpha<1.}
\tag{13}
\]

At `alpha=1/2`, this becomes exactly

\[
\boxed{\beta<\frac{13}{24}.}
\tag{14}
\]

So the numerical endpoint claimed in Route143 is correct, provided a fixed positive margin is retained.

## 5. Primitive descent: one normalization repair

The numerator need not initially be primitive. Let

\[
c=(N/g)j,\qquad D=(c,q),\qquad q=Dq'.
\]

Multiplication by the inverse of `hrv^2` does not change the gcd with `q`, so this is the same divisor removed from the actual phase numerator. Since `D|c`, fixed `j` has only `N^{o(1)}` possible `D`.

After division the phase is primitive modulo `q'`, and the theorem may be applied to the `q'` family whenever

\[
P\le(Q')^{3/2}.
\]

Positive `D` only shrinks the two powers of the modulus, so `D=1` is the theorem-range worst case.

There is one omitted coprimality detail in the terse Route143 description: the original sum requires `(p,q)=1`, while the descended Theorem-3.3 sum only requires `(p,q')=1`. Primes dividing `D` but not `q'` must therefore be removed separately. For fixed `D` there are only `omega(D)=N^{o(1)}` such primes, so after summing the `q'` family and the already restored outer families this correction is power-saving throughout (13). It does not alter the polygon.

Hence nonprimitive descent survives, but the `(p,D)=1` correction should be explicit in any promoted statement.

## 6. Too-giant descended branch

If

\[
P>(Q')^{3/2},
\]

Theorem 3.3 is unavailable. Then `Q'<P^(2/3)`, and direct summation over moduli and primes costs

\[
Q'P\ll P^{5/3}.
\]

After restoring `r,v`,

\[
E_{\rm bad}=\frac53\tau+\nu+\rho
\le\boxed{\frac53\beta}.
\tag{15}
\]

Thus uniform control of **every** descended giant block additionally needs

\[
\boxed{\beta<\frac35.}
\tag{16}
\]

No better uniform inequality follows from the present divisor information on `D` alone.

## 7. Strongest legal collapsed exponent polygon

Combining the theorem-range and too-giant branches, the complete `P>=Q` peeled-prime component is power-saving in the fixed-margin region

\[
\boxed{
\alpha\le\beta,\qquad
\beta<\min\left(\frac35,\,1-\frac{11}{12}\alpha\right).
}
\tag{17}
\]

Equivalently:

- `0<=alpha<24/55`: `alpha<=beta<3/5`;
- `24/55<=alpha<12/23`: `alpha<=beta<1-11alpha/12`;
- `alpha>=12/23`: this collapsed giant-component polygon is empty.

In the actual Route125 geometry `alpha>=1/2+o(1)`, condition (13) already implies `beta<3/5`. Hence the relevant polygon is simply

\[
\boxed{
\frac12\le\alpha<\frac{12}{23},\qquad
\alpha\le\beta<1-\frac{11}{12}\alpha.
}
\tag{18}
\]

At `alpha=1/2`, Route135 already deletes the full smooth box below `10/19` with fixed margin. The new Route143 component interval is therefore

\[
\boxed{
\frac{10}{19}<\beta<\frac{13}{24}
}
\tag{19}
\]

for the **upper/giant peeled-prime component only**.

## 8. Verdict and scope

**Verdict: positive / literature-dependent component theorem, with two explicit repairs.**

The primary theorem is quoted correctly. Composite `q`, the L1 modulus maximum, primitive numerators, and the full `x<=Q^(3/2)` range all match the Route139 reciprocal-prime geometry. The smooth/log weight is legally recoverable by dyadic cumulative bounds and partial summation. The exponent ledger survives restoration of all actual outer families. Nonprimitive descent is valid after explicitly retaining the finitely many primes dividing the stripped divisor `D`.

What this does **not** prove:

- no deletion of the lower peeled-prime side `P<Q` as a whole;
- no deletion of the all-small-prime peel;
- no deletion of the `u=1` squarepart-only layer;
- no whole-H5 or whole-Route125 exterior theorem;
- no use of withdrawn DRZ arXiv:2601.00292 v1;
- no reopening of the already closed Route135 zero mode.

Therefore Route143's claimed `13/24` boundary at `alpha=1/2` is legitimate as an upper/giant peeled-prime **component** boundary, not as a proof of Goldbach or a complete exterior-box deletion. **Goldbach remains OPEN.**
