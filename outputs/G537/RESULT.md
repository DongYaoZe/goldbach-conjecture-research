# G537 RESULT — the M2 mixed wall is a spectral-avoidance problem; Vaughan-before-completion exposes a real Type-I Kloosterman gain but no whole variance subrange

Date: 2026-08-31  
Durable child: `goldbach-g537-260831`

## Verdict

**NEW EXACT TWO-FACTOR / ADDITIVE-RATIO REDUCTION + POSITIVE VAUGHAN TYPE-I COMPONENT GAIN + SHARPENED MISSING THEOREM. NO WHOLE-M2 FIXED-POWER SUBRANGE PROVED. Goldbach remains OPEN.**

G537 attacks the Route225/G518 critical quantity without fully separating the three same-character factors. Two useful reductions survive hostile checking.

First, after the exact injective grouping `x=hp_1`, the triple character product is already a two-spectrum problem:

\[
\boxed{
E_q(c)=\frac1{q-1}\sum_{\chi\ne\chi_0}|A_{q,\chi}|^2|P_{q,\chi}|^2,
}
\tag{537.1}
\]

where `A` is the exact legal `hp_1` coefficient of length

\[
R:=HP=Q^{3\beta-1+o(1)}
\]

and `P` is the remaining prime factor of length

\[
P=Q^{\beta+o(1)}.
\]

Thus `RP=X=QH^2`. The required sub-BDH theorem is not fundamentally a three-independent-factor moment theorem. It is a **negative same-character covariance / spectral-avoidance theorem** saying that the `A`-energy must concentrate on characters on which the remaining prime sum has power-smaller-than-its-unweighted-RMS energy.

Second, the centered product congruence has an exact additive-ratio Fourier form. This gives a legal place to apply Vaughan **before** complete Kloosterman technology. At the critical Vaughan Type-I divisor scale `M=H`, the smooth cofactor has length

\[
L=P/H=Q/P,
\]

so reciprocal completion has dual length

\[
Q/L=P.
\]

The Blomer--Pascadi 2026 bilinear Kloosterman theorem then applies at the exact `P x P` complete scale and gives a genuine fixed-power saving for this **fixed additive-ratio Fourier component** on every compact substrip of

\[
4/7<\beta<7/12.
\]

At equal complete lengths `P=Q^\beta`, their Theorem 1.1 saves, relative to the best complete trivial bound, at least

\[
\boxed{
\delta_{\rm BP}(\beta)=\frac7{18}-\frac{2\beta}{3}
=rac{7-12\beta}{18}>0
}
\tag{537.2}
\]

inside the open M2 strip. Consequently the critical Type-I reciprocal Fourier block has the power bound

\[
\boxed{
Y_{I,H}(a)\ll P^2 Q^{-\delta_{\rm BP}(\beta)+o(1)}
}
\tag{537.3}
\]

uniformly in nonzero additive ratio frequency `a`. This is a real new component gain.

It does **not** close G518. The mixed variance needs the remaining-prime ratio spectrum at its natural scale `P`, whereas (537.3) is only a power saving from the raw `P^2` pointwise scale. Since

\[
\delta_{\rm BP}(\beta)<\beta
\]

throughout M2, (537.3) is still polynomially larger than `P`. Pairing it back with the `hp_1` ratio spectrum by a generic `L^1/L^\infty` argument loses the gain; pairing by `L^2/L^2` returns exactly the G518 critical scale. Thus the current Blomer--Pascadi theorem is **not** a whole mixed-variance attachment, even though Vaughan-before-completion makes it genuinely useful on Type-I Fourier pieces.

The strongest clean successor theorem is therefore a two-factor **`hp`-energy-weighted prime spectral avoidance theorem**, stated in Section 8 below. No audited current theorem proves it on any fixed-power M2 subinterval.

---

## 1. Exact M2 geometry and two-factor grouping

Work on a fixed compact substrip of

\[
\frac47<\beta<\frac7{12},
\]

with the Route194/G477/G518 scales

\[
Q=N^{1/2},\qquad
H=Q^{2\beta-1+o(1)},\qquad
P=Q^{\beta+o(1)},\qquad
P^2=QH.
\tag{537.4}
\]

The G518 product length is

\[
X=HP^2=QH^2=Q^{4\beta-1+o(1)}.
\tag{537.5}
\]

Group one short factor with one prime:

\[
x=hp_1,
\qquad R=HP=Q^{3\beta-1+o(1)}.
\tag{537.6}
\]

As proved already in G495, `H<P` by a fixed power, so `hp` is injective on the legal dyadic M2 boxes. Let

\[
\alpha(x)=\sum_{hp_1=x}a_hb_1(p_1),
\qquad
\gamma(p)=b_2(p),
\]

where the first sum has at most one term. Put

\[
A_{q,\chi}=\sum_{x\sim R}\alpha(x)\chi(x),
\qquad
P_{q,\chi}=\sum_{p\sim P}\gamma(p)\chi(p).
\tag{537.7}
\]

Then the exact G518 identity becomes (537.1). No target averaging and no new Cauchy inequality has been used.

This is already the cleanest character-side statement of what “do not fully separate `H_chi,P1_chi,P2_chi`” means: keep `H_chi P1_chi` as one exact spectrum.

**Status:** `proved_lemma` from G495/G518 plus injective regrouping.

---

## 2. Exact additive-ratio Fourier identity preserving the principal subtraction

Define ratio autocorrelations on `F_q^*` by

\[
R_A(t)=\sum_{x_1\bar x_2=t}\alpha(x_1)\overline{\alpha(x_2)},
\qquad
R_P(t)=\sum_{p_2\bar p_1=t}\gamma(p_2)\overline{\gamma(p_1)}.
\tag{537.8}
\]

The product congruence `x_1p_1=x_2p_2 (mod q)` is exactly

\[
x_1\bar x_2=p_2\bar p_1.
\]

Hence

\[
E_q(c)=
\sum_{t\in\mathbb F_q^*}R_A(t)R_P(t)
-\frac{\bigl(\sum_tR_A(t)\bigr)\bigl(\sum_tR_P(t)\bigr)}{q-1}.
\tag{537.9}
\]

Extend the ratio functions by zero at `t=0` and define the additive transforms

\[
X_q(a)=\sum_{x_1,x_2}\alpha(x_1)\overline{\alpha(x_2)}
 e_q(a x_1\bar x_2),
\]
\[
Y_q(a)=\sum_{p_1,p_2}\gamma(p_2)\overline{\gamma(p_1)}
 e_q(a p_2\bar p_1).
\tag{537.10}
\]

Additive Parseval gives the **exact** formula

\[
\boxed{
E_q(c)
=\frac1q\sum_{a\ne0}X_q(a)Y_q(-a)
-\frac{|\sum_x\alpha(x)|^2|\sum_p\gamma(p)|^2}{q(q-1)}.
}
\tag{537.11}
\]

The final correction is the difference between the additive zero mode `1/q` and the multiplicative principal baseline `1/(q-1)`. It must not be dropped. Thus (537.11) is a legal delta/Kloosterman-facing coordinate that preserves the exact principal subtraction.

`outputs/G537/checker.py` verifies (537.11) with complex finite weights to numerical error below `3e-15`.

**Status:** `proved_lemma`.

---

## 3. Why simultaneous-large-value results alone cannot close the wall

Ignoring only polylogarithmic localizer factors, Parseval gives the marginal scales

\[
\frac1{q-1}\sum_{\chi\ne\chi_0}|A_{q,\chi}|^2\asymp R,
\qquad
\frac1{q-1}\sum_{\chi\ne\chi_0}|P_{q,\chi}|^2\asymp P,
\tag{537.12}
\]

with the principal-character subtraction power-smaller because `R,P<q` on the compact M2 strip.

Normalize

\[
U_\chi=|A_{q,\chi}|^2/R,
\qquad
V_\chi=|P_{q,\chi}|^2/P.
\]

Their separate averages are of natural order one. G518 requires

\[
\frac1{q-1}\sum_{\chi\ne\chi_0}U_\chi V_\chi
\ll N^{-2\eta}
\tag{537.13}
\]

on average over `q` (up to the exact localizer ledger).

This is much stronger than showing that very large values of `U` or `V` are rare. Even if every exceptional character above a large threshold were removed, the bulk where both factors live at their natural RMS sizes still has critical power scale. A successful theorem must show a **bulk anti-correlation**: the `A`-energy must avoid the characters carrying ordinary prime-character energy.

Adam Harper's Theorem 1 in arXiv:2301.04390 proves better-than-square-root **low moments** for ordinary character sums, but the gain is of `log log` type, not a fixed power, and the theorem is not a prime-supported mixed covariance theorem. It therefore cannot imply (537.13).

Likewise, standard Burgess pointwise bounds do not give a sum below its RMS scale; they give cancellation relative to the full length. Such a pointwise input cannot by itself force the weighted second moment in (537.13) to be power-small.

**Conclusion:** simultaneous extreme-large-value control is useful only if upgraded to a weighted bulk covariance theorem. Tail control by itself is not the missing fixed-power theorem.

---

## 4. Prime-product / FKS route misses by exactly one `H`

Friedlander--Kurlberg--Shparlinski, *Products in Residue Classes*, Theorem 1, gives at power level for prime-product variance

\[
R_\pi(P,Q)
\ll Q^{-1}P^4+QP^2
\quad\text{(up to logarithms)}.
\tag{537.14}
\]

Using `P^2=QH`, the two powers are

\[
QH^2,
\qquad
Q^2H,
\]

and the second dominates. If one attaches the remaining short-character factor by the pointwise bound `|H_\chi|^2\ll H^2N^{o(1)}`, the resulting power is

\[
Q^2H^3,
\tag{537.15}
\]

whereas the G518 target scale before the fixed saving is

\[
QX=Q^2H^2.
\tag{537.16}
\]

Thus the stand-alone prime-product theorem misses by exactly

\[
\boxed{H}.
\]

Replacing the pointwise `H^2` by its average scale `H` would remove that miss, but making exactly that replacement **inside the same character family** is the mixed covariance one is trying to prove. It cannot be inserted for free.

This gives a precise no-circularity rule for future uses of prime-product fourth moments.

---

## 5. Large-prime-factor / Titchmarsh coordinate after the `hp` grouping

The G518 large-prime-factor projector becomes four arithmetic variables after grouping. Let

\[
C_{A,P}(d)
=
\sum_{x_1p_1-x_2p_2=d}
\alpha(x_1)\overline{\alpha(x_2)}
\gamma(p_1)\overline{\gamma(p_2)}.
\tag{537.17}
\]

Then exactly

\[
\boxed{
\sum_{q\sim Q}^{\rm prime}E_q(c)
=
\sum_d C_{A,P}(d)\bigl(\omega_Q(d)-\lambda_Q\bigr),
}
\tag{537.18}
\]

with G518's exact convention at `d=0`. For nonzero differences, `|d|\ll X<Q^2`, so `omega_Q(d)` is `0` or `1`.

Thus the Titchmarsh-facing problem is:

> measure, with the exact signed `hp`--prime autocorrelation, whether the difference `x_1p_1-x_2p_2` contains one prime factor `q~Q`, after subtracting its exact principal density.

Current large-prime-factor and triple-convolution technology does not match this range. Even the 2025 Pascadi distribution results reaching exponent `5/8-o(1)` use special well/triply-well-factorable modulus weights or smooth-number factorization. Here the physical prime divisor satisfies

\[
Q=X^{\vartheta+o(1)},
\qquad
\frac34<\vartheta<\frac79,
\tag{537.19}
\]

and the desired statement is a **centered quadratic autocorrelation**, not a first-moment arithmetic-progression theorem. Runbo Li's recent shifted-prime large-prime-factor application likewise does not provide this four-variable centered interface.

No nonempty M2 subrange follows from the audited Titchmarsh/large-prime-factor theorems.

---

## 6. Vaughan before completion: exact critical alignment and what it really buys

This is the most positive new calculation in G537.

Because `b_2(p)` is an inherited legal smooth prime localizer, one may write the prime sum using `Lambda(n)` times a smooth `1/log n` amplitude; prime-power corrections are power-smaller. Apply Vaughan's identity to the **denominator prime in `Y_q(a)`**, not to the already-squared character moment. Choose

\[
U=V=H^{1/2}.
\tag{537.20}
\]

Then both Type-I small factors are at most

\[
UV=H.
\]

Consider a dyadic Type-I small factor `m~M`, `M<=H`, with smooth cofactor length

\[
L_M=P/M.
\]

For fixed `m`, the reciprocal phase is

\[
e_q(a\bar m\,p\bar n).
\]

### 6.1 Far below the critical Type-I scale

Cauchy in the smooth `n` variable followed by additive Parseval over the completed inverse residues gives

\[
Y_{I,M}(a)
\ll P^2\left(\frac{M}{H}\right)^{1/2}N^{o(1)}.
\tag{537.21}
\]

Indeed `P^2=QH` is exactly the identity converting the elementary completion bound to the displayed ratio. Hence every fixed-power range `M<=H Q^{-\kappa}` already has a `Q^{-\kappa/2}` pointwise saving from raw `P^2`.

### 6.2 The critical Type-I face `M=H`

Here

\[
L_H=P/H=Q/P.
\tag{537.22}
\]

Poisson completion of the smooth cofactor gives

\[
\sum_{n\sim L_H}w(n/L_H)e_q(A\bar n)
=
\frac{L_H}{q}
\sum_s \widehat w\!\left(\frac{sL_H}{q}\right)S(A,s;q),
\tag{537.23}
\]

with rapid decay outside

\[
|s|\ll Q/L_H=P
\]

up to polylogarithmic tails. The zero dual frequency is a Ramanujan-sum term and is lower-dimensional/power-smaller here.

The nonzero dual family is therefore a complete bilinear Kloosterman form with **both variable lengths `P`**. Blomer--Pascadi, arXiv:2607.24311, Theorem 1.1 gives

\[
\sum_{p\sim P}\sum_{s\sim P}\alpha_p\beta_s S(ap,s;q)
\ll
\|\alpha\|\|\beta\|q^{1-\delta_{\rm BP}(\beta)+o(1)},
\tag{537.24}
\]

with the worst saving on this M2 interval given by (537.2). Since `||alpha|| ||beta||~P` and `L_H/q=1/P`, each fixed `m` contributes `q^{1-delta_BP+o(1)}`; summing `m~H` gives (537.3).

For `M/H=Q^{-o(1)}`, the unequal-length Theorem 5.5 gives the same fixed-power conclusion on any compact strip away from `beta=7/12`; for a fixed-power drop in `M/H`, (537.21) is already stronger than needed for a component saving.

So Vaughan-before-completion is **not** a dead end: it exposes a certified complete-Kloosterman gain exactly where routine rough completion had a full-frequency obstruction.

### 6.3 Why this still does not prove a G537 subrange

The required mixed energy is not the raw pointwise `P^2` size of `Y_q(a)`. Its natural Fourier RMS scale is `P`. To turn a uniform pointwise estimate for `Y` into (537.11) with only generic control of `X`, one would need the pointwise saving to bridge essentially the whole extra factor `P`.

But

\[
P^2Q^{-\delta_{\rm BP}}/P
=Q^{\beta-\delta_{\rm BP}},
\]

and

\[
\delta_{\rm BP}(\beta)<\beta
\]

by a wide fixed margin throughout M2. At the lower endpoint the BP saving is only `1/126`; it tends to zero as `beta` approaches `7/12`.

Using `L^2` in the additive frequency instead of `L^\infty` avoids this pointwise loss, but it exactly restores the separate ratio-energy / fourth-moment architecture already shown critical in G518.

Therefore **no whole mixed-variance subrange follows from the current BP theorem**, despite the genuine Type-I Fourier gain.

---

## 7. What Vaughan leaves: a balanced rough Type-II corridor

With `U=V=H^{1/2}`, Vaughan's Type-II term can be grouped into bilinear factors

\[
r s\asymp P,
\]

where at power scale

\[
\boxed{
H^{1/2}<r,s<Q^{1/2}.
}
\tag{537.25}
\]

In `Q`-exponents, writing

\[
r=Q^u,\qquad s=Q^v,
\]

one has

\[
\boxed{
\frac{2\beta-1}{2}<u,v<\frac12,
\qquad u+v=\beta.
}
\tag{537.26}
\]

The endpoint identity

\[
P/H^{1/2}=Q^{1/2}
\]

is exact. This corridor is the rough part where the smooth short-dual completion used in Section 6 is unavailable. Completing an arbitrary Type-II coefficient recreates a full `q`-frequency array; fully separating the resulting character factors returns the G518 critical Hölder ledger.

Burgess-type bounds on one plain interval factor would in any event control it relative to its full length, not force its squared character energy below RMS by the fixed power required in (537.13); the actual Vaughan Type-II coefficients are rough divisor/prime convolutions rather than plain interval indicators.

Thus the Type-II corridor remains a genuine live mixed problem. The Type-I success should not be promoted to a whole Vaughan deletion.

---

## 8. Weakest clean successor theorem: `hp`-weighted prime spectral avoidance

The most economical theorem left by G537 is no longer a three-factor statement.

### Spectral-avoidance form

Let `alpha` be the exact legal injective `hp_1` coefficient and `gamma` the remaining legal prime coefficient. A sufficient theorem is: for some fixed `eta>0`, uniformly on compact M2 strips,

\[
\boxed{
\sum_{q\sim Q}^{\rm prime}
\frac1{q-1}
\sum_{\chi\ne\chi_0}
|A_{q,\chi}|^2|P_{q,\chi}|^2
\ll
N^{-2\eta}P
\sum_{q\sim Q}^{\rm prime}
\frac1{q-1}
\sum_{\chi\ne\chi_0}|A_{q,\chi}|^2.
}
\tag{537.27}
\]

Since the final sum on the right has power scale `QR`, this is exactly

\[
\sum_q E_q(c)\ll QRP N^{-2\eta}=QX N^{-2\eta}.
\]

Interpretation: under the probability measure on characters induced by the `hp_1` energy, the remaining prime-character second moment must be a fixed power smaller than its unweighted RMS scale `P`.

This is the **weakest conceptual new input**: it asks only for the covariance that is genuinely missing, with no independent high-moment hypotheses on the two factors.

### Additive-ratio equivalent

By (537.11), the same missing input can be stated as a centered signed estimate for

\[
\sum_{q\sim Q}^{\rm prime}\frac1q
\sum_{a\ne0}X_q(a)Y_q(-a)
\tag{537.28}
\]

after retaining the exact `q(q-1)` correction. A useful new delta/Kuznetsov or Vaughan--Kloosterman theorem must therefore control the **same additive frequency `a` jointly**, not bound `X` and `Y` separately and Cauchy them afterwards.

### Large-prime-factor equivalent

The same theorem is (537.18) with total error `QX N^{-2eta}`. This version asks for centered cancellation of a `Q`-sized prime-factor projector against the exact four-variable `hp`--prime difference autocorrelation.

These three forms are equivalent coordinates of the same missing covariance. Any future theorem can use whichever structure is most natural, but it must preserve the principal subtraction and the common character/additive frequency.

---

## 9. Delta/Kuznetsov and complete-Kloosterman audit

The exact ratio formula (537.11) explains why routine spectralization has stalled.

- Applying Cauchy to the `a` sum separates `X_q(a)` and `Y_q(a)` and returns the critical product of their natural ratio energies.
- Completing the rough prime coefficient before Vaughan gives a full `q`-frequency array, as checked already in G518.
- Vaughan first creates genuine short dual frequency for Type-I pieces, and Blomer--Pascadi then saves a power on those fixed-`a` complete forms.
- But Blomer--Pascadi Theorems 1.1/5.5 treat a fixed Kloosterman multiplier; they do not provide an arbitrary `X_q(a)`-weighted average over the common additive ratio frequency `a` and the prime modulus family `q`.
- The Type-II coefficient remains rough and reintroduces the full-frequency problem.

Therefore a successful delta/Kuznetsov continuation must be a **joint spectral theorem for (537.28)**, or an equivalent Type-II/large-prime-factor theorem. No audited black box has that interface.

The very recent Blomer--Pascadi `q^{-1/32}` saving in the square-root complete Kloosterman range is therefore relevant technology but not a hidden closure of G537.

---

## 10. No nonempty whole-M2 subrange from the tested current inputs

Every tested route retains a fixed-power obstruction throughout the open M2 strip:

1. **simultaneous large values:** tail control does not suppress the natural-size bulk; Harper's low-moment gain is subpower and not the mixed prime theorem;
2. **stand-alone prime-product/FKS:** misses the desired aggregate by exactly `H` after the short factor is maximized;
3. **Titchmarsh / large prime factor:** available first-moment distribution exponents and modulus-weight hypotheses do not reach the centered `Q=X^(3/4..7/9)` projector;
4. **generic delta/Kuznetsov:** separating the two ratio spectra by Cauchy is exactly critical;
5. **Vaughan-before-complete-Kloosterman:** produces a real Type-I pointwise power gain, but the gain is from `P^2`, not below the natural `P` ratio-spectrum scale; Type-II remains rough.

Hence G537 proves **no fixed-positive `eta` for the complete G518 variance on any fixed-power beta subinterval**.

This is not a lower-bound or impossibility theorem. The exact centered variance can in principle be much smaller than its generic scale. The result only isolates the strength and shape of the genuinely new correlation theorem that would be needed.

---

## 11. Claim-status ledger

| Statement | Status |
|---|---|
| G518 triple same-character moment groups exactly to `|A_chi|^2|P_chi|^2` with `A=hp_1` | **proved_lemma / inherited G495-G518** |
| exact additive-ratio identity (537.11), including `q(q-1)` principal correction | **proved_lemma + finite_verified** |
| controlling only exceptional simultaneous large values suffices | **NO; architecture insufficient** |
| Harper 2301.04390 supplies fixed-power mixed prime covariance | **NO / hypothesis and scale mismatch** |
| FKS prime-product theorem plus trivial short-factor weight closes G537 | **NO; exact power miss `H`** |
| current large-prime-factor / triple-convolution theorem proves (537.18) | **NO verified attachment** |
| Vaughan with `U=V=sqrt(H)` makes the critical Type-I dual length equal `P` | **proved algebra** |
| Blomer--Pascadi gives a fixed-power saving for the critical fixed-`a` Type-I complete Kloosterman block on compact `beta<7/12` strips | **literature-dependent proved component estimate** |
| that Type-I pointwise gain alone makes its G537 mixed contribution power-small | **NO; it remains above natural `P` scale** |
| Vaughan Type-II corridor is `sqrt(H)<r,s<sqrt(Q)`, `rs~P` | **proved algebra / standard Vaughan grouping** |
| a current theorem controls the Type-II same-character covariance with fixed power | **OPEN** |
| spectral-avoidance theorem (537.27) | **OPEN; sufficient and essentially exact missing covariance** |
| whole M2 deleted | **NO** |
| Goldbach conjecture | **OPEN** |

---

## Parent-facing reusable statement

> **G537 mixed spectral-avoidance reduction.** On the primitive balanced M2 packet, injectively group `x=hp_1`. The G518 variance is exactly the two-factor same-character moment `(q-1)^-1 sum_{chi!=1}|A_chi|^2|P_chi|^2`, and equivalently the centered additive-ratio correlation
> \[
> E_q=q^{-1}\sum_{a\ne0}X_q(a)Y_q(-a)-\frac{|\sum\alpha|^2|\sum\gamma|^2}{q(q-1)}.
> \]
> This shows that exceptional-character large-value bounds alone cannot close the wall: a fixed-power **bulk negative covariance** is required. The FKS prime-product fourth moment misses by exactly one factor `H` when the short factor is attached trivially. Summing prime moduli gives the exact four-variable centered large-prime-factor projector for `x_1p_1-x_2p_2`, still at `Q=X^(3/4..7/9)`. Vaughan-before-completion is genuinely useful but only componentwise: with `U=V=sqrt(H)`, the critical Type-I divisor `m~H` leaves smooth cofactor `P/H=Q/P`, whose reciprocal dual has length exactly `P`; Blomer--Pascadi therefore gives a fixed-`a` power saving `P^2Q^{-(7-12beta)/18+o(1)}`. This is far above the natural `P` ratio-spectrum scale and does not survive restoration of the common additive frequency by a generic inequality. The rough Type-II corridor is `sqrt(H)<r,s<sqrt(Q)`, `rs~P`. The weakest clean successor is the `hp`-energy-weighted prime spectral-avoidance theorem (537.27), or equivalently a joint `a,q` estimate for the two ratio spectra / centered large-prime-factor projector. No current audited theorem proves it on a nonempty fixed-power M2 subrange.

## Goldbach

**OPEN.** G537 narrows the theorem interface and certifies a genuine Vaughan--Kloosterman component gain, but proves no whole M2 cancellation and no Goldbach theorem.
