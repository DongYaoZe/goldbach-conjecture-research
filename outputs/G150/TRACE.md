# G150 TRACE — replacement hostile audit of the subpower rough-harmonic major

Date: 2026-08-29  
Durable child: `goldbach-g150-260829`  
Logical session: `s_b01736716f24d961c27d2f3d`  
Session run: `r_8c81d35a0011d1fa02111d5f`

## Scope and constraints

Task: independently audit whether, at
\[
\alpha_0=\exp((\log\log N)^3),
\]
the rough harmonic Möbius coefficient
\[
H_p(X)=\sum_{\substack{c\le X\\P^-(c)>p}}\frac{\mu(c)}c
\]
which appears in the G146/Route079 hyperbolically recombined peeled major main has arbitrary logarithmic decay, and determine exactly what this removes from the Route070/Route064 architecture.

Hard constraints obeyed: all task-owned writes are under `outputs/G150`; no Lean/lake command; no push; no destructive workspace operation.

## Inputs read

Mandatory structural inputs:

- `00_RESEARCH_PROTOCOL.md`.
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`.
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`.
- Routes 065, 066, 070, 076, 078, 079, 080.
- G106, G116, G126, G131, G138, G144, G145, G146, G148 `RESULT.md` files.

Additional directly relevant parent candidate:

- `synthesis/PARENT_ROUTE_081_subpower_rough_harmonic_zero_free_candidate.md`.

Primary Perron/zero-free source reopened directly:

- `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`, especially lines 193–368 in the current file, SHA-256
  `9B9A204484EA053EAC27ECA53FF515075FB6C48BF29F7550711CFB2983F8EE4F`.

That source uses Perron with `sigma0=1/log R`, shifts to `sigma1=-c/log T`, takes `T=exp(sqrt(c log R))`, and invokes the classical zeta zero-free region. G106/G116 already hostile-audited the low-height repair and actual-contour bounds. G150 reuses only those classical inputs, not any unproved Goldbach assertion.

## 1. Exact Euler product

For `Re(s)>1`, with `P^-(1)=infinity`,
\[
F_p(s):=\sum_{c\ge1}\frac{\mu(c)1_{P^-(c)>p}}{c^s}
=\prod_{\ell>p}(1-\ell^{-s})
=\zeta(s)^{-1}\prod_{\ell\le p}(1-\ell^{-s})^{-1}.
\]
No approximation is involved.

For the harmonic sum set
\[
G_p(w):=F_p(1+w)
=\sum_{c\ge1}\frac{\mu(c)1_{P^-(c)>p}}{c^{1+w}}.
\]
A Perron integrand is
\[
G_p(w)\frac{x^w}{w}.
\]
Near `w=0`,
\[
\zeta(1+w)^{-1}=w+O(w^2),
\]
while the finite product over `ell<=p` is holomorphic there. Hence
\[
G_p(w)/w
\]
is holomorphic at `w=0`; its finite value is of size comparable to the Mertens product, `O(log(2p))`. The Perron singularity is canceled. There is no residue/main term at zero.

This is the analytic version of G146's observation that `c=1` is the normalization term which cancels the full positive rough tail. It also immediately warns that deleting `c=1` destroys the zero-main statement.

## 2. Finite removed-prime Euler product

On `Re z=1-delta`, `0<=delta<=1/4`,
\[
\left|\prod_{\ell\le p}(1-\ell^{-z})^{-1}\right|
\le \prod_{\ell\le p}(1-\ell^{-1+\delta})^{-1}.
\]
Using `-log(1-u)=u+O(u^2)` uniformly here,
\[
\log P_p(z)
\le \sum_{\ell\le p}\ell^{-1+\delta}+O(1).
\]
If `eta=delta log p`, then
\[
\ell^\delta-1\le e^{\eta}\delta\log\ell,
\]
so Mertens/Chebyshev prime sums give
\[
\sum_{\ell\le p}\ell^{-1+\delta}
=\log\log p+O(1)+O(e^{\eta}\delta\log p).
\]
Consequently
\[
\boxed{
P_p(z)\ll \log(2p)\exp\{O(e^{\eta}\eta)\}.
}
\]
In particular, if `delta log p=o(1)`, the cost is only `O(log(2p))`; if it is merely bounded, the cost remains a fixed multiple of `log(2p)`.

Put
\[
L=\log N,\qquad \ell=\log\log(3N),\qquad p\le\alpha_0=e^{\ell^3}.
\]
On a zero-free displacement `delta asymp 1/sqrt(log X)` with `log X asymp L`,
\[
\delta\log p\ll \frac{\ell^3}{\sqrt L}=o(1),
\]
and
\[
\log(2p)\ll \ell^3.
\]
So the removed Euler factors cost only an iterated-logarithmic factor.

For fixed-power `p=N^rho`, the same product control fails on this displacement because `delta log p asymp rho sqrt L -> infinity`. This is the exact analytic distinction needed to reconcile the result with G146.

## 3. Sharp Perron contour and uniform bound

To eliminate integer-endpoint ambiguity, for a real cutoff `X>=2` choose
\[
x=\lfloor X\rfloor+1/2.
\]
Then the sharp arithmetic sum at `X` equals the sum at `x`, while `x` stays a distance `1/2` from every integer.

Take
\[
\kappa=1/\log x,
\qquad
T=\exp(c_1\sqrt{\log x}),
\qquad
\delta=c_0/\log T\asymp1/\sqrt{\log x},
\]
with `c0` chosen with fixed slack inside the classical zeta zero-free region. Standard truncated Perron for coefficients bounded by `1/n`, together with the half-integer endpoint, gives an error
\[
E\ll (\log x)^C/T
\]
for an absolute fixed `C`; this is the same elementary truncation regime used in Huang–Li, and is easier here because `|a_c|<=1/c`.

Shift from `Re w=kappa` to `Re w=-delta`. No residue is crossed because `G_p(w)/w` is analytic at zero. On the shifted rectangle the already-audited classical zeta bounds give
\[
|1/\zeta(1+w)|\ll (\log T)^C,
\]
with the bounded low-height segment treated by the local expansion at the zeta pole exactly as in G106/G116.

The finite product estimate above then yields on the left side
\[
|G_p(w)|
\ll \log(2p)(\log T)^C
\]
when `delta log p=O(1)`. Therefore
\[
\int_{-T}^T
\left|G_p(-\delta+it)\frac{x^{-\delta+it}}{-\delta+it}\right|dt
\ll
\log(2p)(\log x)^C e^{-c\sqrt{\log x}}.
\]
The horizontal sides are
\[
\ll \log(2p)(\log x)^C/T.
\]
Thus the hostile-safe quantitative statement is
\[
\boxed{
H_p(X)
\ll
\log(2p)(\log X)^C e^{-c\sqrt{\log X}}
}
\]
uniformly whenever `log X` is large and `delta log p=O(1)` for the above displacement.

In particular, uniformly for
\[
2\le p\le\alpha_0,
\qquad
c_1L\le\log X\le c_2L
\]
with fixed positive `c1,c2`, for every fixed `A`,
\[
\boxed{H_p(X)=O_A(L^{-A}).}
\]
Small fixed `p` is easier; `p` near `alpha0` is the worst allowed removed-product case and still satisfies `delta log p=o(1)`.

## 4. Crucial quantifier correction: not every interior X

The estimate above is not true uniformly for all `1<=X<=N/p^2`.

If `1<=X<=p`, then the only `p`-rough integer in the sum is `c=1`, so
\[
H_p(X)=1.
\]
More generally, if `X=p^u` with fixed `u`, G146 proves
\[
H_p(p^u)\to\rho_D(u)>0.
\]
Hence any statement claiming arbitrary-log decay for every partial `c` cutoff is false.

The correct Route079/081 use is the **full hyperbolic endpoint after recombining the c,d bands**. If the product variable is
\[
y=pcd
\]
in a large physical shell and `d>p`, then
\[
c<y/p^2.
\]
For `p<=alpha0` and, say, `y>=N/L^B` with fixed `B`,
\[
\log(y/p^2)=L-O_B(\ell)-O(\ell^3)\asymp L,
\]
and in fact
\[
\log\frac{y/p^2}{p}=L-O_B(\ell)-3\ell^3\asymp L.
\]
Thus the actual full endpoint has enormous `X/p` separation and lies safely in the Perron regime.

The complementary product range `y<N/L^B` can be removed before the major analysis by the original unpeeled/canonically least-prime support bound: there is one least-prime representation per physical `m=pr`, and the normalized prime-divisor peel has total mass one. Its absolute contribution is at most `N/L^{B-C}` after the fixed logarithmic weights, so choosing `B=B(A)` makes it arbitrary-log small. Therefore no small-`X` gap is hidden in the full packet.

## 5. Reconciliation with Dickman

For fixed-power `p=N^rho`, the full `d>p` endpoint is
\[
X\asymp N/p^2=p^{1/\rho-2}.
\]
The rough depth
\[
u=\frac{\log X}{\log p}=1/\rho-2+o(1)
\]
stays fixed, and G146 gives the nonzero limit `rho_D(u)`. The zero-free contour cannot contradict this because its finite Euler product becomes too expensive: `delta log p -> infinity`.

For subpower `p<=e^{ell^3}` and `X\asymp N/p^2`,
\[
u\asymp L/\log p\to\infty,
\]
while simultaneously `delta log p=o(1)`. Thus the full cumulative rough coefficient can genuinely tend to zero, and the zero-free contour strengthens that to arbitrary logarithmic decay.

## 6. Exact denominator audit — no Mellin endpoint is needed

G126 separates `1/log(cd)` by an exact Mellin/Laplace integral. For G150 this is unnecessary and would create an avoidable need to audit an entire `t` range.

After the G146-required hyperbolic recombination, use the product coordinate
\[
y=pcd.
\]
Then **exactly**
\[
cd=y/p,
\qquad
\frac1{\log(cd)}=\frac1{\log(y/p)},
\]
which is independent of `c`. The prime-`d` archimedean length contributes `dy/(pc)`, so the signed `c` dependence is exactly harmonic `mu(c)/c`, and `d>p` gives the cumulative upper endpoint `c<y/p^2`.

Thus the denominator may simply be retained as a smooth weight in `(y,p)`; no replacement by `1/log N` is needed. On `y>=N/L^B`,
\[
\log(y/p)=L+O_B(\ell)+O(\ell^3)\asymp L.
\]
If one nevertheless freezes it at `1/L`, the pointwise difference is only
\[
O_B(\ell^3/L^2),
\]
but G150 does not need that approximation.

This exact product-coordinate step is also why the arbitrary-log result applies only after recombining the full relevant `c,d` hyperbola. It cannot be applied separately to a fixed `c` band or fixed-depth partial peel.

## 7. Singular/local factors

The Route079 derivation treats the small-denominator Goldbach rational kernel as common across the signed `c` layers after the G131 SW audit. Even under the more hostile fixed-`pc` prime-pair normalization, the extra `c`-local singular correction is benign.

For primes `q>p>=2`, the typical factor is
\[
g(q)=\frac{q-1}{q-2}=1+O(1/q).
\]
For squarefree `c`, a weighted rough Dirichlet series
\[
\sum \mu(c)g(c)1_{P^-(c)>p}c^{-s}
\]
can be factored as the same `1/zeta(s)` times the removed-prime product and an Euler product whose generic local ratio differs from `1` by `O(q^{-1-\sigma})`. It is absolutely and uniformly convergent for `sigma>=3/4`. Hence such local corrections do not destroy the zero-free argument. The prime `2` parity factor is handled separately; it is never a factor of rough `c` when `p>=2`.

Restoring the global Goldbach singular factor costs at worst
\[
\mathfrak S(N)\ll\log\log(3N)=O(\ell).
\]
Depending on whether one quotes the stripped Route070 correlation or restores the outer Route064 coefficient `S(N)mu(r)`, there is one additional common `S(N)` factor. Even `S(N)^2<<ell^2` is harmless against the exponential zero-free saving.

## 8. Full major normalization and aggregation

For the unit centered Möbius core, the least-prime family contributes a harmonic prime factor
\[
\sum_{p\le\alpha_0}\frac1p
=\log\log\alpha_0+O(1)
=3\log\ell+O(1).
\]
A hostile `log p` stress weight would instead cost at most `sum_{p<=alpha0}log p/p=O(log alpha0)=O(ell^3)`, still only iterated-logarithmic; the physical `-log p` packet is nevertheless a different sector and is not being canceled here.

Smooth/product shell counts, p-blocks, finite Vaughan classes, endpoint partitions, and local-factor bookkeeping cost at worst a fixed power of `L` (usually much less). Since
\[
\log(2p)(\log X)^C e^{-c\sqrt{\log X}}
\]
beats `L^{-A}` for every fixed `A`, all those fixed logarithmic losses can be prepaid.

Therefore, after full hyperbolic `c,d` recombination, inclusion of `c=1`, and removal of the tiny product boundary, the **complete peeled Möbius-core major main** is
\[
O_A(N/L^A)
\]
for every fixed `A`, in either stripped Route070 normalization or after restoring the harmless common singular-series factor(s).

This is an arbitrary-logarithmic major cancellation, not merely one or finitely many logs.

## 9. What remains open

Nothing above shortens a same-frequency coefficient. G146's identity remains:
\[
\mu(r)W_U(r),\qquad 0\le W_U(r)\le1,
\]
and full prime-divisor recombination returns the original `mu(r)`. Hence the fixed-even-`N` minor/pre-Cauchy correlation remains open.

The surviving theorem target is Route070's special signed family, now interpreted after its explicit/aggregate major has been removed:
\[
\sum_{q\sim Q}\lambda_t(q)
\left[
\sum_{d\sim D}\Lambda(d)d^{-t}\gamma(N-qd)\Xi(q,d)-M_q
\right],
\]
or, avoiding Mellin in the product-shell organization, the equivalent exact `ab+pcd=N` packet. The `q=pc`/`p,c` sum must remain before any Cauchy which squares away `mu(c)`. The target must be uniform in the fixed even `N` and retain squarefree, least-prime, roughness, gcd and moving endpoint selectors.

For a theorem about the **full centered Route064 packet**, this residual cannot be isolated from the physical terms. The clean unique-small-prime coefficient is
\[
-\log p-\mathfrak S(N)\mu(r)+o(1),
\]
so `W_high` / `-log p` remains, as do multiple-small-prime boundary states. Route080/G148 proves that the subpower and `N^(1/3)` pictures are the same only as whole physical/whole centered global scalars up to arbitrary-log error. It supplies no sectorwise identification.

Thus the promoted conclusion, if accepted by the parent, is only:

- peeled Möbius-core **major main** at the full subpower hyperbolic endpoint: controlled to arbitrary logarithmic order;
- full centered physical/boundary packet: not controlled by this lemma;
- fixed-N minor/pre-Cauchy parity correlation: still open;
- Goldbach conjecture: still open.
