# G571 BLIND PROVISIONAL — common-frequency / gcd-stratified small-m M2 unification

Date: 2026-08-31
Blind fence: written before any access to outputs/G566, Route246, Route247, or G566-derived synthesis.

## Provisional verdict

**INDEPENDENT POSITIVE DERIVATION, WITH TWO GUARDRAILS.**

The complete small-projector family, including the physical primitive face `m=1` and every squarefree proper quotient
\[
1\le m\le L^B,\qquad L=\log N,
\]
admits one exact common-frequency coordinate if the literal fixed-m `h`-Poisson transform is performed **before** any positive moment or character norm that would separate numerator-gcd strata.

The two guardrails are:

1. the identity `m=(q,j)` is exact only on primitive additive-numerator support; on the complete literal family it repairs to
   \[
   \boxed{(q,j)=m(q,N),\qquad m=\frac{(q,j)}{(q,N)}};
   \]
2. the exact equality resonance is absent for every proper `m>1`, but the `m=1` face can contain it; the complete resonance is nevertheless fixed-power negligible by a direct target-divisor count.

No M2 deletion is proved here. The output is a structural unification and a single theorem target.

---

## 1. Accepted literal fixed-m block

From Route201/Route237 and the corrected G547 numerator-gcd infrastructure, one fixed squarefree quotient has the literal pre-positive-moment shape
\[
\mathfrak C_m
=\frac{\mu(m)}{\phi(m)}
\sum_{d\asymp Q/m}^{sf}\mu(d)
\sum_{u=p_1p_2\asymp U}
\sum_h W_{dm,u}(h/H)
 e_d\!\left(Nh\overline{mu}\right),
\tag{P1}
\]
with the inherited unit restrictions, squarefree support and compact tensor/localizer class. Here
\[
Q=N^{1/2},\qquad H=N^{\beta-1/2},\qquad U=P^2=QH,
\qquad 4/7<\beta<7/12.
\tag{P2}
\]
The displayed Route201/G547 coordinate is the complete literal h-family. Route243/G558/G559 isolate the primitive-numerator subfamily by a coprimality expansion; G547 certifies that the omitted numerator-gcd descendants are genuine parts of the same literal projector. Therefore recombining those descendants and applying Poisson directly to (P1) is an exact coordinate change, not a new estimate.

No external analytic theorem is used in this provisional derivation.

---

## 2. Fixed-m h-Poisson before positive moments

For one separated smooth h-localizer, ordinary Poisson gives exactly, up to the harmless Fourier-sign convention,
\[
\sum_h W(h/H)e_d(Nh\overline{mu})
=H\sum_{\substack{k\in\mathbb Z\\
k\equiv N\overline{mu}\pmod d}}
\widehat W(Hk/d).
\tag{P3}
\]
Thus
\[
\boxed{d\mid N-mku.}
\tag{P4}
\]
Now set
\[
\boxed{q=dm,\qquad j=mk.}
\tag{P5}
\]
Then the Fourier coordinate becomes
\[
\boxed{\frac{Hk}{d}=\frac{Hj}{q}},
\tag{P6}
\]
so every fixed squarefree `m<=L^B`, including `m=1`, has the same physical dual scale
\[
\boxed{|j|\asymp Q/H}
\tag{P7}
\]
(up to the repaired polylogarithmic near-top collar of Route243/G559). The incidence becomes
\[
\boxed{\frac qm\mid N-ju.}
\tag{P8}
\]
This is the first key point: the common frequency is `j`, not the fixed-m Poisson index `k`.

---

## 3. Exact primitive-support gcd identity and converse

Assume first primitive additive numerator, equivalently `(N,d)=1` on the fixed-m unit support. From (P3), multiplication by the unit `mu mod d` gives
\[
(k,d)=1.
\]
Since `q=dm` is squarefree and `(d,m)=1`,
\[
(q,j)=(dm,mk)=m(d,k)=m.
\]
Hence
\[
\boxed{m=(q,j)}
\tag{P9}
\]
exactly on primitive numerator support.

Conversely, let squarefree `q~Q` and an integer `j` satisfy `m:=(q,j)<=L^B`. Put
\[
d=q/m,\qquad k=j/m.
\]
Then `(d,k)=1`. If the inherited unit conditions hold and
\[
d\mid N-ju=N-mku,
\]
then
\[
k\equiv N\overline{mu}\pmod d.
\]
Thus the primitive fixed-m Poisson tuples are in exact bijection with the common `(q,j)` incidence stratified by `m=(q,j)`. There is no multiplicity from summing the small m-family.

The coefficient also collapses exactly:
\[
\boxed{\mu(d)\mu(m)=\mu(q)},
\tag{P10}
\]
so the physical modulus sign is retained, not replaced by an absolute coefficient.

---

## 4. Exact numerator-gcd descent: the common j survives

Now keep the complete literal numerator family. Put
\[
a=(d,N).
\tag{P11}
\]
The Poisson congruence in (P3) implies the exact gcd identity
\[
\boxed{(d,k)=(d,N)=a},
\tag{P12}
\]
because `mu` is a unit modulo `d`. Write
\[
d=ar,\qquad N=aN_0,\qquad k=ak_0.
\]
Then
\[
(r,N_0)=1,\qquad (r,k_0)=1,
\]
and (P4) descends to the primitive reduced incidence
\[
\boxed{r\mid N_0-mk_0u.}
\tag{P13}
\]

The admissible projector support inherited by the fixed-small-m family has `(m,N)=1`. Hence
\[
a=(q,N).
\]
With `j=mk=amk_0`,
\[
\boxed{G:=(q,j)=am=m(q,N)}.
\tag{P14}
\]
Therefore the physical quotient is recovered uniquely from the common variables:
\[
\boxed{m=\frac{G}{a}=\frac{(q,j)}{(q,N)}}.
\tag{P15}
\]
The reduced primitive modulus is
\[
\boxed{r=\frac qG},
\tag{P16}
\]
and (P13) becomes
\[
\boxed{
\frac qG\mid \frac N{(q,N)}-\frac j{(q,N)}u.
}
\tag{P17}
\]
Equivalently the original physical modulus `d=q/m` satisfies
\[
\boxed{
\frac{q(q,N)}{(q,j)}\mid N-ju.
}
\tag{P18}
\]
The localizer remains exactly `\widehat W(Hj/q)`; no target-gcd factor changes the common frequency scale.

Thus numerator-gcd descent does not create a second dual variable. It merely enlarges the gcd stratum from `m` to `m(q,N)`.

### Converse on the complete family

Given squarefree `q~Q`, `j`, and fixed target `N`, set
\[
a=(q,N),\quad G=(q,j).
\]
If `a|G` and
\[
m=G/a\le L^B,
\]
then `m|q` and automatically `(m,N)=1` because `q` is squarefree and `a` contains every prime of `q` dividing `N`. Put
\[
d=q/m,\qquad k=j/m.
\]
If the inherited unit restrictions and (P18) hold, then
\[
(d,k)=a
\]
and the original Poisson congruence `k=N\overline{mu} (mod d)` follows. Hence (P14)--(P18) are a true bijective reparameterization, not just a one-way implication.

---

## 5. One-count and small-m family ledger

The common variables determine
\[
\boxed{m=(q,j)/(q,N)}
\]
uniquely. Consequently all squarefree `m<=L^B` form a partition of the admissible `(q,j)` family. There is no external factor `#\{m<=L^B\}` and no double count.

The exact projector weight is simply
\[
\boxed{
\frac{\mu(q)}{\phi((q,j)/(q,N))}.
}
\tag{P19}
\]
If one temporarily returns to fixed-m bookkeeping, the standard elementary sums
\[
\sum_{m\le L^B}\frac1{\phi(m)}\ll_B \log L,
\qquad
\sum_m\frac1{m\phi(m)}<\infty
\tag{P20}
\]
show that even an absolute auxiliary restoration costs at most logarithms. The exact common-coordinate theorem need not pay even that first factor.

---

## 6. Low frequencies, zero mode, resonance and principal term

Let
\[
J:=Q/H.
\]

### Low common frequencies

Use the reduced variables
\[
q=amr,\qquad j=am\ell,\qquad (\ell,r)=1.
\]
For fixed `(a,m,r,ell)`, (P17) places `u` in one reduced residue class modulo `r`, so
\[
\#\{u\asymp U\}\ll U/r+1
\]
after enlarging the semiprime support to all integers. Summing
`|j|<=J_0`, `r~Q/(am)`, the target divisors `a|N`, and the exact `1/phi(m)` weight gives
\[
\boxed{
\mathfrak C_{|j|\le J_0}
\ll Q^2H\frac{J_0}{J}(\log N)^C
+Q^2\frac{J_0}{J}(\log N)^C.
}
\tag{P21}
\]
The second term is power-smaller by `H^{-1}` on compact M2 strips. Hence every fixed-power lower band is power-negligible, and for each requested logarithmic accuracy a sufficiently low polylogarithmic band is arbitrary-log negligible. Smooth Fourier decay supplies the matching polylogarithmic upper truncation. The live common-frequency set is therefore
\[
\boxed{|j|=(Q/H)N^{o(1)}}
\tag{P22}
\]
or the corresponding requested-accuracy polylog collar.

### Zero mode

For `j=0`, the incidence forces `d|N`. In the unified gcd variables this is exactly the reduced-modulus face `r=1`; equivalently `G=q`. The target-divisor count and the exact small-m weight give
\[
\boxed{\mathfrak C_{j=0}\ll HUN^{o(1)}=QH^2N^{o(1)}},
\tag{P23}
\]
which is fixed-power below `Q^2H`. Thus the primitive support has exact zero-mode absence, while the complete numerator-gcd family has a possible deep `r=1` zero face that is nevertheless harmless. This distinction must not be erased.

### Exact equality resonance

If
\[
N=ju,
\tag{P24}
\]
then `u` is a semiprime divisor of the fixed adversarial target, so only `N^{o(1)}` choices occur. For every proper `m>1`, `m|j` together with `(m,N)=1` makes (P24) impossible. The primitive `m=1` face can contain it, but summing the remaining `q~Q` family gives only
\[
\boxed{\mathfrak C_{N=ju}\ll QH N^{o(1)}},
\tag{P25}
\]
a fixed-power saving. Hence the unified theorem may excise resonance without losing a critical component.

### Principal character after reduced multiplicative detection

On `r=q/G>1`, detect (P17) by characters modulo `r`. The principal character contains the coprimality `(ell,r)=1`; it does not vanish identically. The exact Möbius-inversion plus second-Poisson argument of the corrected G559 infrastructure applies verbatim to the reduced variable `ell` because
\[
\widehat W(Hj/q)=\widehat W(H\ell/r).
\]
For one `r`, the complete principal frequency coefficient is divisor-bounded; summing `r`, the small-m weight, and target divisors gives
\[
\boxed{\mathfrak C_{\rm principal}\ll QH^2N^{o(1)}},
\tag{P26}
\]
again fixed-power below `Q^2H`. The `r=1` face is already included in (P23).

Thus the live common-frequency theorem target is genuinely nonprincipal and nonresonant.

---

## 7. Weakest single theorem target

After the proved low-frequency, zero, resonance and principal reductions, define for
\[
a=(q,N),\qquad G=(q,j),\qquad m=G/a,\qquad r=q/G
\]
the exact near-top common-frequency packet
\[
\boxed{
\begin{aligned}
\mathcal U_B(N):={}&
\sum_{\substack{q\asymp Q\\q\ sf}}\mu(q)
\sum_{\substack{j\ {
m in\ the\ near\!\!-top\ collar}\\
a\mid G,\ 1\le G/a\le L^B}}
\frac{\Omega_{q,j}}{\phi(G/a)}\\
&\times
\sum_{u=p_1p_2\asymp U}
\mathbf 1_{\,r\mid N/a-(j/a)u}\,
A_{q,j}(u),
\end{aligned}
}
\tag{P27}
\]
where `Omega_{q,j}` contains the exact smooth factor `\widehat W(Hj/q)` and the inherited finite tensor/localizer class, and `A` contains the exact semiprime coefficients and unit restrictions.

A sufficient **single** theorem is:

> For every fixed `A,B>0`, uniformly for the inherited fixed-target M2 tensor/localizer class, while retaining the physical sign `mu(q)` and the exact gcd selector in (P27),
> \[
> \boxed{\mathcal U_B(N)\ll_{A,B}Q^2(\log N)^{-A}.}
> \tag{P28}
> \]

The outer Poisson amplitude `H` then gives `Q^2H L^{-A}` before Route125 normalization and hence `N L^{-A}` after the exact `H^{-1}` prefactor.

This theorem literally includes:

- primitive M2: `a=1, G=1`, hence `m=1`;
- primitive small proper quotient: `a=1, G=m`;
- every numerator-gcd descendant: `a=(q,N)>1, G=am`;
- all `m<=L^B` without a separate m-sum.

The uniformity in (P28) must **not** allow an arbitrary q-dependent coefficient that can cancel `mu(q)`: that would erase the physical Möbius sign and change the theorem. The weakest useful uniformity is only over the inherited smooth/tensor twists and semiprime coefficient class while keeping `mu(q)` exact.

---

## 8. Finite diagnostic

A transient exact checker, not saved outside the child trace, verified:

- 1,054,164 forward tuples satisfying the Poisson congruence;
- 751,806 independently enumerated converse tuples;
- `d|N-ju`;
- `(d,k)=(d,N)`;
- `G=(q,j)=m(q,N)`;
- `m=G/(q,N)`;
- reduced incidence (P17);
- exact localizer cross-identity `k q = j d`.

These checks are diagnostic only; the identities above are algebraic.

---

## 9. Blind provisional classification

| Claim | Blind G571 status |
|---|---|
| fixed-m `j=mk` common scale | **proved algebra** |
| exact localizer `Hk/d=Hj/q` | **proved algebra** |
| incidence `d|N-ju` | **proved algebra** |
| primitive identity `m=(q,j)` | **proved algebra** |
| complete numerator-gcd identity `(q,j)=m(q,N)` | **proved algebra** |
| converse / no double count | **proved algebra** |
| physical sign becomes `mu(q)` | **proved algebra** |
| low common frequencies | **fixed-power / arbitrary-log removable with fixed-log ledger** |
| zero mode on primitive support | **absent** |
| zero mode on full family | **possible only at r=1; power-small** |
| exact resonance for m>1 | **absent** |
| m=1 resonance | **possible but power-small** |
| principal term | **nonzero but power-small** |
| one single common theorem target exists | **YES: (P27)--(P28)** |
| theorem (P28) currently proved | **NO / OPEN** |
| M2 | **OPEN** |
| Goldbach | **OPEN** |

**Goldbach remains OPEN.**
