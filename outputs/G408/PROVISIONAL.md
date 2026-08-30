# G408 PROVISIONAL — BLIND FREEZE BEFORE G398 / Route164

Date: 2026-08-30
Status: **BLIND POSITIVE DUPLICATE, frozen before opening G398 or Route164. Goldbach OPEN.**

## Blind verdict

The broader noncoprime reduced-complementary-modulus collar statement is **TRUE** in the requested form.

Starting from

\[
q=p^e v h,\qquad A=p^e h,\qquad g=(d,m),\qquad d=gD,\ m=gn,
\]
set

\[
F=(D,A),\qquad D_1=D/F,\qquad M_1=N/(gF),
\]
then

\[
H=(D_1,M_1).
\]
Solvability forces `H|v`. Writing `v=Hw` gives the exact reduced complementary modulus

\[
\boxed{
E=\frac{D/(D,A)}{\gcd(D/(D,A),N/(g(D,A)))}.
}
\]

After dividing the forced gcds,

\[
Ek+(A/F)nw=N/(gFH),
\]
and `w` lies in one reduced class mod `E`.

A second gcd normalization is essential to freeze the inherited Route127 Type-II gate. Put

\[
T=(g,A),\quad g=Tg_1,\quad J=(g_1,w),\quad w=Ju,
\quad G=g_1/J.
\]
Then the genuinely free Möbius variable `u` lies in one reduced residue class mod `E`, with finite-prime exclusions `(u,pHg_1)=1`, and

\[
\boxed{
\frac d{(d,q)}=GE.
}
\]

The sign becomes

\[
\mu(v)\mu(d)\mu(m)=\mu(F)\mu(E)\mu(J)\mu(n)\mu(u),
\]
so the free sign is exactly ordinary Möbius.

For a dyadic collar `v~V`, the free length is

\[
U=V/(HJ).
\]

Fix `K,S>0`. If

\[
V\ge\exp(C_{S,K}(\log\log N)^2),
\qquad E\le(\log V)^K,
\]
choose `C_{S,K}` large and split at

\[
U_0=\exp(\tfrac12 C_{S,K}(\log\log N)^2).
\]

- If `U>=U0`, Murty–Vatwani's p.114 small-modulus Möbius AP estimate applies after an exact finite-prime removal identity. The exclusion set is removed via the convolution
  \[
  \mu(n)1_{(n,B)=1}=\sum_{rt=n,\ P(r)|B}\mu(t),
  \]
  and a Rankin split of the resulting `B`-smooth semigroup. Its Euler products are only poly-`loglog N`, not `2^{omega(B)}`. Abel summation costs one `log N`.
- If `U<U0`, then `HJ=V/U>=U0`. Trivial `u` summation leaves a reciprocal `1/(HJ)` factor. Rankin with exponent `1/loglog N` and the fixed-target divisor Euler product gives an arbitrary prescribed power of `log N` once `C_{S,K}` is large.

The raw pivotal representation nonuniqueness and all `F` choices are paid by the reciprocal Euler ledger

\[
\sum_{p,e,h}\frac{(\log p)2^{\omega(p^eh)}}{p^eh}
\ll(\log R)^3.
\]

Hence the complete requested sector is

\[
\boxed{O_{S,K}(N(\log N)^{-S}).}
\]

Finite checker: `outputs/G408/CHECKER.py`, 145,255 exact tuples, PASS for the normalization, reduced class, sign, and actual-modulus factorization.

## Guardrail

This provisional result has been frozen **without reading G398 RESULT/TRACE/PROVISIONAL or Route164**. It does not close the large-`E` or ultra-short collar and does not prove Goldbach.
