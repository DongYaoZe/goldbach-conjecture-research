# Parent Route 116 — hostile-certified centered nonboundary reduction to one reflected prime-selector face

Date: 2026-08-30
Status: **HOSTILE-CERTIFIED by G236 + independent G241, with the `(A,g)` regrouping repair below.** Goldbach remains open.

Let
\[
R=\exp((\log\log(3N))^3),
\qquad
\nu_R(n)=\mu(n)1_{s_R(n)\le R},
\qquad
\rho_R(n)=1_{P^-(n)>R}.
\]
Route108 gives exactly two nonzero nonboundary ordinary coefficient classes:

1. `R`-rough `x`, with `Q_R(x)=\Lambda(x)-\log x`;
2. `x=\ell^e u`, `\ell\le R`, `P^-(u)>R`, `u>1`, with exactly `Q_R(x)=-\log\ell`.

## 1. One-small-prime class closes
For every fixed `A>0`,
\[
\boxed{
\sum_{x+y=N\atop x=\ell^e u,\ \ell\le R,\ P^-(u)>R,\ u>1}
Q_R(x)\nu_R(y)
\ll_A N(\log N)^{-A}.
}
\tag{116.1}
\]
The proof uses:
- the exact factorization `nu_R=b_R*(h_R*mu)`;
- truncation of the smooth divisor `h` with exponentially small reciprocal tail;
- the Grimmelt--Teräväinen beta-sieve **pointwise** fundamental-lemma defect to approximate the unsigned rough indicator only in an absolute-error step;
- the all-residue, maximal-endpoint Möbius Bombieri--Vinogradov theorem quoted by Murty--Vatwani.

G241 independently verified the beta-sieve normalization, treatment of primes `2,3`, divisor support, all-residue BV hypothesis, large-prime-power tail and divisor-moment budgets.

## 2. Required regrouping repair
After opening the beta-sieve divisor, the actual Möbius progression modulus is
\[
A=\frac{qd}{g},\qquad g=(qd,sh).
\]
G236 grouped only by `A`. G241 found that this is not literally legal because different `g` give different physical endpoints. The correct grouping is by the pair
\[
\boxed{(A,g).}
\]
For fixed `A` and `t=sh`, the total coefficient variation over all `g|t` still satisfies
\[
\sum_{g|t}|c_{A,g}(t)|\ll L\tau(t),
\]
including the overlap case where the prime-power base also divides the squarefree sieve divisor. Hence all subsequent BV and reciprocal aggregation bounds are unchanged.

## 3. Rough logarithmic part closes
The same legal mechanism gives, for every fixed `A`,
\[
\boxed{
\sum_{x+y=N}\rho_R(x)(\log x)\nu_R(y)
\ll_A N(\log N)^{-A}.
}
\tag{116.2}
\]
Therefore the entire rough `Q_R` class satisfies
\[
\boxed{
\sum_{x+y=N}\rho_R(x)(\Lambda(x)-\log x)\nu_R(y)
=(\Lambda\oplus\nu_R)(N)+O_A(NL^{-A}).
}
\tag{116.3}
\]
Replacing `rho_R Lambda` by `Lambda` costs only prime powers whose base is `<=R`; proper prime powers are `o(N/L)`. Thus the unique surviving nonboundary face at the theorem scale is
\[
\boxed{
\mathcal P_R(N):=(\Lambda\oplus\nu_R)(N)
=\sum_{p<N}(\log p)\nu_R(N-p)+o(N/L).
}
\tag{116.4}
\]

## 4. What is and is not solved
The beta-sieve/Möbius-BV machinery does **not** estimate (116.4). Expanding the selector gives reflected affine sums of the form
\[
\sum_m\mu(m)\Lambda(N-qm),
\]
but requiring a strong estimate separately for every `q` is unnecessarily strong. Route118/G243 gives the sharper exact compression of this face and supersedes that pointwise target.

Hence Route116's role is now clean: all centered nonboundary ordinary classes except the single reflected prime-selector face (116.4) are rigorously removed. Goldbach remains open.
