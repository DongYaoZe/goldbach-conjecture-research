# G245 RESULT — hostile audit of Route118 selector compression and Type-I deletion

Date: 2026-08-30  
Durable child: `goldbach-g245-260830`  
Logical session: `s_6d00ed7cd1f058d3071f927a`

## Verdict

**PASS. Route118 survives hostile audit.** No exact algebraic or quantitative failure was found in the selector compression, low-q annihilation, reciprocal coefficient budgets, subpower high-q truncation, `Lambda=mu*log` expansion, actual-modulus Type-I deletion, or the final remainder formula.

There is one proof-text clarification worth making before parent promotion: the high-q tail should use the exact counting bound

\[
|S_q(N)|\le \frac{N\log N}{q},
\qquad
S_q(N)=\sum_{1\le m<N/q}\mu(m)\Lambda(N-qm),
\tag{G245.1}
\]

rather than carrying a loose extra `+O(log N)` term. The exact number of positive integers `m<N/q` is `floor((N-1)/q)<=N/q`, so no independent endpoint term exists. If one unnecessarily triangle-summed a separate `O(log N)` over the high-q smooth family, the reciprocal-tail proof would no longer directly control that artifact. This is a **wording/proof-budget repair, not a failure of Route118**, because (G245.1) is immediate.

With that clarification, the exact reduction (118.12) is valid, including the isolated `q=1` slice with coefficient `c_R(1)=1`. G245 does **not** estimate the remaining selector-weighted two-sign Type-II aggregate. Goldbach remains **OPEN**.

---

## 1. Exact selector coefficient

Let

\[
L:=\log(3N),\qquad
\ell:=\log\log(3N),\qquad
R:=\exp(\ell^3),
\]

\[
b_R(s):=\mu(s)1_{s\le R},
\qquad
h_R(h):=1_{P^+(h)\le R}.
\]

Route109/G236 gives exactly

\[
\nu_R=b_R*(h_R*\mu).
\]

Therefore, by associativity of finite Dirichlet convolution sums,

\[
\boxed{
\nu_R=c_R*\mu,
\qquad
c_R:=b_R*h_R.
}
\tag{G245.2}
\]

For every positive integer `q`,

\[
\boxed{
c_R(q)=1_{P^+(q)\le R}
\sum_{\substack{s\mid q\\s\le R}}\mu(s).
}
\tag{G245.3}
\]

Indeed, from

\[
c_R(q)=\sum_{s\mid q}\mu(s)1_{s\le R}1_{P^+(q/s)\le R},
\]

a nonzero term forces `q` itself to be R-smooth because `s<=R` cannot contain a prime `>R`. Conversely, if `q` is R-smooth, every quotient `q/s` is R-smooth. This proves (G245.3) coefficientwise, with prime powers and repeated factors included exactly.

Consequently

\[
\boxed{
\mathcal P_R(N):=(\Lambda\oplus\nu_R)(N)
=\sum_{1\le q<N}c_R(q)S_q(N),
}
\tag{G245.4}
\]

where

\[
S_q(N):=\sum_{1\le m<N/q}\mu(m)\Lambda(N-qm).
\tag{G245.5}
\]

---

## 2. Exact annihilation when `rad(q)<=R`

Suppose `q>1` and

\[
\operatorname{rad}(q)\le R.
\]

Then every squarefree divisor `s` of `q` satisfies

\[
s\le\operatorname{rad}(q)\le R.
\]

Since `mu(s)=0` for nonsquarefree `s`, the cutoff in (G245.3) deletes no nonzero Möbius divisor. Thus

\[
\boxed{
c_R(q)=\sum_{s\mid q}\mu(s)=0.}
\tag{G245.6}
\]

This includes all prime powers `p^e`, where the only nonzero terms are `1` and `p`, and all integers with repeated prime factors.

Hence

\[
\boxed{c_R(1)=1,\qquad c_R(q)=0\quad(2\le q\le R),}
\tag{G245.7}
\]

and every surviving `q>1` obeys

\[
\boxed{P^+(q)\le R,\qquad \operatorname{rad}(q)>R.}
\tag{G245.8}
\]

A dependency-free finite checker independently verified (G245.2), (G245.3), and (G245.6) for `R=5,10,30` and all tested `n,q<1000`, including repeated-prime examples such as `4,8,12,18,24,36,60,72,900`.

---

## 3. Reciprocal selector moments

From the ungrouped majorant

\[
|c_R(q)|
\le
\sum_{sh=q,\ s\le R,\ P^+(h)\le R}|\mu(s)|,
\]

one gets

\[
\sum_q\frac{|c_R(q)|}{q}
\le
\left(\sum_{s\le R}\frac{|\mu(s)|}{s}\right)
\left(\sum_{P^+(h)\le R}\frac1h\right)
\ll(\log(2R))^2.
\tag{G245.9}
\]

Similarly, using `tau(sh)<=tau(s)tau(h)`,

\[
\boxed{
\sum_q\frac{|c_R(q)|\tau(q)}q
\ll(\log(2R))^4.
}
\tag{G245.10}
\]

The relevant Euler products are

\[
\sum_{s\le R}\frac{|\mu(s)|\tau(s)}s
\le\prod_{p\le R}(1+2/p)
\ll(\log(2R))^2,
\]

and

\[
\sum_{P^+(h)\le R}\frac{\tau(h)}h
=\prod_{p\le R}(1-1/p)^{-2}
\ll(\log(2R))^2.
\]

Thus Route118 incurs only reciprocal/polylogarithmic selector cost, never a cardinality factor of the smooth family.

---

## 4. High-q tail with exact endpoint accounting

Because `m` is a positive integer and `m<N/q`,

\[
\#\{m\ge1:m<N/q\}
=\left\lfloor\frac{N-1}{q}\right\rfloor
\le\frac Nq.
\]

Therefore (G245.1) holds with **no `+1` term**.

For `Q>R`, ungroup only inside the absolute error:

\[
\sum_{q>Q}|c_R(q)S_q(N)|
\le
NL
\sum_{s\le R}\frac{|\mu(s)|}{s}
\sum_{\substack{P^+(h)\le R\\h>Q/R}}\frac1h.
\tag{G245.11}
\]

For

\[
\delta:=\frac1{2\log(2R)},
\]

Rankin gives

\[
\sum_{h>T,\ P^+(h)\le R}\frac1h
\le
T^{-\delta}
\prod_{p\le R}(1-p^{-1+\delta})^{-1}.
\tag{G245.12}
\]

Since `delta log p<=1/2`, the shifted product is only logarithmic:

\[
\prod_{p\le R}(1-p^{-1+\delta})^{-1}
\ll\log(2R).
\tag{G245.13}
\]

Thus

\[
\sum_{h>T,\ P^+(h)\le R}\frac1h
\ll
\log(2R)
\exp\!\left(-\frac{\log T}{2\log(2R)}\right).
\tag{G245.14}
\]

This is the same smooth reciprocal Rankin mechanism independently hostile-audited in Route082/G153.

Choose, for each fixed `A>0`,

\[
\boxed{
Q_A
:=R\exp\!\big(C_A\log(2R)\log L\big)
}
\tag{G245.15}
\]

with `C_A` sufficiently large. Then

\[
\boxed{
\sum_{q>Q_A}c_R(q)S_q(N)
=O_A(NL^{-A}).
}
\tag{G245.16}
\]

Moreover

\[
\log Q_A
=\log R+C_A\log(2R)\log L
=O_A(\ell^4),
\]

so

\[
\boxed{Q_A=\exp(O_A((\log\log N)^4))=N^{o(1)}.}
\tag{G245.17}
\]

Thus the only potentially relevant selector coefficients are

\[
\boxed{
q=1
\quad\text{or}\quad
R<q\le Q_A,\quad P^+(q)\le R,\quad\operatorname{rad}(q)>R.
}
\tag{G245.18}
\]

---

## 5. Exact `Lambda=mu*log` geometry

Use the exact identity

\[
\Lambda(n)=\sum_{dk=n}\mu(d)\log k.
\]

Then

\[
\boxed{
S_q(N)=\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
}
\tag{G245.19}
\]

Fix `q,d`, put

\[
g=(d,q),\qquad d=ga,\qquad q=gb,\qquad(a,b)=1.
\]

If `g\nmid N`, there are no solutions. If `g|N`, then

\[
a k+b m=N/g,
\]

so

\[
\boxed{
m\equiv b^{-1}(N/g)\pmod a,
\qquad a=\frac d{(d,q)}.
}
\tag{G245.20}
\]

The residue may be nonprimitive. Murty--Vatwani Proposition 3 explicitly allows all residue classes.

The exact positive-`k` endpoint is

\[
\boxed{
1\le m\le
Y_{q,d}:=\left\lfloor\frac{N-d}{q}\right\rfloor,
\qquad
Y_{q,d}\le X_q:=N/q.
}
\tag{G245.21}
\]

The weight on this progression is

\[
w(m)=\log((N-qm)/d)=\log k.
\]

It is monotone, nonnegative, bounded by `L`, and has total variation at most `L`. Abel summation therefore costs only `O(L)`. If the physical endpoint reaches `k=1`, its weight is exactly `log1=0`, so no hidden boundary contribution occurs.

---

## 6. Maximal Möbius-BV deletes the complete actual-modulus Type-I range

The primary cached Murty--Vatwani PDF was independently rendered and inspected. Proposition 3 states that for every fixed `C>0` there exists `B=B(C)>0` such that

\[
\sum_{a\le X^{1/2}/(\log X)^B}
\max_{r\bmod a}\max_{Y\le X}
\left|\sum_{m\le Y,\ m\equiv r(a)}\mu(m)\right|
\ll_C \frac{X}{(\log X)^C}.
\tag{G245.22}
\]

The source is maximal in the endpoint and over **all** residue classes.

For fixed `q` and actual modulus `a=d/(d,q)`, writing `g=(d,q)` gives

\[
d=ag,\qquad g\mid q,\qquad(a,q/g)=1.
\tag{G245.23}
\]

Hence there are at most `tau(q)` possible `d` for each `(q,a)`. Different `g` values may give different residues, physical endpoints, and logarithmic weights; do **not** combine them. The maxima in (G245.22) dominate each one separately.

Set

\[
D_q:=\frac{X_q^{1/2}}{(\log X_q)^B},
\qquad X_q=N/q.
\]

For the part `S_q^I` with

\[
\frac d{(d,q)}\le D_q,
\]

Abel summation and (G245.22) give

\[
\boxed{
|S_q^I(N)|
\ll_C
L\tau(q)\frac{X_q}{(\log X_q)^C}.
}
\tag{G245.24}
\]

After the high-q cutoff `q<=Q_A=N^{o(1)}`,

\[
\log X_q\asymp L
\]

uniformly. The same fixed `B=B(C)` works for every `q`; there is no q-dependent theorem loss.

Summing (G245.24) with (G245.10),

\[
\begin{aligned}
\sum_{q\le Q_A}|c_R(q)S_q^I(N)|
&\ll_C
N L^{1-C}
\sum_q\frac{|c_R(q)|\tau(q)}q\\
&\ll
N L^{1-C}(\log(2R))^4.
\end{aligned}
\]

Requesting fixed spare powers in `C` yields

\[
\boxed{
\sum_{q\le Q_A}c_R(q)S_q^I(N)
=O_A(NL^{-A}).
}
\tag{G245.25}
\]

No factor `Q_A`, no count of smooth `q`, and no hidden cardinality of gcd values survives.

---

## 7. Exact remainder and the q=1 slice

Let the complementary part satisfy

\[
\frac d{(d,q)}>
\frac{X_q^{1/2}}{(\log X_q)^B}.
\]

Combining the exact low-q cancellation, the high-q tail, and Type-I deletion gives, for every fixed `A>0` and suitable fixed `B=B(A)`,

\[
\boxed{
\begin{aligned}
\mathcal P_R(N)
&=\sum_{q\le Q_A}c_R(q)
\sum_{\substack{dk+qm=N\\
d/(d,q)>X_q^{1/2}/(\log X_q)^B}}
\mu(d)\mu(m)\log k\\
&\qquad+O_A(NL^{-A}),
\qquad X_q=N/q.
\end{aligned}
}
\tag{G245.26}
\]

This is Route118.12.

The support in the main term is precisely (G245.18). In particular,

\[
c_R(1)=1,
\]

so the `q=1` slice is literally

\[
\boxed{
\sum_{\substack{dk+m=N\\
d>N^{1/2}/(\log N)^B}}
\mu(d)\mu(m)\log k.
}
\tag{G245.27}
\]

It is not annihilated, not hidden in an error term, and not estimated here. Thus Route118 does not accidentally claim that the hard singleton disappears.

The remaining theorem target may therefore be stated exactly as

\[
\boxed{
\sum_{q\le Q_A}c_R(q)
\sum_{\substack{dk+qm=N\\
d/(d,q)>X_q^{1/2}/(\log X_q)^B}}
\mu(d)\mu(m)\log k
=o(N/L).
}
\tag{G245.28}
\]

G245 makes **no claim** that (G245.28) is known or true by existing technology; it remains the open two-sign aggregate.

---

## 8. Parent-safe theorem

> **Hostile-certified Route118 reduction.** Let
> \[
> R=\exp((\log\log(3N))^3),\qquad
> \nu_R(n)=\mu(n)1_{s_R(n)\le R},
> \]
> and define
> \[
> c_R(q)=1_{P^+(q)\le R}
> \sum_{s\mid q,\ s\le R}\mu(s).
> \]
> Then `nu_R=c_R*mu` exactly and `c_R(1)=1`, while `c_R(q)=0` for every `q>1` with `rad(q)<=R`. Moreover
> \[
> \sum_q|c_R(q)|/q\ll(\log R)^2,
> \qquad
> \sum_q|c_R(q)|\tau(q)/q\ll(\log R)^4.
> \]
> For every fixed `A>0` there is
> \[
> Q_A=R\exp(C_A\log(2R)\log\log(3N))
> =\exp(O_A((\log\log N)^4))=N^{o(1)}
> \]
> such that the contribution from `q>Q_A` to `(Lambda oplus nu_R)(N)` is `O_A(N(\log N)^{-A})`. After the exact identity `Lambda=mu*log`, let `X_q=N/q`. Using Murty--Vatwani Proposition 3 (Siebert--Wolke), which is maximal in the endpoint and over all residue classes, the entire portion with actual Möbius progression modulus
> \[
> d/(d,q)\le X_q^{1/2}/(\log X_q)^B
> \]
> is also `O_A(N(\log N)^{-A})` after summing the selector coefficients. Hence, for suitable `B=B(A)`,
> \[
> \begin{aligned}
> (\Lambda\oplus\nu_R)(N)
> &=\sum_{q\le Q_A}c_R(q)
> \sum_{\substack{dk+qm=N\\
> d/(d,q)>X_q^{1/2}/(\log X_q)^B}}
> \mu(d)\mu(m)\log k\\
> &\qquad+O_A(N(\log N)^{-A}).
> \end{aligned}
> \]
> The `q` support is only `q=1` or `R<q<=Q_A`, `P^+(q)<=R`, `rad(q)>R`. The isolated `q=1` slice remains with coefficient one. No estimate for the final selector-weighted two-Möbius Type-II aggregate is asserted.

This theorem is safe for parent promotion.

---

## 9. Classification

| challenged item | G245 hostile verdict |
|---|---|
| `nu_R=(b_R*h_R)*mu=c_R*mu` | **VALID, exact coefficientwise** |
| formula for `c_R(q)` | **VALID** |
| annihilation for `q>1`, `rad(q)<=R` | **VALID**, including prime powers/repeated primes |
| all `2<=q<=R` vanish | **VALID** |
| `sum |c_R(q)|/q << (log R)^2` | **VALID** |
| `sum |c_R(q)|tau(q)/q << (log R)^4` | **VALID** |
| high-q smooth-tail cutoff | **VALID** |
| loose `+O(L)` in a trivial `S_q` bound | **UNNECESSARY; replace by exact `NL/q` bound** |
| `Q_A=exp(O_A((loglog N)^4))` | **VALID** |
| `Lambda=mu*log` affine expansion | **VALID, exact** |
| actual modulus `d/(d,q)` | **VALID, exact** |
| nonprimitive residue classes | **LEGAL by primary Murty--Vatwani theorem** |
| physical endpoint `Y=floor((N-d)/q)<=N/q` | **VALID, explicitly retained** |
| Abel variation of `log k` | **O(log N)**, endpoint `k=1` has zero weight |
| summing maximal BV over selector band | **VALID with reciprocal `tau(q)` moment; no cardinality loss** |
| one common `B=B(A)` for the band | **VALID** |
| Route118.12 remainder | **VALID** |
| `q=1` omitted or annihilated | **NO; it remains exactly with coefficient 1** |
| final two-sign aggregate known small | **NO / OPEN** |
| Goldbach conjecture | **OPEN** |

## Bottom line

Route118 is not a false compression. Its main structural gain is real: exact selector aggregation kills every `2<=q<=R`, a smooth reciprocal Rankin tail reduces the remaining slopes to a subpower band, and maximal all-residue Möbius Bombieri--Vinogradov removes the complete actual-modulus Type-I sector without a selector-cardinality loss.

The remaining difficulty is also real and explicit. The exact `q=1` square-root two-Möbius slice survives, along with the signed `R<q<=Q_A` correction band. G245 finds no legal way to declare that final aggregate small. Goldbach remains open.
