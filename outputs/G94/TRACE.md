# G94 TRACE — full-strip excision constant versus the Route008/010 margin

Date: 2026-08-29
Durable child: `goldbach-g94-260829`
Logical session: `s_4ccb5082823d78bb42aebb2b`

## 0. Scope and discipline

Task: hostile audit of Route056/057 when the selected squarefree composite sector is the full canonical ordered `Omega=3` Wu residual-`P1` internal factor strip

\[
g\le u=\frac{\log p_1}{\log N}\le\frac14,
\qquad
D=p_1p_2\asymp \sqrt N,
\qquad
p_3\asymp\sqrt N,
\]

with `p1<p2<p3`, `D p3<N`, and the exact Route006 low/high split. The goal is the sharpest coefficient obtainable from the standard two-linear-form Selberg/Brun interface, then a like-normalized comparison with the **global** Route008/010 squarefree reserve.

No Lean/lake command was run. No push was performed. I only write under `outputs/G94/`.

## 1. Required predecessors read

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G94.md`;
- `outputs/G78/RESULT.md`, `outputs/G79/RESULT.md`, `outputs/G89/RESULT.md` and the relevant traces;
- Routes 008, 010, 014, 053, 054, 055, 056, 057;
- Route006/012/035 passages needed to resolve the physical root geometry and product cutoff.

I did not import their numerical conclusion blindly. I independently re-derived the ordered semiprime integral, local factor, weighted coefficient, product-cutoff volume, and global-margin ratio below.

## 2. Primary-source checks

### Huang--Li physical split

Read the cached v2 TeX:

`outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`.

It explicitly writes the squarefree-restricted Goldbach convolution as `S1(alpha)+S2(alpha)`, with

\[
S_1:\ d\mid(N-n),\ d\le\alpha,
\qquad
S_2:\ d\mid(N-n),\ d>\alpha,
\]

and changes the high divisor to the complementary divisor `k` with the moving condition

\[
k<\frac{N-n}{\alpha}.
\]

Thus Route056 excision really is on the same physical divisor partition as the primary source; it is not an invented factor-restricted centered mean.

### Wu 2008

Read J. Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), arXiv:0709.3764. Primary PDF page containing Lemma 2.2 was visually checked.

Verified:

- Wu's `C_N` convention;
- the `-2 Upsilon_7` coefficient in Lemma 2.2;
- the ordered range
  \[
  N^{1/2-3\kappa_1}\le p_1<p_2<(N/p_1)^{1/2};
  \]
- equation (2.3) drops a nonnegative term, confirming that Wu's certificate is one-sided rather than a signed Route006 identity.

The Li/Wu choice `kappa1=1/11.49` gives

\[
g=\frac12-\frac3{11.49}=0.2389033942558747\ldots .
\]

### Vaughan Selberg sieve

Read Robert C. Vaughan, *Math 571 Chapter 4: The Selberg Sieve* (2025), Goldbach example; the displayed PDF page was visually checked. It gives

\[
R(N)\le 8C_2\frac{N}{(\log N)^2}
\prod_{p\mid N,p>2}\frac{p-1}{p-2}
+O\!\left(\frac{N\log\log N}{(\log N)^3}\right).
\]

For the primitive pair of linear forms `t` and `N-Dt`, the same root-count computation gives

\[
C_D(N)=C_2\prod_{\ell\mid DN,\ell>2}\frac{\ell-1}{\ell-2}.
\]

The standard generic moving-`D` interface therefore has leading constant `8 C_D(N)`. Wu's `7.8209` is for the special `D=1` Goldbach problem and is not a coefficient-uniform theorem for moving `D=p1p2`; it is not used.

## 3. Exact excision algebra

For squarefree composite `m`, Route056 uses

\[
-\sum_{d\mid m}\mu(d)\log d=\Lambda(m)=0.
\]

For

\[
m=p_1p_2p_3,\qquad D=p_1p_2,
\]

in the critical geometry `p1,p2<alpha<D,p3`, the low coefficient is

\[
W_{\rm low}(m)=\log D,
\]

and the complete high coefficient is `-log D`. Hence deleting a selected family costs exactly the positive low-side mass

\[
A_{I,R}(N)
=\sum_{m\in B_{I,R}}
\Lambda(N-m)\log(p_1p_2).
\]

The issue is purely whether this positive amount fits inside the global squarefree reserve.

## 4. Ordered internal semiprime density

Let `I=[a,b] subset [g,1/4]`. For `D~sqrt(N)` and `p1=N^{u+o(1)}`, PNT plus partial summation gives the density of ordered products `D=p1p2`:

\[
\frac{J(I)}{\log N}\,dD,
\qquad
J(I):=\int_a^b\frac{du}{u(1/2-u)}.
\]

Equivalently

\[
\boxed{
J([a,b])
=2\log\frac{b(1/2-a)}{a(1/2-b)}.
}
\]

The ordering `p1<p2` is already encoded by `b<=1/4`; there is **no extra factor 1/2**. The diagonal `p1=p2` is excluded by squarefreeness and is negligible.

For the full Wu interval,

\[
J_0=J([g,1/4])
=2\log\frac{1/2-g}{g}
=0.17766242741323085\ldots .
\]

I independently recomputed this value.

## 5. Root packet and exact product-cutoff volume

Put `Q=sqrt(N)`. Let `R` be a fixed root-scale packet in normalized variables

\[
x=D/Q,\qquad y=p_3/Q.
\]

Define the exact allowed area

\[
\boxed{
V_R:=\iint_R 1_{xy<1}\,dx\,dy.
}
\]

This is the correct leading product-cutoff volume. The phrase `D~sqrt(N), p3~sqrt(N)` by itself does **not** determine one decimal coefficient; it determines a coefficient only after the root packet `R` is specified.

For a same-dyadic square `R_h=(h,2h]^2`, the exact area is

\[
V(h)=
\begin{cases}
h^2,&0<h\le1/2,\\
1-3h^2+\log(4h^2),&1/2<h\le1/\sqrt2,\\
h^2-1-2\log h,&1/\sqrt2<h<1,\\
0,&h\ge1.
\end{cases}
\]

Checks:

- the G79 model `H=Q/2` has `h=1/2`, `V=1/4`;
- for a dyadic block containing `Q`, `h in (1/2,1]`; its product-cutoff area is maximized at `h=1/sqrt(3)`, where
  \[
  V_{\max}=\log(4/3)=0.28768207245178085\ldots .
  \]

Thus using the whole square area `h^2` when it crosses the hyperbola would be a real overcount; G94 keeps the exact area.

## 6. Local two-form sieve and singular factor

Fix primitive `D=p1p2`, `(D,N)=1`. The standard Selberg upper sieve gives for an allowed `p3` interval of length `L_D` at root scale

\[
\#\{p_3:\ p_3,\ N-Dp_3\in\mathbb P\}
\le (8+o(1))C_D(N)\frac{L_D}{(\log Q)^2}.
\]

Since

\[
\mathfrak S(N)=2C_2\prod_{\ell\mid N,\ell>2}\frac{\ell-1}{\ell-2},
\]

and `p1,p2>=N^g`,

\[
C_D(N)
=\frac{\mathfrak S(N)}2
\prod_{p\mid D}\frac{p-1}{p-2}
=\left(\frac12+o(1)\right)\mathfrak S(N)
\]

uniformly on the primitive canonical strip. The two large factors of `D` do not create a `loglog N` loss.

Restoring the physical weights gives

\[
\log D=(1/2+o(1))\log N,
\qquad
\Lambda(N-Dp_3)\le\log N.
\]

Because `(log Q)^2=(1/4+o(1))(log N)^2`, the weighted contribution for fixed `D` is at most

\[
(8+o(1))\mathfrak S(N)L_D.
\]

The use of `Lambda<=log N` does not lose a leading constant on any fixed subregion bounded away from `Dp3=N`, since there `N-Dp3` is a fixed positive fraction of `N` and `log(N-Dp3)=log N+O(1)`.

The nonprimitive `(D,N)>1` and reflected prime-power sectors are `N^{1/2+o(1)}` by the same congruence/root-count degeneration audited in G80/G81/Route057, hence negligible at `N/log N` scale.

## 7. Main coefficient

Summing the fixed-`D` estimate against the ordered semiprime density yields

\[
\boxed{
A_{I,R}(N)
\le
\left(8V_RJ(I)+o(1)\right)
\mathfrak S(N)\frac{N}{\log N}
+N^{1/2+o(1)}.
}
\tag{G94.1}
\]

This recovers G79 exactly when `R=(H/Q,2H/Q]^2` lies wholly below the hyperbola: then `V_R=H^2/N=r`, so the coefficient is `8rJ(I)`.

For the full strip in the model self-reciprocal square `H=Q/2`,

\[
K_{\rm full}=8(1/4)J_0=2J_0
=0.3553248548264617\ldots .
\]

For a root-containing same-dyadic block uniformly over dyadic phase,

\[
K_{\rm full}\le
8\log(4/3)J_0
=0.40888236252041865\ldots .
\]

These are **global `N/log N` excision coefficients in units of `mathfrak S(N)`**, not Route010 dyadic `N/log^2 N` constants.

## 8. Correct like-normalized margin comparison

The pre-excision global positive reserve is

\[
B(N)
=\mathfrak S(N)(1-\mathcal A(N))N+\text{lower-order terms}.
\]

After excision, the certified reserve is `B-A_{I,R}`. Divide both quantities by

\[
\mathfrak S(N)\frac N{\log N}.
\]

Then (G94.1) costs

\[
K(I,R)=8V_RJ(I),
\]

whereas the exact squarefree reserve is

\[
\boxed{
\beta(N):=(1-\mathcal A(N))\log N.
}
\]

Thus the correct sufficient inequality is

\[
\boxed{
8V_RJ(I)<(1-\mathcal A(N))\log N.
}
\tag{G94.2}
\]

The singular series cancels. Comparing `K mathfrak S(N)` to the dyadic number `2e^gamma log 2` is the wrong normalization and is not done here.

## 9. Primorial hostile test

For the even primorial sequence

\[
N_y=2\prod_{3\le p\le y}p,
\]

Routes008/010 give

\[
\mathfrak S(N_y)\sim e^\gamma\log y,
\qquad
1-\mathcal A(N_y)\sim\frac1{y\log y},
\qquad
\log N_y\sim y.
\]

Therefore

\[
\boxed{
\beta(N_y)
=(1-\mathcal A(N_y))\log N_y
\sim\frac1{\log y}
\sim\frac1{\log\log N_y}
\to0.
}
\tag{G94.3}
\]

Any fixed nonzero-width interval `I` has `J(I)>0`; any fixed positive-area root packet has `V_R>0`. Hence its upper-sieve price coefficient `8V_RJ(I)` is a fixed positive number, while the like-normalized guaranteed reserve can tend to zero.

Conclusion: **Route056 + the standard two-form upper sieve + Routes008/010 cannot certify uniform positive margin for any fixed positive internal-factor width.** This is a statement about what these proved inequalities certify. It is not a lower bound showing that the actual excision price exceeds the reserve on primorial targets, and primorials are not Goldbach counterexamples.

G89's PNT averaging separately proves that fixed-width strips really can have `>=cN/log N` price on infinitely many even targets, but it does not couple those targets to the primorial support extremizer. Therefore the stronger claim “every fixed-width excision actually destroys the margin on some counterexample” remains unproved and is not asserted.

## 10. Width optimization

The density

\[
f(u)=\frac1{u(1/2-u)}
\]

is strictly decreasing on `(0,1/4]`. Thus among all intervals of a prescribed width `delta`, the cheapest is the right-end interval

\[
I_\delta=[1/4-\delta,1/4].
\]

It has the exact integral

\[
\boxed{
J_\delta
=2\log\frac{1/4+\delta}{1/4-\delta}
=2\log\frac{1+4\delta}{1-4\delta}
=16\delta+O(\delta^3).
}
\tag{G94.4}
\]

So the optimized coefficient is

\[
K_\delta(R)=8V_RJ_\delta
=128V_R\delta+O(V_R\delta^3).
\]

No fixed `delta>0` survives (G94.3). The asymptotically optimal **uniformly certifiable N-dependent width** is instead order `1/loglog N`.

To make this precise, Route010 gives uniformly

\[
\mathfrak S(N)(1-\mathcal A(N))
\ge(e^\gamma-o(1))/\log N.
\]

A separate elementary support-product exchange plus Mertens gives

\[
\mathfrak S(N)\le(e^\gamma+o(1))\log\log N.
\]

Hence

\[
\beta(N)\ge\frac{1-o(1)}{\log\log N}.
\]

Allocating a fixed fraction `1-epsilon` of that worst-case reserve to excision, solve

\[
8V_RJ_\delta
\le\frac{1-\epsilon}{\log\log N}.
\]

The exact solution is

\[
\boxed{
\delta
\le
\frac14\tanh\!\left(
\frac{1-\epsilon}{32V_R\log\log N}
\right)
\sim
\frac{1-\epsilon}{128V_R\log\log N}.
}
\tag{G94.5}
\]

For the model `V_R=1/4`,

\[
\delta\lesssim\frac{1-\epsilon}{32\log\log N}.
\]

For a same-dyadic root block uniformly over phase, `V_R<=log(4/3)`, so the phase-uniform sufficient width is

\[
\delta\lesssim
\frac{1-\epsilon}{128\log(4/3)\log\log N}
=\frac{0.0271567148\ldots(1-\epsilon)}{\log\log N}.
\]

This is an optimization of the **current certified budget**, not a theorem that wider shrinking strips are impossible by stronger analytic input.

## 11. Route014 check

Route014 strengthens the global margin when the least missing odd prime `q` is early. In regimes with `q^2=o(log N)` by a fixed factor, that extra reserve can make a fixed-width strip affordable after a support-dependent constant check.

But G94 asks for a uniform all-support conclusion. In the dense/primorial regime `q` is of order `log N`, Route014 returns to the Route010 worst scale and (G94.3) remains. Therefore Route014 does not rescue any positive **uniform fixed width**.

## 12. Hostile failure modes checked

1. Extra factor `1/2` from ordering: **wrong**; ordering is already in `u<=1/4`.
2. Use Li's `1.30656` or Wu's `7.8209` as the moving-`D` two-form constant: **unsupported interface**.
3. Replace `C_D(N)` by an absolute constant: **wrong**; it carries the parent singular factor, though the two large primes in `D` add only `1+o(1)`.
4. Compare `mathfrak S(N)N/log N` physical cost to Route010's dyadic `2e^gamma log2 N/log^2 N` witness: **wrong normalization**.
5. Ignore `Dp3<N`: **can change the numerical root-volume coefficient**; exact `V_R` retained.
6. Claim one universal decimal coefficient from the notation `D,p3~sqrt N`: **ill-posed unless the root packet is specified**.
7. Infer actual failure on primorial counterexamples from an upper bound: **invalid**; only failure of the current certification is proved.
8. Extend the polylog-balanced Route057 little-o estimate across the fixed Wu exponent interval: **invalid**; `J_0>0` restores the missing logarithm.

## 13. Final trace verdict

The sharp generic classical-sieve coefficient is the packet-dependent quantity

\[
\boxed{K(I,R)=8V_RJ(I).}
\]

For the full Wu internal interval and the G79 model root square it is `0.355324854826...`; for a root-containing same-dyadic square uniformly over dyadic phase it is at most `0.408882362520...` after the exact product cutoff.

The correct margin comparison is `K(I,R) < (1-A(N))log N`. The right side tends to zero like `1/loglog N` on primorial support. Therefore no nonzero fixed internal-factor width is uniformly certified by the present excision+sieve+margin machinery. The optimal fixed width is zero; the largest endpoint-adjacent width certifiable from the worst-case Route010 margin is `Theta(1/loglog N)`, with exact formula (G94.5).

## 14. Completion hash

RESULT.md SHA-256: `0ce9394f8b60b43824b37637f63ca9cc163eccca6712f6bbd5a3c8cd135084ac`

