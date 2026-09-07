# G1068 RESULT — determinant-energy heavy/light mass split removes the separate weighted-diagonal hard gate

Date: 2026-09-02
Task: `G1068`
Lane: H4 wildcard on compressed Route430 cores
Improved core: **determinant energy**
Goldbach status: **OPEN**

## Executive verdict

\[
\boxed{\textbf{NEW HEAVY/LIGHT PHYSICAL-MASS DICHOTOMY; THE SEPARATE G1006 WEIGHTED-DIAGONAL GATE IS NOT NEEDED IN THE H4 ENDGAME.}}
\]

G1068 does **not** prove the remaining fixed-log H4 covariance estimate and does not prove binary Goldbach.  It does, however, remove one artificial theorem requirement from the determinant-energy route.

G1006 correctly observed that for an *arbitrary* weighted slice

\[
M_h=\sum_t |K_h(t)|,
\qquad
\mathcal D_h=\frac{\sum_t |K_h(t)|^2}{M_h},
\]

the effective participation number can equal `1`; hence one cannot deduce

\[
\sum_h\mathcal D_h\ll M(\log N)^{-\delta}
\]

from slice cardinality alone.  That warning remains valid.

The additional physical information available in the actual H4 packet is enough to bypass this obstruction.  On every cleaned hard determinant packet there is a fixed-polylogarithmic pointwise envelope for the literal Fourier/localizer coefficient and only `O(T)` populated determinant-difference slices, while the two-dimensional endpoint envelope has scale `T^2`.  Split the packets according to their **actual positive physical mass**.

* A packet whose physical mass is smaller than its two-dimensional envelope by a sufficiently large fixed power of `log N` is deleted **before the energy step** by the triangle inequality.
* On every remaining heavy packet, the elementary inequality
  \[
  \frac{\sum_t |K_h(t)|^2}{\sum_t|K_h(t)|}\le \|K_h\|_\infty
  \]
  plus the `O(T)` number of difference slices forces the weighted diagonal to be an arbitrary fixed negative logarithmic fraction of that packet's actual mass, because `T` is macroscopic on the maintained hard core.

Thus G1006's abstract concentration example does not survive as an independent H4 theorem gate: a highly concentrated packet is either light and already negligible, or, if it carries heavy physical mass, the macroscopic `T^2` envelope forces enough aggregate participation for its diagonal to be small.

After this split, the determinant-energy hard core is reduced to the **signed off-diagonal shared-displacement covariance** (`r != 0`) on the heavy packets.  No coefficient-diffuseness theorem is separately required.

---

## 1. Frozen inputs and scope

G1068 is not STRICT BLIND.  The following frozen inputs were read directly and used positively:

```text
40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364  outputs/G609/RESULT.md
0ebdfd066249c817a8a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  outputs/G647/RESULT.md
b8e386ca3ad1c1644e97aa4ce9c7d4a1ef0b451792cbee59b96f83b38b271963  outputs/G685/RESULT.md
584933a5d4bffcf3143151f40d6cc53a30b77f2a960fcdd92b5d9338c6764e61  outputs/G836/RESULT.md
7092ebf126929be91074d7061a58f717dcef5b1e0d154b4dd3d7bdb94bdb16f6  outputs/G946/RESULT.md
20339ae61b4f69a0e8d9b88c728d63b23daf3a199df1d9d0d2d23a732213cb0d  outputs/G1006/RESULT.md
```

Task/protocol hashes at execution time:

```text
5d6e7dc2e707500437233f96df2ed4f7f09d9e42278a2dda7d724e52d2e21dda  tasks/G1068.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
```

No external theorem is used positively in the new argument.  In particular, no new Chowla/Elliott/Gowers result is imported.  The only analytic inputs are already-frozen physical localizer/Fourier bounds and already-frozen H4 scale bookkeeping.

G1063--G1067 had no completed frozen RESULT available when this task began and are not premises of the proof.

---

## 2. Exact determinant-energy setting

G946 disintegrates the actual C4 packet by the physical determinant/difference coordinate.  On one cleaned outer packet, G836's light-cone coordinate gives

\[
u=t+h,
\tag{1068.1}
\]

with literal zero extension outside the physical support.  If the two endpoint parameter intervals have lengths `J_1,J_2`, then the number of possible differences is exactly at most

\[
\boxed{J_1+J_2-1.}
\tag{1068.2}
\]

On the balanced hard packet both lengths are `O(T)`, where G647 has

\[
\boxed{T\asymp \frac{Y}{dK}}
\tag{1068.3}
\]

and explicitly records that `T` is macroscopic; for every fixed logarithmic exponent needed by the bookkeeping one is on a range with `T >> (log N)^D` after `N` is sufficiently large.

Write the literal physical slice coefficient as in G1006,

\[
C_h=\sum_t F(t)G(t+h)K_h(t),
\tag{1068.4}
\]

where all squarefree/target/gcd/one-count masks and all kappa/root-number/orientation/Fourier/localizer factors remain inside the zero-extended `K_h(t)`.  Define

\[
M_h:=\sum_t |K_h(t)|,
\qquad
M:=\sum_hM_h,
\tag{1068.5}
\]

and the exact square diagonal

\[
\mathcal D:=
\sum_{h:M_h>0}
\frac{\sum_t|K_h(t)|^2}{M_h}.
\tag{1068.6}
\]

No Möbius sign is used in what follows.  The split is made using positive physical masses before the relevant positive energy estimate.

---

## 3. Physical pointwise envelope

G609 proves the actual factor-cell mixed seminorm estimate and hence, for every fixed `R`,

\[
|\widehat F_{\xi,m}(\tau)|
\ll_R
L^{C_R}(1+|\tau|)^{-R},
\qquad L:=\log N.
\tag{1068.7}
\]

G647 writes the literal two-endpoint Fourier overlap as

\[
W_t\overline{W_{t'}}
\int_{I_\tau}
\widehat F_{m_t}(\tau)
\overline{\widehat F_{m_{t'}}(\tau)}
 e^{i\tau(z_t-z_{t'})}
\,d\tau.
\tag{1068.8}
\]

Taking `R>1`, (1068.7) makes the absolute `tau` integral finite with only a fixed logarithmic loss.  All remaining legal smooth/tensor/kappa/root-number factors carry only fixed logarithmic budgets in the frozen bookkeeping.  Consequently, after pulling out the fixed outer amplitude of a packet, there is a constant exponent `C_K` such that

\[
\boxed{
\|K_h\|_\infty
\le
A_\omega L^{C_K}
}
\tag{1068.9}
\]

uniformly on every cleaned hard packet `omega`.  Here `A_omega>=0` is simply the product of the absolute outer factors which are independent of the two free endpoint coordinates; retaining it explicitly makes the argument invariant under harmless rescaling of a packet.

This is **not** a lower bound and does not assert pointwise flatness.  It is exactly the kind of upper envelope already available from the physical smooth/Fourier class.

The corresponding two-dimensional envelope mass is

\[
\boxed{
\mathcal E_\omega:=A_\omega T_\omega^2.
}
\tag{1068.10}
\]

Up to one fixed logarithmic restoration exponent, summing these envelope masses is the same natural H4 mean-square bookkeeping used by G647/G685.  G685 has already deleted `g,h,p,q>L^{B(A)}` without spending arithmetic signs; the remaining cross-gcd and cell/tensor restorations therefore cost only a fixed power of `L`.

---

## 4. New diagonal envelope lemma

For every nonempty slice,

\[
\frac{\sum_t|K_h(t)|^2}{\sum_t|K_h(t)|}
\le
\max_t|K_h(t)|.
\tag{1068.11}
\]

This is immediate from

\[
\sum_t|K_h(t)|^2
\le
\|K_h\|_\infty\sum_t|K_h(t)|.
\]

Combining (1068.2) and (1068.9), for one physical packet,

\[
\boxed{
\mathcal D_\omega
\ll
A_\omega T_\omega L^{C_K}.
}
\tag{1068.12}
\]

This bound remains true for arbitrary zero-extended support.  It does not require that the physical coefficient be flat or even nonzero on most lattice points.

Equation (1068.12) is the ingredient missing from the purely abstract participation-number discussion: it controls the **absolute size** of a concentrated diagonal by one-dimensional slice count and the actual H4 coefficient envelope.

---

## 5. Heavy/light mass dichotomy

Fix a final requested logarithmic accuracy `A>0`.  Let `B>0` be a large fixed exponent, chosen only after the fixed restoration and coefficient exponents are known.

For each cleaned packet `omega`, use its actual positive physical mass

\[
M_\omega=\sum_h\sum_t|K_{\omega,h}(t)|.
\tag{1068.13}
\]

### 5.1 Light packets

Call `omega` light if

\[
\boxed{
M_\omega
\le
\mathcal E_\omega L^{-B}
=A_\omega T_\omega^2L^{-B}.
}
\tag{1068.14}
\]

Before forming any square,

\[
\left|\sum_{h,t}F(t)G(t+h)K_{\omega,h}(t)\right|
\le M_\omega.
\tag{1068.15}
\]

Hence the complete light family is bounded by

\[
\sum_{\omega\,\mathrm{light}}M_\omega
\le
L^{-B}\sum_\omega\mathcal E_\omega.
\tag{1068.16}
\]

The inherited outer-state/tensor/cross-gcd restoration is only `L^{C_{out}}` for one fixed exponent.  Taking

\[
B>A+C_{out}+10
\tag{1068.17}
\]

makes the complete light family `O_A(L^{-A})` relative to the natural H4 envelope.  This deletion uses positivity once and never reuses any discarded sign.

### 5.2 Heavy packets

Call `omega` heavy if the reverse strict inequality holds:

\[
M_\omega>A_\omega T_\omega^2L^{-B}.
\tag{1068.18}
\]

Then (1068.12) gives

\[
\frac{\mathcal D_\omega}{M_\omega}
\ll
\frac{A_\omega T_\omega L^{C_K}}
     {A_\omega T_\omega^2L^{-B}}
=
\boxed{\frac{L^{B+C_K}}{T_\omega}}.
\tag{1068.19}
\]

The outer amplitude cancels exactly.  Since the maintained hard core is macroscopic and G647 explicitly works with `T >> L^D` for every fixed material/logarithmic budget selected in advance, choose a fixed `D` satisfying

\[
D>B+C_K+2\delta+C_{out}+10.
\tag{1068.20}
\]

For sufficiently large fixed adversarial target `N`, every heavy hard packet then satisfies

\[
\boxed{
\mathcal D_\omega
\ll
M_\omega L^{-2\delta-C_{out}-5}.
}
\tag{1068.21}
\]

Summing heavy packets and paying the same fixed restoration budget yields the desired diagonal logarithm.

Thus the heavy family automatically satisfies the G1006-style weighted diagonal estimate, while the light family never reaches the energy stage.

---

## 6. Why this does not contradict G1006

G1006's concentration warning is mathematically correct.  If a slice consists of one coefficient of mass `m`, then

\[
\nu_{eff}=1,
\qquad
\mathcal D_h=M_h=m.
\tag{1068.22}
\]

G1068 does not claim otherwise.

The new point is that the actual H4 packet has a macroscopic two-dimensional envelope `A_omega T^2` but only `O(T)` determinant differences.  A singleton-sized or otherwise strongly concentrated packet has physical mass at most the one-dimensional envelope `A_omega T L^{C_K}`.  For macroscopic `T` this lies in the light regime once `B` is fixed with adequate spare logarithms, unless many coefficients collectively carry enough mass to make the packet heavy.  In the latter case (1068.19) forces the diagonal/mass ratio small.

So the correct logical statement is:

\[
\boxed{
\text{arbitrary weights may have }\nu_{eff}=1,
\text{ but such a packet cannot be both H4-heavy and diagonal-dominated.}
}
\tag{1068.23}
\]

This is a bypass of Gate D, not a refutation of the abstract participation identity.

---

## 7. Resulting determinant-energy theorem interface

G1006 wrote the exact shared-displacement expansion

\[
\mathcal Q_{phys}
=
\mathcal D_{phys}
+
\sum_{r\ne0}\sum_{t,\nu}
A_r(t)B_r(\nu)W_r(t,\nu).
\tag{1068.24}
\]

After the G1068 heavy/light split:

1. all light packets are already arbitrary-log negligible by (1068.16);
2. on all heavy packets the diagonal part has arbitrary fixed logarithmic saving by (1068.21).

Therefore the only genuinely new arithmetic theorem still required by this determinant-energy route is the **heavy-packet signed off-diagonal covariance**:

> For some fixed `delta>0`, uniformly for one fixed adversarial target and after the exact cleaned Route430 selectors, prove
> \[
> \boxed{
> \left|
> \sum_{\omega\,\mathrm{heavy}}
> \sum_{r\ne0}\sum_{t,\nu}
> A_{\omega,r}(t)B_{\omega,r}(\nu)
> W_{\omega,r}(t,\nu)
> \right|
> \ll
> \mathfrak S_{H4}L^{-2\delta-C_{out}}.
> }
> \tag{1068.25}
> \]
> Every physical selector, one-count, Möbius/Liouville sign already present in the autocorrelation fields, kappa/root-number/orientation factor and literal Fourier-overlap kernel remains inside the sum.

The theorem may exploit cancellation across the whole heavy physical outer family.  It need not prove coefficient diffuseness and it need not control light packets.

This is strictly narrower than the G1006 package `Gate D + Gate O`.

---

## 8. Sign/one-count firewall

The chronology is legal.

* The exact C4 endpoint and determinant parameterization is inherited from frozen G836/G946 and preserves one-count.
* The light/heavy classification uses only the positive physical mass `M_omega`; light packets are then bounded absolutely and removed.  No sign from them is used later.
* Heavy packets retain every arithmetic phase until the G946/G1006 square is formed.
* The weighted diagonal is bounded after positivity only by absolute coefficient envelopes; no Möbius/kappa/root-number sign is claimed from it.
* The remaining theorem (1068.25) uses only the signs still contained inside the already-formed autocorrelation fields and is explicitly the signed off-diagonal part of that same energy.  No pre-square sign is resurrected outside the energy.
* The Goldbach target is fixed adversarially throughout; there is no target averaging.

---

## 9. Diagnostics

`outputs/G1068/checker.py` is standard-library only.  It verifies:

1. `sum |K|^2 / sum |K| <= ||K||_infty` on thousands of random complex slices;
2. the exact `J_1+J_2-1` difference-slice count for integer intervals;
3. the packet diagonal bound under arbitrary zero extension;
4. the heavy-packet ratio algebra
   \[
   D/M\le cL^{B+C}/T;
   \]
5. the aggregate light-packet triangle-inequality deletion;
6. a singleton concentrated example with `D=M`, confirming that G1006's warning is preserved rather than contradicted.

Expected terminal line:

```text
ALL_G1068_DIAGNOSTIC_CHECKS_PASSED
```

The checker verifies finite algebra/combinatorics only.  The H4 Fourier envelope and macroscopic `T` statements are frozen analytic inputs, not finite computations.

---

## 10. Claim ledger

| Claim | Status |
|---|---|
| G836/G946 difference slice is `u=t+h` with exact one-count | frozen proved input |
| actual H4 Fourier/localizer kernel has fixed-polylog pointwise envelope | derived from frozen G609/G647 |
| weighted slice diagonal is bounded by slice `L^infinity` norm | **proved lemma** |
| one packet has only `O(T)` determinant differences | **proved exact combinatorics** |
| packet diagonal `D_omega << A_omega T L^{C_K}` | **proved lemma / new** |
| light physical-mass packets are arbitrary-log negligible before energy | **proved implication / new** |
| heavy packets automatically satisfy a fixed-log weighted diagonal deficit | **proved implication / new** |
| G1006 arbitrary-weight concentration example is false | **NO; it remains true** |
| separate coefficient-diffuseness theorem Gate D is necessary for Route430 determinant endgame | **NO after the heavy/light split** |
| signed `r != 0` heavy-packet covariance (1068.25) | **OPEN** |
| determinant-energy H4 core fully deleted | **NO** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

G1068 improves exactly the **determinant-energy** Route430 hard core.

The weighted diagonal should not be treated as a second independent arithmetic theorem.  The actual H4 kernel already has a fixed-polylog pointwise envelope, the determinant coordinate has only `O(T)` slices, and the endpoint packet has a macroscopic `T^2` envelope.  Splitting by actual physical mass gives a dichotomy:

\[
\boxed{
\begin{array}{ll}
\text{light packet:}& M_\omega\le A_\omega T_\omega^2L^{-B}
\ \Longrightarrow\ \text{delete absolutely},\\[3pt]
\text{heavy packet:}& M_\omega>A_\omega T_\omega^2L^{-B}
\ \Longrightarrow\
\mathcal D_\omega/M_\omega
\ll L^{B+C_K}/T_\omega
=L^{-\omega(1)}\text{ against fixed logs}.
\end{array}
}
\]

Therefore G1006's Gate D is **bypassed** on the actual Route430 endgame.  The remaining determinant-energy obstruction is purely the signed shared-displacement off-diagonal covariance on the heavy packets.

\[
\boxed{\textbf{Determinant-energy core narrowed; no H4 closure. Goldbach remains OPEN.}}
\]
