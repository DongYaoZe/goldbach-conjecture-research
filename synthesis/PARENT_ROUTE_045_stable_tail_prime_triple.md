# Parent Route 045 — stable pure tail = -Lambda * H^3 and a Maynard-Triple partial deletion

Date: 2026-08-29

Status: **[exact algebraic lemma + sourced partial coverage]**.

Let
\[
H(n)=\mathbf 1_{n>1},\qquad L(n)=\log n\;(L(1)=0).
\]
Then the effective-factor functions satisfy
\[
F_s=L*H^{*(s-1)}.
\]
Since `delta+H` is the constant-one arithmetic function and its Dirichlet inverse is `mu`,
\[
\sum_{r\ge0}(-H)^{*r}=\mu.
\]
Consequently
\[
\boxed{
\sum_{s\ge4}(-1)^{s-1}F_s
=-L*H^{*3}*\mu
=-(L*\mu)*H^{*3}
=-\Lambda*H^{*3}.
}
\tag{1}
\]
This is equivalent to Route042's tau2/tau3 formula, but exposes a much more useful factorization: the completed stable pure tail is one von-Mangoldt factor and three ordinary non-unit factors.  In particular it is pointwise non-positive.

More generally the finite alternating partial sums obey the exact Bonferroni identities
\[
\sum_{s=1}^{K}(-1)^{s-1}F_s
=\Lambda+(-1)^{K+1}\Lambda*H^{*K}.
\tag{2}
\]
Hence even partial sums are pointwise lower bounds for `Lambda` and odd partial sums are upper bounds.  This is an exact algebraic form of the sieve-parity phenomenon; it is not by itself a positive Goldbach lower bound because the convolution remainders have large main mass.

## Balanced-semiprime root scale: short Lambda factor is already covered

Consider a dyadic cell of (1)
\[
-\sum_{m n_1n_2n_3\asymp x}
\Lambda(m)\,
\psi_1(n_1/N_1)\psi_2(n_2/N_2)\psi_3(n_3/N_3)
\]
in progressions to a factorized root-scale modulus `qr`, with
\[
Q\asymp R\asymp x^{1/4},\qquad QR\asymp x^{1/2}.
\]
Maynard's Proposition `prpstn:Triple` allows an arbitrary divisor-bounded residual coefficient `alpha_m` and three smooth displayed variables provided
\[
M<\min\left(\frac{R}{(\log x)^C},\frac{Q^{1/2}}{(\log x)^C}\right)
\asymp \frac{x^{1/8}}{(\log x)^C}
\]
(at zero beyond-root delta; harmless source epsilons are absorbed by taking a strict margin).
Normalize
\[
\alpha_m=\Lambda(m)/\log x,
\]
so `|alpha_m|<=1`.  The three `H` variables carry no arithmetic coefficient and after the standard smooth partition are exactly the three displayed slots of the theorem.  Therefore for every `A` the short-prime sector
\[
\boxed{M<x^{1/8}/(\log x)^{C(A)}}
\]
has averaged progression discrepancy `O_A(x/log^A x)` over the full factorized modulus family.  Restricting the modulus factors to primes/balanced semiprimes and restoring one or finitely many logarithmic weights is harmless by choosing `A` larger.

Thus the stable tail obstruction is strictly narrower than a generic localized F4 theorem: in the root-adjacent balanced-semiprime regime, its distinguished von-Mangoldt factor may be assumed
\[
\boxed{M\ge x^{1/8-o(1)}}.
\]

## What is not covered

Maynard Triple has only one arbitrary residual slot.  Its three displayed factors are smooth unit-weight variables; one cannot simply put a long `Lambda` factor into a displayed slot.  Therefore (1) does not currently close cells with a prime-weighted factor of exponent at least `1/8`.  Nor can the pointwise sign in (1) be transported through an arbitrary centered AP discrepancy, whose sign is not fixed.

This route is a partial deletion, not a Goldbach proof.
