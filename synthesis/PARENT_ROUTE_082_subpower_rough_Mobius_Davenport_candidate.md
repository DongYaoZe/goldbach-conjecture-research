# Parent Route 082 — subpower rough Möbius inherits Davenport linear-phase cancellation

Date: 2026-08-29

Status: **proved lemma, independently hostile-audited by G152 and G153.** The exact rough selector inherits Davenport's arbitrary fixed logarithmic linear-phase saving on macroscopic ranges. G153 sharpens the simple Rankin range statement: `log y=o(log X/loglog X)` is a clean all-orders sufficient condition, with fixed constant multiples of the borderline still available for pre-budgeted accuracy. This is a real subpower Fourier gain, but G152 proves that all separated norm insertions still lose a power of `N`; it does not control the simultaneous reflected prime and does not prove Goldbach.

## 1. Exact convolution

For `y>=2`, define
\[
a_y(n):=\mu(n)\mathbf 1_{P^-(n)>y}
\]
and let
\[
h_y(d):=\mathbf 1_{P^+(d)\le y}
\]
be the indicator of `y`-smooth positive integers, with `h_y(1)=1`.

For `Re(s)>1`,
\[
\sum_n\frac{a_y(n)}{n^s}
=\prod_{p>y}(1-p^{-s})
=\zeta(s)^{-1}\prod_{p\le y}(1-p^{-s})^{-1},
\]
while
\[
\sum_d\frac{h_y(d)}{d^s}
=\prod_{p\le y}(1-p^{-s})^{-1}.
\]
Therefore coefficientwise
\[
\boxed{a_y=h_y*\mu.}
\tag{1.1}
\]
This identity includes prime powers correctly; it is not a squarefree-only inclusion-exclusion approximation.

Hence for every real `theta`,
\[
A_y(X;\theta):=\sum_{n\le X}a_y(n)e(n\theta)
=\sum_{d\le X\atop P^+(d)\le y}
\sum_{m\le X/d}\mu(m)e(dm\theta).
\tag{1.2}
\]

## 2. Subpower regime

Put
\[
L=\log N,\qquad \ell=\log\log(3N),\qquad
\alpha_0=e^{\ell^3}.
\]
Assume
\[
2\le y\le\alpha_0,
\qquad
\log X\asymp L.
\tag{2.1}
\]
The claim is that for every fixed `A>0`, uniformly in `theta`,
\[
\boxed{
A_y(X;\theta)\ll_A X L^{-A}.
}
\tag{2.2}
\]

The only external analytic input is Davenport's classical theorem: for every fixed `B>0`,
\[
\sup_{\beta\in\mathbb R}
\left|\sum_{m\le M}\mu(m)e(m\beta)\right|
\ll_B \frac{M}{(\log M)^B}.
\tag{2.3}
\]

## 3. Small smooth divisor

Split (1.2) at
\[
D=X^{1/2}.
\]
If `d<=D`, then `M=X/d>=X^{1/2}`, so `log M\asymp L`. Applying (2.3) with `beta=d theta`,
\[
\sum_{d\le D\atop P^+(d)\le y}
\left|\sum_{m\le X/d}\mu(m)e(dm\theta)\right|
\ll_B
\frac{X}{L^B}
\sum_{P^+(d)\le y}\frac1d.
\tag{3.1}
\]
The reciprocal mass is the finite Euler product
\[
\sum_{P^+(d)\le y}\frac1d
=\prod_{p\le y}(1-p^{-1})^{-1}
\ll\log(2y)
\ll \ell^3.
\tag{3.2}
\]
Thus, with spare powers in `B`, the small-`d` contribution is `O_A(XL^{-A})`.

## 4. Large smooth divisor

For `d>D`, use the trivial inner bound `X/d`. Let
\[
\delta:=\frac1{2\log(2y)}.
\]
Then
\[
\sum_{d>D\atop P^+(d)\le y}\frac1d
\le
D^{-\delta}
\prod_{p\le y}(1-p^{-1+\delta})^{-1}.
\tag{4.1}
\]
Since `delta log p<=1/2`, comparison prime-by-prime with the Mertens product gives
\[
\prod_{p\le y}(1-p^{-1+\delta})^{-1}
\ll (\log(2y))^C
\tag{4.2}
\]
for an absolute fixed `C`; equivalently the logarithm differs from `sum_{p<=y}1/p` by `O(delta sum_{p<=y}(log p)/p)=O(1)`.

Also
\[
D^{-\delta}
=\exp\!\left(-\frac{\log X}{4\log(2y)}\right)
\le
\exp\!\left(-c\frac{L}{\ell^3}\right),
\tag{4.3}
\]
which beats `L^{-A}` for every fixed `A`. Hence the large-`d` contribution is also `O_A(XL^{-A})`.

Equations (3.1)--(4.3) prove (2.2).

## 5. Dyadic and slowly varying variants

A dyadic interval follows by differencing two initial sums. Partial summation allows multiplication by a smooth weight with derivatives of fixed logarithmic size, and by `n^{-t}` on a polynomial/macroscopic `n`-range when `t=O(loglog N/L)`, at the cost of fixed spare logarithms.

The statement is deliberately restricted to `log X asy L`. It does not claim the same bound in the subpower ranges `X<=alpha0^C`, where G131's large-mean examples can occur and where `log X` no longer dominates `log y`.

## 6. Consequence for the canonical least-prime coefficient at t=0

Route070/G131 gives exactly
\[
\lambda_0(q)
=-\mu(q)\mathbf1_{P^-(q)\le\alpha_0}.
\]
Since
\[
\mu(q)\mathbf1_{P^-(q)\le\alpha_0}
=\mu(q)-a_{\alpha_0}(q),
\]
one has
\[
\boxed{\lambda_0(q)=-\mu(q)+a_{\alpha_0}(q).}
\tag{6.1}
\]
Davenport for `mu` and (2.2) therefore imply, on every range `Q` with `log Q asy L`,
\[
\boxed{
\sup_\theta
\left|\sum_{q\le Q}\lambda_0(q)e(q\theta)\right|
\ll_A QL^{-A}.
}
\tag{6.2}
\]
This is stronger than the logarithmic-modulus Siegel--Walfisz property established in G131.

There is no contradiction with G131's exact interval mean
\[
\sum_{Q<q\le2Q}\lambda_0(q)\sim-Q/\log Q
\]
under `alpha<Q` and `2Q<alpha^2`: that example is a **subpower** `Q`-range once `alpha=alpha0`, outside (2.1).

## 7. What this does not solve

The Route070 hard form still contains a simultaneous prime/Vaughan factor tied by
\[
ab+qd=N
\]
or, before Vaughan recombination, `Lambda(N-qd)`. A small linear-phase transform of `lambda_0` does not automatically imply a small correlation with that prime.

Naive circle norms still risk a power loss. For example, for a fixed small prime factor `p`, Cauchy/Parseval in the basic two-function convolution only gives roughly
\[
\|M_p\|_2\|S_\Lambda\|_2
\asymp N\sqrt{\frac{\log N}{p}},
\]
which is not uniformly below `N/log N` over all `p<=alpha0`; using a Davenport `L^infty` bound against the prime `L^1` norm is worse by a power of `N`.

Thus Route082 is an input for a more refined pre-Cauchy/Type-I-II argument, not a closure by Hölder alone. G152 is tasked with determining exactly which Vaughan/Buchstab ranges it removes.

## 8. Strategic relation to Route081

Route081 is a zero-frequency/harmonic statement for rough Möbius. Route082 gives a full **linear-phase** analogue in the same subpower regime by a different and simpler mechanism: exact convolution with `y`-smooth numbers plus Davenport.

If both survive independent audit, the remaining obstacle is not one-variable rough Möbius pseudorandomness. It is the simultaneous-prime multiplicative/additive geometry and the need to retain Route080's whole physical cross-sector cancellation before a large Cauchy step.

Goldbach remains open.
