# G326 — Adversarial integrator audit: zero-mode deletion does make Route125 a complete smooth-box theorem inside the strict BC polygon

## Verdict

**Positive hostile/integrator certificate at the transformed smooth-box level.** I independently reconstructed the Route125 logarithmic lift, gcd split, Poisson decomposition, Bettin–Chandee exponent ledger, and zero-frequency formula **before reading G301/G302**; that blind ledger was durably written to `outputs/G326/TRACE.md`. Only afterward did I unblind G301/G302.

The answer to the task's central question is:

\[
\boxed{\textbf{YES, with the stated central/macroscopic and strict-margin hypotheses.}}
\]

If the Route125 zero mode is bounded by `o(N/log N)` uniformly for the full lifted smooth box, including every gcd/coprimality layer and smooth family, then together with the hostile-certified nonzero-frequency Bettin–Chandee estimate it gives a **complete deletion of that lifted smooth box** throughout
\[
E_1(\alpha,\beta)<1,\qquad E_2(\alpha,\beta)<1
\]
with fixed margin. After unblinding, I hostile-audited G302's proposed zero-mode estimate and found no missing analytic component or dropped outer family. Its proof survives this audit.

Thus, for `A\asymp N^{1/2}`, Route125 is complete at the smooth-box level for
\[
\boxed{M<N^{10/19-\varepsilon}},
\]
including the square-root box `A\asymp M\asymp N^{1/2}`. The remaining Route125 obstruction is the **large-`M` / short-`f` nonzero-frequency region beyond the published Bettin–Chandee boundary**, together with the boundary itself where the cited estimate has exponent `1` and gives no logarithmic saving.

This is **not** a proof that every remaining Route111/H1 box lies in the Route125 polygon. It is also not a proof of Goldbach. **Goldbach remains OPEN.**

Claim classification:
- blind Route125 reconstruction and whole-box recombination: `proved_lemma`;
- Bettin–Chandee theorem: `literature`;
- Siebert–Wolke Möbius theorem: `literature`;
- G302 zero-mode deletion after hostile audit: `proved_lemma` / independently checked project lemma;
- complete smooth-box deletion in the strict BC polygon: `proved_lemma` from the two preceding inputs;
- global Route111 closure / Goldbach: `open`.

---

## 1. Exact lifted box and independence fence

For `y>1`, let
\[
\kappa:=\mu*\mu.
\]
Since
\[
(\kappa*\log)(y)=-\mu(y)\log y,
\]
one has exactly
\[
\boxed{
\mu(y)=-\frac1{\log y}\sum_{mf=y}\kappa(m)\log f.
}
\tag{326.1}
\]
Hence a smooth dyadic piece of the fixed-target affine core becomes
\[
\boxed{
\mathcal S_{A,B,M,F}(N)
=-\sum_{ab+mf=N}\mu(a)\kappa(m)
\frac{\log b\log f}{\log(mf)}W(a,b,m,f),
}
\tag{326.2}
\]
with `a\asymp A`, `b\asymp B`, `m\asymp M`, `f\asymp F`. In the Route125 central/macroscopic geometry,
\[
AB\asymp N,\qquad MF\asymp N
\]
up to fixed powers of `L=\log N`; Route117 permits imposing both additive shares `\gg N/L^C` with arbitrary-log error.

Before reading any G301/G302 output, G326 independently derived Sections 1–4 below together with the conditional whole-box recombination and eight-item hidden-gap checklist now preserved in `TRACE.md`. Section 5 is the deliberately post-unblinding hostile audit. The later agreement is therefore a genuine duplicate check rather than circular reuse.

---

## 2. Gcd split: the coefficient that must remain intact

Put
\[
g=(a,m),\qquad a=ga_0,\qquad m=gm_0,\qquad K=N/g.
\]
A solution requires `g|N`, and exactly
\[
(a_0,m_0)=1,\qquad a_0b+m_0f=K.
\tag{326.3}
\]

The key hostile bookkeeping rule is
\[
\boxed{\kappa(gm_0)\text{ must remain intact}.}
\tag{326.4}
\]
It is generally false that `(g,m_0)=1`: `\kappa(m)` can be nonzero when `m` contains a square. Thus one may not replace `\kappa(gm_0)` by `\kappa(g)\kappa(m_0)`.

The safe coefficient norm is
\[
\|\kappa(g\,\cdot)\|_{2,m_0\asymp M/g}
\ll \tau(g)(M/g)^{1/2}L^{3/2},
\tag{326.5}
\]
using `|\kappa(n)|\le\tau(n)` and the elementary divisor second moment. This is precisely the correction independently made in final G301, and it leaves the power exponents unchanged.

---

## 3. Independent off-zero reconstruction from the primary Bettin–Chandee theorem

For fixed `(g,a_0,m_0)`, solve (326.3) as
\[
f\equiv K\overline{m_0}\pmod{a_0}.
\]
Smooth Poisson summation in `f` has material dual length
\[
\boxed{H_g\asymp \frac{a_0}{F}\asymp\frac{AM}{gN}}
\tag{326.6}
\]
(up to the fixed polylogarithmic share factors), and for `h\ne0` gives the reciprocal phase
\[
\boxed{
e\!\left(\frac Ng h\frac{\overline{m_0}}{a_0}\right).}
\tag{326.7}
\]
The target `N` remains fixed.

### Primary theorem

S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, **Advances in Mathematics 328 (2018), 1234–1262**, DOI `10.1016/j.aim.2018.01.026`, arXiv:1502.00769. Theorem 1, equation (1.2), Introduction (arXiv source/PDF pp. 2–3) treats
\[
\mathcal B(M,N,A)
=\sum_{a\sim A,m\sim M,n\sim N\atop(m,n)=1}
\alpha_m\beta_n\nu_a
e\!\left(\vartheta\frac{a\overline m}{n}\right),
\]
for arbitrary complex dyadic coefficient arrays and fixed `\vartheta\ne0`, with
\[
\begin{aligned}
|\mathcal B|\ll&\;\|\alpha\|_2\|\beta\|_2\|\nu\|_2
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}\\
&\times\left((AMN)^{7/20+\epsilon}(M+N)^{1/4}
 +(AMN)^{3/8+\epsilon}(AN+AM)^{1/8}\right).
\end{aligned}
\tag{326.8}
\]
The only arithmetic condition in the displayed sum is `(m,n)=1`; there is no primitive-residue hypothesis. The three dyadic variables are averaged, while `\vartheta` may remain fixed and target-dependent because its dependence is explicit in the conductor factor.

Map (326.7) to (326.8) with lengths
\[
H_g,\quad M_0=M/g,\quad A_0=A/g,
\]
and `\vartheta=N/g`. Then
\[
\frac{|\vartheta|H_g}{M_0A_0}=L^{O(1)}
\tag{326.9}
\]
on a macroscopic share, so the conductor factor costs no fixed power of `N`.

After the Poisson normalization `H_g^{-1}`, the coefficient norms, and standard smooth amplitude separation, the two BC contributions are
\[
H_g^{-1}(H_gM_0A_0)^{17/20}(M_0+A_0)^{1/4}N^{o(1)},
\tag{326.10}
\]
\[
H_g^{-1}(H_gM_0A_0)^{7/8}[H_g(M_0+A_0)]^{1/8}N^{o(1)}.
\tag{326.11}
\]
Their geometric gcd powers are respectively
\[
\boxed{g^{-9/5},\qquad g^{-15/8},}
\tag{326.12}
\]
so even after the `\tau(g)` cost in (326.5), the complete `g|N` aggregation is absolutely summable.

Write
\[
A=N^\alpha,\qquad M=N^\beta.
\]
The resulting exponents are exactly
\[
\boxed{
E_1=\frac7{10}(\alpha+\beta)+\frac14\max(\alpha,\beta)+\frac3{20},
}
\tag{326.13}
\]
\[
\boxed{
E_2=\frac78(\alpha+\beta)+\frac18\max(\alpha,\beta).
}
\tag{326.14}
\]
Thus every fixed-margin cell with `E_1<1,E_2<1` has a power-saving nonzero-frequency estimate. If `\alpha+\beta<1-\delta`, then `H_g\ll N^{-\delta}` and the nonzero modes are rapidly negligible directly by smooth Fourier decay.

Exact rational checks made independently by G326 give
\[
(E_1,E_2)(1/2,1/2)=(39/40,15/16),
\]
and
\[
(E_1,E_2)(1/2,10/19)=(1,293/304).
\]
Hence at `A\asymp N^{1/2}` the binding published-BC frontier is
\[
\boxed{M<N^{10/19-\varepsilon}.}
\tag{326.15}
\]

---

## 4. Independent zero-frequency formula

The same Poisson summation has the zero frequency
\[
Z_g^{(0)}=-\sum_{(a_0,m_0)=1}
\mu(ga_0)\kappa(gm_0)\frac1{a_0}
\int \Phi_g(a_0,m_0,f)\,df.
\tag{326.16}
\]
Make the exact continuous change of variable
\[
\boxed{u=\frac{mf}{N}=\frac{m_0f}{K}.}
\tag{326.17}
\]
Then
\[
f=\frac{Ku}{m_0},\qquad
b=\frac{K(1-u)}{a_0},\qquad
df=\frac K{m_0}\,du,
\tag{326.18}
\]
and decisively
\[
\boxed{mf=Nu,\qquad \log(mf)=\log(Nu).}
\tag{326.19}
\]
Therefore the denominator no longer couples `a_0,m_0`, and globally
\[
\boxed{
Z^{(0)}=-N\int\frac{du}{\log(Nu)}
\sum_{g|N}\frac1g
\sum_{(a_0,m_0)=1}
\frac{\mu(ga_0)\kappa(gm_0)}{a_0m_0}
U_{g,u}(a_0)V_{g,u}(m_0).
}
\tag{326.20}
\]
On the Route117/125 macroscopic support, `u,1-u\gg L^{-C}`, hence `\log(Nu)\asymp L` and all normalized smooth derivatives cost only fixed powers of `L`.

This formula was independently obtained before unblinding G302.

---

## 5. Hostile audit of G302's zero-mode proof

After the blind ledger was fixed, G326 read G302. Its proof starts from exactly (326.20), expands
\[
1_{(a_0,m_0)=1}=\sum_{d|(a_0,m_0)}\mu(d),
\tag{326.21}
\]
and isolates
\[
A_{g,d}(u)=\sum_r\frac{\mu(gdr)}rU_{g,u}(dr).
\tag{326.22}
\]
If `\mu(gd)\ne0`, then exactly
\[
\mu(gdr)=\mu(gd)\mu(r)1_{(r,gd)=1}.
\tag{326.23}
\]
Thus one long **coprime Möbius harmonic sum** is retained before absolute values are taken on the `\kappa` side.

### External input audited independently

H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, **Mathematische Zeitschrift 122 (1971), 327–341**, **Korollar 1, p. 328**. G326 independently inspected the primary scan already retained elsewhere in the project. The corollary states, for every fixed `A>0`, with suitable `B=B(A)`,
\[
\sum_{k\le x^{1/2}/(\log x)^B}
\max_l\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv l\pmod k}\mu(n)\right|
\ll_A \frac{x}{(\log x)^A}.
\tag{326.24}
\]
No reduced-residue condition is imposed. Taking the nonnegative `k=1` term legally gives arbitrary-log uniform Mertens cancellation up to every endpoint `y\le x`.

G302 then proves, via the exact semigroup identity
\[
\mu(n)1_{(n,Q)=1}
=\sum_{\ell r=n\atop \ell\in\langle p:p|Q\rangle}\mu(r),
\tag{326.25}
\]
that for `X\ge N^\xi`, `Q\le N^{1/8}` and a normalized smooth dyadic weight,
\[
\sum_{(n,Q)=1}\frac{\mu(n)}nW(n/X)\ll_JL^{-J}.
\tag{326.26}
\]
G326 checked the two tails in this argument:

- `\ell\le X^{1/2}` leaves a long variable, while the reciprocal semigroup mass is only polylogarithmic;
- `\ell>X^{1/2}` is bounded by
  \[
  X^{-1/4}\prod_{p|Q}(1-p^{-1/2})^{-1}=X^{-1/4}N^{o(1)}.
  \]

For the `\kappa` side,
\[
|\kappa(n)|\le2^{\omega(n)}\le\tau(n),
\tag{326.27}
\]
so its dyadic harmonic sum costs only powers of `L`.

With the deliberately nonoptimal cutoffs
\[
G=D=N^{1/16},
\tag{326.28}
\]
the small-`g,d` Möbius variable has length at least `N^{3/8}L^{-B_0}` and coprimality parameter at most `N^{1/8}`; (326.26) applies. The `d>D` tail contributes `N^{-1/32}` from the `d^{-2}` weight. For `g>G`, the already-present `1/g` in (326.20) permits absolute values and Rankin gives
\[
\sum_{g|N,g>G}\frac{2^{\omega(g)}}g
\ll N^{-1/32+o(1)}.
\tag{326.29}
\]
No target average has appeared.

I find no missing `g`, `d`, residue, endpoint, or coefficient family in this argument. Consequently G302's bound survives this hostile audit:
\[
\boxed{
Z^{(0)}_{A,B,M,F}(N)
\ll_J NL^{-J}+N^{31/32+o(1)}=o(N/L)
}
\tag{326.30}
\]
for the stated central/macroscopic post-Route111 smooth boxes.

---

## 6. Does zero + off-zero really equal the whole smooth box?

Yes. Once a smooth progression sum is Poisson-summed exactly, it consists of:

1. `h=0`;
2. material `h\ne0` frequencies;
3. the large-frequency tail, which is arbitrarily small by repeated integration by parts of the smooth Fourier transform.

There is no fourth/hidden analytic term. The possible failure modes are outer bookkeeping interfaces. G326 checked each requested one:

### 6.1 Dyadic and smooth partitions

Dyadic localization in `a,b,m,f`, sign separation of `h`, dyadic `|h|`, and standard Fourier/Mellin separation of normalized smooth amplitudes cost only `L^{O(1)}N^{o(1)}` total coefficient mass. Any fixed power saving inside the strict BC polygon and the arbitrary-log zero-mode estimate absorb these counts.

### 6.2 Exact separation of the log-lift amplitude

One may use, on `mf>1`,
\[
\frac1{\log(mf)}=\int_0^\infty m^{-t}f^{-t}\,dt,
\tag{326.31}
\]
so the off-zero BC coefficients are legally separated rather than replacing `1/\log(mf)` by a constant. For the zero mode, (326.19) is even stronger: the denominator becomes exactly `1/\log(Nu)`.

### 6.3 The `y=1` atom

The log-lift (326.1) excludes `y=1`. Restored directly in the original block, it is supported on `ab=N-1` and has size at most
\[
O(\tau(N-1)\log N)=N^{o(1)},
\tag{326.32}
\]
hence negligible at the `N/L` scale. In the central Route117 setup it is already outside the imposed macroscopic complement.

### 6.4 Macroscopic shares / endpoint restoration

Route117 proves that both additive shares may be restricted to
\[
x,y>N/L^C
\tag{326.33}
\]
with arbitrary-log error. This is exactly what is needed to keep `u` and `1-u` at least inverse-polylogarithmic in the zero-mode integral and to ensure all amplitude derivatives remain polylogarithmic. Route125's complete-box statement must retain this hypothesis; it does not silently cover truly tiny endpoint shares.

### 6.5 Gcd layers

All `g|N` layers are present. The off-zero side has the summable powers (326.12) with intact `\kappa(gm_0)`. The zero side retains the exact `1/g` and treats small/large `g` separately as in (326.28)–(326.29). No `g=1` simplification is being mistaken for the whole box.

### 6.6 Amplitude separation

Bettin–Chandee accepts arbitrary **product coefficient arrays**, not an arbitrary inseparable smooth trivariate amplitude for free. After scaling to normalized compact supports, the smooth transformed amplitude can be expanded by ordinary Fourier/Mellin inversion into product weights with rapidly decaying coefficients and `L^{O(1)}N^{o(1)}` total mass. G301 explicitly records this step; it is compatible with the blind G326 derivation. Thus there is no hidden polynomial-size family loss.

### 6.7 Positive/negative frequencies and Poisson tail

Split `h>0` and `h<0`, dyadically localize `|h|`, and truncate beyond the material scale by repeated integration by parts. This costs only logarithmically many families and leaves no unestimated frequency range inside a box.

### 6.8 Fixed target and outer share count

`N` remains fixed throughout. The only added averages are the legitimate internal variables created by the log lift and Poisson summation. Restoring dyadic share boxes costs only polylogarithmically many families. No averaged-`N` theorem is imported.

Therefore the task's feared gap

> “off-zero + zero mode still not whole box”

is **not present** under these hypotheses.

---

## 7. Comparison with G301/G302 after unblinding

### G301

G301 independently uses the reciprocal Poisson orientation (`b` instead of `f`) and obtains exactly the same `E_1,E_2`, `39/40`, and `10/19` frontier. Its final result also catches the same gcd pitfall: `\kappa(gm_0)` cannot be multiplicatively split, and the repaired `L^2` coefficient norm leaves gcd powers `g^{-9/5}`, `g^{-15/8}`. This strongly corroborates the G326 blind off-zero ledger.

### G302

G302's decisive zero-mode substitution `u=mf/N`, exact identity `mf=Nu`, coprime expansion, and small/large `g,d` ledger agree with the blind G326 zero-frequency formula. G326 independently checked its only external theorem at the primary-source level and found the `k=1` use legal. No hidden target average, discarded sign, or missing outer family was found.

An independent G326 finite checker verified:

- the exact logarithmic lift;
- the coprime Möbius expansion;
- the gcd-reduced equation;
- the exact rational `u=mf/N` substitution

on **28,511 positive-solution tuples** (`20\le N\le80`, even, over the tested factor ranges). The self-contained checker is preserved as `outputs/G326/check_route125_box_algebra.py`; it also verifies the exact `E_1/E_2` frontier values and gcd powers `-9/5,-15/8`. This is an algebraic guardrail only, not evidence for the infinite analytic estimate.

---

## 8. Reusable complete-box lemma

### Lemma 326.A — Route125 complete smooth box inside the strict BC polygon

Let `N` be a fixed sufficiently large even integer. Consider a smooth Route125 logarithmically lifted dyadic box (326.2) with `y=mf>1`,
\[
A\ge N^{1/2}L^{-B_0},
\]
and both additive shares macroscopic up to fixed logarithmic factors. Let
\[
A=N^\alpha,\qquad M=N^\beta.
\]
If the cell lies a fixed positive distance inside
\[
E_1(\alpha,\beta)<1,
\qquad
E_2(\alpha,\beta)<1,
\]
with `E_1,E_2` from (326.13)–(326.14), then after restoring every gcd layer, dyadic/log-lift separation family, the Poisson zero mode, all nonzero frequencies, and the Fourier tail,
\[
\boxed{
\mathcal S_{A,B,M,F}(N)=o(N/\log N).
}
\tag{326.34}
\]
More quantitatively, the zero component obeys (326.30), while the nonzero component has a fixed power saving from Bettin–Chandee.

At `A\asymp N^{1/2}`, (326.34) holds uniformly on any fixed-margin range
\[
\boxed{M\le N^{10/19-\varepsilon}.}
\tag{326.35}
\]

### Boundary / scope guardrail

Lemma 326.A says **complete box**, not **complete master core**. It does not cover:

- `E_1=1` or `E_2=1`, where the cited BC theorem supplies no needed logarithmic saving;
- `A\asymp N^{1/2}`, `M\ge N^{10/19+o(1)}`, the large-`M`/short-`f` nonzero-frequency sector;
- tiny additive-share endpoint boxes before Route117's endpoint removal;
- any global claim that every surviving Route111/H1 cell belongs to the positive polygon.

These are genuine remaining obstructions.

---

## 9. Final status

**G326 verdict:** the pending Route128 zero-mode deletion survives this independent integrator/adversarial audit, and when joined to the hostile-certified G301/Route125 off-zero theorem it does make Route125 a **complete transformed smooth-box theorem throughout the strict Bettin–Chandee polygon**. No hidden “zero + off-zero still misses a term” gap was found.

The first surviving Route125 obstruction is now the published-BC off-zero frontier, especially the large-`M`/short-`f` side at `A\asymp N^{1/2}` beginning at `M=N^{10/19+o(1)}`.

**Goldbach remains OPEN.**
