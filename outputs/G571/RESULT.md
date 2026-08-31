# G571 RESULT — blind hostile duplicate of G566 common-frequency/gcd-stratified M2 unification

Date: 2026-08-31
Durable child: `goldbach-g571-260831`

## Verdict

\[
\boxed{\textbf{REPAIR / PASS}}
\]

G571 independently confirms the central G566 structural unification:

- for every squarefree `1<=m<=log^B N`, fixed-m `h`-Poisson before positive moments has dual scale `k~Q/(mH)`;
- the change
  \[
  \boxed{j=mk}
  \]
  puts **all** primitive/small-proper quotient faces on the common physical scale
  \[
  \boxed{j\asymp J:=Q/H};
  \]
- the incidence becomes
  \[
  \boxed{d\mid N-jp_1p_2};
  \]
- on the primitive-numerator main layer, with `q=dm`, one has the exact bijection
  \[
  \boxed{m=(q,j)},
  \]
  so `m=1` is literally the gcd-one stratum and all small proper quotients are higher small-gcd strata of one common product-incidence packet;
- the exact projector sign collapses to `mu(q)`, and there is no small-m double count after passing to `(q,j)`.

The one required repair is in G566's **full numerator-descendant wording**. G566 states after G547 descent that
\[
(q/t,j)=am.
\]
This is correct on the post-descent `c=1` layer, but the corrected G558/G559 fixed-m Poisson infrastructure requires a second exact coprimality expansion before Poisson. Writing that expansion factor as `c`, the complete descendant has
\[
\boxed{q=amtcr,\qquad j=amk,\qquad ar\mid N-ju,}
\]
with `(r,k)=1`, and the exact gcd identity is
\[
\boxed{(q/(tc),j)=am.}
\tag{571.1}
\]
In general
\[
\boxed{(q/t,j)=am\,(c,k),}
\tag{571.2}
\]
so the extra `c` cannot be silently omitted. The common `j~Q/H` survives perfectly; only the exact gcd stratum and theorem target need repair.

Therefore G566's main dimension/theorem-interface reduction is valid and promotable **after** replacing its literal full-descendant gcd formula by (571.1) and requiring the successor theorem to include the full `(t,c)` descent/coprimality family.

No new M2 deletion is proved. Goldbach remains OPEN.

---

## 1. Blindness record

G571 was a strict blind duplicate. Before freezing `PROVISIONAL.md`, it did not read:

- `outputs/G566/**`;
- Route246;
- Route247;
- any G566-derived synthesis.

The blind provisional was frozen read-only with SHA-256

```text
4efad4d8dd3d313503e9c6f51ee3d7a45d3291a29f64c504f13df1a8a7285064
```

Only afterward were G566 and Route246/247 opened.

The blind provisional independently found the common-`j` map, primitive gcd bijection, one-count structure, and a common theorem target. Its one overreach was to recombine all numerator-gcd/coprimality layers before Poisson and claim a stronger full-family identity `(q,j)=m(q,N)`. Post-unblinding hostile checking against the corrected G559 infrastructure shows that this is not justified: the exact `c`-expansion must remain visible unless it is explicitly recombined by a separate proof. The frozen provisional is left unchanged as required.

---

## 2. Exact primitive common-frequency map — PASS

Balanced M2 scales are
\[
Q=N^{1/2},\qquad H=N^{\beta-1/2},\qquad U=P^2=QH,
\qquad \frac47<\beta<\frac7{12}.
\]
For one squarefree small quotient, Route201/237 gives
\[
\mathcal C_m
=\frac{\mu(m)}{\phi(m)}
\sum_{d\asymp Q/m}^{sf}\mu(d)
\sum_{h\asymp H}\sum_{u=p_1p_2\asymp U}
W_{dm,h}(u)e_d(Nh\overline{mu})
\]
with inherited unit/squarefree/localizer restrictions.

On the primitive-numerator main Poisson layer,
\[
H\sum_k \widehat W(Hk/d)
1_{k\equiv N\overline{mu}\ (d)}
\]
appears, hence
\[
\boxed{d\mid N-mku.}
\]
Set
\[
q=dm,\qquad j=mk.
\]
Then
\[
\boxed{Hk/d=Hj/q}
\]
exactly, so the fixed-m dual length `Q/(mH)` becomes the common physical length
\[
\boxed{j\asymp J=Q/H.}
\]
The incidence is
\[
\boxed{d\mid N-ju.}
\]

On primitive numerator support `(N,d)=1`; since `mu` is a unit modulo `d`, the Poisson congruence gives `(d,k)=1`. Therefore
\[
(q,j)=(dm,mk)=m.
\tag{571.3}
\]
Conversely, for squarefree `q`, if `m=(q,j)`, `d=q/m`, and `d|N-ju`, then `k=j/m` recovers the original fixed-m Poisson congruence on the inherited unit support. Hence (571.3) is an exact bijection, not an exponent heuristic.

The physical signs also reassemble exactly:
\[
\boxed{\mu(d)\mu(m)=\mu(q).}
\tag{571.4}
\]
Thus the common-coordinate primitive packet is one-count and sign-preserving.

G571's independent finite checker verified this on:

- 1,054,164 forward Poisson tuples;
- 751,806 converse tuples.

Finite checking is diagnostic only; the identities are algebraic.

---

## 3. Small-m family count — no polynomial loss

On the primitive common coordinate, `m` is not an independent family after (571.3): it is determined by `(q,j)`. Hence the entire range
\[
1\le m\le (\log N)^B
\]
is simply the gcd cutoff
\[
(q,j)\le (\log N)^B.
\]
There is no factor `#m`.

The coefficient is exactly
\[
\boxed{\frac{\mu(q)}{\phi((q,j))}.}
\tag{571.5}
\]
Even in auxiliary fixed-m restoration one only pays
\[
\sum_{m\le L^B}\frac1{\phi(m)}\ll_B \log L,
\qquad
\sum_m\frac1{m\phi(m)}<\infty,
\]
so the small quotient family has at worst a fixed logarithmic budget, never a fixed power of `N`.

This confirms G566's claim that primitive and small proper quotients are one fixed-power geometry.

---

## 4. Low common frequencies — PASS with corrected collar wording

Let
\[
J=Q/H.
\]
The corrected G559 infrastructure proves for one fixed quotient that every frequency range separated from the top by a fixed power is negligible, while the literal survivor is a polylog/subpower collar rather than one constant-ratio dyadic block.

After `j=mk`, the same statement is common to every small m:
\[
\boxed{|j|=J N^{o(1)}}
\]
or, for requested logarithmic accuracy,
\[
J(\log N)^{-B(A)}\lesssim |j|
\lesssim J(\log N)^{C(A)}.
\tag{571.6}
\]

Independently, fixing reduced primitive variables and using the one-residue-class count `U/r+1` gives the aggregate low-band ledger
\[
\mathcal C(|j|\le J_0)
\ll Q^2H\frac{J_0}{J}(\log N)^C
+Q^2\frac{J_0}{J}(\log N)^C.
\tag{571.7}
\]
The second term is power-smaller on compact M2 strips. Thus a sufficiently low polylogarithmic common band is arbitrary-log negligible.

---

## 5. Zero, resonance and principal terms — no m=1 discontinuity

### Zero mode

On the strict primitive numerator layer, `j=0` forces the reduced modulus to divide the fixed target while remaining coprime to it, so the critical reduced modulus is absent. In the complete numerator-descended family a deep reduced-modulus-one face may exist; the inherited divisor ledger bounds it by
\[
\ll QH^2N^{o(1)},
\]
fixed-power below `Q^2H`.

Thus G566's “lower-dimensional” zero description is safe, but the strongest exact statement is layer-dependent: primitive zero is absent; the complete descended family can contain only a power-small deep face.

### Exact resonance

Every quotient has the same resonance after the common change:
\[
\boxed{N=ju.}
\tag{571.8}
\]
For proper `m>1`, `m|j` and inherited `(m,N)=1` make (571.8) impossible. For `m=1`, resonance can occur, but then `u` is a semiprime divisor of fixed `N`, giving only `N^{o(1)}` choices; restoring the `q~Q` family gives
\[
\ll QH N^{o(1)}.
\]
So G566 is correct to classify the common resonance as power-small rather than to claim universal exact absence.

### Principal term

The principal character does not become critical at `m=1`. Pre-Poisson, on squarefree primitive numerator support,
\[
\tau_d(\chi_0;Nh)=\mu(d),
\]
so its scale is `HU/phi(m)` and hence fixed-power below the M2 target after Route125 normalization. Post-Poisson, the corrected G559 principal coefficient includes a coprimality mask and is **not identically zero**, but exact Möbius inversion plus Poisson again gives a power-small contribution.

Therefore there is no primitive-face principal discontinuity.

---

## 6. Full numerator-gcd descent — G566 needs one exact repair

G547's exact numerator descent starts with
\[
g=(Nh,d_{\rm phys}),\qquad a=(g,N),\qquad t=g/a,
\]
then
\[
h=t h_0,\qquad d_{\rm phys}=at r_0,
\]
and
\[
e_{d_{\rm phys}}(Nh\bar v)
=e_{r_0}((N/a)h_0\bar v),
\qquad ((N/a)h_0,r_0)=1.
\tag{571.9}
\]
G566 then performs h0-Poisson and writes `j=amk`, obtaining common scale `J` and the c=1 identity
\[
(q/t,j)=am.
\]

However the corrected fixed-m infrastructure G558/G559 says that the coprimality in (571.9) must be treated exactly before Poisson. Expand
\[
1_{(h_0,r_0)=1}
=\sum_{c\mid(h_0,r_0)}\mu(c),
\]
and write
\[
r_0=cr,\qquad h_0=cy.
\]
Then the complete descendant is
\[
\boxed{
q=amtcr,
\qquad h=tcy,
}
\tag{571.10}
\]
and the Poisson amplitude/dual localizer are
\[
\frac{H}{tc},
\qquad
\widehat W\!\left(\frac{Hk}{tcr}\right).
\]
Set
\[
\boxed{j=amk.}
\tag{571.11}
\]
Since `q=amtcr`,
\[
\boxed{\frac{Hk}{tcr}=\frac{Hj}{q}},
\tag{571.12}
\]
so the common physical frequency still satisfies
\[
\boxed{j\asymp Q/H}
\]
**independently of a,t,c,m**.

The reduced Poisson congruence is
\[
r\mid N/a-mku,
\]
so
\[
\boxed{ar\mid N-ju.}
\tag{571.13}
\]
On exact reduced support `(r,k)=1`. Therefore
\[
\boxed{(q/(tc),j)=(amr,amk)=am.}
\tag{571.14}
\]
Moreover, because the exact descent has `(m,N)=1` and the reduced non-target factors are coprime to `N/a`,
\[
\boxed{a=(q/(tc),N),}
\]
so the physical quotient is recovered uniquely within each `(t,c)` layer:
\[
\boxed{
m=
\frac{(q/(tc),j)}{(q/(tc),N)}.
}
\tag{571.15}
\]

By contrast,
\[
(q/t,j)=(amcr,amk)
=am(c,k),
\tag{571.16}
\]
and no exact condition forces `(c,k)=1`. Thus the unqualified G566 formula `(q/t,j)=am` does not cover the complete corrected `c` family.

A sampled exact checker verified 120,000 corrected `c`-layer tuples; in 2,546 of them
\[
(q/t,j)>am,
\]
while (571.14) always held. This is a finite diagnostic of the algebraic distinction, not the proof of it.

### Sign ledger on the repaired layer

The original projector coefficient is
\[
\frac{\mu(d_{\rm phys})\mu(m)}{\phi(m)}.
\]
The exact coprimality expansion contributes `mu(c)`. With
`d_phys=atcr`, squarefreeness gives
\[
\mu(d_{\rm phys})\mu(c)\mu(m)
=\boxed{\mu(a)\mu(t)\mu(r)\mu(m)}.
\tag{571.17}
\]
Thus no sign is lost. In reduced-modulus language, with
\[
\widetilde q:=q/(tc)=amr,
\]
the signed coefficient is
\[
\boxed{\frac{\mu(t)\mu(\widetilde q)}{\phi(m)}}
\tag{571.18}
\]
with the Poisson amplitude `H/(tc)`.

The factor `c` disappears from the final Möbius sign only after the exact cancellation (571.17); it may not be dropped before that algebra.

---

## 7. Converse and family restoration on the repaired descended packet

Fix an exact `(t,c)` descent layer and put
\[
\widetilde q=q/(tc).
\]
Given `N`, `\widetilde q`, and `j`, define
\[
a=(\widetilde q,N),
\qquad
G=(\widetilde q,j).
\]
If `a|G`, set
\[
m=G/a,
\qquad
r=\widetilde q/G,
\qquad
k=j/(am).
\]
Then `(r,k)=1`. If the inherited unit conditions and
\[
ar\mid N-ju
\]
hold, one recovers
\[
r\mid N/a-mku,
\]
which is exactly the descended Poisson congruence. Thus the common-coordinate map is bijective **within each exact `(t,c)` layer**, and `m` is again uniquely determined.

There is therefore no small-m double count after the repair. The remaining `t,c` families are genuine descent/inclusion-exclusion layers, not quotient multiplicity.

Their restoration is logarithmic rather than polynomial: the exact Poisson amplitude carries `1/(tc)`, with `tc` constrained by the physical h-support, so harmonic/divisor restoration costs at most fixed logarithmic factors. A future arbitrary-log theorem can pay them, but it must either include all layers jointly or be uniform enough to be applied to each layer before harmonic restoration.

---

## 8. Weakest single corrected theorem target

Let
\[
M_0=(\log N)^B,
\qquad J=Q/H.
\]
For the exact descended packet define
\[
\widetilde q=q/(tc),
\qquad
 a=(\widetilde q,N),
\qquad
 G=(\widetilde q,j),
\qquad
 m=G/a,
\qquad
 r=\widetilde q/G.
\]
The complete near-top target may be written schematically as
\[
\boxed{
\begin{aligned}
\mathcal T^{\rm full}_B(N)
:={}&
\sum_{t,c}\frac1{tc}
\sum_{\substack{q\asymp Q\\q\ sf}}
\mu(t)\mu(\widetilde q)
\sum_{\substack{j\ {
m in\ }(571.6)\\
a\mid G,\ 1\le G/a\le M_0}}
\frac{\Omega_{t,c,q,j}}{\phi(G/a)}\\
&\times
\sum_{u=p_1p_2\asymp U}
A_{t,c,q,j}(u)
\mathbf 1_{\,ar\mid N-ju},
\end{aligned}
}
\tag{571.19}
\]
where `Omega` and `A` range only over the inherited legal smooth/tensor/localizer class and exact unit/squarefree selectors.

The outer h-Poisson amplitude `H` has been factored out of (571.19). The **weakest single useful theorem** is:

> For every fixed `A,B>0`, uniformly for fixed adversarial even `N`, compact M2 beta strips, the exact `(t,c)` descent layers, and the inherited legal tensor/localizer class, while preserving the Möbius coefficient in (571.19),
> \[
> \boxed{
> \mathcal T^{\rm full}_B(N)
> \ll_{A,B}Q^2(\log N)^{-A}.
> }
> \tag{571.20}
> \]

Multiplying back the Poisson amplitude and the exact Route125 `H^{-1}` normalization leaves the same `Q^2=N` target.

The theorem must **not** be uniform under an arbitrary q-dependent sign that can cancel the surviving Möbius coefficient. Acceptable uniformity is over the inherited smooth/tensor twists and exact small quotient/descent masks while retaining `mu(t)mu(tilde q)` (or the equivalent exact sign (571.17)).

Equation (571.20) simultaneously covers:

- primitive M2 (`t=c=1`, `a=1`, `m=1`);
- every primitive small proper quotient (`t=c=1`, `a=1`, `m>1`);
- every target/numerator gcd descendant (`a>1`);
- every corrected h-coprimality descendant (`c>1`);
- all squarefree `m<=L^B` with no separate m-family payment.

No audited existing theorem is asserted to prove (571.20). This is the unified missing theorem.

---

## 9. Comparison with G566 / Route246 / Route247

### Items that PASS exactly

G571 independently agrees with G566 on:

1. fixed-m Poisson length `Q/(mH)`;
2. common frequency `j=mk` on primitive support;
3. common scale `j~Q/H`;
4. incidence `d|N-ju`;
5. exact primitive bijection `m=(q,j)`;
6. `m=1` as gcd-one stratum;
7. physical sign reassembly `mu(d)mu(m)=mu(q)`;
8. quotient-independent resonance `N=ju` and its power-small status;
9. no new principal main at `m=1`;
10. conductor-square fixed-power geometry unchanged by polylogarithmic m;
11. the strategic conclusion that primitive and small proper quotients should be attacked by one joint common-frequency/covariance theorem rather than unrelated fixed-m theorems.

Route246/247's summary of the **primitive-numerator common-frequency candidate** is therefore correct.

### Item requiring repair before hostile promotion

The full numerator-descendant formula must include G559's corrected coprimality layer. Replace
\[
(q/t,j)=am
\]
by the exact complete-layer formula
\[
\boxed{(q/(tc),j)=am}
\]
and include `(t,c)` in the successor theorem. The common frequency itself is unchanged.

Hence the correct certification label is
\[
\boxed{\textbf{REPAIR/PASS}},
\]
not FAIL.

---

## 10. Claim classification

| Claim | G571 verdict |
|---|---|
| strict blind fence before provisional freeze | **PASS** |
| primitive `j=mk` common-frequency map | **proved independently** |
| common scale `j~Q/H` | **proved independently** |
| primitive incidence `d|N-ju` | **proved independently** |
| primitive gcd identity `m=(q,j)` | **proved independently** |
| primitive converse/bijection | **proved independently** |
| small-m family creates polynomial multiplicity | **NO** |
| physical primitive sign becomes `mu(q)` | **proved independently** |
| low common-frequency bands | **negligible with corrected polylog collar** |
| primitive zero mode | **absent** |
| full deep zero layer | **possible but power-small** |
| proper-m resonance | **absent** |
| m=1 resonance | **possible but power-small** |
| principal term | **nonzero representation-dependent, but power-small** |
| G547 numerator descent preserves a common j | **PASS** |
| G566 full formula `(q/t,j)=am` after corrected h0-Poisson | **REPAIR REQUIRED** |
| corrected full formula `(q/(tc),j)=am` | **proved algebra** |
| corrected full sign (571.17) | **proved algebra** |
| one t,c-uniform theorem covers m=1 and all small proper quotients | **YES, interface statement** |
| theorem (571.20) currently proved | **OPEN** |
| M2 deleted | **NO / OPEN** |
| Goldbach conjecture | **OPEN** |

## Bottom line

The valuable part of G566 survives hostile blind replay: **primitive M2 and every polylogarithmically small proper quotient are genuinely one common-frequency problem.** The fixed quotient is not a new power-scale dimension; on primitive support it is exactly the gcd stratum `(q,j)`.

The only repair is bookkeeping at the complete numerator/coprimality level. Once G547's numerator descent is followed by the corrected G559 coprimality Poisson expansion, the common frequency remains unchanged but the exact gcd must be taken after removing both descent cofactors `t` and `c`. The full successor theorem is therefore (571.20), not a c=1-only theorem silently declared uniform over descendants.

**Goldbach remains OPEN.**
