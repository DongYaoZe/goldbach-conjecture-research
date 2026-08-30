# G315 — Direct Gowers/nilsequence attack on the fixed-N bilinear box

Date: 2026-08-30
Role: research
Status: **negative certificate / balanced-region theorem target**. Goldbach remains open.

Throughout, put
\[
L=\log N,
\qquad
R=\exp((\log\log(3N))^3).
\]
The parent Routes111/117/121 isolate, after the proved Möbius-BV collars and harmless endpoints, fixed-target dyadic pieces of the schematic form
\[
\mathcal C_{A,B}(N)
 =\sum_{a\in I_A}\sum_{b\in I_B}
 \mu(a)\mu(N-ab)W_N(a,b),
\tag{315.1}
\]
where \(|I_A|\asymp A\), \(|I_B|\asymp B\), the support enforces the inherited hyperbolic/central constraints, \(AB\lesssim N\) (and on the central hard cells \(AB\gtrsim N/L^{O(1)}\)), and the original logarithmic factor is contained in \(W_N\). The hard range includes highly unbalanced cells; in particular the \(b=2\) slice is not removed by the existing reductions.

## Verdict

**Verdict: negative certificate for a direct ordinary-Gowers closure, plus an exact reusable fixed-fiber box interface for balanced cells.**

Two legal Cauchy–Schwarz steps give an exact generalized-von-Neumann inequality, but the norm that appears is **not** a standard one-dimensional \(U^k\)-norm of the Möbius function. It is the two-dimensional box norm of the fixed-target hyperbola pullback
\[
(a,b)\longmapsto \mu(N-ab)
\]
with the actual cutoff/weight attached. Its fourth power is a fixed-\(N\) four-Möbius rectangle correlation. Published quantitative one-dimensional Möbius Gowers uniformity does not estimate this norm.

Moreover, a uniform bridge from this fixed-fiber box norm to ordinary \(U^k(\mu)\) is **false across all anisotropic boxes**: on a singleton \(b=2\) cell the box norm collapses to an \(L^2\) squarefree density and tends to a positive constant, while ordinary \(U^k(\mu)\) tends to zero with arbitrary logarithmic saving. Thus raw two-sided box Cauchy cannot close the unbalanced sectors that the parent has already proved genuinely survive.

For genuinely balanced cells, a new fixed-fiber box theorem of arbitrary logarithmic strength would suffice, but no audited primary source supplies it. Matthiesen–Teräväinen–Wang (MTW) and Kravitz–Kuca–Leng (KKL) both retain an independent averaged common-shift/base variable; pinning that variable to the Goldbach target incurs a polynomial normalization loss and makes their conclusions vacuous at the required scale.

Classification:

- fixed-fiber box Cauchy inequality below: **PROVED LEMMA**;
- singleton-box degeneration and \(b=2\) positive-density obstruction: **PROVED NO-GO**;
- ordinary quantitative \(U^k(\mu)\) with arbitrary log saving: **PRIMARY-SOURCE LITERATURE INPUT**;
- published MTW/KKL theorem directly controls (315.1) for every fixed \(N\): **NO**;
- balanced fixed-fiber box estimate of size \(L^{-C}\): **OPEN NEW THEOREM INTERFACE**;
- Goldbach: **OPEN**.

## Averaging source

The only averaging used in the new argument is over the **internal block variables** \(a\) and \(b\), and after Cauchy–Schwarz over independent copies \(a_0,a_1,b_0,b_1\). The Goldbach target \(N\) is fixed throughout.

This is exactly what makes the elementary box inequality legal: no average over \(N\) is introduced. It is also exactly where the published polynomial-Gowers theorems cease to apply. Their arithmetic transference mechanisms average an independent common shift/base point. Our fiber has no such independent variable: the candidate shift \(n=N-ab\) is constrained by the nonlinear equation \(n+ab=N\).

## Fixed-N audit

### 1. Exact two-Cauchy fixed-fiber inequality

Let \(I,J\) be finite sets, let \(\alpha:I\to\mathbb C\) satisfy \(|\alpha|\le1\), and let \(G:I\times J\to\mathbb C\). Define the normalized rectangular box seminorm
\[
\|G\|_{\Box(I,J)}^4
:=\mathbb E_{a_0,a_1\in I}\mathbb E_{b_0,b_1\in J}
G(a_0,b_0)\overline{G(a_0,b_1)}
\overline{G(a_1,b_0)}G(a_1,b_1).
\tag{315.2}
\]
Equivalently,
\[
\|G\|_{\Box(I,J)}^4
=\mathbb E_{a_0,a_1}
\left|\mathbb E_b G(a_0,b)\overline{G(a_1,b)}\right|^2\ge0.
\tag{315.3}
\]
Then
\[
\boxed{
\left|\mathbb E_{a\in I}\mathbb E_{b\in J}\alpha(a)G(a,b)\right|
\le \|G\|_{\Box(I,J)}.
}
\tag{315.4}
\]
Indeed, Cauchy in \(a\) gives
\[
|T|^2\le \mathbb E_a\left|\mathbb E_bG(a,b)\right|^2,
\]
and a second Cauchy after expanding the \(b\)-pair gives (315.2). No termwise absolute values are taken before the signed average has been recombined.

For a G315 block set
\[
\ell_B:=1+\log(2B),
\qquad
G_{N,A,B}(a,b)
:=\frac{W_N(a,b)}{\ell_B}\,\mu(N-ab),
\tag{315.5}
\]
with the cutoff included in \(W_N\) and normalized so that \(|W_N|\ll \ell_B\). Taking \(\alpha(a)=\mu(a)\) gives the exact block bound
\[
\boxed{
|\mathcal C_{A,B}(N)|
\ll \ell_B |I_A||I_B|\,
\|G_{N,A,B}\|_{\Box(I_A,I_B)}.
}
\tag{315.6}
\]
Thus the boundary is not an extra technical loss: the hyperbolic cutoff, dyadic cutoffs, and logarithmic weight can be left **inside** the two-dimensional function whose box norm is measured. Trying to remove them may be useful for a future theorem, but is unnecessary for the validity of (315.6).

### 2. The exact arithmetic norm produced by Cauchy

Ignoring only the bounded smooth/cutoff factors, (315.2) becomes
\[
\boxed{
\mathbb E_{a_0,a_1,b_0,b_1}
\mu(N-a_0b_0)\mu(N-a_0b_1)
\mu(N-a_1b_0)\mu(N-a_1b_1).
}
\tag{315.7}
\]
This is a four-Möbius correlation on a fixed nonlinear fiber. It is not an ordinary additive Gowers cube of the one-dimensional sequence \(\mu(n)\).

Writing \(P(a,b)=N-ab\), the elementary rectangle defect is
\[
\boxed{
P(a,b)+P(a+h,b+k)-P(a,b+k)-P(a+h,b)=-hk.
}
\tag{315.8}
\]
Equivalently, if \(x=P(a,b)\), the four arguments are
\[
x,\quad x-ak,\quad x-hb,\quad x-ak-hb-hk.
\tag{315.9}
\]
The extra mixed term \(-hk\) is precisely why the rectangle is not the additive parallelogram \(x,x+r,x+s,x+r+s\) measured by \(U^2(\mu)\). Further PET differencing creates a multivariate polynomial system in \(a,b,h,k,\ldots\); it does not restore an independent common shift while keeping \(N\) fixed.

### 3. A sharp unbalanced no-go: singleton \(b\)-boxes

If \(J=\{b_0\}\), then (315.2) collapses exactly to
\[
\boxed{
\|G\|_{\Box(I,\{b_0\})}
=\left(\mathbb E_{a\in I}|G(a,b_0)|^2\right)^{1/2}.
}
\tag{315.10}
\]
There is no cancellation left in this norm.

For the actual diagnostic \(b_0=2\), let \(N=2M\) and take a central interval \(I\) of length \(|I|\asymp N\) on which \(M-a>0\). Then
\[
\mu(N-2a)^2=\mu(2(M-a))^2
\]
is one exactly when \(M-a\) is odd and squarefree. Elementary squarefree inclusion–exclusion gives
\[
\sum_{\substack{y\le X\\ y\ \mathrm{odd}}}\mu(y)^2
=\sum_{\substack{d\le\sqrt X\\d\ \mathrm{odd}}}\mu(d)
\left(\frac{X}{2d^2}+O(1)\right)
=\frac{4}{\pi^2}X+O(\sqrt X).
\tag{315.11}
\]
Hence on any interval of length \(\asymp N\),
\[
\mathbb E_{a\in I}\mu(N-2a)^2
=\frac{4}{\pi^2}+o(1),
\tag{315.12}
\]
and therefore
\[
\boxed{
\|\mu(N-2\cdot)\|_{\Box(I,\{2\})}
=\frac{2}{\pi}+o(1).
}
\tag{315.13}
\]
The corresponding two-Cauchy estimate is only of order \(N\), whereas the parent needs \(o(N/L)\). This is a rigorous reason the direct box-Cauchy route cannot treat all surviving anisotropic sectors.

In particular, there cannot be a uniform inequality over all boxes of the schematic form
\[
\|\mu(N-ab)W(a,b)\|_{\Box(I_A,I_B)}
\ll L^C\|\mu\|_{U^s[cN]}^c+L^{-C'}
\tag{315.14}
\]
with fixed positive \(c\), bounded polylogarithmic losses, and a nonvanishing weight on \(b=2\): the right side tends to zero by known quantitative Möbius uniformity, while (315.13) stays bounded away from zero.

Thus any viable fixed-fiber theorem must either:

1. restrict to a genuinely two-dimensional region with both side lengths tending sufficiently quickly to infinity and treat the unbalanced sectors by a different mechanism; or
2. avoid the second Cauchy step and retain the original \(\mu(a)\) cancellation, thereby confronting directly the fixed-dilation two-Möbius correlation already isolated by Routes117/121/126.

### 4. Why fixing one slope and invoking ordinary Gowers uniformity also fails

For fixed \(a\), the values \(N-ab\) form one residue class modulo \(a\) of length \(B\asymp N/a\). Ordinary global \(U^k\)-uniformity of \(\mu\) is a dense-interval statement; even the uniform additive-Fourier bound obtained from \(U^2\)-type input only gives a bound at the ambient \(N\)-scale after expanding the progression indicator. At \(a\asymp N^{1/2}\), one needs cancellation at the progression-length scale \(N/a\asymp N^{1/2}\), a polynomial density gain that no fixed power of \(\log N\) can supply. This is exactly why the audited maximal Möbius Bombieri–Vinogradov input is useful only after **averaging the moduli** in the square-root collar; it does not imply the remaining pointwise large-modulus fiber estimate.

## Quantitative ledger

### Current block geometry

The Route111/117 residual has, schematically,
\[
a>Q_{\rm BV}=N^{1/2}L^{-B_0},
\qquad
2\le b\le N^{1/2}L^{B_0},
\qquad
ab<N-R,
\tag{315.15}
\]
and after the parent endpoint removal one may also restrict to a central product range
\[
ab\gtrsim N/L^{C_0}
\tag{315.16}
\]
with arbitrary logarithmic error by choosing \(C_0\) large. A dyadic decomposition therefore has at most \(O(L^2)\) cells and on every active cell \(AB\le N\).

### Required box saving

From (315.6), using \(\ell_B\le O(L)\) and \(|I_A||I_B|\ll AB\le N\), a uniform estimate
\[
\boxed{
\|G_{N,A,B}\|_{\Box(I_A,I_B)}\ll L^{-5}
}
\tag{315.17}
\]
on all relevant cells would give
\[
|\mathcal C_{A,B}(N)|\ll N L^{-4},
\]
and even after the deliberately crude \(O(L^2)\) cell count the total would be \(O(NL^{-2})=o(N/L)\). Thus arbitrary-log box cancellation is quantitatively more than enough.

More generally, any fixed-power generalized-von-Neumann inequality
\[
\|G_{N,A,B}\|_{\Box}
\ll L^{C_1}\|\mu\|_{U^s[cN]}^{c_1}+L^{-C_2}
\tag{315.18}
\]
with **only polylogarithmic** losses would be quantitatively sufficient on a region where such an inequality is true, because MTW Proposition 4.1 supplies arbitrary powers of \(L^{-1}\) for ordinary \(U^s(\mu)\). The failure is therefore not the available logarithmic exponent. It is the absence—and globally the falsity, by (315.13)—of the required fixed-fiber norm bridge.

### Polynomial losses are fatal

If the attempted bridge loses a factor \(A^c\), \(B^c\), or \(N^c\), arbitrary logarithmic uniformity cannot recover it. This matters in the literal MTW substitution: freezing \(b\) and treating \(-bm\) as a polynomial shift produces leading coefficient \(|b|\), whereas MTW Proposition 3.1 only permits \(|c_k|\le M^\eta\) for a small \(\eta=\eta(d)\). On a balanced block \(b\asymp M\) (where \(M\) is the length of the other square-root variable), this coefficient condition already fails, independently of the fixed-target problem.

### Boundary effects

No boundary approximation is needed for (315.6): place the exact indicator \(1_{ab<N-R}\), the central cutoff, dyadic smoothers, and \(\log b/\ell_B\) inside \(G_{N,A,B}\). Thus the elementary GVN inequality has **zero boundary error**. A future theorem that only controls the pure unweighted pullback \(\mu(N-ab)\) would need a multiplier-stability argument, but that is a separate theorem requirement and cannot be silently assumed.

## Primary-source ledger

### 1. Matthiesen–Teräväinen–Wang — quantitative polynomial patterns

Primary source read: Lilian Matthiesen, Joni Teräväinen, Mengdi Wang, *Quantitative asymptotics for polynomial patterns in the primes* (project primary-source TeX; published in Mathematika 72 (2026) per the parent source map).

**Proposition 3.1 (label `prop:GVNT3`).** For fixed univariate integer polynomials \(P_1,\dots,P_k\), with the top polynomial separated in degree from the others, controlled coefficients and leading coefficient \(|c_k|\le M^\eta\), and 1-bounded functions supported on \([-CM^d,CM^d]\), it proves for some fixed \(s,K\)
\[
\left|\frac1{M^{d+1}}
\sum_{n\in\mathbb Z,m\in[M]}
\theta(m)f_0(n)\prod_j f_j(n+P_j(m))\right|
\ll |c_k|^K
\left(M^{-1}+\|f_k\|_{U^s[-CM^d,CM^d]}\right)^{1/K}.
\tag{315.19}
\]
The source explicitly remarks that the corresponding Tao–Ziegler qualitative result permits multivariate polynomial parameters, but that extending this quantitative proposition to multivariate polynomials would be needed for a quantitative multivariate theorem.

**Literal fixed-\(N\) substitution.** If one pins the common shift to one value by taking \(f_0(n)=1_{n=N_0}\), the left side contains only \(O(M)\) summands but is still normalized by \(M^{d+1}\). Solving (315.19) back for the fixed-shift sum incurs an \(M^d\) polynomial loss. Even arbitrary powers of \(\log M\) in the Gowers norm cannot beat that loss. Therefore Proposition 3.1 cannot be specialized from an averaged common shift to one Goldbach target.

Trying instead to choose \(m=a\) and \(P(m)=-bm\) freezes \(b\) and still leaves the common shift fixed; additionally, on balanced cells the growing leading coefficient \(b\) violates the small-coefficient regime. Letting \(b\) vary makes the coefficient of \(m\) a second parameter, outside the published univariate-polynomial statement.

**Proposition 4.1 (label `prop:leng`).** For every fixed \(k\) and \(A>0\),
\[
\boxed{\|\mu\|_{U^k[M]}\ll_A(\log M)^{-A}.}
\tag{315.20}
\]
Its proof in MTW combines James Leng's Theorem 6 with Tao–Teräväinen's Theorem 2.5. Thus the available one-dimensional arithmetic uniformity has ample logarithmic strength; it is simply the wrong norm for (315.7).

### 2. Kravitz–Kuca–Leng — quantitative concatenation for polynomial box norms

Primary source read: Noah Kravitz, Borys Kuca, James Leng, *Quantitative concatenation for polynomial box norms* (arXiv source `2407.08636`; Advances in Mathematics 489 (2026) in the parent bibliography).

**Theorem 1.1 (label `T: single box norm bound simplified`).** For polynomial translations
\[
\mathbf x,\quad \mathbf x+\mathbf p_1(z),\dots,
\mathbf x+\mathbf p_\ell(z),
\qquad \mathbf p_j\in\mathbb Z^D[z],
\tag{315.21}
\]
with one scalar polynomial parameter \(z\), bounded coefficients, 1-bounded functions on \([M]^D\), and
\[
\left|\sum_{\mathbf x}\mathbb E_z
f_0(\mathbf x)\prod_j f_j(\mathbf x+\mathbf p_j(z))\right|
\ge \delta M^D,
\qquad M\ge C\delta^{-C},
\tag{315.22}
\]
the theorem produces a single multidirectional box norm along the leading-coefficient-difference directions, with polynomial losses in \(\delta\).

**Theorem 1.3 (label `T: single box norm bound`).** The full version allows coefficients up to \(V\) and a parameter interval \([K]\), under
\[
C\delta^{-C}\le K\le T(M/V)^{1/d}.
\tag{315.23}
\]

**Literal fixed-base audit.** The theorem fundamentally sums the independent base \(\mathbf x\). To encode one fixed Goldbach target by forcing \(\mathbf x=\mathbf x_0\), one would insert \(f_0=1_{\{\mathbf x_0\}}\). Then the left side of (315.22) is at most \(1\), so its hypothesis can hold only with \(\delta\le M^{-D}\). But the required size condition becomes
\[
M\ge C\delta^{-C}\ge C M^{DC},
\tag{315.24}
\]
which is impossible for large \(M\) (and in the full theorem the lower bound \(K\ge C\delta^{-C}\) is likewise impossible in the allowed parameter range). Thus the KKL theorem is quantitatively **vacuous after singleton localization of its base variable**.

There is also a structural mismatch: KKL treats translations \(\mathbf x+\mathbf p_j(z)\) with one scalar parameter. The map \((a,b)\mapsto N-ab\) multiplies an ambient variable by the other parameter and cannot be written in that form while keeping both \(a,b\) averaged and \(N\) fixed. Promoting both \(a,b\) to parameters would require a multivariate-parameter theorem of a different interface, while promoting one to the base makes the polynomial shift depend on the base point.

The paper itself notes that restricted Gowers norms arising on shorter scales can be difficult to use because their inverse theorems yield short-interval nilsequence structure with no discernible global scale. This is consistent with, but weaker than, the fixed-base obstruction above.

### 3. Leng and Tao–Teräväinen — arithmetic uniformity behind MTW Proposition 4.1

Primary source read: James Leng, *Efficient Equidistribution of Nilsequences*. Its Theorem 6 (label `t:mobiusuniformity` in the source) gives effective pseudopolynomial \(U^{s+1}\)-control of \(\mu-\mu_{\mathrm{Siegel}}\) and the analogous von Mangoldt error.

Primary source read: Terence Tao and Joni Teräväinen, *Quantitative bounds for Gowers uniformity of the Möbius and von Mangoldt functions*. Their Theorem 2.5 / `siegel-uniform` gives logarithmic Gowers smallness of the Siegel correction; their main theorem gives quantitative ordinary \(U^k\)-uniformity. These are one-dimensional interval statements. They do not estimate (315.7), nor do their nilsequence-orthogonality statements provide a density-scale bound after forcing \(n\) into the moving progression \(n\equiv N\pmod a\) with \(a\asymp N^{1/2}\).

No primitive/nonprimitive residue issue arises in the present box formulation because no progression theorem is being invoked. If one changes variables to \(n=N-ab\), the residue class is \(N\pmod a\), possibly nonprimitive; this returns to the all-residue maximal Möbius-BV mechanism already used by Route111 in the sub-square-root collar and does not control the surviving large-\(a\) core.

## Reusable statement

### G315 fixed-fiber box lemma

Let \(I_A,I_B\) be finite intervals and \(H_N(a,b)\) any bounded weight. Then, for fixed \(N\),
\[
\boxed{
\left|\sum_{a\in I_A}\sum_{b\in I_B}
\mu(a)H_N(a,b)\mu(N-ab)\right|
\le |I_A||I_B|\,
\|H_N(a,b)\mu(N-ab)\|_{\Box(I_A,I_B)}.
}
\tag{315.25}
\]
This is a complete, fixed-target generalized-von-Neumann inequality with no target averaging and no boundary loss.

### G315 anisotropic no-go

A theorem attempting to close all Route111/117 cells by bounding the right side of (315.25) solely through ordinary one-dimensional Gowers norms of \(\mu\) cannot be uniform down to bounded \(B\). For \(B=1\), the box norm is exactly an \(L^2\) density; on the actual \(b=2\) Goldbach slice it tends to \(2/\pi\). Therefore ordinary \(U^k(\mu)=o(1)\) cannot imply a uniformly small fixed-fiber box norm.

### Minimal genuinely new balanced theorem

After treating the unbalanced cells by some separate mechanism, a sufficient new statement for a balanced region is:

> For every fixed \(C>0\), uniformly for every sufficiently large even \(N\) and every relevant central dyadic cell with \(A,B\ge L^C\), the actual weighted fixed-fiber pullback satisfies
> \[
> \|G_{N,A,B}\|_{\Box(I_A,I_B)}\ll_C L^{-10}.
> \tag{315.26}
> \]

The exponent \(10\) is arbitrary; any sufficiently large fixed logarithmic power would close that region after dyadic aggregation. No audited primary theorem proves (315.26). It is a four-Möbius fixed-target polynomial-correlation theorem in disguise.

A stronger theorem that is stable under localization all the way to \(b=2\) would have to avoid the raw box norm and directly control the signed two-Möbius fixed-dilation slice. That returns exactly to the hard diagnostic already isolated in Routes121/126, rather than obtaining it for free from known Gowers uniformity.

## Goldbach

**OPEN.** G315 supplies an exact fixed-fiber norm interface and a rigorous no-go for the naive direct box/Gowers bridge, but no theorem controlling the balanced fixed-fiber box norm or the unbalanced two-Möbius slices for every fixed even target.
