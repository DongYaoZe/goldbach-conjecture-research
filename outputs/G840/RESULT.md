# G840 RESULT — local p-adic phase-width pair amplifier beyond phase-blind Schur covers

Date: 2026-09-01
Logical session: `s_d911ac39a95fae63ec04e2a2`

## Verdict

\[
\boxed{\textbf{EXACT NON-PHASE-BLIND LOCAL AMPLIFIER + RANK-DENSITY NO-GO; I30 STILL OPEN}}
\]

G840 constructs an exact local pair operator which keeps the common DFI phase **inside** the operator before positivity and simultaneously enforces the unequal repaired cusp-width one-count of G792. Its local rank and norm can be computed exactly.

The useful conclusion is two-sided.

1. **Positive construction.** On a fixed repaired cell `p^e || q`, after fixing one coherent repaired plus/minus character-cusp packet, the common DFI residue channel can be compressed by a phase-coded Fourier functional of rank one. Tensoring it with the exact local width projector gives a non-phase-blind pair amplifier. In a finite transverse model `t mod p^L`, if
   \[
   m=\min(v_p(w_+),v_p(w_-)),\qquad L\ge m,
   \]
   then the pair amplifier has
   \[
   \boxed{\operatorname{rank}=p^{L-m}},
   \]
   while its unnormalized squared operator norm is
   \[
   \boxed{\frac{\varphi(p^e)}{p^{2e}}
   =p^{-e}(1-p^{-1}).}
   \]
   After removing the physical DFI scalar normalization, the corresponding exact phase-width projector has norm exactly `1`.
2. **Negative global conclusion.** The local rank density can be tiny and can multiply to a genuine `P^{-Omega(1)}` **dimension density** over many primes, but it does not become an operator-norm saving. The normalized global tensor projector still has norm exactly `1`, with an explicit pure-tensor saturating vector. The width part is especially sharp: the physical common-base-`k` packet lies in its image by construction. Hence one may not convert the product of local rank densities into an extra global power for the fixed adversarial arithmetic vector.

The only automatic norm factor in this construction is the already visible DFI normalization

\[
\boxed{\frac{\varphi(q)}{q^2}=q^{-1+o(1)}}
\]

at the **energy** level when the common `r` functional is measured against a raw `ell^2(r)` input. At the top DFI scale `q=P^{1/2+o(1)}`, this is at best the familiar square-root `P^{-1/2+o(1)}` channel. It does not manufacture the additional `P^{-2\delta}` needed in the worst I30 cell.

Therefore the next viable theorem is not a local-rank argument. It is a **phase-width transversality / pair-trace theorem** showing that the actual `d`-dependent arithmetic state has a power-small angle with the selected phase-width line after all common `q,r,d,k` data are kept coherent.

I30 remains OPEN. Goldbach remains OPEN.

---

## 1. Frozen starting interface

The maintained I30 physical ledger is

\[
\mathcal E_{\rm raw}=P^{6+o(1)},
\qquad
\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)},
\]

so the worst missing energy gain is

\[
\boxed{P^{1/2+2\delta}}.
\tag{1.1}
\]

The local repaired data on one side have character-wise level and width

\[
L_\chi=S d_\chi,
\qquad
w_\chi=\frac{d_\chi}{(S,d_\chi)}.
\tag{1.2}
\]

G743/G748/G749 certify the local normalization algebra provided common `q,r,d` is retained. G749 adds the essential global qualifier that the dyadic `q`-cell density cannot be credited after the common `q` family has already been positively separated.

G792 gives the exact unequal-width skew transfer. If

\[
g=(w_+,w_-),\qquad w_+=ga,\qquad w_-=gb,\qquad(a,b)=1,
\]

the skew period has transverse Fourier expansion

\[
U(y)=\sum_t A_{at}\overline{B_{bt}}e(ty),
\tag{1.3}
\]

and the coherent projector to `g|t` returns exactly

\[
\Pi_gU(y)=\sum_k A_{w_+k}\overline{B_{w_-k}}e(gky).
\tag{1.4}
\]

Thus the physical base `k` is selected once, with no positive split of the width packet.

G793 proves that a Pascadi--Thorner-style positive cover erases a DFI phase if that phase sits only in scalar cover coefficients. Hence G840 geometrizes the phase in a vector **before** taking an adjoint square.

No unfinished Wave34 sibling output is used.

---

## 2. One repaired p-adic cell

Fix

\[
p^e\Vert q,
\qquad U_e=(\mathbf Z/p^e\mathbf Z)^\times,
\qquad \phi_e=\varphi(p^e).
\]

Fix one coherent repaired plus/minus character-cusp packet. Multiplying its two local `r`-characters gives one unit-modulus product character `\psi` on `U_e` (possibly induced from a smaller conductor), exactly as in the G743/G749 local ledger.

If the cell is embedded in a composite global modulus `q`, the CRT factorization of `e_q(-rd)` introduces a fixed local unit `c_p`; for a pure `q=p^e` cell one may take `c_p=1`. The local phase is therefore

\[
\overline\psi(r)e_{p^e}(-c_pdr).
\tag{2.1}
\]

Let

\[
a_+=v_p(w_+),\qquad a_-=v_p(w_-),\qquad
m=\min(a_+,a_-).
\tag{2.2}
\]

After the exact skew transfer (1.3), the local transverse parameter `t` must satisfy `p^m|t` in order to recover the physical pair

\[
(A_{p^{a_+}k},B_{p^{a_-}k}).
\]

This preserves the **unequal** widths: no replacement `w_+=w_-` is made.

---

## 3. Phase-coded DFI functional

On

\[
H_e=\ell^2(U_e)
\]

with counting measure define

\[
\boxed{
\ell_{p,e,d,\psi}(x)
:=\frac1{p^e}
\sum_{r\in U_e}
\overline\psi(r)e_{p^e}(-c_pdr)x(r).
}
\tag{3.1}
\]

Define the unit vector

\[
v_{d,\psi}(r)
=\phi_e^{-1/2}\psi(r)e_{p^e}(c_pdr).
\tag{3.2}
\]

Then exactly

\[
\ell_{p,e,d,\psi}(x)
=\frac{\sqrt{\phi_e}}{p^e}\langle v_{d,\psi},x\rangle.
\tag{3.3}
\]

Consequently

\[
\boxed{
\|\ell_{p,e,d,\psi}\|_{2\to\mathbf C}
=\frac{\sqrt{\phi_e}}{p^e},
}
\tag{3.4}
\]

and

\[
Q_{d,\psi}:=\ell_{p,e,d,\psi}^*\ell_{p,e,d,\psi}
=\frac{\phi_e}{p^{2e}}P_{d,\psi},
\tag{3.5}
\]

where

\[
P_{d,\psi}=|v_{d,\psi}\rangle\langle v_{d,\psi}|
\]

is an orthogonal rank-one projector. Hence

\[
\boxed{
\operatorname{rank}P_{d,\psi}=1,
\qquad
\|P_{d,\psi}\|=1,
}
\tag{3.6}
\]

and

\[
\boxed{
\operatorname{rank}Q_{d,\psi}=1,
\qquad
\|Q_{d,\psi}\|
=\frac{\phi_e}{p^{2e}}
=p^{-e}(1-p^{-1}).
}
\tag{3.7}
\]

### Why this is not phase-blind

The matrix kernel of `P_{d,psi}` is

\[
P_{d,\psi}(r,r')
=\frac1{\phi_e}
\psi(r)\overline\psi(r')
 e_{p^e}(c_pd(r-r')).
\tag{3.8}
\]

The relative DFI phase `e_{p^e}(c_pd(r-r'))` is still present **after** the positive adjoint square. This differs fundamentally from a positive cover which replaces phase-bearing scalar coefficients by their phase-free Gram cover.

Thus G840 supplies a genuine non-phase-blind positive operator. It is positive only after the phase has been put into the vector geometry.

**Classification:** `proved_lemma` by finite-dimensional Hilbert-space algebra.

---

## 4. Exact local width projector and combined pair amplifier

For a finite local transverse model

\[
K_L=\ell^2(\mathbf Z/p^L\mathbf Z),\qquad L\ge m,
\]

let `Pi_{m,L}` be the Fourier projector onto frequencies divisible by `p^m`. Equivalently, in the Fourier basis,

\[
\Pi_{m,L}e_t=1_{p^m\mid t}e_t.
\tag{4.1}
\]

Therefore

\[
\boxed{
\operatorname{rank}\Pi_{m,L}=p^{L-m},
\qquad
\|\Pi_{m,L}\|=1.
}
\tag{4.2}
\]

This is the finite `p^L` version of G792's local factor of `Pi_g`.

Define the local phase-width pair map

\[
\boxed{
\mathcal T_{p,e,d,\psi,m}
:=\ell_{p,e,d,\psi}\otimes\Pi_{m,L}:
H_e\otimes K_L\to K_L.
}
\tag{4.3}
\]

It acts concretely by

\[
(\mathcal TX)(t)
=1_{p^m\mid t}\frac1{p^e}
\sum_{r\in U_e}
\overline\psi(r)e_{p^e}(-c_pdr)X(r,t).
\tag{4.4}
\]

Its range is precisely the allowed transverse frequency space, so

\[
\boxed{
\operatorname{rank}\mathcal T_{p,e,d,\psi,m}=p^{L-m}.
}
\tag{4.5}
\]

Since `Pi_{m,L}` has norm one,

\[
\boxed{
\|\mathcal T_{p,e,d,\psi,m}\|
=\frac{\sqrt{\phi_e}}{p^e}.
}
\tag{4.6}
\]

The positive energy operator is

\[
\mathcal A_{p,e,d,\psi,m}
:=\mathcal T^*\mathcal T
=Q_{d,\psi}\otimes\Pi_{m,L},
\tag{4.7}
\]

hence

\[
\boxed{
\operatorname{rank}\mathcal A=p^{L-m},
\qquad
\|\mathcal A\|=\frac{\phi_e}{p^{2e}}.
}
\tag{4.8}
\]

After removing the physical DFI scalar define the normalized exact pair projector

\[
\widehat{\mathcal A}_{p,e,d,\psi,m}
:=P_{d,\psi}\otimes\Pi_{m,L}.
\tag{4.9}
\]

Then

\[
\boxed{
\operatorname{rank}\widehat{\mathcal A}=p^{L-m},
\qquad
\|\widehat{\mathcal A}\|=1.
}
\tag{4.10}
\]

Its rank density in the finite ambient space of dimension `phi_e p^L` is

\[
\boxed{
\frac{\operatorname{rank}\widehat{\mathcal A}}
{\dim(H_e\otimes K_L)}
=\frac1{\phi_e p^m}.
}
\tag{4.11}
\]

So the desired local object really is very low-dimensional without being phase-blind.

---

## 5. Sharpness: low rank is not a local power saving

Take any allowed transverse basis vector `e_t` with `p^m|t` and the phase vector `v_{d,psi}`. Then

\[
X=v_{d,\psi}\otimes e_t
\]

has norm one and

\[
\widehat{\mathcal A}X=X.
\tag{5.1}
\]

Therefore (4.10) is sharp, regardless of how small the rank density (4.11) is.

Equivalently,

\[
\|\mathcal TX\|^2
=\frac{\phi_e}{p^{2e}}\|X\|^2.
\tag{5.2}
\]

No extra factor `p^{-m}` is available in the operator norm. The width rank reduction counts how many *irrelevant proportional-frequency states* have been removed. The physical common-base-`k` signal is already supported on the surviving states.

This directly rules out the implication

\[
\text{small local rank density}
\Longrightarrow
\text{uniform arithmetic power saving}.
\]

**Classification:** exact sharpness / local no-go.

---

## 6. A tight-frame identity for the DFI phase lines

For fixed `psi`, let `d` run through all classes modulo `p^e`. Additive orthogonality gives the exact frame identity

\[
\boxed{
\sum_{d\bmod p^e}P_{d,\psi}
=\frac{p^e}{\phi_e}I_{H_e}.
}
\tag{6.1}
\]

Consequently

\[
\boxed{
\sum_{d\bmod p^e}Q_{d,\psi}
=p^{-e}I_{H_e}.
}
\tag{6.2}
\]

With the width projector attached,

\[
\boxed{
\sum_{d\bmod p^e}\mathcal A_{p,e,d,\psi,m}
=p^{-e}I_{H_e}\otimes\Pi_{m,L}.
}
\tag{6.3}
\]

This clarifies exactly when complete `d`-orthogonality is legal: if the same input vector is being tested against all phase lines, (6.1)--(6.3) give an exact frame average.

But the actual I30 one-side/pair spectral vector varies materially with `d` through the Kloosterman numerator, delta-symbol transform, gcd/localizer data and repaired cusp realization. For a family `X_d`, (6.1) does **not** allow replacing

\[
\sum_d\langle X_d,P_dX_d\rangle
\]

by a scalar multiple of `sum_d ||X_d||^2`. One can choose `X_d=v_{d,psi}` and saturate every projector simultaneously.

This is the local linear-algebra version of the G744 warning that bare `d`-orthogonality does not diagonalize the actual moving pair packet.

**Classification:** exact tight-frame lemma + sharp `d`-dependence guardrail.

---

## 7. Relation to the G743/G749 product-character selector

If the `r`-dependent spectral payload is constant, `x(r)=1`, then (3.1) becomes exactly the G743/G749 normalized common-`r` transform

\[
\mathcal R_{p^e}(d;\psi)
=\frac1{p^e}\sum_{r\in U_e}
\overline\psi(r)e_{p^e}(-c_pdr).
\tag{7.1}
\]

For product-character conductor `p^t`, this scalar transform is supported on the matching `d`-valuation layer and, together with that layer's density, contributes `p^{-e+o(1)}`. This is the certified local normalization compensation.

G840 shows why that scalar fact does not automatically become the missing analytic pair-covariance theorem. Once the payload is an arbitrary vector `x(r)` coming from the moving spectral data, the valuation-support miracle in (7.1) can disappear completely; the sharp general statement is only the operator norm (3.4).

So:

- G743/G749's scalar product-character compensation is preserved and not contradicted;
- its favorable support is **not** a uniform property of arbitrary `r`-dependent pair states;
- exploiting more than the trivial DFI row norm requires structure of the actual arithmetic state.

---

## 8. Product over primes

For a fixed global `q`, CRT factors the common residue channel. Let

\[
q=\prod_{p^e\Vert q}p^e,
\qquad
m_p=\min(v_p(w_+),v_p(w_-)),
\qquad
g=\prod_{p^e\Vert q}p^{m_p}.
\tag{8.1}
\]

Tensor the local operators over all prime-power cells. The phase-width map then has exact squared norm

\[
\boxed{
\|\mathcal T_q\|^2
=\prod_{p^e\Vert q}\frac{\phi(p^e)}{p^{2e}}
=\frac{\phi(q)}{q^2}.
}
\tag{8.2}
\]

The normalized tensor projector has

\[
\boxed{\|\widehat{\mathcal A}_q\|=1.}
\tag{8.3}
\]

In the product finite transverse model its rank density is

\[
\boxed{
\rho_{\rm rank}(q)
=\frac1{\phi(q)g}.
}
\tag{8.4}
\]

Thus `rho_rank(q)` may indeed be `P^{-Omega(1)}` when many primes are present or when `g` is polynomially large. Nevertheless a tensor product of local saturating vectors lies in the image and gives equality in (8.3). Therefore

\[
\boxed{
\text{multiplicative rank density is not multiplicative operator saving.}
}
\tag{8.5}
\]

The only multiplicative norm factor here is (8.2), coming from the original DFI `1/q` normalization itself.

At the top DFI scale

\[
q=P^{1/2+o(1)},
\]

(8.2) is

\[
P^{-1/2+o(1)}
\]

at energy scale. This is exactly the borderline full-`q` channel discussed in G744/G749. The worst I30 deficit still asks for another

\[
\boxed{P^{-2\delta+o(1)}}
\]

beyond it.

---

## 9. Do not confuse width-projector rank density with the G743 overlap credit

There are two different local densities.

### 9.1 Certified physical normalization credit

For

\[
M_{\pm,p}=v_p(S_\pm),
\]

G743/G748/G749 obtain, while `q,r,d` remain coherent, the local normalization factor

\[
p^{-\min(e,M_{+,p})-\min(e,M_{-,p})+o(1)}.
\tag{9.1}
\]

Globally define

\[
\mathfrak D_{\rm cell}
=\prod_{p^e\Vert q}
 p^{\min(e,M_{+,p})+\min(e,M_{-,p})},
\qquad
\vartheta_{\rm cell}
=\frac{\log\mathfrak D_{\rm cell}}{\log P}.
\tag{9.2}
\]

When a future theorem preserves the common `q` family as required by G749, polynomial overlap can give a genuine deterministic cell credit `P^{-vartheta_cell}`. But the worst locally coprime cell has

\[
\vartheta_{\rm cell}=0.
\tag{9.3}
\]

### 9.2 G840 projector rank density

The new `g^{-1}` in (8.4) is a **state-space rank density** of the exact common-`k` selector. It is not the physical density (9.1), and adding it to (9.1) would double-count a nonexistent saving.

Indeed, on a locally coprime normalization cell one may still have a large common width gcd in a particular character packet, hence a tiny width-projector rank density, while the physical common-`k` packet lies exactly in that low-rank image. The operator norm stays one.

This distinction is the main global no-go of G840.

---

## 10. Exact residual power target after a hypothetical full `q` channel

Suppose a dyadic common-`q` block has

\[
q\asymp Q=P^{\alpha+o(1)}
\]

and suppose a future coherent pair theorem genuinely realizes the full DFI energy gain `Q^{-1}` relative to the correct physical input norm. On a cell with certified overlap exponent `vartheta_cell`, the raw physical cell is at most

\[
P^{6-\vartheta_{\rm cell}+o(1)}
\]

provided the G749 common-`q` condition is honored. To reach the target, the still-needed factor is

\[
\boxed{
P^{-\max(0,\,1/2+2\delta-\vartheta_{\rm cell}-\alpha)+o(1)}.
}
\tag{10.1}
\]

At top scale `alpha=1/2`, this becomes

\[
\boxed{
P^{-\max(0,\,2\delta-\vartheta_{\rm cell})+o(1)}.
}
\tag{10.2}
\]

Hence polynomial-overlap cells with `vartheta_cell>=2delta` would be closed **if** the full top `q` channel were realized coherently. But the worst cell `vartheta_cell=0` still needs exactly the extra `P^{-2delta}`.

The projector rank density (8.4) does not alter (10.1) or (10.2).

---

## 11. Sharp successor theorem: arithmetic angle, not rank

The correct quantity for the new amplifier is not its rank but the angle of the actual arithmetic state with its image.

For the normalized global phase-width projector define

\[
\eta_{q,d}(X)
:=\frac{\|\widehat{\mathcal A}_{q,d}X\|^2}{\|X\|^2}
\in[0,1].
\tag{11.1}
\]

Rank alone gives no useful upper bound on `eta`: §5 gives `eta=1` even when the rank density is tiny.

A genuinely new local-to-global amplifier theorem would have to prove a weighted arithmetic transversality estimate for the **actual** DFI pair state, retaining common

\[
\boxed{q,r,d,k}
\]

and all repaired character/cusp/width data, such that after the full top-scale `q` channel the worst-cell average of `eta` gains at least

\[
\boxed{P^{-2\delta-o(1)}}.
\tag{11.2}
\]

More generally, on `q=P^{\alpha+o(1)}` and overlap exponent `vartheta_cell`, the required angle gain is the factor displayed in (10.1).

This is precisely a nonseparable pair-trace / reciprocity problem: one must prove that the moving arithmetic state is delocalized relative to the DFI phase-width line. Neither PSD-cover rank, local projector rank, nor generic Hilbert-space dimension gives it.

---

## 12. Finite diagnostic

`outputs/G840/CHECKER.py` uses only the Python standard library and checks:

- `P_d^2=P_d` and saturation on the phase vector;
- exact DFI row squared norm `phi(p^e)/p^(2e)`;
- tight-frame identity `sum_d P_d=(p^e/phi(p^e))I`;
- exact width-projector rank `p^(L-m)`;
- global tensor norm `phi(q)/q^2`;
- global rank density `1/(phi(q)g)`;
- existence of normalized tensor saturating vectors despite tiny rank density.

Final output:

```text
G840 CHECKER PASS
phase projector cases= 70
tight-frame cases= 6
width-rank cases= 42
global tensor cases= 3
max numerical error= 3.2437306639770445e-15
```

Finite checks are diagnostic only. The claims above are exact algebraic identities.

---

## 13. Classification table

| Claim | G840 status |
|---|---|
| local phase-coded DFI functional (3.1) | **PROVED exact** |
| DFI phase survives in the positive adjoint-square kernel | **PROVED exact** |
| local phase projector rank `1`, norm `1` | **PROVED exact** |
| unnormalized local energy norm `phi(p^e)/p^(2e)` | **PROVED exact** |
| unequal-width local projector rank `p^(L-m)`, norm `1` | **PROVED exact** |
| combined phase-width amplifier rank/norm (4.5)--(4.10) | **PROVED exact** |
| complete-`d` phase lines form a tight frame | **PROVED exact** |
| G743 scalar valuation selector extends to arbitrary `r`-dependent payload | **NO / REFUTED as uniform operator claim** |
| product of local rank densities yields a uniform global power | **NO / PROVED NO-GO** |
| product of local DFI scalar norms gives `phi(q)/q^2` | **PROVED exact** |
| width rank density gives an extra `g^-1` operator saving | **NO / SHARP NO-GO** |
| G743 physical overlap credit can be a true power on polynomial-overlap cells | **YES, inherited with G749 common-`q` qualifier** |
| worst coprime cell gets such overlap credit | **NO** |
| ideal top `q` channel alone closes worst I30 cell | **NO; leaves `P^(2delta)`** |
| arithmetic phase-width transversality theorem (11.2) known | **OPEN** |
| I30 | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 14. Provenance and guardrails

Frozen/project inputs directly inspected include:

```text
00_RESEARCH_PROTOCOL.md
synthesis/PARENT_ROUTE_344_repaired_candidate_I30_padic_spectral_interface.md
synthesis/PARENT_ROUTE_366_repaired_candidate_I30_Schur_product_Gram.md
synthesis/PARENT_ROUTE_377_candidate_I30_normalization_closed_pair_Gram.md
synthesis/PARENT_ROUTE_391_hostile_certified_I30_local_normalization_frontier.md
outputs/G649/RESULT.md
outputs/G713/RESULT.md
outputs/G717/RESULT.md
outputs/G743/RESULT.md
outputs/G748/RESULT.md
outputs/G749/RESULT.md
outputs/G792/RESULT.md
outputs/G793/RESULT.md
```

The main G840 claims are elementary finite harmonic analysis and Hilbert-space algebra; no new external theorem is invoked positively. G792 supplies the already-proved exact skew-width coordinate, and G743/G748/G749 supply the frozen repaired local normalization ledger and its common-`q` qualifier.

Protocol guardrails honored:

- one fixed adversarial target; no target averaging;
- no reuse of Möbius/kappa/root-number signs after inherited positivity;
- no unfinished Wave34 sibling output used;
- no Lean/lake;
- no push;
- writes restricted to `outputs/G840`.

---

## Bottom line

There **is** a clean local p-adic pair amplifier beyond phase-blind Schur covers. Put the common DFI phase and repaired product character into a rank-one Fourier vector first, take its exact adjoint-square, and tensor it with the G792 width projector. This keeps both the phase and unequal cusp widths, and its local rank/norm are completely explicit.

But this construction also closes off a tempting false shortcut. The local projector may have extremely small rank density, and those densities may multiply over many primes to `P^{-Omega(1)}`, while the normalized operator norm remains exactly one. The physical common-`k` packet can live entirely in that low-dimensional image. Hence **rank density is not the missing I30 power**.

The only automatic energy norm in the phase channel is the original `phi(q)/q^2=q^{-1+o(1)}` DFI normalization. Even at `q=P^{1/2+o(1)}`, the worst coprime cell still needs a genuine extra `P^{-2delta}` covariance gain. The next theorem must therefore control the arithmetic **angle** with the phase-width image, not merely count its dimension.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
