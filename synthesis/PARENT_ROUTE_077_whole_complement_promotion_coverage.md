# Parent Route 077 — whole-complement promotion: exact escape, quantitatively irrelevant current coverage

Date: 2026-08-29

Status: **promoted from G125 and G141. Whole-complement promotion exactly removes the reflected quotient, but current AP theorems cover only shells that are already trivially negligible; the first project-relevant residual is near-linear complement size. No Goldbach closure.**

## 1. Exact shell identity

For a dyadic shell
\[
M<m=N-n\le2M,
\]
one has, up to harmless endpoint conventions,
\[
\boxed{
\sum_{M<m\le2M}\lambda_m\Lambda(N-m)
=
\sum_{M<m\le2M}\lambda_m
\sum_{\substack{N-2M\le n<N-M\\n\equiv N\pmod m}}
\Lambda(n).
}
\tag{1.1}
\]
The AP modulus is the **entire complement** `m`. The interval forces the progression step `(N-n)/m` to be one, so the reflected quotient disappears exactly.

For the actual least-prime packet the grouped modulus coefficient is not arbitrary. G141 derives
\[
\lambda_\alpha(m)
=
\mathbf1_{\mu^2(m)=1,\ \Omega(m)\ge2,\ P^-(m)\le\alpha}
H_\alpha(m),
\tag{1.2}
\]
with
\[
|\lambda_\alpha(m)|\le\tau(m)\log N.
\tag{1.3}
\]
Any theorem application must use this actual whole-modulus weight or dominate it through an absolute modulus average; replacing it by a product model without proof is illegal.

## 2. Strong current theorem coverage

For a growing common Goldbach residue, G141's source audit identifies the strong arbitrary-log coverage union
\[
\boxed{
\mathcal C_{\rm strong}
=
\mathcal C_{\rm BV}
\cup
\mathcal C_{\rm Polymath\ smooth}
\cup
\mathcal C_{\rm Maynard\ III\ AlmostUniform}.
}
\tag{2.1}
\]
The exact packet weight (1.2) is insertable in these regions because their relevant discrepancy sums are absolute and divisor moments control (1.3).

The other audited families fail for independent interface reasons:

- ABL accepts growing residue but not this arbitrary outer modulus weight;
- Runbo accepts separated divisor-bounded modulus-factor weights with strong error but states a fixed-residue prime theorem;
- Wright has an absolute modulus average in relevant convolution results but its residue-size hypotheses exclude the common representative `a=N`, and it is not a full-prime theorem for the whole packet;
- Maynard's completely uniform two-factor prime theorem has too weak an error for the live project margin.

A theorem-interface hole already appears just above the BV root/log edge on factorization-poor semiprimes, e.g.
\[
m=p\ell\asymp N^{1/2}/(\log N)^B,
\]
with subpower `p<=alpha` and large prime `ell`, for which the actual packet weight is nonzero.

## 3. But every polynomially sublinear shell is already harmless by size

The decisive project-level observation is simpler. From (1.3),
\[
\sum_{M<m\le2M}
|\lambda_\alpha(m)\Lambda(N-m)|
\ll
M(\log N)^3.
\tag{3.1}
\]
Therefore every shell with, for example,
\[
\boxed{M\le N/(\log N)^6}
\tag{3.2}
\]
is already
\[
O(N/\log^3N),
\]
well below the conservative `N/log^2 N` local budget, without using any AP theorem at all.

All current beyond-root theorem ranges cited in G141 are polynomially sublinear: roughly root scale with a fixed power improvement. Hence every shell to which those theorems apply lies inside the trivially disposable region (3.2).

Thus theorem-level enlargement around the root does not move the project hard frontier.

## 4. First project-relevant residual

After the trivial size disposal, the first non-negligible whole-complement shells satisfy
\[
\boxed{
M>N/(\log N)^6
}
\tag{4.1}
\]
(up to an inessential chosen log power). Here
\[
m\asymp N^{1-o(1)},
\]
so promoting the entire complement makes the AP modulus nearly as large as the prime scale itself.

None of the audited Maynard/Polymath/ABL/Runbo/Wright theorem families supplies the required full-prime growing-residue actual-weight estimate anywhere near this modulus size.

Therefore:

> Whole-complement promotion is a correct local algebraic transport, but with present theorems it only operates in a range which is already negligible by size. It does not move the genuinely hard near-linear complement sector.

## 5. Strategic implication

The reflected quotient should not be removed globally by promoting all of `m`; on the hard sector that makes the modulus analytically impossible.

A viable proof must instead do one of two things:

1. retain a **proper** theorem-sized factor of the complement while controlling the remaining quotient jointly, as in Route070; or
2. use a coarse cross-sector identity/grouping whose mains cancel before the complement is converted into a near-linear AP modulus.

This aligns with Route076: the missing theorem is about joint signed structure and cross-sector main cancellation, not merely about pushing more AP moduli beyond the square-root barrier.

Goldbach remains open.
