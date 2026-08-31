# G539 RESULT — the heavy d=1 H4 layer is an exact fixed-target prime-projector/reflection component; no current deletion

Date: 2026-08-31  
Durable child: `goldbach-g539-260831`  
Logical session: `s_57589262969859d99c6d813c`

## Executive verdict

**STRUCTURAL POSITIVE / ANALYTIC NEGATIVE.**

Isolating the heavy `d=1` layer of Route226 produces a substantially sharper theorem interface, but no unconditional arbitrary-logarithmic deletion was found.

For the normalized H4 bulk

\[
\mathcal S=
\sum_{k\asymp K}(\log k)
\sum_{u\asymp X}\mu(u)
\sum_{\substack{E\asymp Q,\ n\asymp Y\\kE+Bun=C}}
\mu(E)\mu(n)W,
\qquad KQ\asymp C,
\qquad BXY\asymp C,
\]

put `d=(Bu,k)`.  On `d=1`:

1. the affine determinant is exactly
   \[
   \boxed{\Delta=C};
   \]
2. the layer has natural absolute support mass
   \[
   \boxed{
   \mathfrak M_1^{\rm abs}\asymp
   \delta_B XY,
   \qquad
   \delta_B=\frac1{\zeta(2)}
   \prod_{p\mid B}\frac1{1+1/p},
   }
   \]
   so it cannot be discarded as a sparse boundary;
3. every fixed `(u,k)` fiber is an exact reflected two-Möbius correlation
   \[
   \sum_t\mu(E_0-Bu t)\mu(n_0+k t)W(t),
   \]
   with determinant `C`;
4. after converting the two inner Möbius factors to Liouville on squarefree support, the **entire sign** becomes a weighted fixed-sum reflection at the single target `C`;
5. most importantly, complete `(k,E)` reassembly on the `d=1` coprime projector has an exact prime formula:
   \[
   \boxed{
   \sum_{\substack{kE=m\\(k,q)=1}}
   \mu(E)\log k
   =
   \sum_{r\mid(q,m)}\mu(r)\Lambda(m/r)
   +\mathbf 1_{m\mid q}\mu(m)\log m.
   }
   \tag{G539.1}
   \]

With `q=Bu` and `m=C-Bun`, one has `(q,m)=(Bu,C)`, so the completed `d=1` layer is a finite divisor correction of fixed-target Möbius–prime correlations:

\[
\boxed{
\sum_u\mu(u)
\sum_n\mu(n)
\sum_{r\mid(Bu,C)}\mu(r)
\Lambda\!\left(\frac Cr-\frac{Bu}{r}n\right)W_{u,n,r},
}
\tag{G539.2}
\]

plus the explicit endpoint atom from (G539.1) whenever it is supported.  In the clean coprime face `(Bu,C)=1`, the completed projector is simply `\Lambda(C-Bun)`.

This is a real structural advance over the generic Route226 weighted target-divisor formulation: **the heavy `d=1` problem is a single-target prime-projector/reflection problem, not an averaging-over-`d` problem.**

But the actual H4 packet is localized to one dyadic `E\asymp Q`, `k\asymp K` component.  That truncated projector is not `\Lambda`; cancellation obtained only after summing all factor cells cannot be assigned to one cell.  None of the audited Titchmarsh, shifted-prime, circle, dispersion, or reflected-Liouville results supplies the required component-localized fixed-target estimate.

Therefore:

\[
\boxed{\text{No unconditional }d=1\text{ H4 deletion is proved by G539.}}
\]

Goldbach remains **OPEN**.

---

## 1. Exact d=1 geometry and mass

For a fixed `(u,k)` let

\[
d=(Bu,k),\qquad
 a=Bu/d,\qquad b=k/d,\qquad C'=C/d.
\]

On `d=1`,

\[
(Bu,k)=1,\qquad a=Bu,\qquad b=k,\qquad C'=C.
\]

Every solution has the exact parameterization

\[
\boxed{
E=E_0-Bu\,t,
\qquad
n=n_0+k t,
}
\tag{1.1}
\]

with common length

\[
T_{u,k}\asymp
\min\left(\frac Q{Bu},\frac Yk\right)
\asymp\frac Q{BX}
\tag{1.2}
\]

on a generic populated bulk cell.  Hence the determinant of the two affine forms is

\[
\boxed{Bu\,n_0+kE_0=C.}
\tag{1.3}
\]

The dyadic density of `(Bu,k)=1` is

\[
\boxed{
\delta_B=
\prod_{p\mid B}(1-p^{-1})
\prod_{p\nmid B}(1-p^{-2})
=
\frac1{\zeta(2)}
\prod_{p\mid B}\frac1{1+1/p}.
}
\tag{1.4}
\]

Thus, up to the inherited smooth/boundary factors,

\[
\#\{u\asymp X,k\asymp K:(Bu,k)=1\}
\asymp\delta_B XK
\]

and therefore

\[
\boxed{
\delta_B XK\,T_{u,k}
\asymp\delta_B XY.
}
\tag{1.5}
\]

This confirms that `d=1` is a mass-scale layer.  It does **not** assert that its signed contribution has this size.

---

## 2. Exact reflected Liouville coordinate

On nonzero Möbius support write

\[
\mu(E)\mu(n)
=\lambda(E)\lambda(n)\mu^2(E)\mu^2(n).
\]

Set

\[
x=Bu\,n,
\qquad C-x=kE.
\]

Complete multiplicativity gives

\[
\lambda(E)\lambda(n)
=\lambda(Buk)\lambda(x)\lambda(C-x).
\]

Including the outer `\mu(u)` and using `\mu(u)\lambda(u)=\mu^2(u)` gives the exact identity

\[
\boxed{
\mu(u)\mu(E)\mu(n)
=\lambda(B)\mu^2(u)\lambda(k)
\lambda(x)\lambda(C-x)
\mu^2(E)\mu^2(n).
}
\tag{2.1}
\]

Thus the `d=1` layer is a fixed-target reflected Liouville component at target `C`, but with indispensable restrictions:

- `x=Bu n` lies in a sparse multiplicative component;
- `u,n,E` retain squarefree selectors;
- `C-x=kE` retains the prescribed factorization `k\asymp K,E\asymp Q`;
- `(Bu,k)=1` is retained;
- the weight contains `\lambda(k)\log k` and the exact H4 smooth tensor.

A theorem about the complete unweighted sum

\[
\sum_{x<C}\lambda(x)\lambda(C-x)
\]

therefore does not automatically estimate this component.

---

## 3. New exact lemma: the d=1 coprime prime projector

For positive integers `q,m` define

\[
\mathcal P_q(m)
:=
\sum_{\substack{kE=m\\(k,q)=1}}
\mu(E)\log k.
\]

Using

\[
1_{(k,q)=1}=\sum_{r\mid(k,q)}\mu(r)
\]

and then `k=rk'`, one obtains

\[
\begin{aligned}
\mathcal P_q(m)
&=\sum_{r\mid(q,m)}\mu(r)
\sum_{k'E=m/r}\mu(E)(\log r+\log k')\\
&=\sum_{r\mid(q,m)}\mu(r)\Lambda(m/r)
+\mathbf 1_{m\mid q}\mu(m)\log m.
\end{aligned}
\]

This proves (G539.1) exactly.

A finite independent check over all `1<=q<50`, `1<=m<100` found zero failures; the maximum floating residual was `8.8818e-16`.

For the H4 equation,

\[
q=Bu,\qquad m=C-Bun,
\]

and

\[
\boxed{(q,m)=(Bu,C).}
\tag{3.1}
\]

Hence

\[
\boxed{
\mathcal P_{Bu}(C-Bun)
=
\sum_{r\mid(Bu,C)}\mu(r)
\Lambda\!\left(\frac Cr-\frac{Bu}{r}n\right)
+\mathcal B_{u,n},
}
\tag{3.2}
\]

where the exact boundary atom is

\[
\mathcal B_{u,n}
=
\mathbf1_{C-Bun\mid Bu}
\mu(C-Bun)\log(C-Bun).
\tag{3.3}
\]

On ordinary long-`Y` bulk support this atom is absent by size, but it must be retained in any endpoint state where that size separation has not been established.

If `(Bu,C)=1`, then (3.2) reduces to

\[
\boxed{
\mathcal P_{Bu}(C-Bun)=\Lambda(C-Bun)
}
\tag{3.4}
\]

apart from the explicit boundary atom.

This is the cleanest exact prime interpretation found for the heavy `d=1` layer.

---

## 4. The component-vs-whole obstruction is real

The Route226 packet fixes a dyadic `E\asymp Q` and complementary `k\asymp K`.  Its actual coefficient is a **truncated** projector

\[
\mathcal P_{q;K,Q}(m)
=
\sum_{\substack{kE=m\\k\asymp K,E\asymp Q\\(k,q)=1}}
\mu(E)(\log k)w_K(k)w_Q(E).
\tag{4.1}
\]

Only after the complete smooth partition over all factor cells is restored does one recover (G539.1).  Therefore:

\[
\boxed{
\text{one dyadic }(K,Q)\text{ component is not a prime weight.}
}
\tag{4.2}
\]

This prevents an illegal inference of the form “the completed Möbius–prime sum cancels, so each `Q` cell cancels.”  Cross-cell cancellation is allowed and may be essential.

The strongest valid conclusion is instead that the completed `d=1` packet is governed by (G539.2), while a component theorem must control the truncated projector itself or preserve localization through the prime reconstruction.

---

## 5. Audit of the requested theorem interfaces

### Titchmarsh divisor technology

Assing–Blomer–Li's uniform Titchmarsh theorem estimates prime weights against `\tau(\sigma n+f)` with arbitrary logarithmic error, and its printed variants allow certain fixed small-conductor character convolutions.  That is extremely close on the **prime side** of (G539.2), but the other H4 coefficient is a localized Möbius / two-Möbius factorization coefficient, not `\tau` or a fixed character convolution.

Opening the coefficient gives the hard fixed-target sum

\[
\sum_n\mu(n)
\Lambda\!\left(\frac Cr-\frac{Bu}{r}n\right),
\]

rather than an ABL theorem input.  Arbitrary coefficient sequences that appear later in their Kloosterman analysis occur after transformations/Cauchy and do not furnish this pre-Cauchy signed black box.

**Verdict: no direct attachment.**

### Fixed-shift Möbius on primes

Lichtman's theorem gains cancellation by averaging the additive shift.  The source explicitly presents the individual fixed-shift assertion as a conjectural problem.

The cleanest G539 face already has

\[
\sum_n\mu(n)\Lambda(C-Bu n),
\]

and even `B=u=1` gives the reflected growing-target correlation

\[
\sum_{n<C}\mu(n)\Lambda(C-n).
\]

Changing `u` changes a **slope**, not a free additive shift, while the adversarial target `C` remains fixed.

**Verdict: no direct attachment.**

### Circle method

After completed coprime reassembly, group `r=un` and write schematically

\[
\sum_{Br+m=C}A_X(r)\Lambda(m).
\]

The corresponding product polynomial has

\[
\|F_B\|_2^2\ll XY(\log N)^{O(1)},
\]

while

\[
\|S_\Lambda\|_2^2\asymp C\log C.
\]

Cauchy therefore gives only

\[
\ll (XYC)^{1/2}(\log N)^{O(1)}
\asymp XY\sqrt B\,(\log N)^{O(1)},
\]

using `C\asymp BXY`.  This is at or above the critical scale, not `XY\log^{-A}N`.  Major-arc Möbius cancellation is not the issue; the missing input is the coupled minor coefficient.

**Verdict: ordinary separated circle norms fail.**

### Dispersion / Kloosterman

The natural `d=1` diagonal already has `XY` mass.  A first Cauchy that turns one Möbius-bearing family into a positive energy spends exactly the sign needed to beat this diagonal.  Current reciprocal/Kloosterman bounds can improve transformed off-diagonal pieces but no audited theorem controls the original signed packet before this sign-spending step.

**Verdict: no pre-Cauchy theorem attachment found.**

### Pointwise reflected Liouville

Mangerel has the correct fixed-sum geometry and proves strict non-extremality of the **whole** reflected Liouville convolution for every sufficiently large target.  The theorem does not give `o(C)`, fixed-proportion quantitative cancellation, or arbitrary log saving, and it does not localize cancellation to the H4 squarefree/factorization component (2.1).

**Verdict: right geometry, insufficient strength and component control.**

### Guo 2026

Guo v3 supplies much stronger quantitative harmonic correlation estimates.  Its arbitrary bounded second-sequence theorem can encode a reflection, but its strong gain is averaged over the translation variable; under reversal this is an average over reflected targets.  G539 has one fixed adversarial `C`.

**Verdict: quantitatively strong near-miss, wrong fixed-target resource.**

---

## 6. Sharp missing d=1 theorem

A direct component theorem sufficient for G539 is:

> For every populated exact H4 tensor with fixed adversarial `C`, `B,X=N^{o(1)}`, `KQ\asymp C`, and all inherited selectors,
> \[
> \boxed{
> \sum_{\substack{u\asymp X,k\asymp K\\(Bu,k)=1}}
> \mu(u)\log k
> \sum_{\substack{E\asymp Q,n\asymp Y\\kE+Bun=C}}
> \mu(E)\mu(n)W
> \ll_A XY(\log N)^{-A}
> }
> \tag{6.1}
> \]
> for every fixed `A>0` (or at least one fixed saving exceeding the inherited H4 ledger).

A cleaner but stronger completed target is the divisor-corrected Möbius–prime estimate

\[
\boxed{
\sum_{u\asymp X}\mu(u)
\sum_{n\asymp Y}\mu(n)
\sum_{r\mid(Bu,C)}\mu(r)
\Lambda\!\left(\frac Cr-\frac{Bu}{r}n\right)
W_{u,n,r}
\ll_A XY(\log N)^{-A},
}
\tag{6.2}
\]

with the boundary atom (3.3) included when supported.

A proof of (6.2) is useful for the actual dyadic H4 component only if it also proves a localization/reassembly statement showing that the saving is not created solely by cancellation between different `Q` cells.

So the precise remaining obstruction after G539 is:

\[
\boxed{
\text{fixed-target, component-localized Möbius–prime/reflected cancellation at determinant }C.
}
\]

---

## 7. Classification

| Claim | G539 verdict |
|---|---|
| `d=1` determinant is exactly `C` | **PROVED exact algebra** |
| `d=1` support has natural mass `\delta_BXY` | **PROVED/inherited density ledger; no signed lower bound claimed** |
| exact weighted reflected Liouville identity | **PROVED exact algebra** |
| coprime prime-projector identity (G539.1) | **PROVED exact algebra; finite-checked** |
| `(Bu,C-Bun)=(Bu,C)` reduction | **PROVED exact algebra** |
| completed coprime face `(Bu,C)=1` gives `\Lambda(C-Bun)` | **PROVED, with explicit endpoint atom guard** |
| one dyadic `(K,Q)` cell equals the full prime projector | **FALSE** |
| ABL uniform Titchmarsh directly estimates the d=1 packet | **NO: wrong second coefficient class** |
| Lichtman shifted-prime theorem gives fixed-C cancellation | **NO: averaging variable mismatch** |
| ordinary circle/Parseval gives arbitrary-log saving | **NO: critical energy** |
| current dispersion/Kloosterman theorem preserves the needed signs before critical Cauchy | **NONE FOUND** |
| Mangerel whole reflected theorem deletes this component | **NO: insufficient strength/component localization** |
| Guo v3 deletes fixed target `C` | **NO: strong reflection encoding spends target averaging** |
| unconditional arbitrary-log d=1 H4 deletion | **NOT PROVED** |
| meaningful component advance | **YES: exact prime-projector/reflection theorem interface (G539.1–2)** |
| Goldbach conjecture | **OPEN** |

---

## 8. Provenance / safeguards

Detailed derivations and primary-source audit are in `outputs/G539/TRACE.md`.

No Goldbach-target average was introduced.  Principal/boundary terms were retained.  The full prime reconstruction was never assigned illegally to a single dyadic component.  No Lean/lake command was run.  No push was performed.  All G539 writes are under `outputs/G539/`.
