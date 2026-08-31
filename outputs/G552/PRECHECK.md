# G552 PRECHECK — independent d=1 algebra before Route219/232/234 and G538/G539

Date: 2026-08-31
Status: independent algebra precheck; written before reading Route219/232/234 or G538/G539.

Start only from the task packet:

\[
kE+Bun=C,
\qquad (Bu,k)=1,
\]
with physical sign `mu(u) mu(E) mu(n) log k` and one factor cell `k~K,E~Q`.

## 1. Reflected coordinate

Set

\[
m:=C-Bun.
\]

Then the affine equation is exactly

\[
\boxed{kE=m.}
\]

The gcd with the coefficient is fixed by the target:

\[
\boxed{(Bu,m)=(Bu,C-Bun)=(Bu,C).}
\]

This follows from the elementary identity `(a,b-ac)=(a,b)` with `a=Bu`, `b=C`, `c=n`.

Thus any divisor of both `Bu` and the reflected integer `m` is automatically a divisor of the fixed target `C`; there is no target average in this reduction.

## 2. Completed coprime prime projector

For integers `q,m>=1`, define

\[
F_q(m):=\sum_{kE=m\atop(k,q)=1}\mu(E)\log k.
\]

Use exact Möbius inclusion-exclusion

\[
1_{(k,q)=1}=\sum_{r|(k,q)}\mu(r).
\]

Then

\[
\begin{aligned}
F_q(m)
&=\sum_{r|(q,m)}\mu(r)
\sum_{\ell E=m/r}\mu(E)\log(r\ell)\\
&=\sum_{r|(q,m)}\mu(r)
\left(
\log r\sum_{E|m/r}\mu(E)
+\sum_{\ell E=m/r}\mu(E)\log\ell
\right).
\end{aligned}
\]

The second inner sum is the standard von Mangoldt convolution

\[
\sum_{\ell E=M}\mu(E)\log\ell=\Lambda(M).
\]

The first inner sum vanishes unless `M=1`. Hence only `r=m` contributes, which is possible exactly when `m|q`. Therefore

\[
\boxed{
F_q(m)
=
\sum_{r|(q,m)}\mu(r)\Lambda(m/r)
+1_{m|q}\mu(m)\log m.
}
\]

The endpoint atom is not optional: it is the `log r` term from the coprimality inclusion-exclusion and is present when the full reflected integer `m` divides `q`.

For the H4 d=1 layer one should take `q=Bu`; by the reflected gcd identity the divisor sum may equivalently restrict to

\[
r|(Bu,C).
\]

## 3. Why one (K,Q) cell is not itself a prime projector

Let smooth dyadic factors be `W_K(k)` and `W_Q(E)`. The localized factor sum is

\[
F_{q;K,Q}(m)
:=\sum_{kE=m\atop(k,q)=1}
\mu(E)\log k\,W_K(k)W_Q(E).
\]

There is no identity reducing this single cell to a prime-supported weight plus a uniformly small error.

A literal counterexample already occurs for `q=1` and `m=p_1p_2` with two distinct primes. The complete projector is

\[
F_1(p_1p_2)=\Lambda(p_1p_2)=0.
\]

But a cell selecting only `(k,E)=(p_1,p_2)` contributes

\[
-\log p_1,
\]
which is macroscopic on that cell. The cancellation to zero uses other factor cells, e.g.

\[
(k,E)=(p_2,p_1),\quad (p_1p_2,1).
\]

Indeed

\[
-\log p_1-\log p_2+\log(p_1p_2)=0.
\]

Therefore a whole reflected convolution estimate cannot be inherited by an individual physical factor cell without an additional localization theorem.

## 4. Mellin localization does not restore prime support for free

On `kE=m`, a double Mellin representation has schematic form

\[
W_K(k)W_Q(E)
=\iint \widehat W_1(s)\widehat W_2(t)
K^sQ^t k^{-s}E^{-t}\,ds\,dt.
\]

Substituting `E=m/k` gives inner divisor sums

\[
\sum_{kE=m\atop(k,q)=1}
\mu(E)\log k\,k^{t-s}.
\]

Only the zero twist `t-s=0` is the completed prime projector above. For nonzero Mellin twist the divisor convolution is not supported on primes. Thus ordinary Mellin inversion rewrites the localization problem but does not eliminate it.

A theorem sufficient for one physical cell must control these twisted/localized coprime Möbius-log divisor sums directly, or prove cancellation after a localization decomposition whose pieces are individually bounded. It cannot merely invoke cancellation of the sum over all factor cells.

## 5. Independent preliminary verdict

- reflected coordinate `m=C-Bun`: exact;
- `(Bu,C-Bun)=(Bu,C)`: exact;
- completed coprime projector including endpoint atom: exact;
- individual `(K,Q)` cell inherits completed prime support: **false in general**;
- smooth Mellin partition alone makes the localization error negligible: **not established; nonzero twists retain a genuine divisor correlation**.

This precheck is intentionally frozen before reading Route219/232/234 or G538/G539.