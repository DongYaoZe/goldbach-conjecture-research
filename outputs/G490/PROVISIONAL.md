# G490 PROVISIONAL — blind hostile verdict on M2 lift compression

**Blind status:** frozen before reading G478 or Route206.

**Verdict: PASS with a strict-margin repair.**

Starting only from hostile-certified Route194/G448 conductor coordinates, the claimed near-primitive lift compression is valid.

Let
\[
Q=N^{1/2},\qquad H=N^{\beta-1/2+o(1)},\qquad U=QH,
\qquad q=rs,
\]
with lift block `s~S` and conductor scale
\[
R_c:=Q/S.
\]
After the exact induced-Gauss factorization, the lift Möbius sign has already cancelled; the lift appears as `chi(s)/phi(s)`. In the range `S^2H<Q` with the fixed dyadic-support margin required below, the prime coprimality exclusions `(p_i,s)=1` are automatic because `S<P_i`.

Define the combined lift/material polynomial
\[
L_{r,\chi}
=\sum_{s\asymp S}\frac{W_r(s)\chi(s)}{\phi(s)}
\sum_{h\asymp H\atop(h,s)=1}w_H(h)\overline{\chi(h)}.
\]
Character orthogonality imposes
\[
s_1h_2\equiv s_2h_1\pmod r.
\]
If the dyadic supports satisfy a fixed-margin form `C_0S^2H<=Q`, then all cross-products are `<r~Q/S`, so the congruence is the integer equality
\[
s_1h_2=s_2h_1.
\]
Since `(s_i,h_i)=1`, both ratios `s_i/h_i` are reduced and uniqueness forces
\[
\boxed{s_1=s_2,\qquad h_1=h_2.}
\]
Thus
\[
\boxed{
\sum_{r\asymp R_c}\sum_{\chi^*\bmod r}^{*}|L_{r,\chi^*}|^2
\ll \frac{R_c^2H}{S}(\log N)^{O(1)}.
}
\]

The same inequality `S^2H<Q` is equivalent to `R_c^2>U`, so the prime-pair polynomial obeys
\[
\sum_{r\asymp R_c}\sum_{\chi^*}^{*}
|P_{1,\chi^*}P_{2,\chi^*}|^2
\ll R_c^2U(\log N)^{O(1)}.
\]
Using `|tau_r|/phi(r)<<R_c^{-1/2}(log N)^{O(1)}` and applying Cauchy only after the lift sum is inside `L`, one obtains
\[
\boxed{
\mathfrak G(S)\ll Q^2H\,S^{-2}(\log N)^C.
}
\]
After the Route125 `H^{-1}` prefactor,
\[
\boxed{
\mathcal B(S)\ll N\,S^{-2}(\log N)^C.
}
\]
for one fixed absolute exponent `C` determined by the legal smooth/totient/prime-weight bookkeeping.

Therefore for every requested `A>0` there is `B=B(A)` such that all dyadic lift blocks in the compression range with
\[
S>(\log N)^B
\]
are `O_A(N(log N)^{-A})` after summing dyadic blocks.

At the literal transition `S^2H~Q`, exact modular diagonalization need not hold. This is the only repair to the informal claim: one needs a constant dyadic margin. The transition and all larger lifts are already polynomially imprimitive and hence fixed-power negligible by hostile-certified G448. Consequently, combining the new compression with G448 gives
\[
\boxed{
\text{all lift quotients }s>(\log N)^B
\text{ are arbitrary-log negligible.}
}
\]
The critical family is reduced to
\[
\boxed{s\le(\log N)^B,}
\]
including the primitive slice `s=1`, which remains unresolved.

Finite exact checks confirm both guardrails: removing `(s,h)=1` permits exact off-diagonal equal-ratio collisions, while removing the size barrier permits reduced modular off-diagonals.

This is a component theorem for the balanced residual-free M2 Gauss-character moment only. Goldbach remains **OPEN**.
