# PARENT ROUTE 164 — candidate broader H4 reduced complementary-modulus collar

Date: 2026-08-30
Status: **NEW CANDIDATE STRENGTHENING from G398; independent hostile duplication required. Goldbach OPEN.**

## Exact normalization

For one Route127 pivotal tuple write
\[
A=p^eh,
\qquad g=(d,m),
\qquad d=gD,
\qquad m=gn.
\]
After removing forced gcd layers, define
\[
c=(D,A),
\qquad D=cD_0,
\qquad A=cA_0,
\]
then
\[
r=(D_0,N/(gc)),
\qquad D_0=rE.
\]
The exact theorem-facing complementary modulus is
\[
\boxed{
E=
\frac{D/(D,A)}
{\gcd(D/(D,A),\,N/(g(D,A)))}.
}
\]
After the corresponding forced factor `r|v` is removed, the normalized free collar variable lies in one reduced residue class modulo `E`.

G398 further derives the exact identity
\[
\boxed{d/(d,q)=GE}
\]
after the remaining gcd normalization, so the Route127 Type-II gate becomes only an interval lower endpoint in the final free Möbius variable.

## Candidate deletion

Fix `A_final,K>0`. G398 proves internally that if
\[
V\ge \exp(C_{A_{final},K}(\log\log N)^2)
\]
and
\[
\boxed{E\le(\log V)^K,}
\]
then the complete normalized pivotal Type-II block is
\[
O_{A_{final},K}(N(\log N)^{-A_{final}}).
\]

The proof handles the additional coprimality condition by the exact finite-Euler-factor identity
\[
\mu(n)1_{(n,H)=1}=(\mu*\rho_H)(n),
\]
splits the auxiliary semigroup at `sqrt X`, and uses Murty–Vatwani p.114 on the long part plus a Rankin tail on the compressed part.

The coprime Route163 theorem is the specialization `E=D`.

## Why this is not yet promoted

This reduced-`E` statement is **strictly stronger** than the G374 theorem and was first derived in G398. Its finite algebra was checked on 79,235 tuples, and the analytic ledger is explicit, but it has not yet received an independent hostile pass.

The next duplicate should independently reconstruct:
- the forced `c|N/g` and `r|v` layers;
- the exact modulus `E`;
- `d/(d,q)=GE`;
- the finite-prime deletion convolution;
- long/compressed normalized-length restoration;
- the exact `(loglog N)^2` threshold.

Until then, use Route163 as certified and Route164 only as a candidate extension.

**Goldbach remains OPEN.**
