# G842 RESULT — nonseparable four-structure relative trace and primitive-shell compression

Date: 2026-09-01  
Durable logical session: `s_fae086d27f04251c94d95dcd`

## Verdict

\[
\boxed{\textbf{EXACT NONSEPARABLE RELATIVE-TRACE TRANSFORM + FIXED-POWER HIGH-SHELL DELETION}}
\]

but

\[
\boxed{\textbf{NO COMPLETE }K^{-\delta}\textbf{ GAIN ON THE FULL LOW-EXCESS M1 PACKET.}}
\]

G842 finds a coherent transform of the G736/G787 favorable-coprime dual-resonance packet that never tensorizes the two circle factors and never takes a positive norm in either Möbius or centered-semiprime family before the new gain is extracted.

The first new point is an exact correction to the way the G787 obstruction was phrased. On the G736 favorable-coprime circle sector,

\[
(q_1c_2,c_1)=(q_2c_1,c_2)=1,
\]

the dual resonance

\[
\nu=h_1q_1c_2-h_2q_2c_1+m c_1c_2
\]

satisfies

\[
\boxed{(\nu,c_1c_2)=1.}
\tag{0.1}
\]

In particular `nu=0` is impossible on this sector. The genuine identity obstruction appears only **after coherent primitive-frequency inversion**, as the `d=1` geometric shell described below.

Put

\[
C:=c_1c_2,
\qquad
X_i:=a_0b_i-N_0.
\]

The favorable conditions imply `(c_1,c_2)=1`. Define the CRT relative quotient coordinate `rho mod C` by

\[
\boxed{
\rho\equiv X_1\overline{q_1}\pmod{c_1},
\qquad
\rho\equiv X_2\overline{q_2}\pmod{c_2}.
}
\tag{0.2}
\]

Then the two G736 reciprocal phases collapse **exactly and coherently** to one additive character:

\[
\boxed{
 e_{c_1}\!\left(\nu X_1\overline{q_1c_2}\right)
 e_{c_2}\!\left(\nu X_2\overline{q_2c_1}\right)
 =e_C(\nu\rho).
}
\tag{0.3}
\]

Moreover the primitive numerator pair `(h_1,h_2)` together with the Poisson integer `m` is equivalent to one integer `nu` with `(nu,C)=1`. Therefore, for one fixed smooth common-quotient cell `W(r_0/R)`, the complete two-circle/common-`r_0` resonance can be written as the single nonseparable trace

\[
\boxed{
\mathcal T_C(\rho)
:=R\sum_{\substack{\nu\in\mathbf Z\\(\nu,C)=1}}
\widehat W\!\left(\frac{R\nu}{C}\right)e_C(\nu\rho).
}
\tag{0.4}
\]

All four physical arithmetic structures remain outside this trace **linearly**:

\[
\mu(q_1)\mu(q_2)
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}.
\tag{0.5}
\]

No Kloosterman tensor lift is needed.

Möbius inversion of `(nu,C)=1`, followed by ordinary one-dimensional Poisson summation, gives the exact geometric relative-trace formula

\[
\boxed{
\mathcal T_C(\rho)
=C\sum_{d\mid C}\frac{\mu(d)}d
\sum_{k\in\mathbf Z}
W\!\left(\frac{\rho-kC/d}{R}\right).
}
\tag{0.6}
\]

This is the main G842 transform. It turns the two-modulus dual-resonance packet into a **signed primitive divisor-shell trace on one relative quotient coordinate**. The shell combination is kept coherent; (0.6) is not a positive decomposition.

It also gives a genuine fixed-power component result. Let

\[
V:=\frac CR.
\]

On G736's natural M1 circle scales `c_1,c_2\asymp Q` and `R\asymp QK^{-o(1)}`, one has `V=QK^{o(1)}`. For a compact fixed-complexity physical `r_0` cell and `1\le Y\le V`, the tail

\[
\mathcal T_C^{\ge Y}(\rho)
:=C\sum_{\substack{d\mid C\\d\ge Y}}
\frac{\mu(d)}d
\sum_k W\!\left(\frac{\rho-kC/d}{R}\right)
\]

obeys uniformly in `rho`

\[
\boxed{
|\mathcal T_C^{\ge Y}(\rho)|
\ll C\,C^{o(1)}\left(Y^{-1}+V^{-1}\right).
}
\tag{0.7}
\]

Taking `Y=K^eta` on a compact strict M1 cell gives

\[
\boxed{
\mathcal T_C^{\ge K^\eta}
\ll K^{-\eta+o(1)}\times(\text{identity-shell scale}).
}
\tag{0.8}
\]

After this pointwise trace gain is obtained, the four outer arithmetic signs may be spent by the inherited positive envelope. In the same G736 normalization, the high relative-shell component is therefore

\[
\boxed{
\ll ARK^{2-\eta+o(1)}.
}
\tag{0.9}
\]

Thus G842 does obtain the requested fixed `K` power on a rigorously isolated part of the low-excess favorable-coprime packet.

The remaining hard object is now sharply localized. It consists only of

\[
\boxed{d<K^\eta,}
\tag{0.10}
\]

and necessarily contains the `d=1` orbit. That orbit is

\[
\boxed{
\mathcal T_C^{(1)}(\rho)
=C\sum_k W\!\left(\frac{\rho-kC}{R}\right).
}
\tag{0.11}
\]

On the exact physical support `E_i=a_0b_i-q_ir_0-N_0=0`,

\[
X_i=q_ir_0,
\qquad
\rho\equiv r_0\pmod C.
\tag{0.12}
\]

Since the physical cell has `r_0\asymp R\ll C`, (0.11) is exactly the common-quotient identity orbit. It is not a spurious spectral zero mode and it carries no pointwise power saving. Coherent inversion has therefore moved the obstruction from “`nu=0`” to the correct geometric place: **the physical identity shell**.

There is nevertheless exact global cancellation in the full relative coordinate:

\[
\boxed{
\sum_{\rho\bmod C}\mathcal T_C(\rho)=0,
}
\tag{0.13}
\]

because every dual frequency is primitive and hence nonzero modulo `C`. Equivalently, in the geometric formula the proper divisor shells cancel the identity shell when all `rho mod C` are sampled uniformly. The physical M1 coefficient does not sample `rho` uniformly; it attaches the four structured coefficients (0.5) to a sparse affine/semiprime set. The missing theorem is therefore now a **small-shell four-structure relative-trace discrepancy theorem**, not an ambient tensor large-sieve estimate.

G842 does not prove that theorem. It also does not prove that the non-favorable circle sectors are negligible. Consequently whole M1 remains open and binary Goldbach remains open.

---

## 1. Frozen starting point and sign discipline

The fixed adversarial even target `N` is never averaged.

G736 supplies the pre-determinant two-delta packet

\[
E_i=a_0b_i-q_ir_0-N_0,
\qquad i=1,2,
\tag{1.1}
\]

with one common physical quotient `r_0`, both exterior Möbius signs, and both true centered semiprime coefficients. On the critical strict-M1 scale,

\[
Q=N^{1/2},
\qquad A=Q/K,
\qquad R=QK^{-o(1)},
\tag{1.2}
\]

and the maintained positive envelope is

\[
\boxed{ARK^2N^{o(1)}.}
\tag{1.3}
\]

After the two delta expansions and Poisson in the common quotient, G736 obtains

\[
\nu=h_1q_1c_2-h_2q_2c_1+m c_1c_2,
\tag{1.4}
\]

with material size `|nu|\ll c_1c_2R^{-1}(\log N)^B`, and on the favorable sector

\[
(q_1c_2,c_1)=(q_2c_1,c_2)=1
\tag{1.5}
\]

the reciprocal kernel is

\[
 e_{c_1}\!\left(\nu X_1\overline{q_1c_2}\right)
 e_{c_2}\!\left(\nu X_2\overline{q_2c_1}\right),
\qquad X_i=a_0b_i-N_0.
\tag{1.6}
\]

G787 Kloostermanizes (1.6) by two independent finite Fourier inversions and proves that the resulting tensor lift is norm preserving. G842 deliberately does **not** use that tensor lift. It sums the complete primitive dual frequency coherently first.

No physical sign in (0.5) is used after a positive norm and then reused. The only absolute-value step in the positive component theorem occurs after the pointwise trace gain (0.7) has already been obtained.

---

## 2. Primitive dual resonance is automatically a unit

### Lemma 2.1

Assume (1.5). Then

\[
(c_1,c_2)=1
\tag{2.1}
\]

and every `nu` in (1.4) satisfies

\[
(\nu,c_1)=(\nu,c_2)=1.
\tag{2.2}
\]

Hence `(nu,C)=1` for `C=c_1c_2`.

### Proof

If a prime divided both `c_1` and `c_2`, it would divide `(q_1c_2,c_1)`, contradicting (1.5). Thus (2.1) holds.

Reduce (1.4) modulo `c_1`:

\[
\nu\equiv h_1q_1c_2\pmod{c_1}.
\tag{2.3}
\]

The circle numerator `h_1` is primitive modulo `c_1`, and `q_1c_2` is a unit modulo `c_1` by (1.5). Therefore `nu` is a unit modulo `c_1`. The same argument modulo `c_2` gives

\[
\nu\equiv-h_2q_2c_1\pmod{c_2}
\]

and proves (2.2). CRT gives `(nu,C)=1`. ∎

### Consequence for G787

G787's statement that the favorable dual packet has a possible `nu=0` flat reciprocal slice is too broad. On the favorable-coprime sector used for its exact kernel, `nu=0` cannot occur for material `c_i>1`.

This does **not** invalidate G787's Parseval/tensor no-gain theorem. It corrects only the zero-mode diagnosis. Outside the favorable sector, G842 makes no such claim.

**Classification:** `proved_lemma`.

---

## 3. The CRT relative quotient coordinate

Under (1.5), `q_1` is a unit modulo `c_1` and `q_2` is a unit modulo `c_2`. Define `rho mod C` by (0.2).

An explicit CRT representative is

\[
\rho\equiv
X_1\overline{q_1}\,c_2\overline{c_2}_{c_1}
+
X_2\overline{q_2}\,c_1\overline{c_1}_{c_2}
\pmod C.
\tag{3.1}
\]

Now

\[
\begin{aligned}
 e_C(\nu\rho)
={}&
 e_{c_1}\!\left(
 \nu X_1\overline{q_1}\,\overline{c_2}_{c_1}
 \right)\\
&\times
 e_{c_2}\!\left(
 \nu X_2\overline{q_2}\,\overline{c_1}_{c_2}
 \right),
\end{aligned}
\]

which is exactly (0.3).

Thus the two moving reciprocal phases are not intrinsically a tensor object on the favorable sector. They are the two CRT components of a **single relative additive character**.

This recoding is performed before any positive norm. The four physical arithmetic structures remain entries of one signed outer coefficient.

**Classification:** `proved_lemma`.

---

## 4. Bijection from circle numerators to the primitive relative frequency

G736 gives

\[
h_1\equiv \nu\overline{q_1c_2}\pmod{c_1},
\qquad
h_2\equiv-\nu\overline{q_2c_1}\pmod{c_2}.
\tag{4.1}
\]

By Lemma 2.1, every resonance arising from primitive `(h_1,h_2)` gives `(nu,C)=1`.

Conversely, fix any integer `nu` with `(nu,C)=1`. Equations (4.1) determine unique primitive residues `h_1 mod c_1` and `h_2 mod c_2`. The quantity

\[
\nu-h_1q_1c_2+h_2q_2c_1
\]

is divisible by both `c_1` and `c_2`, hence by `C`; this determines a unique integer `m` in (1.4).

Therefore

\[
\boxed{
(h_1,h_2,m)
\longleftrightarrow
\nu\in\mathbf Z,\quad(\nu,C)=1
}
\tag{4.2}
\]

is an exact bijection after the fixed circle moduli and physical variables are frozen.

This is the reason the complete two-circle resonance should be summed as one primitive relative frequency rather than expanded into two full Kloosterman Fourier vectors.

**Classification:** `proved_lemma`.

---

## 5. Exact nonseparable primitive relative trace

Absorb the fixed smooth physical `r_0` localizer and the two delta kernels into one normalized smooth weight `W(r_0/R)` as in G736's common-quotient Poisson step. With

\[
\widehat W(y)=\int_{\mathbf R}W(x)e(-xy)\,dx,
\tag{5.1}
\]

G736's Poisson factor is

\[
R\widehat W(R\nu/C).
\]

Using (0.3) and the bijection (4.2), the complete favorable-coprime numerator packet is exactly (0.4):

\[
\mathcal T_C(\rho)
=R\sum_{(\nu,C)=1}
\widehat W(R\nu/C)e_C(\nu\rho).
\tag{5.2}
\]

The complete local four-structure packet therefore has schematic form

\[
\boxed{
\mathfrak F_{842}^{\rm fav}
=
\sum_X
\mu(q_1)\mu(q_2)
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}
\,\mathcal H_X\,
\mathcal T_{C_X}(\rho_X),
}
\tag{5.3}
\]

where `H_X` retains the exact normalized delta weights, common one-count data, low-excess masks, and fixed legal localizers. Equation (5.3) suppresses only normalization factors already present in G736; the new trace (5.2) and the four arithmetic slots are exact.

No tensor positive norm has occurred.

**Classification:** `proved exact transform` on the favorable-coprime G736 sector.

---

## 6. Geometric side: signed primitive divisor shells

Open the primitive condition by Möbius inversion:

\[
1_{(\nu,C)=1}=\sum_{d\mid(\nu,C)}\mu(d).
\tag{6.1}
\]

Then

\[
\mathcal T_C(\rho)
=R\sum_{d\mid C}\mu(d)
\sum_{n\in\mathbf Z}
\widehat W\!\left(\frac{Rdn}{C}\right)
 e\!\left(\frac{dn\rho}{C}\right).
\tag{6.2}
\]

Apply the elementary Poisson identity

\[
\sum_{n\in\mathbf Z}
\widehat W(n/L)e(n\alpha)
=L\sum_{k\in\mathbf Z}W(L(\alpha-k))
\tag{6.3}
\]

with `L=C/(Rd)`. This gives

\[
\boxed{
\mathcal T_C(\rho)
=C\sum_{d\mid C}\frac{\mu(d)}d
\sum_{k\in\mathbf Z}
W\!\left(\frac{\rho-kC/d}{R}\right).
}
\tag{6.4}
\]

No external theorem is used: (6.4) is finite Möbius inversion plus ordinary Poisson summation.

The shells are signed. G842 does not replace

\[
\sum_{d\mid C}\mu(d)(\cdots)
\]

by a sum of absolute values until a shell range has already acquired a pointwise power saving.

**Classification:** `proved_lemma / exact relative-trace formula`.

---

## 7. Fixed-power deletion of the high primitive shells

Take one fixed compact physical common-quotient cell, so `W` is supported in a fixed bounded interval and has bounded fixed-complexity seminorms. For fixed `d|C`, the condition

\[
W\!\left(\frac{\rho-kC/d}{R}\right)\ne0
\]

allows

\[
\ll 1+\frac{Rd}{C}=1+\frac dV
\tag{7.1}
\]

integers `k`, uniformly in `rho`.

Hence for `1\le Y\le V`,

\[
\begin{aligned}
|\mathcal T_C^{\ge Y}(\rho)|
&\ll
C\sum_{d\mid C\atop d\ge Y}
\frac1d\left(1+\frac dV\right)\\
&\ll
C\left(
\frac{\tau(C)}Y+
\frac{\tau(C)}V
\right)\\
&\ll
C\,C^{o(1)}\left(Y^{-1}+V^{-1}\right).
\end{aligned}
\tag{7.2}
\]

This proves (0.7).

On `c_1,c_2\asymp Q` and `R=QK^{-o(1)}`,

\[
C\asymp Q^2,
\qquad
V=C/R=QK^{o(1)}.
\tag{7.3}
\]

On a compact strict M1 exponent cell, `K` is a fixed positive power of `N`, so divisor/subpower losses may be written as `K^{o(1)}`. For any fixed small `eta>0`, take

\[
Y=K^\eta.
\]

Then the `V^{-1}` term is much smaller than the required fixed `K` power and

\[
\boxed{
|\mathcal T_C^{\ge K^\eta}(\rho)|
\ll C K^{-\eta+o(1)}.
}
\tag{7.4}
\]

The natural `d=1` trace scale is `O(C)` on a fixed cell. Thus (7.4) is a pointwise trace saving obtained **before** spending any outer physical sign.

Now bound the outer four-structure coefficients by the same positive envelope used for the G736 trivial packet. Since the pointwise factor `K^{-eta+o(1)}` has already been secured, the high-shell component satisfies

\[
\boxed{
\mathfrak F_{842}^{d\ge K^\eta}
\ll ARK^{2-\eta+o(1)}.
}
\tag{7.5}
\]

This is a genuine fixed-power component deletion.

For rapidly decaying rather than compact `W`, dyadic tail decomposition gives the same statement with an arbitrary fixed logarithmic/seminorm loss, absorbed in the `o(1)` exponent.

**Classification:** `proved fixed-power component theorem` on the favorable-coprime relative trace.

---

## 8. The identity orbit is the physical common quotient

The `d=1` shell of (6.4) is

\[
\mathcal I_C(\rho)
=C\sum_kW\!\left(\frac{\rho-kC}{R}\right).
\tag{8.1}
\]

On the exact physical support (1.1),

\[
X_i=a_0b_i-N_0=q_ir_0.
\]

Therefore (0.2) gives

\[
\rho\equiv r_0\pmod{c_1},
\qquad
\rho\equiv r_0\pmod{c_2},
\]

and hence

\[
\boxed{\rho\equiv r_0\pmod C.}
\tag{8.2}
\]

Because `r_0\asymp R` while `C/R\asymp Q`, the physical cell occupies one local representative of (8.2). Thus the identity shell is exactly the original common-quotient orbit.

This is the correct replacement for G787's favorable-sector `nu=0` obstruction:

- dual side: every `nu` is primitive, so no zero frequency exists;
- geometric side: coherent primitive inversion contains a `d=1` identity orbit with full physical size.

A relative trace cannot delete its own identity orbit pointwise. Any full `K^{-delta}` theorem must exploit cancellation between that orbit and the proper primitive shells **after they are weighted by the four physical arithmetic structures**, or show an independent four-structure cancellation on the identity orbit itself.

**Classification:** `proved exact identification / obstruction to pointwise trace-only gain`.

---

## 9. Exact mean zero and the sharpened successor theorem

For `C>1`, sum (5.2) over all `rho mod C`:

\[
\sum_{\rho\bmod C}e_C(\nu\rho)=0
\]

for every `(nu,C)=1`. Consequently

\[
\boxed{
\sum_{\rho\bmod C}\mathcal T_C(\rho)=0.
}
\tag{9.1}
\]

Thus the identity orbit and the proper divisor shells cancel exactly on the complete relative quotient space.

The physical coefficient in (5.3), however, is far from a uniform `rho` measure. It is generated by

\[
\mu(q_1)\mu(q_2)
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}
\]

plus the exact affine/common-one-count constraints. G842 finds no theorem that transfers the exact mean zero (9.1) to that sparse structured measure with a fixed power.

After Section 7 the missing theorem can be stated with only **small geometric shells**. For some fixed `eta,delta>0`, prove

\[
\boxed{
\left|
\sum_X a_X\,
C_X\sum_{d\mid C_X\atop d<K^\eta}
\frac{\mu(d)}d
\sum_kW_X\!\left(\frac{\rho_X-kC_X/d}{R}\right)
\right|
\ll ARK^{2-\delta}N^{o(1)},
}
\tag{9.2}
\]

where

\[
a_X=
\mu(q_1)\mu(q_2)
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}
\times(\text{exact signed/legal cell coefficient}).
\tag{9.3}
\]

The shell sum in (9.2) must stay coherent at least until the identity orbit has interacted with the proper shells. Bounding the `d=1` term separately by positivity merely recovers the G736 critical envelope.

This is a more concrete successor than “vector-valued two-modulus Kuznetsov”: it is a **small-divisor relative-trace discrepancy estimate for the actual four-structure physical measure**.

**Classification:** `open theorem target`.

---

## 10. Non-favorable circle sectors

The exact CRT collapse uses the G736 favorable conditions (1.5). G842 does not silently extend it to cells with

\[
(q_1c_2,c_1)>1
\quad\text{or}\quad
(q_2c_1,c_2)>1.
\]

On those cells the dual numerator congruences have gcd multiplicities and the simple modulus `C=c_1c_2` primitive trace is not the correct object. A further gcd descent may produce reduced relative moduli, but G842 does not prove the resulting full restoration is power-neutral or negligible.

Therefore (7.5) is a component theorem on the favorable-coprime part of the G736 low-excess dual packet, not a deletion of every circle cell and not a proof of M1.

**Classification:** explicit unresolved restoration gate.

---

## 11. Why this avoids the G787 tensor no-gain theorem

G787's exact two-Kloosterman lift replaces each reciprocal phase by a full finite Fourier vector. Parseval then shows the tensor lift has no ambient `L^2` compression.

G842 takes a different route:

1. keep `(h_1,h_2,m)` coupled;
2. identify the single primitive frequency `nu`;
3. combine the two reciprocal phases by CRT into `e_C(nu rho)`;
4. sum the entire primitive `nu` vector coherently;
5. only then pass by one-dimensional Poisson to the signed geometric shell formula (6.4).

No tensor product operator appears. The fixed-power tail gain comes from the `1/d` geometric shell coefficient plus the support density `1+d/V`, not from an ambient Hilbert-space norm improvement.

This does not contradict G787's norm theorem. It bypasses the architecture to which that theorem applies.

---

## 12. Diagnostics

`outputs/G842/CHECKER.py` is stdlib-only. It checks finite instances of:

1. primitive resonance `(nu,C)=1` and the G736 numerator congruences;
2. the CRT kernel collapse (0.3);
3. the physical identity `rho=r_0 mod C`;
4. the finite periodic primitive-frequency/Ramanujan divisor-shell identity;
5. exact mean zero over `rho mod C`;
6. the support-count inequality used in (7.1).

Recorded checker output:

```text
G842 EXACT/DIAGNOSTIC CHECKS PASS
unit_resonance_checks 1500
kernel_crt_checks 1500
physical_rho_checks 1500
ramanujan_shell_checks 4004
mean_zero_checks 88
tail_count_checks 25897
finite checks are diagnostic only
```

Finite computations are diagnostic only. The asymptotic tail bound follows from the displayed divisor/support estimate.

---

## 13. Claim classification

| Claim | G842 status |
|---|---|
| G736 dual-resonance kernel and critical envelope | **frozen input** |
| G787 tensor Kloosterman lift / Parseval no-gain result | **frozen input** |
| favorable conditions force `(c_1,c_2)=1` | **PROVED LEMMA** |
| favorable dual resonance satisfies `(nu,c_1c_2)=1` | **PROVED LEMMA** |
| `nu=0` exists on the favorable-coprime G736 packet | **NO / corrected** |
| CRT relative quotient coordinate (0.2) | **PROVED LEMMA** |
| two reciprocal phases collapse to one `e_C(nu rho)` | **PROVED LEMMA** |
| `(h_1,h_2,m)` ↔ primitive integer `nu` | **PROVED LEMMA** |
| primitive relative trace (0.4) | **PROVED EXACT TRANSFORM** |
| geometric signed divisor-shell trace (0.6) | **PROVED EXACT TRANSFORM** |
| high shells `d>=K^eta` gain `K^{-eta+o(1)}` | **PROVED FIXED-POWER COMPONENT THEOREM** |
| physical `d=1` shell equals common-quotient identity orbit | **PROVED** |
| complete trace has exact mean zero in full `rho mod C` | **PROVED** |
| physical four-structure measure is equidistributed in `rho` with a fixed power | **OPEN** |
| small-shell theorem (9.2) | **OPEN** |
| non-favorable circle sectors restored with a fixed power | **OPEN** |
| full low-excess M1 gains `K^{-delta}` | **OPEN** |
| M1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 14. Provenance and source status

Direct project inputs read and, for inherited outputs, hash-validated against their `RESULT.sha256` files:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
fa868bdb36b3769ddbd3300591e8c91c4627daaf1f4bdb48e89905618d81f380  tasks/G842.md
c2f245649a32b28e94f8e1ff2ea04996bd4be29c37df6d23548396901512fbd8  outputs/G736/RESULT.md
96b7be3f8517327346416b2bf64b454f383365e78da99cd7e8782abcee6a932b  outputs/G787/RESULT.md
9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b  outputs/G710/RESULT.md
21d599ec4cfd706e3fc5e9e79f8f9111f3f0a5c0aaf2ad074b4de365c611b334  outputs/G738/RESULT.md
```

G788/G786/G790/G792 were inspected only for architecture comparison and were not used as positive theorem inputs.

No unfinished sibling RESULT/TRACE is promoted. No external theorem is used positively in the new G842 claims: the transform uses only exact CRT, Möbius inversion, finite character orthogonality, and ordinary Poisson summation proved in the text. Consequently no new external primary-source theorem is required.

No target averaging. No Lean/lake. No push. All task-owned writes are under `outputs/G842`.

---

## Parent-facing conclusion

G842 finds a genuinely nonseparable way to use the G736/G787 dual resonance. On the favorable-coprime circle sector the dual variable is automatically primitive modulo `C=c_1c_2`; the apparent `nu=0` obstruction of G787 is absent there. The two reciprocal phases are CRT components of one character `e_C(nu rho)`, where `rho` is the relative quotient coordinate. Coherently summing the complete primitive `nu` packet and applying one Poisson transform gives the exact signed relative trace

\[
\mathcal T_C(\rho)
=C\sum_{d|C}\frac{\mu(d)}d
\sum_kW((\rho-kC/d)/R).
\]

This avoids tensor positive norms and preserves both Möbius and both centered-semiprime structures until the trace gain is realized. The shells `d>=K^eta` are pointwise `K^{-eta+o(1)}` smaller and hence give a genuine fixed-power component deletion. The survivor is compressed to `d<K^eta`, including the `d=1` identity orbit. On physical support `rho=r_0 mod C`, so that identity orbit is exactly the original common quotient and cannot be deleted pointwise.

The complete relative trace has exact mean zero over all `rho mod C`; the remaining question is whether the actual four-structure affine/semiprime measure has enough discrepancy from the identity orbit to exploit that cancellation. That small-shell four-structure relative-trace theorem, and the restoration of non-favorable circle sectors, remain open.

\[
\boxed{\textbf{M1 remains OPEN. Binary Goldbach remains OPEN.}}
\]
