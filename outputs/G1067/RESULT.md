# G1067 RESULT — physical determinant-slice energy theorem for H4

Date: 2026-09-02  
Task: `G1067`  
Durable child: `goldbach-g1067-260901`  
Logical session: `s_1c9d34bf125c01abf4f8449c`

## Executive verdict

\[
\boxed{
\begin{array}{c}
\textbf{NEW EXACT PHYSICAL SLICE-BIAS NORMALIZATION AND MASS-WEIGHTED DIFFUSENESS LEMMA;}\\
\textbf{NEW EXACT DIFFUSE-vs-SIGNED-COMPENSATION DICHOTOMY;}\\
\textbf{NO FIXED-LOG C4 ENERGY DEFICIT IS PROVED.}
\end{array}}
\]

Starting from G1006's exact shared-displacement identity, G1067 isolates the actual analytic content of the determinant-slice theorem more sharply.

For every populated determinant slice, define

\[
p_h(t):=\frac{|K_h(t)|}{M_h},
\qquad
\zeta_h(t):=
F(t)G(t+h)\frac{K_h(t)}{|K_h(t)|},
\tag{1067.1}
\]

on `K_h(t) != 0`, where

\[
M_h=\sum_t|K_h(t)|,
\qquad
F(t)=\mu(A_t)\mu(C_t),
\quad
G(u)=\mu(B_u)\mu(D_u).
\]

Then `p_h` is exactly the physical probability measure on the slice and `|zeta_h|=1`. The slice coefficient is

\[
C_h=M_h\,\mathbb E_{p_h}\zeta_h,
\]

so the whole physical energy is exactly

\[
\boxed{
\mathcal Q_{\rm phys}
=
\sum_h M_h\left|\mathbb E_{p_h}\zeta_h\right|^2.
}
\tag{1067.2}
\]

This is the central G1067 result. The remaining H4 problem is a **mass-weighted physical phase-bias theorem**, not merely a cardinality or coefficient-spreading theorem.

The requested estimate

\[
\mathcal Q_{\rm phys}
\ll M(\log N)^{-2\delta}
\tag{1067.3}
\]

for some fixed `delta>0` is **not proved**.

**H4 remains OPEN. Binary Goldbach remains OPEN.**

---

## 1. Frozen starting point

G946 removed the ambient-box Cauchy loss and showed that the physical C4 packet disintegrates exactly by determinant/difference slices `u=t+h`. Its correct normalized energy is

\[
\mathcal Q_{\rm phys}
=
\sum_{h:M_h>0}\frac{|C_h|^2}{M_h},
\qquad
\left|\sum_xz_x\right|^2\le M\mathcal Q_{\rm phys}.
\tag{1067.4}
\]

G1006 then writes one fixed cleaned outer state as

\[
C_h=\sum_tF(t)G(t+h)K_h(t),
\tag{1067.5}
\]

and proves the exact shared-displacement factorization

\[
\boxed{
\mathcal Q_{\rm phys}
=
\sum_r\sum_{t,\nu}
A_r(t)B_r(\nu)W_r(t,\nu),
}
\tag{1067.6}
\]

where

\[
A_r(t)=F(t)F(t+r),
\qquad
B_r(\nu)=G(\nu)G(\nu+r),
\tag{1067.7}
\]

and

\[
W_r(t,\nu)
=
\frac{K_{\nu-t}(t)\overline{K_{\nu-t}(t+r)}}{M_{\nu-t}}.
\tag{1067.8}
\]

The `r=0` expansion term is

\[
\mathcal D_{\rm phys}
=
\sum_h\frac{\sum_t|K_h(t)|^2}{M_h}.
\tag{1067.9}
\]

All of these are frozen exact inputs. No target averaging is introduced in G1067.

---

## 2. New exact slice-bias identity

Define (1067.1). Since

\[
\sum_t p_h(t)=1,
\]

we have term by term

\[
\begin{aligned}
C_h
&=\sum_tF(t)G(t+h)|K_h(t)|\frac{K_h(t)}{|K_h(t)|}\\
&=M_h\sum_tp_h(t)\zeta_h(t).
\end{aligned}
\]

Substitution into (1067.4) proves (1067.2).

Thus if

\[
\beta_h:=\left|\mathbb E_{p_h}\zeta_h\right|,
\tag{1067.10}
\]

then

\[
\boxed{\mathcal Q_{\rm phys}=\sum_hM_h\beta_h^2.}
\tag{1067.11}
\]

The physical energy problem is therefore exactly a statement that the slice phases have small mean on almost all **physical mass**.

For every `eta>0`, define

\[
\mathcal B_\eta:=\{h:\beta_h>\eta\}.
\]

Then trivially but exactly

\[
\boxed{
\mathcal Q_{\rm phys}
\le
\eta^2 M+\sum_{h\in\mathcal B_\eta}M_h,
}
\tag{1067.12}
\]

and conversely

\[
\boxed{
\sum_{h\in\mathcal B_\eta}M_h
\le
\eta^{-2}\mathcal Q_{\rm phys}.
}
\tag{1067.13}
\]

So a fixed-log energy theorem is equivalently approachable as a physical-mass theorem saying that large slice bias occurs only on logarithmically negligible mass.

**Classification:** `proved_lemma / new exact normalization`.

---

## 3. Mass-weighted coefficient diffuseness

G1006 defines

\[
\nu_{\rm eff}(h)
:=
\frac{M_h^2}{\sum_t|K_h(t)|^2}.
\tag{1067.14}
\]

In the probability notation this is simply

\[
\boxed{
\nu_{\rm eff}(h)=\frac1{\sum_tp_h(t)^2}.
}
\tag{1067.15}
\]

Therefore

\[
\boxed{
\mathcal D_{\rm phys}
=
\sum_hM_h\sum_tp_h(t)^2
=
\sum_h\frac{M_h}{\nu_{\rm eff}(h)}.
}
\tag{1067.16}
\]

For a threshold `R>=1`, put

\[
\mathcal B_R^{\rm diff}
:=\{h:\nu_{\rm eff}(h)<R\},
\qquad
M_{\rm bad}(R):=\sum_{h\in\mathcal B_R^{\rm diff}}M_h.
\]

Splitting (1067.16) into good and bad slices gives the new aggregate inequalities

\[
\boxed{
\mathcal D_{\rm phys}
\le
\frac{M}{R}+M_{\rm bad}(R),
}
\tag{1067.17}
\]

and, since `nu_eff(h)<R` on the bad set,

\[
\boxed{
M_{\rm bad}(R)
\le
R\mathcal D_{\rm phys}.
}
\tag{1067.18}
\]

This sharpens G1006's Gate D. A useful physical diffuseness theorem does not need to prove a pointwise lower bound on every determinant slice. It is enough to prove that slices with small participation carry very little **actual physical mass**.

For example, after harmless exponent adjustment, a theorem of the shape

\[
M_{\rm bad}(L^{2\delta_D})
\ll M L^{-2\delta_D},
\qquad L=\log N,
\tag{1067.19}
\]

would make the diagonal logarithmically small.

**Classification:** `proved_lemma / new mass-weighted Gate D interface`.

---

## 4. Diffuseness is neither sufficient nor necessary for the signed theorem

There is a decisive distinction between coefficient spreading and phase cancellation.

### 4.1 Diffuse but fully coherent

Take a slice with `J` equal coefficients:

\[
p_h(t)=1/J,
\qquad
\zeta_h(t)=1.
\]

Then

\[
\nu_{\rm eff}(h)=J,
\]

which may be arbitrarily large, but

\[
\beta_h=1
\]

and the slice contributes its full mass `M_h` to `Q_phys`.

Thus even perfect coefficient diffuseness cannot by itself prove (1067.3).

### 4.2 Low participation but exact cancellation

With two equal weights and phases `+1,-1`,

\[
\nu_{\rm eff}=2,
\qquad
\beta_h=0.
\]

The slice energy vanishes exactly despite small participation.

Therefore diffuseness is **not necessary** for a proof which exploits the signed physical phases before positivity. It is required only by proof architectures that intend to control the shared-displacement off-diagonal absolutely or by positive operator norms.

**Classification:** `proved model obstruction / architecture no-go`, not an assertion that actual H4 slices realize either extremum.

---

## 5. Exact phase-variance identity

Since every `zeta_h(t)` has modulus one,

\[
\boxed{
1-\left|\mathbb E_{p_h}\zeta_h\right|^2
=
\frac12
\mathbb E_{t,t'\sim p_h}
|\zeta_h(t)-\zeta_h(t')|^2.
}
\tag{1067.20}
\]

Hence

\[
\boxed{
M-\mathcal Q_{\rm phys}
=
\frac12\sum_hM_h
\mathbb E_{p_h\times p_h}
|\zeta_h(t)-\zeta_h(t')|^2.
}
\tag{1067.21}
\]

This identity is exact but not itself a saving: the requested estimate `Q_phys << M L^{-2delta}` asks for nearly maximal phase balancing on most physical mass, not merely the existence of phase variation.

It nevertheless identifies the correct direct observable. The hard theorem is a **fixed-target physical phase-equidistribution/bias estimate** for the literal C4 coefficient, with Möbius and Fourier/root-number phases still coupled.

---

## 6. New exact diffuse-vs-compensation dichotomy

Let

\[
\mathcal O_{\rm phys}
:=
\sum_{r\ne0}\sum_{t,\nu}
A_r(t)B_r(\nu)W_r(t,\nu).
\tag{1067.22}
\]

Then from (1067.6),

\[
\boxed{
\mathcal Q_{\rm phys}
=
\mathcal D_{\rm phys}+\mathcal O_{\rm phys}.
}
\tag{1067.23}
\]

Suppose the desired theorem has strength

\[
\mathcal Q_{\rm phys}\le\varepsilon M.
\]

If simultaneously

\[
\mathcal D_{\rm phys}>2\varepsilon M,
\]

then necessarily

\[
\boxed{
\mathcal O_{\rm phys}
=
\mathcal Q_{\rm phys}-\mathcal D_{\rm phys}
<-\varepsilon M.
}
\tag{1067.24}
\]

Therefore an absolute estimate

\[
|\mathcal O_{\rm phys}|\ll\varepsilon M
\]

cannot be the successful mechanism in a regime where the diagonal is not already small. The off-diagonal must instead carry a negative main contribution cancelling the expansion diagonal.

This produces a precise proof-strategy dichotomy:

1. **Diffuse/absolute branch:** prove (1067.19), hence small `D_phys`, then prove a small absolute `O_phys`.
2. **Signed compensation branch:** retain the common displacement and all physical phases and prove
   \[
   \boxed{
   \mathcal O_{\rm phys}
   =-\mathcal D_{\rm phys}
    +O(M L^{-2\delta})
   }
   \tag{1067.25}
   \]
   or prove the total (1067.3) directly.

The second branch is strictly more cancellation-sensitive and does not require coefficient diffuseness first.

**Classification:** `proved_lemma / new exact G1067 architecture dichotomy`.

---

## 7. Why determinant geometry does not prove Gate D

On the raw equal-length physical light-cone box, G946 gives slice lengths

\[
J-|h|,
\qquad |h|<J.
\tag{1067.26}
\]

The two extreme difference slices have one lattice point. Thus determinant geometry itself cannot imply a uniform pointwise lower bound `nu_eff(h)>>L^A` for every populated slice.

This is not a fatal obstruction because those edge fibres may have negligible physical mass. It confirms that (1067.17)--(1067.19), rather than a uniform minimum-participation statement, is the correct Gate D formulation.

More importantly, the actual `K_h(t)` is not merely the indicator of this interval. Frozen G647/G685 give a state-dependent coefficient built from smooth/log weights, target selectors, root-number/kappa data and a punctured Fourier-overlap. No frozen theorem gives a source-legal estimate

\[
\max_t|K_h(t)|
\ll
M_hL^{-A}
\]

on all but logarithmically small physical mass. Therefore actual coefficient diffuseness remains unproved.

---

## 8. Updated literature audit: Guo v4 materially improves the near match, but still does not attach

The current primary record checked on 2026-09-02 is:

Jizhou Guo, *Logarithmic Chowla Correlations Across All Shift Scales*, `arXiv:2608.23500v4`, revised 2026-09-01.

This is a substantial update relative to the v3 description inherited in G647. In particular:

- Theorem 1.1 gives a fixed power-logarithmic two-point Liouville estimate through the full natural shift range outside one exceptional set whose density in **every initial segment** is smaller than every fixed negative power of `log x`.
- Theorem 1.8 gives a fixed power-log bound for all shifts in every fixed polylogarithmic range, with no exceptional shifts.
- Theorem 1.6 gives all fixed moments on shift windows of length at least `x^theta`, `theta>1/3`.
- The progression-of-starts Fourier object is
  \[
  \sum_{Z<y\le2Z}
  \left|
  \sum_{t\le M}\lambda(y+ht)e(\alpha t)
  \right|.
  \tag{1067.27}
  \]

So **shift size itself is no longer the main literature obstruction** for G1067.

However (1067.27) exposes the remaining mismatch sharply: the theorem averages the starting point `y`. In H4 the corresponding start/intercept is determined by one fixed adversarial Goldbach target and the cleaned physical outer state. Restricting a positive start-average to that one physical start yields no density gain. In addition:

1. the endpoint sign before Liouville compression is the nonmultiplicative two-Möbius sequence
   \[
   \mu(A_0+\beta qt)\mu(C_0-\alpha pt);
   \]
2. the Liouville-compressed sequence is sampled on a target-dependent sparse progression/lattice;
3. the physical `K_h(t)` is nonseparable and state-dependent;
4. G1067's energy couples two endpoint autocorrelation fields through the **same displacement** `r`.

No literal theorem in Guo v4 states a fixed-start, fixed-target, physical-kernel determinant-slice energy estimate of the form (1067.3). G1067 therefore uses the paper only as an updated near-match/literature-interface audit, not as a positive proof input.

No withdrawal or correction marker was found on the current arXiv record.

---

## 9. Weakest sufficient successor theorem

The sharpest direct theorem is simply the actual-measure bias estimate suggested by (1067.2).

Let `L=log N`. Prove, uniformly for each hard fixed target state or after the allowed coherent sum over physical outer states before positivity,

\[
\boxed{
\sum_hM_h
\left|\mathbb E_{p_h}\zeta_h\right|^2
\ll
ML^{-2\delta}
}
\tag{1067.28}
\]

for some fixed `delta>0`.

A useful distributional sufficient form is: for some fixed `delta>0`,

\[
\boxed{
\sum_{h:\,|\mathbb E_{p_h}\zeta_h|>L^{-\delta}}
M_h
\ll
ML^{-2\delta}
}
\tag{1067.29}
\]

with a harmless adjustment of exponents/constants. Equation (1067.12) then yields the required energy deficit.

If the future proof uses absolute off-diagonal estimates, it may instead establish the two separate gates:

### Gate D1067 — mass-weighted diffuseness

For some fixed `delta_D>0`,

\[
M_{\rm bad}(L^{2\delta_D})
\ll
ML^{-2\delta_D}.
\tag{1067.30}
\]

### Gate O1067 — absolute shared-displacement covariance

For some fixed `delta_O>0`,

\[
|\mathcal O_{\rm phys}|
\ll
ML^{-2\delta_O}.
\tag{1067.31}
\]

If Gate D1067 is unavailable because physical mass remains concentrated, then the only viable version is the signed compensation theorem (1067.25), not (1067.31).

No audited current theorem proves (1067.28), (1067.29), or the needed combination of (1067.30)--(1067.31) on the exact H4 physical packet.

---

## 10. Diagnostics

`outputs/G1067/checker.py` is standard-library only. It verifies:

1. (1067.2) and (1067.16) on random weighted complex slices;
2. (1067.17)--(1067.18);
3. diffuse-but-coherent saturation;
4. low-participation exact cancellation;
5. one-point edge fibres of the raw `u=t+h` geometry;
6. phase-variance identity (1067.20);
7. the signed compensation implication (1067.24).

The recorded run is:

```text
PASS exact physical slice-bias and participation identities
PASS aggregate bad-mass participation inequalities
PASS diffuse-but-coherent saturation: nu_eff=J while Q=M
PASS low-participation exact phase cancellation example
PASS raw C4 u=t+h geometry contains one-point edge fibres
PASS exact unit-phase pair-variance identity
PASS signed diagonal-compensation dichotomy
ALL_G1067_DIAGNOSTIC_CHECKS_PASSED
```

The checker confirms exact finite algebra only. It is not evidence for an asymptotic Goldbach estimate.

---

## 11. Claim ledger

| Claim | G1067 status |
|---|---|
| G946 physical determinant-slice normalization | frozen proved input |
| G1006 shared-displacement factorization | frozen proved input |
| exact slice-bias identity (1067.2) | **PROVED LEMMA / NEW** |
| participation is inverse collision probability (1067.15) | **PROVED LEMMA / NEW FORM** |
| mass-weighted bad-slice inequalities (1067.17)--(1067.18) | **PROVED LEMMA / NEW** |
| large `nu_eff` alone implies small `Q_phys` | **NO; coherent saturation** |
| large `nu_eff` is necessary for signed cancellation | **NO; two-point opposite-phase example** |
| raw determinant geometry forces pointwise diffuseness | **NO; edge one-point fibres** |
| if diagonal is large, a successful route needs negative off-diagonal compensation | **PROVED EXACTLY / NEW** |
| Guo v4 now gives full-range sparse-exception logarithmic two-Liouville control | **CURRENT PRIMARY LITERATURE / UPDATED** |
| Guo v4 averages away the prescribed H4 physical start at no cost | **NO** |
| actual H4 coefficient diffuseness Gate D1067 | **OPEN** |
| actual shared-displacement cancellation / phase-bias theorem | **OPEN** |
| fixed-log physical C4 energy deficit | **NOT PROVED** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

G1067 does not close H4, but it changes the determinant-energy target in a useful way.

The exact energy is not fundamentally controlled by how many coefficients lie on a slice. It is

\[
\boxed{
\mathcal Q_{\rm phys}
=\sum_hM_h
\left|\mathbb E_{p_h}\zeta_h\right|^2,
}
\]

the squared **physical phase bias** averaged with the exact slice mass.

Coefficient diffuseness has a precise supporting role: it controls the positive expansion diagonal through the participation number, and G1067 gives the mass-weighted form needed to ignore short/concentrated slices. But diffuseness does not itself cancel coherent phases. If the physical diagonal is not already small, then a successful theorem must instead prove a genuinely signed common-displacement cancellation which nearly cancels that diagonal.

The current literature situation also improved overnight: Guo's 2026 paper is now at v4 and gives fixed power-logarithmic Liouville control across the full shift scale outside an all-prefix arbitrarily sparse exceptional set. That removes much of the old shift-range objection. The remaining mismatch is more structural and narrower: H4 fixes the target/start and sparse physical progression and retains a nonseparable physical kernel, whereas the new progression Fourier theorem obtains its strength from an average over starts.

Thus the next honest target is either the mass-sparse physical slice-bias estimate (1067.29), or—if coefficient concentration persists—the signed compensation theorem (1067.25).

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]
