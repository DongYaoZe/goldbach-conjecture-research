# G301 TRACE — independent Route125 hostile duplicate

Date: 2026-08-30
Durable child: `goldbach-g301-260830`
Logical session: `s_2ae606169fcbfb6075ecf6ba`

## Independence fence

The derivation and exponent ledger below were completed **before reading** `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`, `synthesis/PARENT_ROUTE_126_wave1_live_obstruction_map.md`, or either `outputs/G273/RESULT.md` / `outputs/G273/TRACE.md`. Routes116–124 and the primary Bettin–Chandee / Wright source archives were read first. This section is the durable pre-unblinding record required by the task.

No sibling G273 output has been read as of this checkpoint.

## Inputs read before unblinding

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G301.md`
- parent Routes116–124 (Route125 deliberately deferred)
- local primary archive `literature/bettin_chandee_1502.00769_source`
- local primary archive `literature/wright_2604.25177_source`

No Lean/lake. No push.

## 1. Exact logarithmic lift

Put

\[
c:=\mu*\mu.
\]

Since `mu*log=Lambda` and `mu*Lambda=-mu log`, associativity gives

\[
(c*\log)(y)=((\mu*\mu)*\log)(y)=(\mu*\Lambda)(y)=-\mu(y)\log y.
\]

Therefore, for every integer `y>1`, exactly

\[
\boxed{
\mu(y)=-\frac1{\log y}\sum_{mf=y}c(m)\log f,
\qquad c=\mu*\mu.
}
\tag{301.1}
\]

A direct finite checker verified

\[
\sum_{mf=y}c(m)\log f=-\mu(y)\log y
\]

for every `2<=y<=150`.

For a smooth dyadic Route111 block with `a~A`, `b~B`, `y~Y`, `AB\asymp N`, inserting (301.1) and dyadically splitting `m~M`, `f~F` (`MF\asymp Y`) yields signed pieces of

\[
-\sum_{ab+mf=N}
\mu(a)c(m)\frac{\log b\log f}{\log(mf)}W(a,b,m,f).
\tag{301.2}
\]

No sign has been discarded.

## 2. Exact separation of `1/log(mf)`

On every central dyadic piece `mf>1` and in fact `mf\gg N/L^C`. Use the exact Laplace identity

\[
\boxed{
\frac1{\log(mf)}=\int_0^\infty (mf)^{-t}\,dt.
}
\tag{301.3}
\]

For each fixed `t`, the factor is `m^{-t}f^{-t}` and therefore separates. The total `t`-mass on `mf\asymp Y` is exactly `1/\log Y` up to the harmless dyadic variation `O(L^{-2})` after partial summation. Smooth dyadic cutoffs and the later Poisson transform can be separated into one-variable coefficient factors by ordinary Fourier/Mellin inversion with `L^1` mass `N^{o(1)}`; repeated integration by parts gives the needed truncation. Thus (301.3) causes only logarithmic/subpower coefficient losses, not an `N^c` family loss.

This is important: replacing `1/log(mf)` by `1/L` pointwise without such a separation would not be an exact operation.

## 3. Gcd split and coefficient sign

For one lifted dyadic piece, put

\[
g=(a,m),\qquad a=gr,\qquad m=gs.
\]

Because `mu(a)\ne0` on a nonzero term, `g` and `r` are squarefree and coprime. Since `(r,s)=1` by definition of the gcd and `(g,s)=1`, the equation becomes

\[
\boxed{rb+sf=K,\qquad K=N/g,\qquad g\mid N.}
\tag{301.4}
\]

Moreover `c=mu*mu` is multiplicative, so

\[
\mu(a)c(m)=\mu(g)\mu(r)c(g)c(s).
\]

For squarefree `g`,

\[
c(g)=(-2)^{\omega(g)},
\qquad
\boxed{\mu(g)c(g)=2^{\omega(g)}.}
\tag{301.5}
\]

Thus the gcd layer is a positive scalar `2^{omega(g)}` times the still-signed `mu(r)c(s)` sum. A finite checker verified `c(g)=(-2)^{omega(g)}` for every squarefree `g<=100`.

## 4. Poisson family and dual length

For fixed `(g,r,s)`, `(r,s)=1` and (301.4) gives the unique residue class

\[
b\equiv K\bar r\pmod s.
\]

Poisson summation in the smooth `b` variable of native length

\[
B\asymp N/A
\]

produces frequencies

\[
|h|\lesssim HN^{o(1)},
\qquad
\boxed{H\asymp \frac{s}{B}\asymp\frac{AM}{gN}.}
\tag{301.6}
\]

The Poisson prefactor is

\[
B/s\asymp H^{-1}.
\]

For `h\ne0`, reciprocity/sign convention gives a Kloosterman-fraction phase of the form

\[
\boxed{e\!\left(\pm\frac{Kh\bar r}{s}\right),}
\tag{301.7}
\]

with all other smooth factors absorbed into separated coefficient weights after (301.3).

If `H<1` by a fixed power, there are no material off-zero modes after smooth Poisson truncation; the interesting central bridge is `AM\gtrsim N`, i.e. `alpha+beta>=1` in exponent notation.

## 5. Bettin–Chandee mapping and conductor

Use Bettin–Chandee's trilinear theorem with

- amplitude variable `a_BC=h`, length `H`;
- inverse-base variable `m_BC=r`, length `A/g`;
- denominator variable `n_BC=s`, length `M/g`;
- fixed nonzero phase integer `vartheta=K=N/g`.

The theorem requires `(r,s)=1`, which is exact here. Its coefficients are arbitrary complex dyadic sequences and are measured in `L^2`, so the Möbius / `c` coefficients are admissible.

The conductor is

\[
\frac{|K|H}{(A/g)(M/g)}
\asymp
\frac{(N/g)(AM/(gN))}{AM/g^2}
\asymp1.
\tag{301.8}
\]

Thus the conductor factor is `O(1)`: fixed `N` is retained in `K=N/g`, but does not create a hidden power loss.

Coefficient norms, after the separated smooth weights, satisfy

\[
\|\alpha_r\|_2\ll (A/g)^{1/2},
\]

\[
\|\beta_s\|_2
\ll |c(g)|(M/g)^{1/2}L^{O(1)},
\]

using `|c(s)|<=tau(s)` and the standard elementary second moment `sum_{n<=X}tau(n)^2\ll X(log X)^3`, and

\[
\|\nu_h\|_2\ll H^{1/2}N^{o(1)}.
\]

The dyadic/frequency/Mellin partitions contribute only `N^{o(1)}` total mass.

## 6. Primary Bettin–Chandee theorem used

The archived source is S. Bettin and V. Chandee, **“Trilinear forms with Kloosterman fractions”**, *Advances in Mathematics* 328 (2018), 1234–1262, arXiv:1502.00769. Its first main theorem (`thm:boundTri` in the source) defines

\[
\mathcal B(M,N,A)=
\sum_{a\sim A,m\sim M,n\sim N\atop(m,n)=1}
\alpha_m\beta_n\nu_a
e\!\left(\vartheta\frac{a\bar m}{n}\right)
\]

for arbitrary complex dyadic coefficients and `vartheta !=0`, and proves

\[
\begin{aligned}
|\mathcal B|
\ll&\;\|\alpha\|_2\|\beta\|_2\|\nu\|_2
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}\\
&\times\left((AMN)^{7/20+\epsilon}(M+N)^{1/4}
 +(AMN)^{3/8+\epsilon}(AN+AM)^{1/8}\right).
\end{aligned}
\tag{301.9}
\]

There is no primitive/nonprimitive residue-class hypothesis: the arithmetic condition is `(m,n)=1`. The averaging variables are all three dyadic variables; `vartheta` is fixed but may be the target-dependent integer `N/g` because the theorem is uniform through the displayed conductor factor. No average over `N` is invoked.

Wright's 2026 archived source was also checked independently. Its Theorem 2.1 (`BCimprovement` in the TeX source) treats a fixed factor `R` in the denominator and explicitly says its `R=1` case is Bettin–Chandee (7.2). G301 does not need the stronger fixed-factor form for the exponent `10/19`; the original Bettin–Chandee theorem suffices, avoiding any dependence on a source-level exponent typo in one displayed Wright term.

## 7. Independent E1/E2 exponent ledger

Write

\[
A=N^\alpha,\qquad M=N^\beta,
\qquad u=\max(\alpha,\beta),
\qquad S=\alpha+\beta.
\]

For one gcd layer, let

\[
R_1=A/g,\quad S_1=M/g,\quad H=AM/(gN),
\quad P=R_1S_1H=\frac{A^2M^2}{g^3N}.
\]

Multiplying the Bettin–Chandee bound by the Poisson prefactor `H^{-1}` and by the three coefficient norms gives two contributions.

### E1

\[
E_{1,g}
\ll
2^{\omega(g)}N^{o(1)}
H^{-1}P^{17/20}(R_1+S_1)^{1/4}.
\tag{301.10}
\]

The gcd power is exactly

\[
g^{-9/5}.
\]

Ignoring the summable gcd factor, its `N` exponent is

\[
\boxed{
e_1(\alpha,\beta)
=1-S+\frac{17}{20}(2S-1)+\frac u4
=\frac{3+14S+5u}{20}.}
\tag{301.11}
\]

Thus E1 is power-saving precisely inside

\[
\boxed{14(\alpha+\beta)+5\max(\alpha,\beta)<17.}
\tag{301.12}
\]

### E2

\[
E_{2,g}
\ll
2^{\omega(g)}N^{o(1)}
H^{-1}P^{7/8}\{H(R_1+S_1)\}^{1/8}.
\tag{301.13}
\]

The gcd power is exactly

\[
g^{-15/8},
\]

and its `N` exponent is

\[
\boxed{
e_2(\alpha,\beta)
=\frac{7(\alpha+\beta)+\max(\alpha,\beta)}8.}
\tag{301.14}
\]

Thus E2 is power-saving precisely inside

\[
\boxed{7(\alpha+\beta)+\max(\alpha,\beta)<8.}
\tag{301.15}
\]

The gcd sums cause no family-count loss:

\[
\sum_{g\mid N\atop g\ \mathrm{sqfree}}
\frac{2^{\omega(g)}}{g^{9/5}}
\le\prod_p(1+2p^{-9/5})=O(1),
\]

and likewise with `15/8`. This is stronger than an `N^{o(1)}` bound.

If `beta>=alpha`, (301.12) and (301.15) become

\[
14\alpha+19\beta<17,
\qquad
7\alpha+8\beta<8.
\tag{301.16}
\]

At the post-BV lower edge `alpha=1/2`, these give

\[
\boxed{\beta<10/19}
\qquad\text{and}\qquad
\beta<9/16.
\]

Hence E1 is binding. Exactly at `beta=10/19`,

\[
e_1=1,
\qquad
e_2=293/304=1-11/304.
\]

A rational-arithmetic checker verified these values and the gcd exponents `-9/5`, `-15/8`. Therefore the published BC theorem gives a power saving for every fixed-margin region `beta<=10/19-delta`, with E1 saving `N^{-19delta/20}` at `alpha=1/2`, but gives **no logarithmic saving on the boundary itself**.

The symmetric formulas for `alpha>=beta` are `19 alpha+14 beta<17` and `8 alpha+7 beta<8`.

## 8. Zero mode: explicit, not discarded

Poisson also has `h=0`. Before any cancellation, its exact schematic form on a separated dyadic piece is

\[
\boxed{
Z_g=
2^{\omega(g)}
\sum_{r\asymp A/g}\mu(r)
\sum_{s\asymp M/g\atop(r,s)=1}c(s)
\frac1s
\int_{\mathbb R}
\mathcal W_{g,r,s}(x,K-rx)\,dx,
}
\tag{301.17}
\]

where `mathcal W` contains the smooth cutoffs, `log x`, `log((K-rx)/s)`, and the exact separated representation (301.3). This is the `h=0` term corresponding to the progression density `1/s`.

Termwise absolute values give only

\[
|Z_g|
\ll
2^{\omega(g)}\frac{N}{g}L^{O(1)},
\]

because the `r` family has length `A/g`, the `x` integral length is `B\asymp N/A`, and `sum_{s\asymp M/g}|c(s)|/s=L^{O(1)}`. After summing `g`, this is **not** `o(N/L)`.

Therefore the off-zero Bettin–Chandee saving cannot by itself delete the central block. A separate signed zero-mode theorem/cancellation argument is mandatory. It may exploit the `c(s)=mu*mu` double-zeta-zero structure and the smooth `1/s` kernel, but G301 has not imported such a theorem at this pre-unblinding checkpoint. The first exact obstruction, if no such legal zero-mode estimate is available in Route125/G273, is (301.17).

This is deliberately recorded before unblinding so the later comparison cannot silently erase the zero frequency.

## 9. Unblinding and hostile comparison

**Unblinding point:** only after Sections 1–8 above were durably written, G301 read Route125, Route126, and then `outputs/G273/RESULT.md` and `outputs/G273/TRACE.md` in that order.

The independent exponent ledger agrees with G273/Route125: the same BC exponents `E1,E2`, the square-root value `39/40`, and the `beta=10/19` E1 boundary are recovered. The independent choice to Poisson-sum `b` rather than G273's `f` is the reciprocal orientation of the same equation and produces the same exponent region. Its conductor is more accurately `N/(AB)=L^{O(1)}` on a macroscopic dyadic share, just as G273's `f`-Poisson conductor is `N/(MF)=L^{O(1)}`; the pre-unblinding phrase “exactly 1” should therefore be read only at exponent level.

### Hostile correction to the pre-unblinding gcd claim

The pre-unblinding Section 3 contains one genuine algebraic error: from `g=(a,m)`, `a=gr`, `m=gs`, it is true that `(r,s)=1`, but **not** that `(g,s)=1`. The coefficient `c=mu*mu` does not force `m` squarefree; for example, if `p|a` and `p^2|m`, then `p|g` and `p|s` are compatible with `mu(a) !=0` and `c(m)!=0`. Consequently

\[
c(gs)=c(g)c(s)
\]

is not a legal factorization in general, and the claimed exact positive scalar `mu(g)c(g)=2^{omega(g)}` is **withdrawn** from the theorem proof.

The repair is clean and leaves the power exponents unchanged. Keep the second coefficient as the one sequence

\[
\beta_s:=c(gs).
\]

Since `|c(n)|<=tau(n)` and `tau(gs)<=tau(g)tau(s)`, the elementary divisor second moment gives

\[
\boxed{
\|c(g\,\cdot)\|_{2,s\asymp M/g}
\ll \tau(g)(M/g)^{1/2}L^{3/2}.
}
\tag{301.18}
\]

The first coefficient still obeys `||mu(gr)||_2 <= (A/g)^{1/2}`. Repeating the BC calculation therefore gives (301.10) and (301.13) with `2^{omega(g)}` replaced by `tau(g)`. The geometric powers are still exactly

\[
\boxed{g^{-9/5}\quad\text{and}\quad g^{-15/8}.}
\tag{301.19}
\]

Because `g|a` and `mu(a) !=0`, every contributing `g` is squarefree, hence `tau(g)=2^{omega(g)}` numerically and

\[
\sum_{g\mid N\atop g\text{ squarefree}}\frac{\tau(g)}{g^{9/5}}
\le \prod_p(1+2p^{-9/5})<\infty,
\]

with the analogous convergent product for `15/8`. Thus G273's `N^{o(1)}` gcd-family statement can be strengthened here to an **absolute O(1) gcd aggregation after the explicit geometric g-powers are retained**. The E1/E2 region is unaffected.

This correction is exactly why the pre-unblinding record was preserved rather than rewritten.

### Zero-mode comparison

G273 independently retained the zero mode and left it open. Its `f`-Poisson version is

\[
Z=\sum_{g|N}\sum_{a_0,m_0}
\mu(ga_0)c(gm_0)\frac1{a_0}\widehat\Phi_{a_0,m_0}(0),
\]

whereas (301.17) is the reciprocal `b`-Poisson orientation with density `1/s`. These are not termwise identical presentations, but both certify the same issue: `h=0` has no reciprocal oscillation, and absolute values return size `N L^{O(1)}` rather than `o(N/L)`.

Route061's source-certified/candidate zero-free machinery concerns specific one-dimensional coefficients such as `mu(d)/phi(d)` with controlled Euler factors. It does not directly state the coupled, gcd-restricted zero-mode estimate above. G301 therefore does **not** silently import it. The zero mode remains the first exact obstruction to upgrading the off-zero BC lemma into a full central-block deletion.

### Route126 guardrail

No ordinary selector-`q` or slope-`b` localization, positive BDH energy, or external Cauchy shortcut was used. Route126's atom warning is therefore respected: the positive result is explicitly only for the newly created nonzero Poisson frequency family, while the original fixed-target `q=1` / affine two-Mobius obstruction survives through the zero mode and large-`M` remainder.

## Freeze / completion audit

`RESULT.md` was frozen read-only after the final structural audit.

Final SHA-256:

`9d20f4e3550a07e80935e69ca3e9297d5682af11f75d412013baa5f0be1210af`

No edits to `RESULT.md` are permitted after this hash.
