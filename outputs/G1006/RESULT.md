# G1006 RESULT — physical determinant-slice energy deficit for H4

Date: 2026-09-01  
Task: `G1006`  
Durable child: `goldbach-g1006-260901`  
Logical session: `s_d6e04e1ed94f2221cb6c9604`

## Executive verdict

\[
\boxed{\textbf{NEW EXACT SHARED-DISPLACEMENT ENERGY FACTORIZATION + WEIGHTED DIAGONAL GATE; FIXED-LOG PHYSICAL C4 ENERGY DEFICIT REMAINS OPEN.}}
\]

G1006 starts from frozen G946's lossless physical determinant-slice normalization

\[
\mathcal Q_{\rm phys}
=\sum_{h:M_h>0}\frac{|C_h|^2}{M_h},
\qquad
\left|\sum_x z_x\right|^2\le M\mathcal Q_{\rm phys},
\tag{1006.1}
\]

and attacks the remaining arithmetic energy directly on the actual C4 measure, with one fixed adversarial sufficiently large even target and no target averaging.

The requested estimate

\[
\boxed{
\mathcal Q_{\rm phys}
\ll M(\log N)^{-2\delta}
}
\tag{1006.2}
\]

for some fixed `delta>0` is **not proved**.

However, the eight-Möbius description left by G946 can be sharpened exactly. On one fixed cleaned C4 outer state, write

\[
F(t)=\mu(A_t)\mu(C_t),
\qquad
G(u)=\mu(B_u)\mu(D_u),
\tag{1006.3}
\]

and zero-extend the literal physical coefficient so that

\[
C_h=\sum_t F(t)G(t+h)K_h(t).
\tag{1006.4}
\]

Here `K_h(t)` retains the exact physical support, one-count, kappa/root-number/orientation and Fourier/localizer coefficient; it is not replaced by an arbitrary ambient weight. Put

\[
M_h=\sum_t |K_h(t)|,
\tag{1006.5}
\]

on the nonzero physical support, consistently with G946's physical mass convention.

Expanding (1006.1), changing variables

\[
r=t'-t,
\qquad
u=t+h,
\tag{1006.6}
\]

gives the exact identity

\[
\boxed{
\mathcal Q_{\rm phys}
=
\sum_r\sum_{t,\nu}
A_r(t)B_r(\nu)\,W_r(t,\nu),
}
\tag{1006.7}
\]

where

\[
A_r(t):=F(t)F(t+r),
\qquad
B_r(\nu):=G(\nu)G(\nu+r),
\tag{1006.8}
\]

and

\[
\boxed{
W_r(t,\nu)
:=
\frac{
K_{\nu-t}(t)
\overline{K_{\nu-t}(t+r)}
}{M_{\nu-t}},
}
\tag{1006.9}
\]

with literal zero extension whenever either endpoint is not physically legal.

Thus the G946 eight-sign off-diagonal is not an unstructured eight-point correlation. It is a **shared-displacement bilinear form between two endpoint autocorrelation fields**. Each `A_r` and `B_r` contains four Möbius signs, and the same physical displacement `r` drives both. This is the sharpest exact arithmetic reorganization obtained here.

A second correction is necessary when one insists on the **actual** C4 coefficient measure. G946's statement that the square diagonal is thin was explicitly a unit-weight model statement. For the true weights, the `r=0` term is exactly

\[
\boxed{
\mathcal D_{\rm phys}
:=
\sum_h
\frac{\sum_t|K_h(t)|^2}{M_h}.
}
\tag{1006.10}
\]

Define the effective participation number of slice `h` by

\[
\boxed{
\nu_{\rm eff}(h)
:=
\frac{M_h^2}{\sum_t|K_h(t)|^2}.
}
\tag{1006.11}
\]

Then

\[
\boxed{
\mathcal D_{\rm phys}
=
\sum_h\frac{M_h}{\nu_{\rm eff}(h)}.
}
\tag{1006.12}
\]

This identity is exact. In a flat slice of length `J`, `nu_eff=J`, reproducing G946's `O(J)` versus `O(J^2)` unit-weight accounting. But an actual slice concentrated on one physical coefficient has `nu_eff=1` and contributes its entire mass to the diagonal. Therefore the unit-weight diagonal conclusion cannot be promoted to the actual measure without a separate physical diffuseness statement.

This is not an impossibility theorem for (1006.2): the signed `r!=0` terms in (1006.7) can cancel the positive `r=0` expansion term inside each square. It is a chronology warning. Any route that bounds the off-diagonal absolutely, or applies a positive operator norm before exploiting its sign, must first prove that (1006.10) is already small. Otherwise it has no logarithmic room.

There is a useful exact model showing what the arithmetic deficit would mean if the physical kernel were flat and translation-invariant. On the cyclic group `Z/JZ`, take `K_h(t)=1`, so `M_h=J` and `M=J^2`. With the unnormalized Fourier transform

\[
\widehat F(\xi)=\sum_{t\bmod J}F(t)e(-\xi t/J),
\tag{1006.13}
\]

and similarly for `G`, Parseval gives

\[
\boxed{
\mathcal Q_{\rm flat}
=
\frac1{J^2}
\sum_{\xi\bmod J}
|\widehat F(-\xi)|^2
|\widehat G(\xi)|^2.
}
\tag{1006.14}
\]

Hence the one-sided spectral cap

\[
\sup_\xi|\widehat F(\xi)|
\ll J(\log N)^{-\delta}
\tag{1006.15}
\]

would already imply

\[
\mathcal Q_{\rm flat}
\ll J^2(\log N)^{-2\delta}
=M(\log N)^{-2\delta}.
\tag{1006.16}
\]

So in the flat determinant-slice model the missing energy deficit is exactly a `U^2`/Fourier spectral-flattening problem for one endpoint sequence, not intrinsically an eight-point theorem.

But (1006.15) is itself a hard fixed-target arithmetic statement. Frozen G836 gives

\[
A_t=A_0+\beta q t,
\qquad
C_t=C_0-\alpha p t,
\qquad
\alpha pA_t+\beta qC_t=c_2,
\tag{1006.17}
\]

so its Fourier coefficient is the twisted fixed-target two-Möbius correlation

\[
\boxed{
\sum_t
\mu(A_0+\beta qt)
\mu(C_0-\alpha pt)
V(t)e(\theta t),
}
\tag{1006.18}
\]

with the exact physical support/weight `V`. At `theta=0` this already contains the prescribed fixed-target affine two-Möbius correlation; for `p=q=1` it is the direct target-line reflection `alpha A+beta C=c_2`. Frozen G647's primary-source audit found no theorem uniform in the actual growing H4 coefficients and fixed adversarial target that supplies the needed logarithm.

Moreover the true `K_h(t)` is not flat or translation-invariant. Frozen G647 shows that the Fourier/localizer part is a literal physical overlap kernel, and G729/G836 explicitly retain state-dependent physical coefficients. G1006 proves no polylogarithmic-cost separable/nuclear decomposition of this kernel. Therefore (1006.14)--(1006.18) are a theorem-interface model, not a transfer theorem from the actual packet.

Current primary-source comparison does not change this conclusion. Matomäki--Radziwiłł--Tao's averaged Chowla theorem averages complete additive shift families of a multiplicative function; Menon's 2026 improvement strengthens that averaged-Chowla bound. The G1006 endpoint object (1006.18) is a product of Möbius values on two linked growing affine forms at one prescribed target, and the actual energy also carries the nonseparable physical coefficient (1006.9). These sources are comparison-only and are **not used positively** in G1006.

The smallest sufficient direct theorem exposed by G1006 is therefore the following actual-measure package.

### Gate D — physical slice diffuseness for an absolute off-diagonal strategy

Prove, for some fixed `delta_D>0`,

\[
\boxed{
\mathcal D_{\rm phys}
\ll M(\log N)^{-2\delta_D},
}
\tag{1006.19}
\]

or a stronger polynomially small bound, directly from the literal physical `K_h(t)` mass distribution. This gate is unnecessary only if the later signed off-diagonal theorem is strong enough to cancel a non-small diagonal contribution rather than bounding it absolutely.

### Gate O — physical shared-displacement arithmetic covariance

With `A_r,B_r,W_r` exactly as in (1006.8)--(1006.9), prove

\[
\boxed{
\left|
\sum_{r\ne0}
\sum_{t,\nu}
A_r(t)B_r(\nu)W_r(t,\nu)
\right|
\ll
M(\log N)^{-2\delta_O}
}
\tag{1006.20}
\]

for some fixed `delta_O>0`, uniformly at the fixed adversarial target, with no ambient coefficient enlargement and no target averaging.

Gates D and O together imply (1006.2) with `delta=min(delta_D,delta_O)` up to harmless adjustment of constants. A still weaker but more cancellation-sensitive successor would bound the **signed total** `D_phys + offdiag` directly instead of taking the absolute value in (1006.20).

No source-legal proof of Gate O is obtained. The exact obstruction is now sharper than “eight-Möbius correlation”: the theorem must control two linked endpoint autocorrelation fields at the same displacement through the actual C4 overlap kernel. The flat model shows that even a favorable factorization immediately exposes a fixed-target twisted two-Möbius spectral-flatness problem.

Accordingly,

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen inputs and provenance

The positive project inputs used in G1006 were directly read, read-only checked where applicable, and their stored hashes matched:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
523fb2b7e3110da79d6a047ad123ba4ffca43d600ca1bb001bb7d1bd6cb8a41d  tasks/G1006.md
7092ebf126929be91074d7061a58f717dcef5b1e0d154b4dd3d7bdb94bdb16f6  outputs/G946/RESULT.md
584933a5d4bffcf3143151f40d6cc53a30b77f2a960fcdd92b5d9338c6764e61  outputs/G836/RESULT.md
0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b  outputs/G647/RESULT.md
c7357c9ca7913102f26e1dcc4796ed1646c02e45d66518d7cb6dfaa37e789c49  outputs/G884/RESULT.md
6dc6e32c27c72abc02fa7e762165662afc12f8b802ef39ddef6a3dfcc161b449  outputs/G885/RESULT.md
```

The task itself is not STRICT BLIND. No unfinished G1003/G1004/G1005 RESULT was used positively; only their task packets were inspected to understand wave partitioning.

No external theorem is used positively to prove a G1006 saving. Therefore no new literature theorem is promoted beyond its primary hypotheses.

---

## 2. Exact derivation of the shared-displacement identity

Starting from (1006.4),

\[
\begin{aligned}
\mathcal Q_{\rm phys}
&=
\sum_h\frac1{M_h}
\sum_{t,t'}
F(t)F(t')G(t+h)G(t'+h)
K_h(t)\overline{K_h(t')}.
\end{aligned}
\tag{1006.21}
\]

Put `r=t'-t` and `nu=t+h`. Then

\[
t'=t+r,
\qquad
t'+h=\nu+r,
\qquad h=\nu-t.
\]

Substitution into (1006.21) gives (1006.7)--(1006.9) term for term. The change of variables is bijective on the zero-extended physical integer lattice, so it preserves the one-count exactly.

The Möbius chronology is also exact: no sign is discarded before the square. After the square is formed, each endpoint contributes one autocorrelation field `F(t)F(t+r)` or `G(nu)G(nu+r)`; no pre-square sign is later reused outside this energy.

**Classification:** `proved_lemma / new exact G1006 factorization`.

---

## 3. Weighted diagonal and effective participation

At `r=0`, (1006.7) gives

\[
\sum_h\frac1{M_h}
\sum_t
|F(t)G(t+h)K_h(t)|^2.
\]

On the legal nonzero Möbius support, `|F|=|G|=1`; outside it the coefficient is zero by convention. Hence this is exactly (1006.10).

Equation (1006.12) follows algebraically from the definition (1006.11).

Cauchy gives

\[
1\le\nu_{\rm eff}(h)\le \#\{t:K_h(t)\ne0\},
\tag{1006.22}
\]

with the lower extreme attained by a single concentrated coefficient and the upper extreme attained by equal-magnitude weights on the slice.

Thus cardinality alone does not control the actual weighted diagonal. The physical coefficient distribution matters.

**Classification:** `proved_lemma / new actual-measure normalization gate`.

---

## 4. Flat cyclic model and exact Fourier interpretation

Let `F,G` be functions on `Z/JZ` and put

\[
C_h=\sum_tF(t)G(t+h).
\]

Then the Fourier transform in `h` satisfies

\[
\widehat C(\xi)
=\widehat F(-\xi)\widehat G(\xi).
\tag{1006.23}
\]

Parseval gives

\[
\sum_h|C_h|^2
=\frac1J\sum_\xi
|\widehat F(-\xi)|^2|\widehat G(\xi)|^2.
\]

Since `M_h=J`, dividing by `J` proves (1006.14).

If `|G|<=1`, Parseval also gives

\[
\sum_\xi|\widehat G(\xi)|^2
=J\sum_u|G(u)|^2
\le J^2.
\]

Combining with (1006.15) yields (1006.16).

This exact identity explains why the second moment need not be attacked as a generic eight-Möbius moment if the physical kernel can be reduced to controlled Fourier atoms. But no such reduction is proved for the actual H4 kernel here.

**Classification:** `proved_lemma / exact comparison model`; attachment to actual `K`: `OPEN`.

---

## 5. Why current averaged-Chowla inputs do not attach

The relevant current primary records checked for comparison are:

- K. Matomäki, M. Radziwiłł, T. Tao, *An averaged form of Chowla's conjecture*, arXiv:1503.05121: the displayed main result averages the absolute correlation over complete shift tuples `h_1,...,h_k<=H`.
- S. Menon, *Improved bounds for multiplicative functions in almost all short intervals*, arXiv:2607.15574 (2026-07-17): the current abstract states an improved bound for the averaged Chowla conjecture of Matomäki--Radziwiłł--Tao.

Neither statement is used positively. The mismatch is structural:

1. `F(t)=mu(A_0+beta q t)mu(C_0-alpha p t)` is not itself a multiplicative function of `t`;
2. the two affine coefficients grow with the physical H4 state;
3. the target intercept `c_2` is prescribed adversarially rather than averaged;
4. the actual energy is weighted by the nonseparable physical overlap (1006.9), not by a complete uniform shift box.

Therefore a complete-shift averaged Chowla theorem cannot simply be restricted to this determinant slice after positivity. Doing so would reintroduce exactly the kind of normalization/interface error G884/G946 were designed to avoid.

**Classification:** `primary-source comparison / no positive attachment`.

---

## 6. Diagnostics

`outputs/G1006/checker.py` is standard-library only and verifies:

1. the exact equality between direct physical energy and the shared-displacement form (1006.7);
2. the weighted diagonal participation identity (1006.12), including both concentrated and flat extremes;
3. the cyclic Fourier identity (1006.14) and the one-sided spectral-cap implication;
4. the exact affine target-line invariant (1006.17).

Final output:

```text
PASS shared-displacement exact energy identity cases=13
PASS weighted diagonal participation-ratio identity and concentration extremes
PASS cyclic flat-slice Fourier/U2 energy identity and one-sided spectral-cap bound
PASS endpoint affine target-line invariant cases=2365
ALL_G1006_DIAGNOSTIC_CHECKS_PASSED
```

Earlier exploratory finite arithmetic diagnostics also found both behaviors one should expect from the exact identities: very small sparse C4 toy packets can have `Q/M=1`, while a simplified unweighted `p=q=1` target-line model showed decreasing `Q/M` as the target-line length increased. Those experiments are **diagnostic only** and are not promoted to any asymptotic claim.

---

## 7. Claim ledger

| Claim | G1006 status |
|---|---|
| G946 physical-mass restriction normalization | **frozen proved input** |
| G836 C4 affine endpoint/light-cone representation | **frozen proved input** |
| actual C4 kernel may be replaced by an arbitrary/flat weight | **NO** |
| exact shared-displacement identity (1006.7) | **PROVED LEMMA / NEW** |
| eight signs reorganize into two linked endpoint autocorrelation fields | **PROVED EXACTLY / NEW** |
| actual weighted diagonal equals participation formula (1006.12) | **PROVED LEMMA / NEW** |
| unit-weight thin diagonal automatically implies actual-measure thin diagonal | **NO** |
| concentrated physical weights can make `D_phys=M` | **PROVED MODEL EXTREME** |
| flat cyclic energy has Fourier/U2 identity (1006.14) | **PROVED LEMMA / MODEL** |
| one endpoint Fourier cap implies flat-model energy deficit | **PROVED IMPLICATION** |
| current averaged Chowla theorem gives the required fixed-target endpoint cap | **NO ATTACH** |
| actual H4 kernel has a proved polylog-cost separable Fourier decomposition | **NOT PROVED** |
| Gate D actual physical diffuseness | **OPEN** |
| Gate O shared-displacement fixed-target covariance | **OPEN** |
| fixed-log physical energy deficit (1006.2) | **NOT PROVED** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

G1006 does not prove the fixed-log physical determinant-slice deficit, but it sharpens the theorem interface materially.

The G946 eight-Möbius square can be rewritten **exactly** as

\[
\mathcal Q_{\rm phys}
=
\sum_r\sum_{t,\nu}
[F(t)F(t+r)]
[G(\nu)G(\nu+r)]
W_r(t,\nu).
\]

Thus the hard off-diagonal is a common-shift covariance of two endpoint autocorrelation fields through the literal physical C4 kernel. This is a more structured target than a generic eight-point correlation.

At the same time, working with the actual coefficient measure exposes a correction to the optimistic unit-weight diagonal heuristic: the diagonal is governed by the slice participation number `nu_eff(h)`, not merely by slice cardinality. Any absolute off-diagonal proof needs an actual physical diffuseness lemma first.

In the flat cyclic comparison model the whole energy is exactly a Fourier/`U^2` overlap, and a one-sided endpoint spectral cap suffices. But that cap is already a fixed-target twisted two-Möbius affine correlation theorem, while the real H4 coefficient is additionally nonseparable. Current averaged-Chowla results average the wrong variable/family and do not attach.

The next honest theorem is therefore Gate O, the physical shared-displacement covariance (1006.20), together with Gate D if the proof treats the off-diagonal absolutely. No ambient-box Cauchy and no target averaging should be reintroduced.

\[
\boxed{\textbf{No H4 closure. Goldbach remains OPEN.}}
\]
