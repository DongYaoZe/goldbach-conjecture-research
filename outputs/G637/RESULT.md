# G637 RESULT — REPAIR: Route294 integrated h_tau(1) deletion survives, but G629's coordinate wording and second BV survivor must be corrected

Date: 2026-08-31  
Durable child: `goldbach-g637-260831`  
Logical session: `s_8d6b089e364f78390b7cbeea`

## Verdict

\[
\boxed{\textbf{REPAIR}}
\]

The central G629/Route294 component is valid: with the **actual m-dependent ratio-Fourier kernel** and the maintained primitive balanced Type-II localizer, the full-line analytic `h_tau(1)` face samples the forbidden primitive factor point and vanishes exactly; hostile-certified Route278/G609 then makes its punctured-middle contribution arbitrary-logarithmically small after choosing the truncation exponents with the correct quantifiers.

This positive component should be retained.

However three theorem-facing repairs are required before promotion:

1. `h_tau(1)` is **not coefficientwise the literal `E=1` summand** of the primitive projector. The `h_tau(1)` coefficient is `Lambda(m)`, while the literal residual-`E=1` summand has coefficient `log m`. What is literal is the Fourier sampling point: `z=log m` corresponds to the **primitive residual factor** `E_prim=1`. Undoing the Route261 collapse maps this to the original physical factor `E_phys=g`, where `g=(Bu,C)`, not generally to physical `E=1`.
2. G629's later unconditional second target-gcd `d/e` Type-I deletion is **not source-legal**. Hostile-certified Route287/G619 proves that the exact descended Mobius variable carries the selector `(n_2,c)=1`; Murty--Vatwani Proposition 3 / Siebert--Wolke Corollary 1 control bare `mu(n)` and do not state the required target-uniform theorem for `mu(n)1_(n,c)=1`. The `d/e` square-root gate is therefore conditional.
3. The linked four-Mobius mean-square successor is structurally correct, but its parent-safe form must retain the exact target-sieve/gcd/localizer selectors, define the post-descent physical product in the Fourier kernel explicitly, and pay the `L^{D(A)}` tau-band length in the logarithmic exponent. Its present unconditional domain is Route287's `de<Y^eta`, not G629's stronger `d/e`-restricted domain.

The Fourier/Parseval `2pi` conventions, the balanced-cell support zero, the continuous-large-sieve critical scale, the four-Mobius sign pattern, and the mean-square **power scale** all pass hostile audit.

No whole-H4 deletion is proved. Goldbach remains **OPEN**.

---

## 1. Exact integrated projection identity — PASS

Work in the Route261 primitive residual factor coordinate:

\[
m=kE>0,\qquad z=\log(k/E).
\]

Let `F_m(z)` be the actual smooth factor-cell profile, retaining its dependence on the physical product `m`. Use the hostile-certified normalization

\[
\boxed{
\widehat F_m(\tau)
=\frac1{2\pi}\int_{\mathbb R}F_m(z)e^{-i\tau z}\,dz,
\qquad
F_m(z)=\int_{\mathbb R}\widehat F_m(\tau)e^{i\tau z}\,d\tau.
}
\tag{637.1}
\]

The primitive ratio-twisted projector is

\[
\mathcal P_1^{(\tau)}(m)
=\sum_{kE=m}\mu(E)\log k\,(k/E)^{i\tau}.
\tag{637.2}
\]

With

\[
\Lambda_\tau(a)=\Lambda(a)a^{i\tau},
\qquad
h_\tau(b)=b^{i\tau}\sum_{r\mid b}\mu(r)r^{-2i\tau},
\]

one has exactly

\[
\boxed{\mathcal P_1^{(\tau)}=\Lambda_\tau*h_\tau.}
\tag{637.3}
\]

Expanding and applying Fourier inversion term by term gives

\[
\begin{aligned}
\int_{\mathbb R}\widehat F_m(\tau)\mathcal P_1^{(\tau)}(m)d\tau
&=\sum_{ab=m}\Lambda(a)\sum_{r\mid b}\mu(r)
F_m\!\left(\log\frac{m}{r^2}\right)\\
&=\sum_{r\mid m}\mu(r)
F_m\!\left(\log\frac{m}{r^2}\right)
\sum_{a\mid m/r}\Lambda(a)\\
&=\boxed{
\sum_{r\mid m}\mu(r)\log\frac mr
F_m\!\left(\log\frac{m}{r^2}\right).
}
\end{aligned}
\tag{637.4}
\]

The last step uses only

\[
\sum_{a\mid q}\Lambda(a)=\log q.
\]

Putting

\[
E=r,\qquad k=m/r
\]

recovers the original primitive physical divisor sum exactly:

\[
\log(m/r)=\log k,
\qquad
\log(m/r^2)=\log(k/E).
\]

There is no missing `2pi`: the factor `1/(2pi)` sits in the forward transform (637.1), so the inverse integral carries none.

**Classification:** `proved_lemma / PASS`.

---

## 2. `h_tau(1)` samples E_prim=1, but is not the literal E=1 coefficient

The `b=1` face of (637.3) is

\[
\boxed{\Lambda(m)m^{i\tau}.}
\tag{637.5}
\]

Its full-line integrated contribution is

\[
\boxed{
\Lambda(m)\int_{\mathbb R}\widehat F_m(\tau)m^{i\tau}d\tau
=\Lambda(m)F_m(\log m).
}
\tag{637.6}
\]

At the sample point

\[
z=\log m,
\]

the inverse factor coordinates

\[
k=\sqrt m\,e^{z/2},
\qquad
E=\sqrt m\,e^{-z/2}
\]

give

\[
\boxed{E_{\rm prim}=1,\qquad k=m.}
\tag{637.7}
\]

This geometric correspondence is exact.

But the literal `E_prim=1` term of the projector (637.2) is

\[
\boxed{(\log m)m^{i\tau},}
\tag{637.8}
\]

not (637.5). Thus the analytic `h_tau(1)` face and the literal `E=1` divisor summand are not coefficientwise identical. For example, if `m=6`, then `Lambda(6)=0` while `log 6>0`; for `m=p^j`, `j>1`, one has `Lambda(m)=log p` but `log m=j log p`.

The other `h`-faces supply the difference when the convolution is recombined. What Route294 may state literally is therefore:

> **the full-line `h_tau(1)` analytic face is Fourier-sampled at the primitive factor coordinate corresponding to `E_prim=1`.**

There is a second coordinate distinction. Route261/G586 has

\[
\boxed{E_{\rm phys}=gE_{\rm prim},\qquad g=(Bu,C).}
\tag{637.9}
\]

Hence

\[
E_{\rm prim}=1
\iff
E_{\rm phys}=g,
\tag{637.10}
\]

not generally physical `E=1`.

**Classification:** G629/Route294 literal wording `REPAIR`; the support mechanism below survives unchanged.

---

## 3. The maintained balanced primitive cell excludes E_prim=1 — PASS

G586 hostile-certifies the exact localizer transport under the primitive collapse. A physical joint factor/ratio localizer becomes

\[
W\!\left(
\frac{k}{K},
\frac{E_{\rm prim}}{E_{0,\rm phys}/g},
\frac{k/E_{\rm prim}}{gR}
\right),
\tag{637.11}
\]

with compact support in positive normalized variables and the same normalized smooth seminorm class. The map `E_phys=gE_prim` is a literal bijection: there is no endpoint collar or smoothing error.

The maintained hard **primitive balanced Type-II** block is reached only after the first source-legal primitive Mobius Type-I deletion and satisfies

\[
\boxed{
E_{\rm prim}\asymp E_{0,\rm prim},
\qquad
E_{0,\rm prim}>Y^{1/2}(\log N)^{-B}\to\infty.
}
\tag{637.12}
\]

Because the normalized `E`-support is compact away from zero, for all sufficiently large targets it is separated from `E_prim=1`. Consequently

\[
\boxed{F_m(\log m)=0}
\tag{637.13}
\]

exactly on this maintained block, and therefore

\[
\boxed{
\text{full-line integrated }h_\tau(1)\text{ face}=0.
}
\tag{637.14}
\]

No Mobius sign is used in this deletion; it is pure support geometry.

Boundary/Type-I cells that can support `E_prim=1` are outside this statement.

**Classification:** `proved component / PASS`.

---

## 4. Punctured-band deletion — PASS with Route278 quantifiers

Put

\[
L=\log N,
\qquad
\delta=L^{-J},
\qquad
T=L^D.
\]

Since the full integral in (637.6) vanishes on the hard cell, its punctured middle part is minus the central and tail pieces.

The hostile G609 mixed-seminorm audit supplies, for the actual m-dependent kernel,

\[
|\widehat F_m(\tau)|\ll L^{C_0},
\tag{637.15}
\]

and for every fixed `R>=2`,

\[
|\widehat F_m(\tau)|
\ll_R L^{C_R}(1+|\tau|)^{-R}.
\tag{637.16}
\]

Let `C_out` contain the fixed logarithmic one-count/tensor/localizer restoration budget. Since `Lambda(m)<=L`,

\[
S_{\rm cen}
\ll XY L^{C_0+C_{\rm out}+1-J},
\tag{637.17}
\]

and

\[
S_{\rm tail}
\ll_R XY L^{C_R+C_{\rm out}+1-D(R-1)}.
\tag{637.18}
\]

Thus for every requested `A>0`, choose fixed exponents **after** `A` and the legal localizer class are fixed, for example

\[
J>A+C_0+C_{\rm out}+3,
\tag{637.19}
\]

\[
D(R-1)>A+C_R+C_{\rm out}+3.
\tag{637.20}
\]

Then

\[
\boxed{
S_{h_\tau(1),\,L^{-J(A)}\le|\tau|\le L^{D(A)}}
=O_A(XY L^{-A}).
}
\tag{637.21}
\]

This is exactly the parent-safe Route278 quantifier structure. In particular:

- one fixed finite `J` does not give arbitrary `A`;
- `D` may depend on `A` and the fixed seminorm budget;
- an unspecified `N^{o(1)}` factor may not be hidden inside a fixed logarithmic choice;
- the actual `m`-dependent kernel is never replaced by an `m`-independent representative.

**Classification:** `proved component / PASS after explicit quantifier wording`.

---

## 5. G629's second d/e Type-I gate is not presently unconditional

G629 next uses the two-stage target-gcd descent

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

which gives exactly

\[
\boxed{k_2E_1+an_2=c_2.}
\tag{637.22}
\]

The physical sign and ratio phase transport correctly:

\[
\boxed{
\mu(E)\mu(n)(k/E)^{i\tau}
=\mu(e)\mu(E_1)\mu(n_2)
(e/d)^{i\tau}(k_2/E_1)^{i\tau}.
}
\tag{637.23}
\]

The algebraic root-minus-log threshold is

\[
\frac{E_0}{d}
\le
\left(\frac{Y}{de}\right)^{1/2}L^{-B},
\tag{637.24}
\]

or schematically

\[
\frac d e
\gtrsim
\frac{E_0^2}{Y}L^{2B}.
\tag{637.25}
\]

This exponent arithmetic is correct.

But hostile-certified G619/Route287 proves an additional exact selector:

\[
\boxed{(n_2,c)=1.}
\tag{637.26}
\]

The actual progression presented to any Mobius-BV theorem is therefore

\[
\sum_{\substack{n_2\equiv c_2\bar a\pmod{E_1}\\(n_2,c)=1}}
\mu(n_2)W(n_2).
\tag{637.27}
\]

G637 re-read Murty--Vatwani Proposition 3 directly. The printed theorem controls

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{r\pmod q}\max_{y\le x}
\left|
\sum_{n\le y\atop n\equiv r\pmod q}\mu(n)
\right|
\ll_A x(\log x)^{-A},
\tag{637.28}
\]

with maxima over all residue classes and endpoints. It does **not** state a target-uniform analogue for the growing family

\[
\mu(n)1_{(n,c)=1}.
\]

Therefore (637.25) is only a **conditional interface** pending a new target-sieved Mobius BV theorem.

The unconditional Route287 reduction deletes only the power-large target gcd:

\[
\boxed{de\ge Y^\eta}
\]

for every fixed `eta>0`. Thus the unconditional hard survivor may impose

\[
\boxed{de<Y^\eta}
\tag{637.29}
\]

but not the additional G629 `d/e` restriction.

This source repair does not affect Sections 1--4, because the integrated `h_tau(1)` zero is established on the primitive balanced block before this second BV attachment.

**Classification:** target-gcd algebra `PASS`; G629 unconditional second Type-I source attachment `FAIL / REPAIR to conditional`.

---

## 6. Tau-Plancherel normalization — PASS with one notation repair

Fix one unconditional target-gcd state `(d,e)` and `k_2`. Every solution of (637.22) in one cell is

\[
E_t=E_*+at,
\qquad
n_t=n_*-k_2t,
\tag{637.30}
\]

with fiber length

\[
H\asymp \frac{Y}{dK}.
\tag{637.31}
\]

After the `(d,e)` descent the exact primitive physical product and ratio are

\[
\boxed{
m_t=de\,k_2E_t,
\qquad
z_t^{\rm phys}=\log(e/d)+\log(k_2/E_t).
}
\tag{637.32}
\]

The fixed state phase `e^{i\tau\log(e/d)}` has modulus one and disappears inside a tau mean square. Put

\[
z_t=\log(k_2/E_t).
\]

With every tau-independent physical smooth/log coefficient retained in `alpha_t`, the exact Fourier block is

\[
\boxed{
A_{d,e,k_2}(\tau)
=\sum_t
\alpha_t\widehat F_{m_t}(\tau)e^{i\tau z_t}.
}
\tag{637.33}
\]

If a later transformation introduces an additional tau-dependent amplitude, it must remain inside the kernel and cannot be hidden in a tau-independent `alpha_t`.

Define

\[
G_{d,e,k_2}(x)
:=\sum_t\alpha_tF_{m_t}(x+z_t).
\tag{637.34}
\]

Then under (637.1), `A` is exactly the Fourier transform of `G`, and Parseval gives

\[
\boxed{
\int_{\mathbb R}|A_{d,e,k_2}(\tau)|^2d\tau
=\frac1{2\pi}\int_{\mathbb R}|G_{d,e,k_2}(x)|^2dx.
}
\tag{637.35}
\]

Equivalently,

\[
\boxed{
\int
\widehat F_{m_t}(\tau)
\overline{\widehat F_{m_s}(\tau)}
 e^{i\tau(z_t-z_s)}d\tau
=\frac1{2\pi}\int
F_{m_t}(x)
\overline{F_{m_s}(x-(z_t-z_s))}dx.
}
\tag{637.36}
\]

Thus G629's `2pi` and sign conventions are correct. The only notation repair is to make the post-descent physical `m_t` explicit instead of suppressing the fixed rescaling.

**Classification:** `proved_lemma / PASS`.

---

## 7. Continuous large sieve remains at the critical scale — PASS

On the dyadic affine fiber,

\[
E_t\asymp E_0/d,
\qquad
H\asymp \frac{E_0/d}{a},
\]

so

\[
\boxed{
|z_{t+r}-z_t|
=\left|\log\left(1+\frac{ar}{E_t}\right)\right|
\asymp \frac{|r|}{H}.
}
\tag{637.37}
\]

The minimum frequency spacing is therefore `asymp 1/H`. Expanding a generic continuous mean square gives

\[
\int_{-T}^{T}
\left|\sum_tb_te^{i\tau z_t}\right|^2d\tau
\ll
(T+H\log(2H))\sum_t|b_t|^2,
\tag{637.38}
\]

while a sharp continuous large sieve can remove the harmless `log H` but not the `H`. On the maintained hard fiber,

\[
H\gg L^{D(A)},
\]

so the coefficient-uniform positive norm remains

\[
\asymp H\sum_t|b_t|^2.
\tag{637.39}
\]

For `H` coefficients of unit size this is `H^2`.

G637 independently strengthens the no-go with a lower witness. Take `b_t=1`. The `z_t` occupy an `O(1)` ratio interval, so on a fixed small interval such as

\[
0.01\le\tau\le0.08,
\]

which is contained in the punctured band for sufficiently large `N`, the phases remain coherent and

\[
\left|\sum_te^{i\tau z_t}\right|\gg H.
\]

Hence

\[
\boxed{
\int_{0.01}^{0.08}
\left|\sum_te^{i\tau z_t}\right|^2d\tau
\gg H^2.
}
\tag{637.40}
\]

Thus no coefficient-uniform positive continuous-large-sieve mechanism can obtain the missing logarithmic saving from tau geometry alone. This is a method no-go, not a lower bound for the true signed Mobius sequence.

**Classification:** `proved scale no-go / PASS`.

---

## 8. Exact linked four-Mobius successor — PASS structurally, selectors must be explicit

Before any positive norm, the descended physical sign is

\[
\mu(E)\mu(n)
=\mu(e)\mu(E_t)\mu(n_t).
\tag{637.41}
\]

The first gcd sign `mu(d)` has already canceled as `mu(d)^2=1`; it is unavailable for later cancellation. For fixed `(d,e)`, `mu(e)` is fixed and is erased when the tau/k mean square is formed; it must not be reused after that positive norm.

Expanding the punctured mean square gives the exact off-diagonal sign product

\[
\boxed{
\mu(E_t)\mu(E_{t+r})
\mu(n_t)\mu(n_{t+r}),
}
\tag{637.42}
\]

where

\[
E_{t+r}=E_t+ar,
\qquad
n_{t+r}=n_t-k_2r.
\]

The corresponding exact Fourier-overlap kernel contains

\[
\int_{I_{J,D}}
\widehat F_{m_t}(\tau)
\overline{\widehat F_{m_{t+r}}(\tau)}
 e^{i\tau(z_t-z_{t+r})}d\tau,
\tag{637.43}
\]

along with every inherited physical smooth/log factor.

The summation domain must retain the exact selectors, including

\[
(de,E_tn_t)=1,
\tag{637.44}
\]

\[
(E_t,c_2)=(k_2,c_2)=(a,c_2)=(a,k_2)=1,
\tag{637.45}
\]

and, crucially from G619,

\[
\boxed{(n_t,c)=1.}
\tag{637.46}
\]

Thus the genuine successor is a **selected linked fixed-target four-Mobius affine mean square**, not a free rectangular Chowla average.

The diagonal `r=0` has scale

\[
\boxed{
\sum_{k_2\asymp K/e}H
\asymp \frac{Y}{de}
}
\tag{637.47}
\]

up to fixed logarithmic weights.

**Classification:** exact sign/affine structure `PASS`; G629's displayed selector ledger needs `REPAIR / make explicit`.

---

## 9. Corrected mean-square target

For one `(d,e)` state, the natural first-moment scale is

\[
Y/(de).
\]

Define

\[
\mathfrak M_{d,e}
:=
\sum_{k_2\asymp K/e}
\int_{I_{J,D}}
|A_{d,e,k_2}(\tau)|^2d\tau.
\tag{637.48}
\]

Cauchy in `k_2` and the tau interval gives schematically

\[
|S_{d,e}|^2
\ll
\left(\frac Ke\right)L^D
\mathfrak M_{d,e}
L^{C_{\rm loc}},
\tag{637.49}
\]

where `C_loc` is a fixed legal localizer/logarithm bookkeeping exponent not already absorbed into `A`.

Therefore a sufficient theorem for

\[
|S_{d,e}|\ll_A\frac{Y}{de}L^{-A}
\]

is

\[
\boxed{
\mathfrak M_{d,e}
\ll_A
\frac{Y^2}{d^2eK}
L^{-2A-D(A)-C_{\rm loc}-C_{\rm sp}}.
}
\tag{637.50}
\]

Here `C_sp` is any fixed spare exponent needed by the remaining outer/tensor restoration.

Thus G629's **power scale**

\[
\boxed{Y^2/(d^2eK)}
\tag{637.51}
\]

is correct. Its notation `L^{-2A-C}` is parent-safe only if `C` is chosen after the Route278 `D(A)` and all fixed localizer losses are known; it cannot mean one universal spare constant independent of every final requested `A`.

The ratio of the natural mean-square scale to the diagonal is

\[
\frac{Y^2/(d^2eK)}{Y/(de)}
=\boxed{\frac{Y}{dK}=H},
\tag{637.52}
\]

which is macroscopic. Hence the diagonal is not the obstruction; the missing theorem is genuinely off-diagonal.

**Classification:** power scale `PASS`; logarithmic quantifier `REPAIR`.

---

## 10. Exact unconditional theorem domain and restoration

The target-gcd states restore at their natural reciprocal scale with only fixed logarithmic loss:

\[
\sum_{\substack{d,e\ {m squarefree}\ (d,e)=1\\de\mid c}}
\frac1{de}
=
\prod_{p\mid c}(1+2/p)
\ll (\log c)^2.
\tag{637.53}
\]

Therefore a rowwise theorem of the form (637.50) can be restored over the exact `(d,e)` state family after enlarging the requested logarithmic exponent by fixed spare logs; no bare `tau(c)^2` or unspecified `N^{o(1)}` loss needs to be charged against an arbitrary-log saving.

But the presently certified **unconditional** domain is Route287's

\[
\boxed{de<Y^\eta}
\tag{637.54}
\]

for every fixed `eta>0`, together with all selectors above. The additional `d/e` gate is conditional on a future target-uniform BV theorem for

\[
\mu(n)1_{(n,c)=1}.
\]

Hence the parent-safe successor theorem is:

> Given final `A>0` and a fixed legal H4 localizer class, choose the hostile-certified puncture exponents `J(A),D(A)`. Uniformly for every maintained primitive balanced row and every exact target-gcd state with `de<Y^eta`, prove (637.50) with all target-sieve/gcd/squarefree/localizer selectors retained, or prove an equivalent stronger signed aggregate before statewise Cauchy.

This theorem is **OPEN**.

---

## 11. Fixed adversarial target and source ledger

All positive statements remain at one fixed adversarial even Goldbach target `N`, or its exact descended fixed targets `c,c_2`. No target averaging is used.

Primary positive source checks:

- Murty--Vatwani, *A remark on a conjecture of Chowla*, Proposition 3, cached primary PDF SHA-256  
  `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.  
  The statement is maximal over all residue classes and endpoints, but is a **bare Mobius** theorem; G637 does not extend it to `(n,c)=1`.
- Siebert--Wolke 1971 original p.328 scan, SHA-256  
  `b814b2a9bf385a45635133ba9b719282d3214776da958a103175e3c4f37f409e`.
- Lee--Leong primary TeX used in the maintained centering ancestry, SHA-256  
  `bf18cb21624b66aa2bf55d1fa9950f1645fff7a05abe414b3b6f6b0e3beb5ca4`.

No withdrawn/corrected theorem is used positively in G637. The new projection/Parseval/large-sieve diagnostics are elementary and proved directly.

---

## 12. Final classification

| Item | G637 verdict |
|---|---|
| Fourier normalization / `2pi` convention | **PASS** |
| exact integrated projector identity | **PASS / proved** |
| actual `m`-dependent kernel retained | **PASS** |
| `h_tau(1)` coefficient is literally the residual `E=1` summand | **NO / wording FAIL** |
| `h_tau(1)` samples the ratio point corresponding to `E_prim=1` | **PASS** |
| `E_prim=1` means pre-collapse physical `E=1` | **NO; physical `E=g`** |
| balanced primitive Type-II support excludes `E_prim=1` | **PASS** |
| full integrated `h_tau(1)` face vanishes | **PASS** |
| punctured-middle `h_tau(1)` face is arbitrary-log small | **PASS with `J=J(A),D=D(A)`** |
| two-stage target-gcd algebra/sign transport | **PASS** |
| G629 unconditional second `d/e` Mobius-BV deletion | **FAIL / superseded by Route287-G619** |
| full-line tau-Plancherel convention | **PASS** |
| generic continuous large sieve gives saving | **NO; critical `H^2` scale** |
| linked four-Mobius sign structure | **PASS** |
| exact target-sieve/gcd selectors complete in G629 display | **REPAIR** |
| mean-square power scale `Y^2/(d^2eK)` | **PASS** |
| one universal fixed spare log exponent pays `D(A)` for all A | **NO / REPAIR** |
| reciprocal restoration over `(d,e)` | **PASS / fixed-log** |
| repaired four-Mobius successor on Route287 domain | **OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

## Bottom line

\[
\boxed{\textbf{REPAIR}.}
\]

The Route294 integrated `h_tau(1)` deletion is a real component advance and should be retained, but it should be stated as a **Fourier-support projection to the primitive residual `E_prim=1` coordinate**, not as coefficientwise equality with the literal `E=1` divisor summand. G629's later second target-gcd BV deletion must be removed from the unconditional survivor and replaced by hostile-certified Route287. The remaining open theorem is the selected fixed-target off-diagonal four-Mobius mean square (637.50) on the resulting `de<Y^eta` survivor.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]