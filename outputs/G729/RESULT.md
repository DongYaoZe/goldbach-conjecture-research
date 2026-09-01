# G729 RESULT — common-discriminant H4 is a reflection-sequence autocorrelation; no current fixed-log closure

Date: 2026-09-01  
Durable child: `goldbach-g729-260831`  
Logical session: `s_ebd542b94bdd3f54ea20c749`

## Executive verdict

\[
\boxed{\textbf{NEW EXACT STRUCTURAL COMPRESSION / SHARPER OPEN THEOREM.}}
\]

G729 does **not** prove a fixed negative power of `log N` for the surviving H4 packet, does not close H4, and does not prove Goldbach.

It does sharpen the frozen G708 common-discriminant coordinate in a useful way. Let

\[
P=akgh,\qquad C_-=c_2-Ps,\qquad C_+=c_2+Ps,
\]

and let `z` be G708's common discriminant root. Put

\[
\boxed{\mathcal T:=2c_2},\qquad
\boxed{R_{\mathcal T}(x):=\lambda(x)\lambda(\mathcal T-x)},
\]

\[
\boxed{x:=C_- -z}.
\]

Then the full primitive two-Liouville sign has the exact identity

\[
\boxed{
\lambda(M)\lambda(M+c_2s)
=R_{\mathcal T}(x)R_{\mathcal T}(x+2Ps),
}
\tag{729.1}
\]

where `M=En'/(gh)` is the hostile-certified primitive cross product.

Thus G708's “two linked fixed-target reflections sharing one root” are in fact one ordinary additive autocorrelation of the **single fixed-target reflection sequence** `R_T`.

There is a second exact simplification. Parameterize the fixed target line independently of `s` by

\[
X_t=X_0+ah\,t,\qquad Y_t=Y_0-kg\,t,
\qquad kgX_t+ahY_t=c_2.
\]

Then

\[
x_t:=2ahY_t=x_0-2Pt,
\qquad
R_{2c_2}(x_t)=\lambda(P)\lambda(X_t)\lambda(Y_t),
\]

because `P=akgh` and `lambda(4)=1`. The two endpoints in the determinant pair are exactly `t` and `t+s`. Equivalently the G708 common root moves by `2P` per unit fibre step. Thus, defining

\[
\boxed{B(t):=R_{2c_2}(x_0-2Pt),}
\]

the complete arithmetic sign is simply

\[
\boxed{B(t)B(t+s)}
\tag{729.2}
\]

(up to reversing the orientation of `s`).

The common-discriminant survivor is therefore a weighted **Toeplitz autocorrelation of a target-dependent reflection sequence on a moving macroscopic lattice**. The actual physical Fourier-overlap/localizer/kappa/root-number coefficient remains attached; no selector is dropped.

This exposes a rigorous no-free-lunch: averaging over the root or over `s` does not by itself create cancellation. For an arbitrary bounded sequence the same geometry is present, and the constant sequence saturates the positive overlap count. Any gain must use actual Liouville arithmetic or retained signed outer-state structure.

The compression also explains why entropy decrement does not become a free black box. `R_T` is nonmultiplicative; for a prime `p` and `pn<T`,

\[
\boxed{
\frac{R_T(pn)}{R_T(n)}
=-\lambda(T-pn)\lambda(T-n).
}
\tag{729.3}
\]

So the first attempted multiplicative rescaling already recreates a hard two-Liouville correlation.

Direct primary-source checks show that the closest present tools still do not attach:

- Menon's 2026 improved averaged Chowla theorem has sufficient logarithmic strength on a **complete independent shift box**, but not on the moving root lattice or on the nonmultiplicative sequence `B`;
- Matomaki--Radziwill--Tao's affine averaged Elliott theorem carries an explicit `A^2` coefficient loss and averages independent shifts; expanding (729.2) back to four Liouville factors restores the linked growing-affine geometry;
- Tao--Teravainen 2026 has small/polylogarithmic affine/progression data and exceptional-scale quantifiers, incompatible with a fixed adversarial Goldbach scale and macroscopic root step;
- Mangerel's fixed-target Liouville-Goldbach theorem gives strict non-extremality only, not a fixed logarithmic deficit and not sparse-lattice control;
- Teravainen's 2024 polynomial-Liouville/99%-Elliott theorem is a genuine conceptual near-match because
  \[
  R_T(x)=\lambda(x(T-x)),
  \]
  but its non-extremality constant and asymptotic thresholds are for **fixed affine/polynomial data** and may depend on those coefficients. It gives no target-uniform estimate when `T=2c_2` itself grows with the adversarial Goldbach target.

The shortest successor theorem is therefore no longer best phrased as pointwise Chowla on every Route345 sparse progression. For the cleaned physical outer states `omega`, define

\[
B_\omega(t)=
\lambda(x_{0,\omega}-2P_\omega t)
\lambda(2c_{2,\omega}-x_{0,\omega}+2P_\omega t).
\]

A sufficient new input is an aggregate weighted reflection-autocorrelation estimate

\[
\boxed{
\sum_{\omega\in\Omega_{\rm H4}(d,e)}
\sum_{t,s\ne0}
B_\omega(t)B_\omega(t+s)\mathcal K_\omega(t,s)
\ll
\frac{Y^2}{d^2eK}(\log N)^{-\delta}
}
\tag{729.4}
\]

for some fixed `delta>0`, with every exact physical selector and coefficient retained. The theorem may average over the complete physical outer family before the final absolute value; it need not control every sparse progression separately.

No audited theorem proves (729.4).

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Starting primitive packet

Use the hostile-certified Route345/Route331 anatomy and the frozen G708 common-discriminant switch. Write

\[
E=gX,\quad E'=gX',\quad n=hY,\quad n'=hY',\qquad r=ghs,
\]

with

\[
X'-X=ahs,\qquad Y'-Y=-kgs,
\]

\[
kgX+ahY=kgX'+ahY'=c_2,
\]

and

\[
XY'-X'Y=-c_2s.
\]

On squarefree physical support,

\[
\boxed{
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(M)\lambda(M+c_2s),
\qquad M=XY'=\frac{En'}{gh}.
}
\tag{1.1}
\]

The natural unsaved mean-square scale is

\[
\boxed{
\mathfrak S_{d,e}\asymp\frac{Y^2}{d^2eK}=\frac Ke T^2,
\qquad T\asymp\frac{Y}{dK}.
}
\tag{1.2}
\]

G708's common-discriminant identities are

\[
C_- -z=2ahY',\qquad C_-+z=2kgX,
\]

\[
C_+ -z=2ahY,\qquad C_++z=2kgX',
\tag{1.3}
\]

where

\[
P=akgh,\qquad C_\pm=c_2\pm Ps,\qquad z=kgX-ahY'.
\]

No external theorem is needed for the reductions below.

---

## 2. New exact autocorrelation identity

Set

\[
\mathcal T=2c_2,\qquad x=C_- -z,\qquad H=2Ps.
\]

From (1.3),

\[
C_+-z=x+H,
\]

\[
C_++z=\mathcal T-x,
\]

\[
C_-+z=\mathcal T-x-H.
\]

Therefore G708's four-factor identity becomes

\[
\begin{aligned}
\lambda(M)\lambda(M+c_2s)
&=\lambda(x)\lambda(x+H)\lambda(\mathcal T-x)\lambda(\mathcal T-x-H)\\
&=R_{\mathcal T}(x)R_{\mathcal T}(x+H),
\end{aligned}
\]

which is (729.1).

Since Liouville is completely multiplicative,

\[
\boxed{R_{\mathcal T}(x)=\lambda(x(\mathcal T-x)).}
\tag{2.1}
\]

Thus the entire four-endpoint arithmetic sign is the autocorrelation of one reducible-quadratic Liouville sequence.

**Classification:** `proved_lemma`, new in G729.

---

## 3. Exact root-lattice normalization

Parameterize the fixed target line by

\[
X_t=X_0+ah\,t,\qquad Y_t=Y_0-kg\,t.
\]

One unit step changes `kgX_t-ahY_t` by `2P`, which is the common-root step in G708. More directly, put

\[
x_t:=2ahY_t=x_0-2Pt.
\]

Then

\[
2c_2-x_t=2kgX_t
\]

and therefore

\[
R_{2c_2}(x_t)=\lambda(2ahY_t)\lambda(2kgX_t)
=\lambda(P)\lambda(X_t)\lambda(Y_t).
\tag{3.1}
\]

The determinant pair uses the two points `t` and `t+s`, so the fixed factor `lambda(P)` squares out and the four-endpoint sign is `B(t)B(t+s)` with `B(t)=R_{2c_2}(x_t)`. Reversing the orientation of the fibre replaces `s` by `-s`.

This proves (729.2) with an `s`-independent root-lattice residue `x_0`.

The physical kernel remains `K_phys(t,s)` and need not be translation invariant. The statement is only that the **arithmetic sign** has exact Toeplitz/autocorrelation form.

**Classification:** `proved_lemma`, new in G729.

---

## 4. What this does and does not buy

### 4.1 Positive result

The missing theorem no longer has to be described as a generic four-Liouville or four-Mobius correlation. It is a two-point autocorrelation theorem for a very specific target-reflection sequence, and it may average over all physical outer states.

### 4.2 No free root average

The t/s state count is already the natural H4 mean-square volume. If one treats `B` as an arbitrary bounded coefficient sequence, the constant sequence gives no cancellation at all. Therefore common-root multiplicity, square-discriminant density, or shift density alone cannot produce a saving.

This is an architecture no-go only. The true arithmetic B may of course cancel.

### 4.3 No free entropy decrement on B

For a prime p, complete multiplicativity of lambda gives (729.3). Thus the multiplicative rescaling that powers entropy-decrement arguments does not close inside the B-sequence; it generates another two-Liouville correlation. A successful entropy approach would have to work on the original lambda factors while preserving the full growing physical geometry, or prove a new target-reflection entropy theorem.

**Classification:** exact structural conclusions, no H4 estimate claimed.

---

## 5. Why complete averaged Chowla still misses

Expanding B gives

\[
R_T(x)R_T(x+H)
=\lambda(x)\lambda(x+H)\lambda(T-x-H)\lambda(T-x).
\tag{5.1}
\]

In primitive endpoint coordinates this is

\[
\lambda(X_t)\lambda(X_{t+s})\lambda(Y_t)\lambda(Y_{t+s}).
\tag{5.2}
\]

Menon and MRT average ordinary Liouville shifts over complete independent shift boxes. In (5.2), the same scalar s drives both pairs, while the physical affine coefficients/dilations are linked to the same determinant state. Restricting a positive absolute-value shift-box theorem to this linked line supplies no density factor.

The MRT affine theorem allows one multiplicative slot and arbitrary other bounded functions, but those functions must be fixed across the shift average. If one keeps one lambda factor as the multiplicative slot, the other factors depend on s. If one packages each endpoint pair into B, the packaged sequence is nonmultiplicative. The theorem also pays an explicit `A^2` where A must dominate the physical affine coefficients, which are macroscopic on the hard H4 core.

Hence the new coordinate gives a cleaner formulation, not an existing theorem attachment.

---

## 6. Primary-source audit

No external result is used positively to prove a fixed-log estimate.

### Menon 2026

Primary author TeX: `outputs/G690/sources/menon_src/MAIN.tex`, SHA-256

`8ad390a70b1c2a64a9363e46517538bfef56d4a95e179d4fa39a02c87ae6ae4b`.

Theorem `thm:improved_avg_chowla` gives, for `X>=H>=10`,

\[
\frac1{H^{k-1}}\sum_{h_2,\ldots,h_k\le H}
\left|\frac1X\sum_{n\le X}\lambda(n)\lambda(n+h_2)\cdots\lambda(n+h_k)\right|
\]

\[
\ll k\left(\frac{\log\log H}{\log H}+\frac{(\log\log X)^2}{\log X}\right).
\]

Numerically strong enough in a perfect match; wrong moving-lattice/linkage interface here.

### Matomaki--Radziwill--Tao

Primary author TeX: `outputs/G112/sources/mrt_chowla/Chowla.tex`, SHA-256

`b2149e24446e3dc653bb646b25d44e2c7c955fd8b3ba1a9b720fa9166ca95c6e`.

Theorem `elliott-thm` has affine coefficients `a_j<=A`, an explicit `A^2` loss, and independent shift averaging. No legal fixed-log attachment to (5.2).

### Tao--Teravainen 2026

Primary TeX: `outputs/G690/sources/tao_teravainen_2512.01739v2_main.tex`, SHA-256

`66eb00d6506974a42db872c26f6e4673eed0a4d5ab68b552c86a38d2f1bc3292`.

The quantitative two-point theorem uses small/polylogarithmic progression/shift data and excludes a small set of scales. The Goldbach target is fixed adversarially and the root-lattice step is macroscopic.

### Mangerel

Primary TeX: `outputs/G690/sources/mangerel_src/LGConjV5.tex`, SHA-256

`08663fe3ad83b624608c6dd49485baa17db67356114e3024ea5e9d9f242a5ef5`.

The main theorem proves strict non-extremality

\[
\left|\sum_{n<N}\lambda(n)\lambda(N-n)\right|<N-1,
\]

not a fixed-log deficit and not sparse-lattice control.

### Teravainen 2024

Joni Teravainen, *On the Liouville function at polynomial arguments*, Amer. J. Math. 146 (2024), arXiv:2010.07924. The published primary PDF was read directly.

Theorem 2.6 states a 99%-Elliott bound with a positive `delta` depending on the **fixed** affine coefficients `a_i,h_i` and the root-of-unity order. Its proof section explicitly treats those affine parameters as fixed and allows constants to depend on them. Corollary 2.7 yields positive lower density for a fixed polynomial factoring into linear factors.

Although `R_T(x)=lambda(x(T-x))` is exactly a reducible-quadratic Liouville sequence, G729 requires a uniform result while `T~N` grows and the sampling interval/lattice is itself at the adversarial target scale. The fixed-polynomial theorem has the wrong quantifiers.

---

## 7. Sharpened successor theorem

Let `Omega_H4(d,e)` denote the exact cleaned ordinary-H4 outer family after the hostile-certified ratio, gcd, determinant and integrated-face deletions. For each state omega put

\[
\mathcal T_\omega=2c_{2,\omega},\qquad
P_\omega=a_\omega k_\omega g_\omega h_\omega,
\]

and choose its exact root residue `x_{0,omega}`. Define

\[
B_\omega(t)=
\lambda(x_{0,\omega}-2P_\omega t)
\lambda(\mathcal T_\omega-x_{0,\omega}+2P_\omega t).
\tag{7.1}
\]

Let `K_omega(t,s)` be the **actual** physical Fourier-overlap/localizer/kappa/root-number coefficient with every one-count, squarefree, gcd and support selector retained.

A sufficient theorem is: for some fixed `delta>0`,

\[
\boxed{
\sum_{\omega\in\Omega_{\rm H4}(d,e)}
\sum_{t,s\ne0}
B_\omega(t)B_\omega(t+s)\mathcal K_\omega(t,s)
\ll
\mathfrak S_{d,e}(\log N)^{-\delta}.
}
\tag{7.2}
\]

The theorem is allowed to exploit cancellation across the entire physical outer family; it does **not** require pointwise cancellation on each sparse root progression.

This is the narrowest G729 formulation of the remaining ordinary-H4 problem.

**Status:** OPEN.

---

## 8. Exact diagnostic

`outputs/G729/CHECKER.py` is stdlib-only. It reports

```text
PASS common-discriminant reflection-autocorrelation cases=124848
PASS root-lattice Toeplitz step cases=62208
PASS reflection multiplicative-ratio identity cases=5391
NONMULTIPLICATIVE witness T,p,n,R(pn),R(p)R(n)= (20, 2, 1, 1, -1)
```

Finite checks are diagnostic only; Sections 2--4 are direct proofs.

---

## 9. Claim classification

| Claim | G729 status |
|---|---|
| Route345 primitive two-Liouville reduction | hostile-certified input |
| G708 common-discriminant coordinate | frozen structural input / independently algebra-checked |
| (729.1) reflection-autocorrelation compression | **proved_lemma / new** |
| (729.2) root-lattice Toeplitz normalization | **proved_lemma / new** |
| `R_T` multiplicative | **refuted / exact formula (729.3)** |
| common-root averaging alone gives a gain | **NO; architecture no-go** |
| naive entropy decrement on compressed B closes H4 | **NO black-box attachment** |
| Menon/MRT closes linked reflection family | **NO literal attachment** |
| TT 2026 closes it | **NO: macroscopic data + fixed exceptional target** |
| Mangerel supplies fixed log | **NO: strict non-extremality only** |
| Teravainen polynomial theorem is uniform in growing T | **NO: fixed-coefficient quantifiers** |
| aggregate theorem (7.2) | **OPEN / sharpened successor** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Bottom line

G729 turns the G708 common-discriminant packet into the exact arithmetic form

\[
\boxed{
R_{2c_2}(x)R_{2c_2}(x+2akghs),
\qquad
R_T(x)=\lambda(x)\lambda(T-x),
}
\]

and then, on the exact common-root lattice, into

\[
\boxed{B(t)B(t+s).}
\]

This is a meaningful simplification: the remaining H4 arithmetic is an autocorrelation of one fixed-target reflection sequence, not four independent Liouville factors. But the new sequence is target-dependent and nonmultiplicative, and complete averaged-Chowla/entropy/pretentious theorems do not retain the moving macroscopic root lattice with the required fixed-target quantifiers.

The honest next theorem is the aggregate reflection-autocorrelation estimate (7.2), with all physical outer states and signs retained before any further positive norm.

\[
\boxed{\textbf{H4 remains OPEN. Goldbach remains OPEN.}}
\]



