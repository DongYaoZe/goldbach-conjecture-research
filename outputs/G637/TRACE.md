# G637 TRACE — hostile functional/source audit of G629 integrated H4 projection and four-Mobius successor

Date: 2026-08-31
Durable child: `goldbach-g637-260831`
Logical MCP session: `s_8d6b089e364f78390b7cbeea`
Owned write scope: `outputs/G637` only.

## 0. Verdict preview

**REPAIR.**

The central new G629/Route294 component survives hostile audit: with the actual m-dependent ratio-Fourier kernel and the maintained primitive balanced Type-II support, the full-line `h_tau(1)` analytic face samples the forbidden primitive divisor point and vanishes; Route278 then makes its punctured middle-band contribution arbitrary-log small with `J=J(A), D=D(A)`.

Three parent-facing repairs are required:

1. `h_tau(1)` is **not coefficientwise the literal E=1 summand** of the primitive projector. Its coefficient is `Lambda(m)`, while the literal E=1 summand has coefficient `log m`. What is literal is the Fourier sampling point: `z=log m` corresponds to the primitive residual factor `E_prim=1`. Before the Route261 gcd collapse this maps to the original H4 factor `E_phys=g`, not generally `1`.
2. G629 re-promotes the second target-gcd `d/e` Type-I gate using bare Mobius BV. This is superseded by hostile-certified Route287/G619: the exact descendant carries `1_(n2,c)=1`, and the cited Murty--Vatwani/Siebert--Wolke corollary does not provide the needed target-uniform theorem. The `d/e` gate is conditional, not an unconditional restriction on the four-Mobius survivor.
3. The four-Mobius mean-square target is structurally correct for a fixed `(d,e)` state, but its theorem-facing version must use the exact post-descent physical product `m_t=de k2 E1(t)`, retain every target-sieve/gcd/localizer selector, and pay the punctured-band length `L^D` explicitly in the requested logarithmic exponent. It must be posed on the unconditional Route287 survivor `de<Y^eta`, unless a new target-sieved BV theorem is supplied.

The exact Fourier/Parseval conventions, the physical support zero, the continuous-large-sieve critical scale, and the four-Mobius sign structure otherwise PASS.

Goldbach remains **OPEN**.

---

## 1. Protocol and provenance

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G637.md`;
- `outputs/G629/RESULT.md` and `TRACE.md`;
- Route294;
- hostile-certified Route278;
- hostile-certified Route261 and blind G586 localizer audit;
- hostile G609 Fourier/mixed-seminorm audit;
- hostile-certified Route287 and G619 source repair;
- G629 task/checker for scope comparison.

Key hashes:

- task G637: `4d993f40485815a844b682bd93a3a1500164b399dee63294f3e094f618a52efa`;
- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- G629 RESULT: `e7a0124c961d643b118e3a750a19b4ffc16b3ec90331c7e2f80b480ff243dafe`;
- G629 TRACE: `e64cdade5ba0e9acd7e6f1f9d3e2e56e3d483ee1a191be74a9c43d456e0735ad`;
- Route294: `fd1b7d3dc8c66d5f5657c53649af486be6a3328f9da36aef144b442e0ef2f893`;
- Route278: `38e4d89bea102da4ed496c7a4a9b89406ee570a193298c2a1eb09937998b312a`;
- G586 RESULT: `ef0ca489b67e89cd057f4a2b559acfae4fe5aae5627fa53bc0c2a42c84df58b6`;
- G609 RESULT: `40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364`;
- G619 RESULT: `3d4ac2fff7a1a21e1fdbac6501ee77a0703079526ca140e4e468207510d5ac67`.

Primary positive sources re-read directly from cached primary files:

1. M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, Proposition 3, PDF SHA-256
   `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.
   The printed proposition is the maximal bare-Mobius BV theorem through root-minus-log, with maxima over all residue classes and endpoints.
2. Ethan S. Lee and Nicol Leong, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, cached primary TeX SHA-256
   `bf18cb21624b66aa2bf55d1fa9950f1645fff7a05abe414b3b6f6b0e3beb5ca4`.
   The source contains explicit `M(x)<<x exp(-c sqrt(log x))` / Korobov--Vinogradov-strength forms and reciprocal-zeta bounds used in the maintained centering ancestry.
3. Siebert--Wolke 1971 original p.328 scan is preserved at SHA-256
   `b814b2a9bf385a45635133ba9b719282d3214776da958a103175e3c4f37f409e`;
   G619/G609 had already inspected the printed corollary directly. G637 independently checked the identical published Proposition 3 statement in Murty--Vatwani and does not extend it beyond bare Mobius.

No withdrawn/corrected theorem is used positively by the new G637 argument. Fourier inversion, Parseval, the coherent-frequency lower witness, and the four-Mobius expansion are proved directly and need no external theorem.

No Lean/lake. No push.

---

## 2. Exact primitive ratio-Fourier normalization: PASS

Work first in the Route261 **primitive residual factor coordinate**. Let

\[
m=kE>0,\qquad z=\log(k/E),
\]

where here `E` denotes the primitive residual factor after the first H4 gcd collapse. The actual rescaled physical factor cell is encoded by an m-dependent profile `F_m(z)`.

Use exactly the G609/G629 convention

\[
\boxed{
\widehat F_m(\tau)
=\frac1{2\pi}\int_{\mathbb R}F_m(z)e^{-i\tau z}\,dz,
\qquad
F_m(z)=\int_{\mathbb R}\widehat F_m(\tau)e^{i\tau z}\,d\tau.
}
\tag{T2.1}
\]

The primitive twisted projector is

\[
\mathcal P_1^{(\tau)}(m)
=\sum_{kE=m}\mu(E)\log k\,(k/E)^{i\tau}.
\tag{T2.2}
\]

Define

\[
\Lambda_\tau(a)=\Lambda(a)a^{i\tau},
\]

\[
h_\tau(b)=b^{i\tau}\sum_{r|b}\mu(r)r^{-2i\tau}.
\tag{T2.3}
\]

Then exactly

\[
\boxed{\mathcal P_1^{(\tau)}=\Lambda_\tau*h_\tau.}
\tag{T2.4}
\]

Indeed

\[
(\Lambda_\tau*h_\tau)(m)
=\sum_{ab=m}\Lambda(a)\sum_{r|b}\mu(r)(m/r^2)^{i\tau}.
\]

Because the divisor sum is finite, integrate termwise using (T2.1):

\[
\begin{aligned}
\int_{\mathbb R}\widehat F_m(\tau)\mathcal P_1^{(\tau)}(m)d\tau
&=\sum_{ab=m}\Lambda(a)\sum_{r|b}\mu(r)
F_m\!\left(\log\frac m{r^2}\right)\\
&=\sum_{r|m}\mu(r)F_m\!\left(\log\frac m{r^2}\right)
\sum_{a|m/r}\Lambda(a)\\
&=\boxed{
\sum_{r|m}\mu(r)\log\frac mr
F_m\!\left(\log\frac m{r^2}\right).
}
\end{aligned}
\tag{T2.5}
\]

There is no missing `2pi`: the `1/(2pi)` is entirely in the forward transform. Putting

\[
E=r,\qquad k=m/r
\]

turns (T2.5) into the original localized primitive divisor sum because

\[
\log(m/r)=\log k,
\qquad
\log(m/r^2)=\log(k/E).
\]

This is an exact identity with the **actual m-dependent kernel**. No replacement of `F_m` by a representative kernel is legal or needed.

**Verdict:** PASS / `proved_lemma`.

`CHECKER.py` independently rechecks the coefficient reindex in 970 divisor samples.

---

## 3. What `h_tau(1)` actually means: wording REPAIR

The `b=1` term in (T2.4) is

\[
\boxed{\Lambda(m)m^{i\tau}.}
\tag{T3.1}
\]

Its full-line integrated contribution is

\[
\boxed{
\Lambda(m)\int\widehat F_m(\tau)m^{i\tau}d\tau
=\Lambda(m)F_m(\log m).
}
\tag{T3.2}
\]

At the sampling point `z=log m`, the inverse factor coordinates give

\[
k=\sqrt m e^{z/2}=m,
\qquad
E=\sqrt m e^{-z/2}=1.
\tag{T3.3}
\]

So the **sampling point** is literally the primitive residual factor point

\[
\boxed{E_{\rm prim}=1,\quad k=m.}
\tag{T3.4}
\]

However, the analytic `h_tau(1)` face is **not coefficientwise the literal E=1 summand** of (T2.2). The literal E=1 summand is

\[
\boxed{(\log m)m^{i\tau},}
\tag{T3.5}
\]

while (T3.1) has coefficient `Lambda(m)`. These differ for every composite nonprime m and even for prime powers `p^j`, `j>1` (`Lambda(p^j)=log p` whereas `log(p^j)=j log p`). The remaining h-faces supply the difference when the convolution is recombined.

This distinction matters for theorem wording but **not** for the support deletion: both (T3.1) and (T3.5) are evaluated at the same physical ratio point `z=log m`, and the hard cell kills that point.

There is a second coordinate guardrail. Route261/G586 starts from an original q-level factor `E_phys` and writes on surviving support

\[
E_{\rm phys}=gE_{\rm prim},
\qquad g=(Bu,C).
\tag{T3.6}
\]

Therefore

\[
E_{\rm prim}=1
\quad\Longleftrightarrow\quad
E_{\rm phys}=g,
\tag{T3.7}
\]

not generally `E_phys=1`.

Accordingly Route294/G629 should say:

> the integrated `h_tau(1)` face samples the primitive residual factor boundary `E_prim=1`; after undoing the Route261 collapse this is the original H4 factor state `E_phys=g`.

It should **not** call the h-face itself the literal E=1 summand, nor call the pre-collapse physical factor necessarily `1`.

**Verdict:** theorem wording REPAIR; support mechanism survives.

`CHECKER.py` gives composite coefficient witnesses `m=6,10,12,14,15,...` and verifies `E_prim=1 -> E_phys=g` on finite examples.

---

## 4. The maintained balanced primitive cell excludes E_prim=1: PASS

The hostile-certified Route261/G586 localizer statement is exact. After primitive collapse, a joint factor/ratio localizer has the form

\[
W\!\left(
\frac{k}{K},
\frac{E_{\rm prim}}{E_0/g},
\frac{k/E_{\rm prim}}{gR}
\right),
\tag{T4.1}
\]

with compact support in positive normalized coordinates and controlled normalized derivatives. The scale map

\[
E_{\rm phys}=gE_{\rm prim},
\qquad E_{0,\rm prim}=E_{0,\rm phys}/g
\tag{T4.2}
\]

is a literal bijection; G586 explicitly proves that there is no endpoint collar or smoothing error. If `E_prim=1` is supported, it must remain.

The maintained **balanced primitive Type-II** block, however, is defined only after the source-legal first primitive Type-I deletion and has

\[
\boxed{
E_{\rm prim}\asymp E_{0,\rm prim},
\qquad
E_{0,\rm prim}>Y^{1/2}L^{-B}\to\infty
}
\tag{T4.3}
\]

on the macroscopic H4 bulk. Because the normalized E-support is a compact subset of `(0,infinity)`, there is a fixed support constant `c_W>0` with

\[
E_{\rm prim}\ge c_W E_{0,\rm prim}>1
\]

for all sufficiently large targets on this cell.

Hence the sample (T3.4) is absent **exactly**:

\[
\boxed{F_m(\log m)=0.}
\tag{T4.4}
\]

Therefore

\[
\boxed{
\text{full-line integrated }h_\tau(1)\text{ analytic face}=0
}
\tag{T4.5}
\]

on the maintained balanced primitive Type-II block.

This does not hold on boundary/Type-I cells that allow `E_prim=1`; those remain outside Route294's scope.

**Verdict:** PASS / exact support geometry.

---

## 5. Full line to punctured band: PASS only with Route278 quantifiers

Let

\[
\delta=L^{-J},
\qquad T=L^D,
\]

and let

\[
I_{J,D}:=\{\tau:\delta\le|\tau|\le T\}.
\]

Since the full integral (T3.2) is zero on the hard cell,

\[
\int_{I_{J,D}}
\widehat F_m(\tau)\Lambda(m)m^{i\tau}d\tau
= -\int_{|\tau|<\delta}(\cdots)d\tau
  -\int_{|\tau|>T}(\cdots)d\tau.
\tag{T5.1}
\]

For the actual mixed localizer class G609 supplies fixed exponents

\[
|\widehat F_m(\tau)|\ll L^{C_0},
\qquad
|\widehat F_m(\tau)|\ll_R L^{C_R}(1+|\tau|)^{-R}.
\tag{T5.2}
\]

Let `C_out` denote the already-certified fixed logarithmic outer/tensor/one-count budget. Since `Lambda(m)<=L`, the complete physical h-face obeys

\[
S_{\rm cen}
\ll XY L^{C_0+C_{\rm out}+1-J},
\tag{T5.3}
\]

and for fixed `R>=2`,

\[
S_{\rm tail}
\ll_R XY L^{C_R+C_{\rm out}+1-D(R-1)}.
\tag{T5.4}
\]

Thus, given final requested `A`, it is enough to choose fixed exponents after `A` and the legal localizer class are fixed, e.g.

\[
J>A+C_0+C_{\rm out}+3,
\tag{T5.5}
\]

\[
D(R-1)>A+C_R+C_{\rm out}+3.
\tag{T5.6}
\]

Then

\[
\boxed{
S_{h_\tau(1),\ I_{J(A),D(A)}}
=O_A(XY L^{-A}).
}
\tag{T5.7}
\]

This is exactly the quantifier discipline of hostile-certified Route278/G609:

- one fixed finite J does **not** give every A;
- D may also depend on A and the fixed seminorm budget;
- no unspecified `N^{o(1)}` restoration factor may be absorbed into a fixed log choice;
- the actual `m`-dependent kernel stays inside the physical sum.

G629's mechanism is correct provided its phrase “choose fixed J,D with spare logs” is read in this quantified sense. Route294 should state `J=J(A), D=D(A)` explicitly.

**Verdict:** PASS after explicit quantifier wording.

---

## 6. G629's second target-gcd Type-I source claim is superseded: REPAIR

After the primitive balanced packet, G629 performs the two-stage target-gcd descent

\[
kE+an=c,
\qquad(a,c)=1,
\]

\[
d=(E,c),\qquad e=(k,c/d),
\]

\[
E=dE_1,\quad k=ek_2,\quad n=de n_2,\quad c=de c_2,
\]

\[
\boxed{k_2E_1+an_2=c_2.}
\tag{T6.1}
\]

The exact sign/phase transport is correct:

\[
\boxed{
\mu(E)\mu(n)(k/E)^{i\tau}
=
\mu(e)\mu(E_1)\mu(n_2)
(e/d)^{i\tau}(k_2/E_1)^{i\tau}.
}
\tag{T6.2}
\]

G629 then reuses Murty--Vatwani Proposition 3 to declare an unconditional re-entry when

\[
\frac{E_0}{d}
\le
\left(\frac{Y}{de}\right)^{1/2}L^{-B},
\tag{T6.3}
\]

equivalently, schematically,

\[
\frac d e
\gtrsim
\frac{E_0^2}{Y}L^{2B}.
\tag{T6.4}
\]

The **algebraic threshold is correct**, but the positive source attachment is not.

Hostile-certified G619/Route287 proves that every exact descendant also satisfies

\[
\boxed{(n_2,c)=1.}
\tag{T6.5}
\]

Thus the exact progression is

\[
\sum_{n_2\equiv c_2\bar a\;(E_1)
      \atop (n_2,c)=1}
\mu(n_2)W(n_2),
\tag{T6.6}
\]

not a bare Mobius progression. Murty--Vatwani Proposition 3, re-read directly by G637, states the maximal theorem for bare `mu(n)` only. It does not supply uniformity in the growing target-sieved family

\[
\mu(n)1_{(n,c)=1}.
\]

Consequently the current unconditional Route287 survivor is only

\[
\boxed{de<Y^\eta}
\tag{T6.7}
\]

for arbitrary fixed `eta>0`, together with all exact gcd/squarefree/target selectors. The further `d/e` restriction is **conditional** on a new target-uniform target-sieved Mobius BV theorem.

This source repair does **not** damage Sections 2--5: the integrated h-face zero is proved on the primitive balanced block before this second target-gcd BV re-entry is invoked.

But it **does** enlarge the honest domain of the remaining four-Mobius theorem relative to G629 equation (1.8).

**Verdict:** G629 Section 1.1 / its hard-state restriction needs substantive REPAIR.

---

## 7. Exact Plancherel normalization: PASS with a notation repair

Fix an unconditional target-gcd state `(d,e)` and `k_2`. The descended affine fiber is

\[
E_t=E_*+at,
\qquad
n_t=n_*-k_2t,
\tag{T7.1}
\]

with length

\[
H\asymp \frac{Y}{dK}.
\tag{T7.2}
\]

The exact physical primitive product and ratio **before suppressing the fixed `(d,e)` phase** are

\[
\boxed{
m_t=de\,k_2E_t,
\qquad
z_t^{\rm phys}=\log(e/d)+\log(k_2/E_t).
}
\tag{T7.3}
\]

The fixed state phase `exp(i tau log(e/d))` has modulus one and may be dropped inside a tau mean square. Define

\[
z_t:=\log(k_2/E_t)
\tag{T7.4}
\]

and absorb every tau-independent physical smooth/log weight into `alpha_t`. The exact ratio-Fourier block is then

\[
\boxed{
A_{d,e,k_2}(\tau)
=\sum_t\alpha_t\,
\widehat F_{m_t}(\tau)e^{i\tau z_t},
}
\tag{T7.5}
\]

where `F_{m_t}` is the actual inherited physical profile after the exact scale relabelings. If any later preprocessing introduces an additional tau-dependent smooth multiplier, that multiplier must be retained inside the kernel; it may not be hidden in a tau-independent `alpha_t`.

With

\[
G_{d,e,k_2}(x)
:=\sum_t\alpha_tF_{m_t}(x+z_t),
\tag{T7.6}
\]

(T2.1) gives

\[
\widehat G_{d,e,k_2}(\tau)=A_{d,e,k_2}(\tau).
\]

Parseval under the same normalization is exactly

\[
\boxed{
\int_{\mathbb R}|A_{d,e,k_2}(\tau)|^2d\tau
=\frac1{2\pi}
\int_{\mathbb R}|G_{d,e,k_2}(x)|^2dx.
}
\tag{T7.7}
\]

The cross kernel is

\[
\boxed{
\int_{\mathbb R}
\widehat F_{m_t}(\tau)
\overline{\widehat F_{m_s}(\tau)}
 e^{i\tau(z_t-z_s)}d\tau
=
\frac1{2\pi}\int
F_{m_t}(x)
\overline{F_{m_s}(x-(z_t-z_s))}dx.
}
\tag{T7.8}
\]

G629's `1/(2pi)` and sign convention are correct. Its notation should simply define `m_t` explicitly as in (T7.3) after the `(d,e)` descent rather than leaving the fixed physical rescaling implicit.

`CHECKER.py` numerically verifies (T7.7) for nonidentical Gaussian `F_{m_t}` profiles with relative error below `4e-18`.

**Verdict:** PASS with parent notation repair.

---

## 8. Ratio spacing and generic continuous large-sieve criticality: PASS

On a dyadic descended fiber `E_t\asymp E'=E_0/d`,

\[
H\asymp E'/a,
\]

and for any admissible `r`,

\[
|z_{t+r}-z_t|
=\left|\log\left(1+\frac{ar}{E_t}\right)\right|
\asymp \frac{|r|}{H}
\tag{T8.1}
\]

with fixed dyadic constants. Thus the minimal frequency spacing is `asymp 1/H`.

The elementary expansion gives

\[
\int_{-T}^{T}\left|\sum_tb_te^{i\tau z_t}\right|^2d\tau
\ll
(T+H\log(2H))\sum_t|b_t|^2,
\tag{T8.2}
\]

and the sharp continuous large sieve can at best replace `H log H` by `H` at this spacing. Since on the hard macroscopic fiber

\[
H\gg L^{D(A)},
\]

this remains

\[
\asymp H\sum|b_t|^2.
\tag{T8.3}
\]

For `H` unit coefficients, this is `H^2`.

G637 adds an elementary lower witness showing the `H` term is not merely an artifact of the upper bound. Take `b_t=1`. All `z_t` lie in an O(1) dyadic ratio interval. For a fixed small interval

\[
0.01\le\tau\le0.08,
\]

which lies inside the punctured band for all sufficiently large N, the phases remain uniformly coherent, so

\[
\left|\sum_t e^{i\tau z_t}\right|\gg H
\]

throughout that interval and hence

\[
\int_{0.01}^{0.08}
\left|\sum_t e^{i\tau z_t}\right|^2d\tau
\gg H^2.
\tag{T8.4}
\]

`CHECKER.py` gives normalized ratio `0.999905` in a finite model.

Therefore **no coefficient-uniform positive continuous-large-sieve argument can generate the missing logarithmic saving from tau geometry alone**. This is not a lower bound for the true signed Mobius coefficients.

**Verdict:** PASS / method no-go strengthened.

---

## 9. Exact four-Mobius mean-square expansion: PASS after restoring selectors

In the exact descended packet, before any positive norm,

\[
\mu(E)\mu(n)
=\mu(e)\mu(E_t)\mu(n_t).
\tag{T9.1}
\]

The stage-one `mu(d)` signs have canceled as `mu(d)^2=1`; they do not exist for later use. For fixed `(d,e)`, `mu(e)` is a fixed outer sign. Once the tau/k mean square is taken it is squared away and must not be reused.

Expanding (T7.5) over the punctured interval `I=I_{J,D}` gives exactly

\[
\boxed{
\sum_r\sum_t
\mu(E_t)\mu(E_{t+r})
\mu(n_t)\mu(n_{t+r})
\,\mathcal K_{d,e,k_2,t,r},
}
\tag{T9.2}
\]

where

\[
E_{t+r}=E_t+ar,
\qquad
n_{t+r}=n_t-k_2r,
\tag{T9.3}
\]

and the exact kernel contains

\[
\int_I
\widehat F_{m_t}(\tau)
\overline{\widehat F_{m_{t+r}}(\tau)}
 e^{i\tau(z_t-z_{t+r})}d\tau
\tag{T9.4}
\]

multiplied by the inherited physical log/smooth factors.

The summation domain/kernel must retain all exact selectors, in particular

\[
(de,E_tn_t)=1,
\qquad
(E_t,c_2)=(k_2,c_2)=(a,c_2)=(a,k_2)=1,
\tag{T9.5}
\]

and the hostile G619 consequence

\[
\boxed{(n_t,c)=1.}
\tag{T9.6}
\]

Thus the honest successor is a **selected linked four-Mobius affine mean square**, not a free rectangular four-point Chowla average.

The `r=0` diagonal has total scale

\[
\sum_{k_2\asymp K/e}H
\asymp
\frac{Y}{de}
\tag{T9.7}
\]

up to fixed logarithmic weights.

**Verdict:** sign structure PASS; selector ledger must be made explicit.

---

## 10. Mean-square threshold: scale PASS, logarithmic quantifier REPAIR

For one `(d,e)` state the physical first-moment mass is

\[
\asymp \frac{Y}{de}.
\tag{T10.1}
\]

Let

\[
\mathfrak M_{d,e}
:=
\sum_{k_2\asymp K/e}
\int_I|A_{d,e,k_2}(\tau)|^2d\tau.
\]

Cauchy over `k_2` and the tau band gives

\[
|S_{d,e}|^2
\ll
\left(\frac Ke\right)L^D
\mathfrak M_{d,e}
\times L^{C_{\rm loc}},
\tag{T10.2}
\]

where `C_loc` is the fixed legal localizer/log budget not already built into A.

Hence to obtain

\[
|S_{d,e}|\ll_A\frac{Y}{de}L^{-A},
\]

a sufficient exact-scale target is

\[
\boxed{
\mathfrak M_{d,e}
\ll_A
\frac{Y^2}{d^2eK}
L^{-2A-D-C_{\rm loc}-C_{\rm spare}}.
}
\tag{T10.3}
\]

The power scale

\[
\boxed{Y^2/(d^2eK)}
\tag{T10.4}
\]

in G629 equation (7.3) is therefore correct. `CHECKER.py` verifies the algebra independently.

But G629 writes `L^{-2A-C}` with a “fixed spare C”. Since Route278 has `D=D(A)`, parent-safe wording must ensure that the spare exponent includes the actual integration-length and localizer losses **after D is chosen**. It cannot be interpreted as one universal C independent of every final A.

This is only a logarithmic quantifier repair, not a power-scale defect.

The diagonal (T9.7) is smaller than the natural mean-square scale (T10.4) by the factor

\[
\frac{Y^2/(d^2eK)}{Y/(de)}
=\frac{Y}{dK}
=H.
\tag{T10.5}
\]

Thus the diagonal is genuinely harmless; the missing cancellation is off-diagonal.

---

## 11. Restoration over target-gcd states and the correct unconditional theorem domain

A statewise first-moment estimate at natural reciprocal scale restores over squarefree coprime target-gcd assignments with only fixed logarithmic loss:

\[
\sum_{(d,e)}\frac1{de}
=\prod_{p|c}(1+2/p)
\ll(\log c)^2.
\tag{T11.1}
\]

So the rowwise mean-square theorem (T10.3) is a legitimate sufficient interface after increasing the requested logarithmic exponent by fixed spare logs. There is no need to pay a bare `tau(c)^2` against a logarithmic saving.

However, by Section 6, the **unconditional domain** is Route287's

\[
\boxed{de<Y^\eta}
\tag{T11.2}
\]

for arbitrary fixed `eta>0`, with no unconditional `d/e` deletion. Thus the repaired successor theorem is:

> For every final A and fixed legal H4 localizer complexity, choose Route278 exponents J(A), D(A). Uniformly for every maintained primitive balanced row, every exact target-gcd state with `de<Y^eta` and all selectors (T9.5)--(T9.6), prove (T10.3), or prove the corresponding fully restored signed aggregate before statewise Cauchy.

If a future target-uniform BV theorem for `mu(n)1_(n,c)=1` is proved, the domain may then be narrowed by the conditional `d/e` gate.

This is the exact four-Mobius successor supported by current certified ancestry.

---

## 12. Fixed adversarial target / no target averaging

All identities above are for one fixed H4 target `c` descended from the fixed adversarial even Goldbach target N. The four-Mobius kernel uses the linked determinant relation inherited from

\[
k_2E_t+an_t=c_2.
\]

No average over c, C, or N is introduced. Comparisons with generic Chowla/large-sieve mechanisms are no-go diagnostics only.

**Verdict:** PASS.

---

## 13. Final PASS / REPAIR / FAIL ledger

| Item | G637 verdict |
|---|---|
| Fourier convention `Fhat=(2pi)^-1 int F e^-itauz` | **PASS** |
| integrated convolution projection | **PASS / exact** |
| m-dependent physical kernel retained | **PASS**, but define post-descent `m_t=de k2E_t` explicitly |
| `h_tau(1)` coefficient equals literal E=1 summand | **FAIL as wording** (`Lambda(m)` vs `log m`) |
| h-face Fourier sampling point corresponds to primitive E=1 | **PASS** |
| primitive E=1 equals original pre-collapse physical E=1 | **NO; it maps to E_phys=g** |
| maintained balanced primitive cell excludes E_prim=1 | **PASS / exact support** |
| full integrated h-face zero on hard cell | **PASS** |
| punctured-band h-face arbitrary-log small | **PASS with J=J(A), D=D(A)** |
| G629 unconditional second `d/e` Type-I gate | **FAIL / superseded by Route287-G619** |
| target-gcd algebra/sign transport | **PASS** |
| full-line Plancherel 1/(2pi) factor | **PASS** |
| continuous large-sieve generic scale | **PASS / critical** |
| puncture itself gives generic positive-norm saving | **NO; coherent H^2 witness** |
| four-Mobius off-diagonal sign pattern | **PASS** |
| exact target-sieve/gcd selectors explicit in G629 display | **INCOMPLETE / REPAIR** |
| mean-square power scale `Y^2/(d^2 e K)` | **PASS** |
| mean-square log exponent pays `L^D` automatically with one universal C | **NO / REPAIR quantifier** |
| rowwise target restores over d,e | **PASS with reciprocal log^2 ledger** |
| current unconditional four-Mobius domain includes `d/e` restriction | **NO** |
| repaired four-Mobius successor on Route287 survivor | **OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

Categorical G637 verdict:

\[
\boxed{\textbf{REPAIR}.}
\]

The Route294 integrated h-face deletion itself should be retained after the wording/coordinate repair. G629's later unconditional target-gcd anatomy must be replaced by Route287, and the four-Mobius successor must be broadened accordingly.

---

## 14. Diagnostic checker

`outputs/G637/CHECKER.py` reports:

```text
PASS integrated projection coefficient reindex cases=970 maxerr=8.882e-16
PASS h_tau(1) is NOT literal E=1 coefficient; composite witnesses=[6, 10, 12, 14, 15]
PASS primitive E=1 maps to pre-collapse physical E=g examples=[(2, 1, 2), (3, 1, 3), (5, 1, 5)]
PASS target-sieved descendant selector gcd(n2,c)=1 cases=22195
PASS 2pi Parseval convention tau=0.026694296 physical=0.026694296 relerr=3.469e-18
PASS punctured coherent-frequency H^2 lower witness ratio=0.999905
PASS rowwise mean-square threshold algebra tests=9
ALL G637 DIAGNOSTIC CHECKS PASSED
```

Finite checks are diagnostic only; the mathematical claims above are proved algebraically or inherited from the named hostile-certified/source-audited inputs.
## 15. Freeze / completion ledger

- RESULT frozen read-only at: 2026-08-31T17:30:23+08:00
- RESULT SHA-256: `7e0f3d2f52725c07ddd2c2a3494ab8e7fa4dbea2929a20965555ffb245e3d223`
- RESULT.sha256 written with the same hash.
- Final diagnostic checker: PASS.
- Strict UTF-8 validation: PASS.
- git diff --check on owned path: PASS.
- conservative secret scan on G637-owned files: PASS (0 matches).
- pre-freeze path/reparse audit: PASS.
