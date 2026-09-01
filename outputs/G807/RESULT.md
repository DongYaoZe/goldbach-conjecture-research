# G807 RESULT — optimize the bad-semiprime threshold conditional on certified inputs

Date: 2026-09-01
Target regime: one adversarial sufficiently large fixed even integer `N` throughout.
Overall verdict: **three thresholds must be kept separate. The strict currently frozen bad-count architecture crosses `1.9728` at `a_BV in (1.88057742355,1.88057742356)`. A support-legal optimization of Bado's refined coefficient would cross at `a_cap in (1.75147434130,1.75147434134)` if the still-blocking analytic interfaces are repaired and re-certified. Bado's reported `~1.7510558` is exploratory because it extrapolates the refined correction beyond the region currently proved for that local proposition. Goldbach remains OPEN.**

## 1. What “currently certified” means in this child

G807 distinguishes frozen/hash-valid evidence from unfinished or merely provisional siblings, exactly as required by the task packet.

At the final G807 cutoff the following relevant Wave34 outputs were hash-valid and readable as frozen evidence:

- `G797`: Bado provenance/status only; confirms a single 19-Aug-2026 unpublished author preprint and does not validate its mathematics.
- `G799`: Lichtman interface audit; residue uniformity passes, but Bado Proposition 4.5 is **not closed as written** because of a small-`nu` factorization defect and coefficient/separation obligations.
- `G800`: double Heath–Brown audit; no fatal exponent cell, but **three blocking interface gaps** remain as written (lower Type-II epsilon split, two-log interface, long-coefficient truncation citation/reduction).
- `G801`: one-count/sign audit; central chronology is coherent only after explicit local repairs; verdict **REPAIR / BLOCKING AS WRITTEN**.
- `G802`: singular-series/normalization audit; central normalization agrees, but de-weighting/prime-power and endpoint repairs remain; verdict **REPAIR**.
- `G803`: exact numerical audit at `a=221/125`; the rational inequality is certified, conditional on the source's analytic coefficient formula/support.
- `G805`: independent Bombieri–Vinogradov/linear-sieve bad-semiprime upper bound; frozen as a `proved_lemma` modulo its stated standard literature inputs.

`G798` and `G806` had result material but were not hash-valid at the final G807 status check, and `G804` had no frozen result. They therefore are not used as positive frozen inputs here.

Consequently there is **no frozen Wave34 certificate for the full refined Bado transfer**. The strict answer to “what coefficient architecture is currently certified?” must therefore use G805, not silently assume that the Bado repairs have already been completed.

A separate logical issue is Runbo Li's published `1.9728` lower theorem. It is a genuine published primary-source theorem and is used as the comparison constant throughout this wave, but the dedicated project hostile re-audit G806 was not frozen at this cutoff. Thus G807's strict theorem statement below is first a theorem about the **bad-count coefficient crossing `1.9728`**. Promotion of the combined `(1+a)` consequence inside this project's hostile-audit hierarchy still awaits the frozen G806/end-to-end chain.

## 2. Strict currently frozen coefficient: G805

Frozen G805 proves independently, for `1<a<2`,

\[
B_a(N)\le \left(K_{\rm BV}(a)+o(1)\right)C(N)\frac{N}{(\log N)^2},
\]
with
\[
K_{\rm BV}(a)=8\bigl(2-a-\log(a-1)\bigr).
\tag{2.1}
\]

No Bado anatomy correction is used in this formula. Its derivative is
\[
K'_{\rm BV}(a)=-8\left(1+\frac1{a-1}\right)<0,
\]
so there is exactly one crossing with
\[
\frac{1233}{625}=1.9728.
\]

G807 evaluates the crossing with outward-rounded interval logarithms. The persisted verifier proves
\[
K_{\rm BV}(1.88057742355)-1.9728
\in[1.2627331954,1.2627331954]\times10^{-10}>0,
\]
and
\[
K_{\rm BV}(1.88057742356)-1.9728
\in[-4.4576159287,-4.4576159287]\times10^{-11}<0.
\]
Therefore the unique strict frozen coefficient threshold satisfies
\[
\boxed{1.88057742355<a_{\rm BV}<1.88057742356.}
\tag{2.2}
\]

Hence, **for every fixed `a>a_BV`, the currently frozen G805 bad-count architecture rigorously gives `K_BV(a)<1.9728`.** For every `a<a_BV`, that particular coefficient is above `1.9728`.

This is the answer to the literal optimization question when “currently certified architecture” is interpreted strictly as frozen Wave34 bad-count evidence.

## 3. Refined Bado coefficient: support must not be extrapolated

Bado's refined local coefficient has the schematic form
\[
\frac4L-\Delta(L),
\]
but the improved local proposition audited in this wave only supplies this correction on the support
\[
L\le \frac{125}{221}.
\tag{3.1}
\]
Equivalently, with `L=1-rho`, the refined correction is justified only for
\[
\rho\ge\frac{96}{221}.
\]

This matters precisely when optimizing below the advertised rational value
\[
\frac{221}{125}=1.768,
\]
because then
\[
\tau(a)=\frac{a-1}{a}<\frac{96}{221},
\]
so part of the bad-semiprime range lies outside the proved refined-support interval.

G807 therefore defines the **support-capped** coefficient by using the Bado correction only where (3.1) is available and reverting to the baseline elsewhere. In the saturated range `a<=221/125`, this is
\[
K_{\rm cap}(a)
=4\bigl(2-a-\log(a-1)\bigr)-E_{\rm legal},
\tag{3.2}
\]
where the correction is the fixed support-legal integral
\[
E_{\rm legal}
=\int_{1/2}^{125/221}\frac{\Delta(L)}{L(1-L)}\,dL.
\tag{3.3}
\]

The sign in (3.2) is inherited from the physical chronology audited by G801: the Buchstab layers are globally subtracted, the improved distribution level enlarges a positive lower bound for those layers, and hence the coefficient decreases. G807 never uses an inner Heath–Brown/Mobius sign after an absolute discrepancy norm has erased it.

## 4. Rigorous interval evaluation of the support-legal correction

The double integral defining (3.3) was algebraically reversed and split at the exact rational branch points

\[
\frac19,\quad \frac{29}{221},\quad \frac{25}{128},\quad \frac{19}{96},
\]
and, for the subtracted part after the change of variable `x=s/L`, at
\[
\frac15,\quad \frac29,\quad \frac{29}{125},\quad \frac13.
\]

This reduces `E_legal=E_+-E_-` to six smooth one-dimensional integrals. The persisted script `verify_interval.py` evaluates each piece using interval arithmetic and a rigorous panelwise Simpson remainder
\[
|R|\le \frac{(B-A)^5}{2880}\max_{[A,B]}|f^{(4)}|,
\]
with 128 panels per piece. Exact rational panel endpoints are widened outward before interval evaluation of the fourth derivative.

The resulting certificate is
\[
E_+\in[
0.8247061344005840058698292395688607986,
0.8247061344053912019226871371377008949],
\]
\[
E_-\in[
0.6605306451879969382768585079913866306,
0.6605306451905520389681374696821181663],
\]
and therefore
\[
\boxed{
E_{\rm legal}\in[
0.1641754892100319669016917698867426324,
0.1641754892173942636458286291463142642].
}
\tag{4.1}
\]

This is a numerical theorem about the stated coefficient/support formula; it does not repair the analytic gaps found by G799–G802.

## 5. Conditional support-legal optimum of the refined architecture

On `a<=221/125`, (3.2) is strictly decreasing because
\[
\frac{d}{da}4(2-a-\log(a-1))
=-4\left(1+\frac1{a-1}\right)<0.
\]
Using the enclosure (4.1), G807 proves
\[
K_{\rm cap}(1.75147434130)-1.9728
\in[3.2411500439,3.3147730113]\times10^{-10}>0,
\]
while
\[
K_{\rm cap}(1.75147434134)-1.9728
\in[-4.8799783518,-4.1437486774]\times10^{-11}<0.
\]
Thus the unique support-legal refined crossing is
\[
\boxed{1.75147434130<a_{\rm cap}<1.75147434134.}
\tag{5.1}
\]

A convenient rational test point is
\[
a=\frac{219}{125}=1.752.
\]
The rigorous enclosure is
\[
K_{\rm cap}(219/125)
\in[
1.9679003309117946466105522046465363022,
1.9679003309191569433546890639061079341],
\]
so
\[
1.9728-K_{\rm cap}(219/125)
>0.0048996690808430566.
\tag{5.2}
\]

**Classification of (5.1): `conditional`.** It is a rigorous optimum of the support-capped coefficient **if** the refined local Bado transfer, sign/count repairs, de-weighting and theorem interfaces are all repaired and independently certified. Frozen G799–G802 explicitly say those obligations are not all closed as written, so `a_cap` is not a current theorem exponent.

## 6. Why Bado's `~1.7510558` is only exploratory here

The Bado source reports a numerical optimized threshold near
\[
a_{\rm explor}\approx1.7510558.
\]
That number is smaller than (5.1). The difference is not a quadrature accident. At such an `a`, the lower endpoint `tau(a)` falls below `96/221`, i.e. the corresponding `L=1-rho` exceeds `125/221` on an initial portion of the bad range. Applying the full refined `Delta(L)` there extrapolates it beyond the support for which the audited local proposition supplies the correction.

Therefore G807 does **not** promote `~1.7510558` as a theorem or as the support-certified optimum. It is retained only as an **exploratory optimum of the formally extrapolated coefficient**. A future analytic extension proving the same local correction for the extra `L` strip could legitimately reopen that lower threshold.

## 7. Threshold ledger

| Threshold | Value | Meaning | G807 status |
|---|---:|---|---|
| `a_BV` | `(1.88057742355, 1.88057742356)` | Crossing of frozen independent G805 coefficient `8(2-a-log(a-1))` with `1.9728` | **currently certified coefficient threshold** |
| `a_cap` | `(1.75147434130, 1.75147434134)` | Crossing of refined coefficient with correction clipped to the actually stated support `L<=125/221` | **rigorous numerical/conditional analytic threshold** |
| Bado exploratory | `~1.7510558` | Full refined correction extrapolated into the additional unsupported strip | **exploratory only** |
| advertised rational | `221/125=1.768` | Point where the source's correction support starts exactly at `tau=96/221`; G803 certifies its rational numerical inequality | **numerics pass; full analytic route still blocked in this wave** |

## 8. Sign, support and one-count safeguards used in the optimization

1. The target remains one fixed adversarial even `N`; no averaging over Goldbach targets is substituted.
2. The physical bad semiprime is oriented once by `r<=q`; no factor two is inserted during optimization.
3. Only the surviving outer Buchstab minus sign produces the refined saving. Signs internal to Heath–Brown/Mobius discrepancy terms are considered dead after absolute norms and are never reused.
4. The correction is set to zero outside the proved support `L<=125/221`; this is the decisive difference between `a_cap` and the exploratory lower root.
5. `K_BV` and `K_cap` are both strictly decreasing on their respective optimization intervals, so sign-certified endpoint brackets prove uniqueness of each root.
6. Finite computation is used only to rigorously enclose explicit integrals/root signs, not as evidence for Goldbach over an infinite range.

## 9. Claim-status ledger

- `proved_lemma`: monotonicity and unique crossing of `K_BV`; interval root bracket (2.2); algebraic support-capping rule; reduction of `E_legal` to six one-dimensional integrals; interval enclosure (4.1); conditional coefficient root bracket (5.1); rational test-point margin (5.2).
- `literature`: standard BV/linear-sieve inputs as imported in frozen G805; Runbo Li's published `1.9728` comparison theorem as a published source, noting that the dedicated hostile G806 audit was not frozen at G807 cutoff.
- `conditional`: the use of Bado's refined coefficient after all G799–G802 blocking repairs are supplied and re-certified; the exponent `a=1.752` and optimum `a_cap` under those repaired interfaces.
- `exploratory`: the lower numerical root near `1.7510558` obtained by extending the full refined correction past its currently audited support.
- `open`: full end-to-end certification of Bado's `(1+1.768)` or any stronger exponent; binary Goldbach.

## Final conclusion

The smallest `a` for which the **currently frozen bad-semiprime architecture** gives a coefficient below `1.9728` is characterized by
\[
\boxed{1.88057742355<a_{\rm BV}<1.88057742356.}
\]
The much stronger Bado-shaped architecture, clipped to the support actually supplied by its local proposition, has a rigorously optimized conditional threshold
\[
\boxed{1.75147434130<a_{\rm cap}<1.75147434134,}
\]
and in particular rigorously beats `1.9728` at `a=1.752` **conditional on the outstanding analytic-interface repairs**. The source's still lower `~1.7510558` should remain exploratory until the refined local estimate is proved on the extra support strip. **Goldbach remains OPEN.**
