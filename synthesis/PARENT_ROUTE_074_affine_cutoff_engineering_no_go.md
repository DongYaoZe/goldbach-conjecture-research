# Parent Route 074 — signed affine cutoff engineering: exact freedom and frozen-plateau no-go

Date: 2026-08-29

Status: **promoted after independent hostile audit G147. Signed affine cutoff engineering enlarges the intermediate-annulus design space but leaves exact frozen outer plateaux; it is not a parity-breaking mechanism. No Goldbach closure.**

## 1. Affine combinations are legal for finitely many audited cutoffs

Let
\[
\alpha_j=N^{\eta_j},\qquad 0<\eta_j<1/2,
\]
be finitely many fixed-power cutoffs lying in a compact audited exponent interval, and let fixed real coefficients `theta_j` satisfy
\[
\sum_j\theta_j=1.
\]
Because G119/G120 and Route072 give
\[
\mathcal E_\triangle(N;\alpha_j)=\mathcal E_\triangle(N;\alpha_*)+O_A(N/\log^A N)
\]
for every fixed `A`, multiplication by finitely many fixed coefficients and summation yields
\[
\boxed{
\sum_j\theta_j\mathcal E_\triangle(N;\alpha_j)
=\mathcal E_\triangle(N;\alpha_*)+O_{A,\theta}(N/\log^A N).
}
\tag{1.1}
\]
Positivity of the `theta_j` is unnecessary for this identity. Thus the convex family of Route071 enlarges to an affine family.

The correct error multiplier is the affine total variation
\[
\|\theta\|_1:=\sum_j|\theta_j|.
\]
Thus fixed coefficients are harmless with constants depending on `||theta||_1`. Polylogarithmically growing `||theta||_1` can be absorbed only when the per-cutoff error theorem is uniform on the chosen cutoff family and one requests enough spare logarithms. Current audits do **not** certify an arbitrary growing `N`-dependent cloud of cutoffs through the gap between the fixed-power compact regime and the single promoted subpower endpoint. Super-polylogarithmic amplification of tiny mean differences is not licensed by the existing arbitrary-*fixed*-log error statements.

## 2. Exact oscillatory cutoff kernel

Define
\[
F(t)=\sum_j\theta_j\mathbf1_{t\le\eta_j}.
\tag{2.1}
\]
Unlike Route071, `F` need not be monotone and need not lie in `[0,1]`.

For a squarefree composite `m`, the affine-averaged physical coefficient is still exactly
\[
\boxed{
W_F(m)=\sum_{d\mid m}\mu(d)\log d\,
F\!\left(\frac{\log d}{\log N}\right).
}
\tag{2.2}
\]
On the fixed-power bulk, the complete centered coefficient is
\[
\boxed{
C_F(m)=W_F(m)+\mathfrak S(N)\mu(m)+o(1).
}
\tag{2.3}
\]
The singular-series parity term is unchanged because `sum theta_j=1`.

## 3. The two frozen plateaux survive signed weights

Let
\[
\eta_-:=\min_j\eta_j,
\qquad
\eta_+:=\max_j\eta_j.
\]
Since every indicator in (2.1) equals one when `t<=eta_-` under the low-divisor convention `d<=alpha`,
\[
\boxed{F(t)=\sum_j\theta_j=1\qquad(t\le\eta_-).}
\tag{3.1}
\]
Likewise every indicator is zero when `t>eta_+`, so
\[
\boxed{F(t)=0\qquad(t>\eta_+).}
\tag{3.2}
\]
These identities are independent of the signs and magnitudes of the affine coefficients.

Hence affine oscillation can only modify the intermediate exponent annulus `[eta_-,eta_+]`. It cannot alter arithmetic whose divisor exponents lie entirely on the two frozen plateaux.

## 4. Frozen semiprime obstruction

Choose fixed
\[
0<\rho<\eta_-,
\]
and a macroscopic primitive semiprime cell
\[
p\asymp N^\rho,
\qquad
q\asymp N^{1-\rho},
\qquad pq\asymp cN<N.
\]
Then `F(rho)=1`, while the exponent of `q` and of `pq` exceeds `eta_+`. Therefore (2.2) gives
\[
W_F(pq)=-\log p,
\]
and since `mu(pq)=+1`,
\[
\boxed{
C_F(pq)=\mathfrak S(N)-\log p+o(1)<0.
}
\tag{4.1}
\]
The G123/G129 derivative semiprime survives every finite signed affine combination with positive minimum exponent.

## 5. Frozen pure-parity Omega3 obstruction

Choose fixed `x,y>0` with
\[
x+y<\eta_-,
\]
and a macroscopic squarefree cell
\[
p_1\asymp N^x,
\quad p_2\asymp N^y,
\quad q\asymp N^{1-x-y},
\quad p_1p_2q\asymp cN.
\]
Every divisor of the smooth core `a=p_1p_2` lies below `eta_-`, so `F=1` there. The large prime and every divisor containing it lie above `eta_+`. Therefore the complete physical divisor sum over the smooth core is
\[
W_F(p_1p_2q)
=\sum_{d\mid p_1p_2}\mu(d)\log d
=-\Lambda(p_1p_2)=0.
\]
But `mu(p_1p_2q)=-1`, hence
\[
\boxed{
C_F(p_1p_2q)=-\mathfrak S(N)+o(1).
}
\tag{5.1}
\]
This pure parity cell is completely invariant under signed affine engineering.

## 6. Consequence for the audited subpower minimum cutoff

The strongest currently audited very small cutoff is
\[
\alpha_{\min}=\exp((\log\log N)^3),
\qquad
\eta_{\min}=\frac{(\log\log N)^3}{\log N}.
\]
Even if one combines this cutoff affinely with larger fixed-power cutoffs, the plateau identity remains `F=1` for divisors below `alpha_min`.

G147 strengthens the elementary stress test: choose a prime in the upper part of the common frozen core,
\[
\alpha_{\min}/2<p<\alpha_{\min},
\]
with a macroscopic complementary prime `q`. Then
\[
\log p=(1+o(1))(\log\log N)^3,
\]
and therefore
\[
C_F(pq)
=\mathfrak S(N)-\log p+o(1)
\le-(1+o(1))(\log\log N)^3,
\]
because uniformly `S(N)<<loglog N`. Thus affine engineering cannot push every derivative obstruction below the currently certified subpower core; a hostile semiprime can sit arbitrarily close to that core's upper edge. The earlier `sqrt(alpha_min)` example was not sharp.

Similarly, choosing two even smaller primes whose product remains below `alpha_min` leaves a pure-parity Omega3 coefficient `-S(N)+o(1)`.

## 7. What affine engineering can still change

Signed coefficients are not useless. On the intermediate annulus `[eta_-,eta_+]`, the step kernel `F` may oscillate, so one can design exact linear combinations that cancel selected subset-sum derivative coefficients. This may improve a future theorem interface or preserve a Route072 whole-packet grouping more naturally than convex smoothing.

But such engineering cannot itself yield pointwise sign-definiteness or remove the minimal hostile sectors. Any successful use must exploit **aggregate cross-sector cancellation** in an analytic theorem, rather than solve parity algebraically through the cutoff kernel.

## 8. No-go scope

The argument above rules out finite affine combinations of audited cutoff representations as a standalone parity-breaking mechanism. It does not rule out:

- an `N`-dependent continuum of cutoffs reaching below the present subpower infrastructure;
- coefficients whose growth is coupled to a new stronger error theorem;
- a signed affine kernel chosen only to make a new pre-Cauchy theorem applicable, while accepting frozen cells and controlling them jointly by another mechanism.

Those are genuinely new analytic inputs, not consequences of alpha-invariance alone.

Goldbach remains open.
