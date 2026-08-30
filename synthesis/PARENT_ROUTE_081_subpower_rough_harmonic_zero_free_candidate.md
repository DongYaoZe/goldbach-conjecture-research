# Parent Route 081 — candidate subpower rough-harmonic zero-free lemma

Date: 2026-08-29

Status: **proved major-component lemma after independent hostile audit G150.** For the promoted subpower least-prime scale, the fully hyperbolically recombined peeled Möbius-core major coefficient is arbitrary-logarithmically small, provided the endpoint is genuinely macroscopic (`log X asymp log N`), the complete relevant `c,d` hyperbola is recombined first, and `c=1` is retained. The statement is false for arbitrary interior/fixed-depth `c` cutoffs. It is not a bound for the full centered packet or the fixed-N minor correlation. No Goldbach closure.

## 1. Rough harmonic coefficient

For a threshold `y>=2`, define
\[
a_y(n):=\mu(n)\mathbf 1_{P^-(n)>y},
\qquad
H_y(X):=\sum_{n\le X}\frac{a_y(n)}n.
\tag{1.1}
\]
For `Re(s)>1`,
\[
F_y(s)
:=\sum_{n\ge1}\frac{a_y(n)}{n^s}
=
\prod_{\ell>y}(1-\ell^{-s})
=
\boxed{
\zeta(s)^{-1}
\prod_{\ell\le y}(1-\ell^{-s})^{-1}.
}
\tag{1.2}
\]
The prime-divisor peel of Routes070/079 produces exactly this harmonic coefficient in the hyperbolically recombined major main.

## 2. Candidate uniform regime

Put
\[
L:=\log N,
\qquad
\ell:=\log\log(3N),
\qquad
\alpha_0:=e^{\ell^3}.
\]
The Route070 full `c` range has, for every selected `p<=alpha0`,
\[
X\asymp \frac{N}{p^2},
\]
up to fixed/smooth shell constants. Hence uniformly
\[
\log X=L+O(\ell^3)\asymp L.
\tag{2.1}
\]
The candidate lemma is:

> **Rough harmonic zero-free lemma (G150-audited).** Uniformly for `2<=y<=alpha0` and `X` satisfying `log X\asymp L`, there are absolute `c,C>0` such that
> \[
> \boxed{
> H_y(X)\ll \log(2y)(\log X)^C e^{-c\sqrt{\log X}},
> }
> \tag{2.2a}
> \]
> and hence, for every fixed `A>0`,
> \[
> \boxed{H_y(X)=O_A(L^{-A}).}
> \tag{2.2}
> \]
> The large-endpoint hypothesis is essential: `H_y(X)=1` for `X<=y`, and for `X=y^u` with fixed `u` the G146 Dickman law gives a nonzero limiting constant.

The key distinction from G146's fixed-power Dickman regime is that
\[
\log y\le\ell^3=o(\sqrt L).
\tag{2.3}
\]

## 3. Perron integrand and the point `s=0`

Apply Perron to the harmonic coefficients using
\[
G_y(s):=F_y(1+s)
=
\zeta(1+s)^{-1}
\prod_{\ell\le y}(1-\ell^{-1-s})^{-1}.
\tag{3.1}
\]
The integrand is
\[
G_y(s)\frac{X^s}{s}.
\]
Near `s=0`,
\[
\zeta(1+s)^{-1}=s+O(s^2),
\]
while Mertens gives
\[
\prod_{\ell\le y}(1-\ell^{-1})^{-1}\asymp\log y.
\]
Therefore
\[
G_y(s)/s
\]
is analytic at `s=0`, with size `O(log y)`. **No residue is crossed** when the Perron contour is shifted to the left. This is the harmonic analogue of G116's `1/zeta` zero in the `U_N` contour.

The missing main term at `s=0` is precisely the analytic form of the cancellation between `c=1` and the full positive rough tail observed combinatorially in G146.

## 4. Finite Euler product on the zero-free contour

Take
\[
T=\exp(c_1\sqrt{\log X}),
\qquad
\delta=c_0/\log T\asymp1/\sqrt{\log X},
\]
and shift to
\[
\Re(1+s)=1-\delta.
\]
Because of (2.3),
\[
\delta\log y
\ll\frac{\ell^3}{\sqrt L}=o(1).
\tag{4.1}
\]
Hence, uniformly on the shifted contour,
\[
\sum_{q\le y}q^{-1+\delta}
=
\sum_{q\le y}\frac1q
+O\!\left(
\delta\sum_{q\le y}\frac{\log q}{q}
\right)
=
\log\log y+O(1)+O(\delta\log y).
\tag{4.2}
\]
The higher prime-power terms converge absolutely. Therefore
\[
\boxed{
\prod_{q\le y}|1-q^{-1+\delta-it}|^{-1}
\ll (\log y)^C
\ll \ell^C
}
\tag{4.3}
\]
for an absolute/fixed `C`.

The standard zeta zero-free rectangle gives
\[
1/\zeta(1+s)\ll (\log T)^C
\]
there, with the bounded low-height segment handled separately exactly as in G106/G116.

Thus the shifted vertical integrand has size bounded schematically by
\[
\ell^C(\log T)^C X^{-\delta}/|s|,
\]
and
\[
X^{-\delta}
=
\exp(-c\sqrt{\log X}).
\tag{4.4}
\]
Vertical and horizontal contour integrals are therefore smaller than every fixed power of `L^{-1}`.

G150 supplies a sharp-endpoint implementation by replacing `X` with the half-integer `floor(X)+1/2`, which leaves the arithmetic sum unchanged and gives a standard Perron truncation error `O((log X)^C/T)`. Thus no smoothing assumption is needed for (2.2).

## 5. Why fixed-power `p` does not contradict the candidate

If instead
\[
y=p=N^\rho
\]
with fixed `rho>0`, then on the same zero-free displacement
\[
\delta\log y\asymp\rho\sqrt L\to\infty.
\]
The finite Euler product can no longer be bounded by a harmless power of `log y` on that contour. The zero-free shift cannot be made far enough left while keeping the removed Euler factors controlled.

This is exactly consistent with G146:
\[
H_p(p^u)\to\rho_D(u)
\]
for fixed `u`; at the geometric fixed-power endpoint `u=1/rho-2`, the residual is a fixed positive Dickman constant.

At the subpower threshold, by contrast,
\[
u_{\max}\asymp\frac{\log N}{\log p}\to\infty,
\]
and the analytic contour has enough room for the rough Euler product to converge toward its zero total.

## 6. Formal implication for the peeled major main

G150 verifies that on the non-negligible hyperbolically recombined product range `Y=pcd >= N/L^B`, the exact endpoint forced by `d>p` is
\[
X_{p,Y}\asymp Y/p^2,
\]
so uniformly for `p<=alpha0`,
\[
\log X_{p,Y}=L-o(L)\asymp L.
\]
The short product boundary `Y<N/L^B` is arbitrary-log negligible after choosing `B` with slack.

The denominator causes no Mellin endpoint problem at major-main level. In the exact product coordinate `Y=pcd`,
\[
\boxed{\frac1{\log(cd)}=\frac1{\log(Y/p)},}
\]
which is independent of `c`; the prime-`d` archimedean change of variables contributes the usual `1/c`, so the complete signed `c` dependence is exactly the rough harmonic coefficient. Thus the correct order is

1. recombine the whole relevant `c,d` hyperbola;
2. retain `c=1`;
3. pass to the product coordinate `Y=pcd`;
4. only then apply (2.2) at the large endpoint `X_{p,Y}`.

G150 also checks that the `c`-dependent prime-pair local corrections factor into an absolutely convergent Euler product and do not destroy the zero-free mechanism. The remaining costs satisfy

- `sum_{p<=alpha0}1/p=3 log ell+O(1)`;
- even a hostile `sum (log p)/p` costs only `O(ell^3)`;
- singular-series growth costs only iterated logarithms;
- the shell/partition count costs fixed powers of `L`.

All are absorbed by spare logarithms. Therefore the full hyperbolically recombined peeled Möbius-core major satisfies the proved estimate
\[
\boxed{
M_{\rm peel,major}(N;\alpha_0)=O_A(N/L^A)
}
\]
for every fixed `A`.

## 7. Critical limitation: this is only the Möbius-core major main

The full Route064 centered coefficient in the clean least-prime sector is
\[
-\log p-\mathfrak S(N)\mu(r)+o(1).
\]
The candidate lemma addresses only the rough Möbius/parity major contribution arising from the `mu(r)` term after prime-divisor peeling.

It does **not** make the physical `-log p` contribution small, and it does not control multiple-small-prime boundary cells. Route080 proves that those physical cells undergo enormous cross-sector cancellation when changing from `N^(1/3)` to `alpha0`, but that cancellation is only known for the **whole physical packet**, not for a selected least-prime sector.

Nor does (2.2) imply a fixed-target minor-arc estimate. Same-frequency peeled coefficients retain the original `mu(r)` sign by Route079.

Therefore even if (2.2) is fully proved, the remaining new input is still a fixed-`N`, selector-compatible, cross-sector/pre-Cauchy estimate for the **centered packet**, with the physical whole-packet cancellation and the parity minor terms retained together.

## 8. Post-G150 theorem design

G150 certifies (2.2) and its insertion into the exact major normalization. The theorem-design picture is now:

1. fixed-power `c` recombination: only fixed Dickman main gain;
2. subpower `c` recombination: the fully recombined peeled parity major main is arbitrary-log small;
3. whole physical one-third/subpower change: arbitrary-log small by Route080;
4. **but** the full centered coefficient still contains the physical `W_high` / clean `-log p` term and multiple-small-prime boundary terms;
5. same-frequency peeled coefficients retain the original `mu(r)` sign, so no Parseval coefficient shortening follows;
6. remaining obstruction: **fixed-N minor/pre-Cauchy cross-correlation plus the requirement to preserve whole physical cross-sector cancellation**.

Thus G150 removes “peeled rough Möbius major main” as an independent obstruction. It does not prove that the full centered major packet vanishes; that stronger question is assigned to G151. Goldbach remains open.
