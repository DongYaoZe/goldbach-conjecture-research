# G273 RESULT — logarithmic lift exposes a fixed-N Bettin--Chandee interface

## Verdict

**Partial region / positive off-zero lemma, with a sharp no-closure certificate.**

There is an exact transformation of the Route111/121 fixed-target two-Mobius core that creates the same reciprocal-fraction phase used successfully in Route088. The transformation is

\[
\boxed{
\mu(y)=-\frac1{\log y}\sum_{mf=y}(\mu*\mu)(m)\log f
}\qquad(y>1).
\tag{1}
\]

Writing `kappa=mu*mu`, a smooth dyadic piece of

\[
\sum_{ab+y=N}\mu(a)\mu(y)\log b
\]
therefore becomes a four-variable fixed-target sum

\[
\boxed{
-\sum_{ab+mf=N}
\mu(a)\kappa(m)
\frac{\log b\log f}{\log(mf)}W(a,b,m,f).
}
\tag{2}
\]

After a finite smooth separation of `1/log(mf)`, `a,m` are arbitrary arithmetic coefficient variables and `b,f` are smooth variables. Poisson in `f` is legal and gives an exact Bettin--Chandee Kloosterman-fraction phase. This yields a genuine power-saving theorem for the **nonzero Poisson frequencies** in a nonempty exponent region, including the square-root box.

It does **not** close the centered core: the Poisson zero mode remains, and the BC exponent loses power saving in sufficiently unbalanced large-`m` / short-`f` sectors. Goldbach remains open.

## Averaging source

Fix the even target `N`. On a dyadic box

\[
a\asymp A,\quad b\asymp B,\quad m\asymp M,\quad f\asymp F,
\]
with macroscopic additive shares satisfying

\[
N(\log N)^{-O(1)}\ll AB,MF\le N,
\]

let

\[
g=(a,m),\qquad a=ga_0,\qquad m=gm_0,\qquad N=gN_0.
\]

A solution requires `g|N`, and `(a_0,m_0)=1`. The equation is

\[
a_0b+m_0f=N_0,
\]
so

\[
f\equiv N_0\overline{m_0}\pmod{a_0}.
\]

Poisson in the **smooth variable `f`** gives the nonzero-frequency phase

\[
\boxed{
 e\!\left(\frac Ng\,h\frac{\overline{m_0}}{a_0}\right).
}
\tag{3}
\]

The averaging family used by Bettin--Chandee is therefore exactly

\[
\boxed{(h,m_0,a_0),}
\]
not an average over targets. The frequency length is

\[
\boxed{
H\asymp \frac{a_0}{F}\asymp\frac{A}{gF}
      \asymp\frac{AM}{gN},
}
\tag{4}
\]
and the Poisson prefactor is

\[
\boxed{F/a_0\asymp gF/A.}
\tag{5}
\]

Before invoking Bettin--Chandee, split `h!=0` into positive and negative frequencies, absorb the sign into `vartheta=\pm N/g`, and dyadically decompose `|h|`. This costs only powers of `log N` and matches the theorem's positive dyadic frequency variable exactly.

## Fixed-N audit

`N` is fixed throughout. It enters Bettin--Chandee only through the phase parameter

\[
\vartheta=N/g.
\]

Bettin--Chandee Theorem 1 is uniform for every nonzero `vartheta`; it does not require `vartheta` to be averaged or independent of the dyadic lengths. Hence taking `vartheta=N/g` is legal. The conductor factor becomes

\[
\frac{(N/g)H}{(M/g)(A/g)}
\asymp \frac{N}{MF}
=\log(N)^{O(1)}
\tag{6}
\]
in the central/macroscopic region. Thus fixing `N` is **not** fatal for the off-zero reciprocal family.

What remains fatal to this particular mechanism is different:

1. the `h=0` mode has no reciprocal oscillation at all;
2. sufficiently unbalanced boxes have too little three-variable reciprocal averaging for the available BC exponents.

No averaging in `N` is smuggled into either point.

## Quantitative ledger

Let

\[
A=N^\alpha,\qquad M=N^\beta,
\]
up to powers of `log N`, and put `s=alpha+beta`.

### Coefficient norms

For `kappa=mu*mu`,

\[
\kappa(p)=-2,\quad \kappa(p^2)=1,\quad \kappa(p^e)=0\ (e\ge3),
\]
so `|kappa(n)|<=tau(n)`. Since `tau(n)^2<=tau_4(n)` and

\[
\sum_{n\le x}\tau_4(n)\ll x(1+\log x)^3,
\]
we have, uniformly for fixed gcd block `g`,

\[
\boxed{
\|\mu(ga_0)\|_2\le(A/g)^{1/2},
}
\tag{7}
\]

\[
\boxed{
\|\kappa(gm_0)\|_2
\ll \tau(g)(M/g)^{1/2}(\log N)^{3/2}.
}
\tag{8}
\]

After separating the logarithmic amplitude, the frequency coefficient norm is

\[
\boxed{\ll H^{1/2}(\log N)^{O(1)}.}
\tag{9}
\]

The `g|N` aggregation costs only `N^{o(1)}`; the `g=1` exponent is the worst power exponent.

### Nonzero-frequency estimate

If `s<1` by a fixed amount, then `H=N^{s-1}<1` by a fixed power, so repeated integration by parts makes all `h!=0` modes rapidly negligible.

For `s>=1`, Bettin--Chandee Theorem 1 gives two power exponents

\[
\boxed{
E_1(\alpha,\beta)
=\frac7{10}(\alpha+\beta)
 +\frac14\max(\alpha,\beta)+\frac3{20},
}
\tag{10}
\]

\[
\boxed{
E_2(\alpha,\beta)
=\frac78(\alpha+\beta)
 +\frac18\max(\alpha,\beta).
}
\tag{11}
\]

Consequently the complete nonzero-frequency part of the lifted box satisfies

\[
\boxed{
\mathcal C^{\ne0}_{A,M}(N)
\ll N^{\max(E_1,E_2)+\varepsilon}(\log N)^C.
}
\tag{12}
\]

Whenever `E_1<1` and `E_2<1` with fixed margin, (12) is `o(N/log N)`, the required theorem scale.

Important points:

- Central square root: `alpha=beta=1/2` gives
  \[
  E_1=39/40,\qquad E_2=15/16,
  \]
  hence
  \[
  \boxed{\mathcal C^{\ne0}\ll N^{39/40+o(1)}=o(N/\log N).}
  \]
- Root line `alpha+beta=1`: the open interval
  \[
  \boxed{2/5<\alpha,\beta<3/5}
  \]
  is power-saving.
- At the Route111 square-root collar `alpha=1/2`, BC extends into the large-`m` side only until
  \[
  \boxed{\beta<10/19.}
  \]
  At `beta=10/19`, `E_1=1` exactly; `E_2=293/304<1`. Thus the first BC-uncontrolled off-zero region is
  \[
  \boxed{M\ge N^{10/19+o(1)},\qquad F\le N^{9/19+o(1)}.}
  \tag{13}
  \]

No termwise absolute-value or external Cauchy replacement of the signed `(a,m)` aggregate is used in deriving (12); the only `L^2` losses are those already built into the cited Bettin--Chandee theorem and the explicitly recorded coefficient norms.

### Zero mode

Poisson also produces

\[
\boxed{
Z=\sum_{g\mid N}\sum_{a_0,m_0}
\mu(ga_0)\kappa(gm_0)
\frac{1}{a_0}\widehat\Phi_{a_0,m_0}(0),
}
\tag{14}
\]
up to the finite separated logarithmic factors. This is generally large under absolute values and contains no Kloosterman phase. G273 does not discard it and does not claim it is small. A separate zero-free/PNT or exact recombination argument would be required and must be audited independently.

## Spectral / Kuznetsov / newer-theorem audit

### Direct completion + Kuznetsov/Deshouillers--Iwaniec

For fixed `c=a_0`, completion of the arbitrary `m_0` coefficient gives

\[
\sum_{m_0}\beta_{m_0}e(k\overline{m_0}/c)
=\frac1c\sum_{r\bmod c}\widehat\beta_c(r)S(r,k;c).
\tag{15}
\]

The dual sequence `hat beta_c(r)` depends on the modulus `c`. At the central root `M~c`, Parseval plus the complete-Kloosterman second moment shows that completion followed by Cauchy is of size `~c` per modulus; summing `c~N^{1/2}` gives `~N`, i.e. no saving over the target. Standard Kuznetsov/Deshouillers--Iwaniec large-sieve forms do not remove this loss because they require a theorem-facing coefficient geometry across moduli, whereas (15) supplies a different Fourier coefficient array for every modulus.

Thus the direct spectral completion is a **negative/no-gain certificate**, not an improvement over the reciprocal-fraction theorem.

### Wright 2026

Wright's Theorem `BCimprovement` is designed for a fixed factor `R` in the denominator `nR`. In (3), the gcd `g` has moved into `vartheta=N/g`, while the denominator is `a_0`; there is no fixed denominator factor. Hence only `R=1` applies. Under the G273 variable mapping, at `alpha=1/2` one Wright term becomes critical already at

\[
\beta=11/21\approx0.52381,
\]
slightly before Bettin--Chandee's `10/19≈0.52632`. It is therefore a theorem near-miss, not an extension.

### Blomer--Pascadi 2026

Their general theorem concerns bilinear forms of **complete** Kloosterman sums for one fixed modulus. After the necessary completion (15), one argument interval is the full dual interval of length `c`. In their `thm:bilinear-forms-general`, the saving factor then contains

\[
M^{1/15}/c^{1/15}=1,
\]
so it is non-saving in this geometry before the moduli are even summed. Moreover the displayed theorem assumes a unit fixed multiplier modulo `c`, whereas `(N/g)h` need not be a unit modulo `a_0`. This newer theorem therefore does not improve (12).

## Primary-source ledger

### External theorem actually used

**S. Bettin and V. Chandee, _Trilinear forms with Kloosterman fractions_, arXiv:1502.00769.** Primary TeX inspected from `literature/bettin_chandee_1502.00769_source`.

- Exact result used: **Theorem 1 (`thm:boundTri`), printed pp. 2--3**, equation `(1.2)` in the source.
- Coefficients: arbitrary complex sequences supported on dyadic intervals.
- Coprimality: the reciprocal sum is over `(m,n)=1`, exactly matching `(m_0,a_0)=1` after the gcd split.
- Primitive/nonprimitive residues: not an AP-residue theorem; there is no primitivity hypothesis. The only inverse requirement is `(m,n)=1`.
- Phase parameter: every `vartheta != 0`; the bound is explicit and uniform in it through `(1+|vartheta|A/(MN))^{1/2}`. Thus `vartheta=N/g` may depend on the fixed Goldbach target.
- Length/modulus range: arbitrary positive dyadic lengths in the theorem; no square-root balancing hypothesis is required for the statement.
- Weight hypothesis: arbitrary coefficient sequences; the G273 extra smooth amplitude is separated into finitely many product weights before invoking the theorem, with only logarithmic losses.
- Fixed versus averaged target: the theorem itself has no target variable. G273 applies it pointwise at one fixed `N`; there is no target averaging.

Remark 1 (p. 3) and Corollary 1 (p. 4) were independently checked as compatibility references, but the quantitative bound (12) is obtained from Theorem 1 itself.

### Primary sources tested but not invoked for the positive estimate

- **Thomas Wright**, arXiv:2604.25177, Theorem `BCimprovement`: fixed denominator factor `R`; legal G273 specialization is `R=1`, giving no extension.
- **Valentin Blomer and Alexandru Pascadi**, arXiv:2607.24311, Theorem `thm:bilinear-forms-general`: fixed-modulus complete Kloosterman bilinear form; completion geometry leaves a unit saving factor and has an additional coprimality mismatch.

These two sources support only the near-miss/no-go audit and are not premises of (12).

## Reusable statement

### Log-lift fixed-target Kloosterman bridge lemma

Let `N` be a fixed sufficiently large even integer and let a smooth dyadic component of

\[
\sum_{ab+y=N}\mu(a)\mu(y)\log b
\]
have `y>1`, `a~A`, and, after applying (1), `m~M`, with both additive shares macroscopic up to fixed powers of `log N`. Put `kappa=mu*mu`. After finite logarithmic amplitude separation and exact gcd splitting, the `h!=0` Poisson part is a Bettin--Chandee trilinear reciprocal-fraction sum with

\[
H\asymp AM/(gN),\qquad
\vartheta=N/g,
\]
coefficient norms (7)--(9), and conductor `log(N)^{O(1)}`. If `A=N^alpha`, `M=N^beta`, then:

1. if `alpha+beta<1-delta`, the nonzero frequencies are rapidly negligible;
2. if `alpha+beta>=1` and both (10), (11) are `<1-delta`, then
   \[
   \mathcal C^{\ne0}_{A,M}(N)\ll N^{1-\delta'}
   \]
   up to logarithmic factors for some `delta'>0`, hence `o(N/log N)`.

At `A~N^{1/2}`, this proves the off-zero estimate throughout `M<N^{10/19-epsilon}` (with the region `M<N^{1/2-epsilon}` already rapidly negligible) and gives `N^{39/40+o(1)}` at `M~N^{1/2}`.

This lemma is localization-stable only for the **off-zero component**. It makes no claim about the zero mode (14) or about the large-`m` region (13).

### Reusable no-go

A direct strategy that first completes (3) into complete Kloosterman sums and then applies a standard spectral/Kuznetsov/Deshouillers--Iwaniec or current fixed-modulus bilinear theorem does not improve the square-root G273 core: the modulus-dependent completed coefficient has full dual length and completion+Cauchy already returns `N` at the central scale. Any improvement must preserve the incomplete reciprocal-fraction averaging, exploit additional arithmetic structure of `kappa`, or introduce a new legal treatment of the zero mode/unbalanced short-`f` sectors.

## Goldbach

**OPEN.** The exact bridge and the power-saving off-zero region are partial progress only. The zero mode and the unbalanced remainder remain unproved, and the selector `q=1` fixed-target obstruction is not globally eliminated.
