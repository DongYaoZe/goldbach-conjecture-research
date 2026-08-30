# Parent Route 113 — giant-prime/cofactor completion does not locally collapse to Lambda

Date: 2026-08-30
Status: **exact no-go / corrected completion identity**, hostile-derived by G215. Goldbach remains open.

Consider a canonical squarefree largest-prime decomposition
\[
a=pm,\qquad p=P^+(a),\qquad P^+(m)<p,
\]
so `mu(a)=-mu(m)`, and put `z=mb`.

## 1. Fixed-p completed coefficient
Define
\[
F_p(z)=\sum_{mb=z,\ P^+(m)<p}\mu(m)\log b.
\]
If `S_p(z)` is the set of prime divisors of `z` below `p`, then exactly
\[
F_p(z)=
\begin{cases}
\log z,&|S_p(z)|=0,\\
\log q,&S_p(z)=\{q\},\\
0,&|S_p(z)|\ge2.
\end{cases}
\]
Thus `F_p` is not `Lambda` in general. Only when the cutoff is inactive on every divisor, e.g. `p>P^+(z)`, does the full fixed-`p` convolution reduce to `Lambda(z)`.

## 2. Exact localized correction
For an actual dyadic/cofactor-selected divisor set `D_sel(p,z)`, let
\[
K_{\mathcal R}(p,z)=\sum_{m\in D_{sel}(p,z)}\mu(m)\log(z/m).
\]
Then
\[
\boxed{
K_{\mathcal R}(p,z)=\Lambda(z)-E_{\ge p}(p,z)-E_{\rm dyad}(p,z).
}
\]
Here `E_{>=p}` contains divisors whose prime factor `>=p` changes the canonical largest prime, while `E_dyad` contains `p`-smooth divisors outside the selected cofactor/factorization box. Neither is a negligible endpoint by algebra alone.

In the symmetric first Route097 corridor `A=X^t`, `B=X^{1-t}`, with cofactor exponent `m=X^s`, the cutoff becomes globally inactive only in the lower half
\[
s<t-1/2.
\]
Even there, the dyadic completion restores the missing `m=1` face, producing a prime modulus `p>X^{1/2}` and hence another hard packet.

## 3. Global largest-prime identity
Summing all canonical largest-prime packets gives the decisive exact identity
\[
\boxed{
\sum_{pmb=y,\ p\text{ prime},\ P^+(m)<p}
\mu(m)\log b
=\log y-\Lambda(y).
}
\]
So completing a selected giant-prime family does not create a new standalone von-Mangoldt coefficient. Restoring all missing divisor ranges reconstructs the original Möbius-log cancellation mechanism.

## 4. Parent consequence
A theorem for only a completed `p x Lambda` object cannot control the original localized giant-prime packet unless it also estimates `E_{>=p}` and `E_dyad`. Any proof that silently drops those corrections is circular: it has moved the unresolved factorization anatomy rather than removed it.

This guardrail remains relevant after Route106. Route106's exact two-toggle boundaryization should be used directly; one must not subsequently undo it by locally completing a giant-prime cofactor band and declaring the result `Lambda`.

Goldbach remains open.
