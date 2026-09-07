# G1052 RESULT — exact common-space audit of G991 cross-level covariance and G933/G989 restricted sampling

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g1052-260901`  
Logical session: `s_e228dcd145394bd3581732ec`

## Executive verdict

\[
\boxed{\textbf{ONE COMMON GRAM OPERATOR; DIAGONAL AND CROSS-LEVEL BRANCHES ARE RELATED BUT NOT EQUIVALENT.}}
\]

For one fixed adversarial sufficiently large even target `N`, the G991 signed cross-level energy and the G933/G989 same-level restricted-Parseval problem can be placed exactly in one Hilbert-space framework.

The common object is the physical second-prime evaluation map

\[
V_D:\ell^2(U_D)\longrightarrow \ell^2(\mathcal P_2),
\qquad
(V_Dc_D)(p)
=b_{2,D}(p)\sum_{u\in U_D}c_D(u)e_D(u\bar p),
\tag{1052.1}
\]

where, on the G867 large branch, injectivity identifies the occupied frequency set

\[
U_D=\{c_D^{(0)}h\overline{p_1}\pmod D\}
\]

with the physical `(h,p_1)` packet and

\[
E_D=\|c_D\|_2^2.
\]

For the level set `\mathcal I={D\asymp X}` define

\[
\mathscr H:=\bigoplus_{D\in\mathcal I}\ell^2(U_D),
\qquad
\mathscr P:=\ell^2(\mathcal P_2).
\tag{1052.2}
\]

Then every G991 block is a block of the single Gram operator

\[
\mathbf G:=V^*V,
\qquad
G_{12}=V_{D_1}^*V_{D_2},
\tag{1052.3}
\]

and the G991 global post-`p_2`-Cauchy energy is exactly

\[
\boxed{
\mathcal E_{s,v}
=
\left\|\sum_{D\in\mathcal I}\mu(D)\rho_DV_Dc_D\right\|_{\mathscr P}^2.
}
\tag{1052.4}
\]

Thus:

- **G989 is the diagonal centered block problem** `D_1=D_2`;
- **G991 is the signed off-diagonal quadratic form** of the same physical Gram operator, after its diagonal and small-lcm pieces have already been shown power-small.

The two formulations are therefore structurally unified, but their successor estimates are not logically equivalent.

The exact implication audit is:

1. **G933 raw difference-energy criterion implies the corrected G989 balanced criterion, but not conversely.** This is exactly the Pythagorean rank-one obstruction already exposed by G989.
2. **G989's centered same-level scalar target is equivalent, at every fixed logarithmic scale relevant here, to a raw same-level restricted-sampling bound**, because the nonzero-frame density operator is power-smaller than `D L^{-A}` for every fixed `A`.
3. **A uniform G989-type same-level bound implies the full G991 logarithmic energy gain by one ordinary Cauchy inequality over the level index.** No signed cross-level theorem is then needed.
4. **The G991 signed hard covariance estimate does not imply the G989 same-level theorem.** It contains no diagonal information and may exploit the physical `\mu(D)\rho_D` cross-level cancellation that G989 deliberately does not use.
5. G991's all-residue cross-centering and G989's nonzero-frame centering are **not literally the same block**, but on distinct levels they differ by one explicit rank-one term. On the hard G991 region that rank-one correction is fixed-power smaller than the critical energy, so the two cross-centering conventions are equivalent for every required fixed logarithmic saving.

Most importantly, there **is** one clean centered operator theorem that would close both branches:

\[
\boxed{
\|\mathbf K_{DD}\|_{\ell^2(U_D)\to\ell^2(U_D)}
\ll D L^{-2A-C_*}
\quad\text{uniformly for every legal large }D,
}
\tag{1052.OP}
\]

where `\mathbf K_{DD}` is the exact G989 nonzero-frame centered Gram block and `C_*` pays the fixed tensor/restoration budget.

This theorem is stronger than G991 needs. The **weakest common physical successor identified here** is only the corresponding quadratic-form estimate on the actual physical coefficient vector `c_D`:

\[
\boxed{
|\langle c_D,\mathbf K_{DD}c_D\rangle|
\ll D E_D L^{-2A-C_*}
\quad\text{for every legal physical packet }c_D.
}
\tag{1052.PHYS}
\]

Because the density term is power-small, (1052.PHYS) gives

\[
\|V_Dc_D\|_2^2\ll D E_D L^{-2A-C_*},
\tag{1052.5}
\]

and then

\[
\mathcal E_{s,v}
\ll
X\sum_{D\asymp X}DE_D\,L^{-2A-C_*+O(1)},
\tag{1052.6}
\]

which is exactly the G991 energy saving whose square root yields the desired `L^{-A}` gain in the linear signed level family.

No frozen project theorem proves (1052.PHYS) or (1052.OP). Therefore this audit unifies the frontier but does not cross it.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence gate and chronology

G1052 is not STRICT BLIND. The following project inputs are currently read-only and SHA-256 valid and are used positively:

```text
65d2bc0322b2183c2f1270d1f8ef530160fb28a55b24a57277213c174505df87  outputs/G991/RESULT.md
4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4  outputs/G933/RESULT.md
70012bf79d47e9884c82a76a104b039a2ebe963fc5f77b1c084bb1812aff21a9  outputs/G989/RESULT.md
352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0  outputs/G867/RESULT.md
```

This updates the provenance note in G991: G991 correctly treated G989 as provisional at its own earlier evidence gate, but G989 is now frozen/hash-valid and may be used positively by G1052.

No new external theorem is used positively. All new statements below use finite Fourier orthogonality, Hilbert-space identities, Cauchy--Schwarz, and the frozen exact algebra of G867/G933/G989/G991. Therefore no new literature correction/withdrawal audit is needed.

The physical chronology is preserved:

1. the exact Möbius/root-number/kappa history has already produced the linear signed level coefficient `\mu(D)\rho_D` in G991;
2. the single physical `p_2` Cauchy creates the nonnegative energy (1052.4);
3. no sign erased by that positivity is reused inside a later positive norm;
4. G989/G1052 centering occurs only inside this already-defined sampling Gram structure;
5. no target averaging occurs anywhere.

---

## 2. The common Hilbert space

Fix one legal polylogarithmic `s,v` collar state from G991 and put

\[
D\asymp X\asymp Q/(sv).
\]

For each legal large level `D`, frozen G867 injectivity gives a collision-free occupied frequency set

\[
U_D\subset \mathbb Z/D\mathbb Z,
\qquad
u_D(h,p_1)=c_D^{(0)}h\overline{p_1}\pmod D.
\tag{1052.7}
\]

Absorb the physical `(h,p_1)` coefficients into

\[
c_D(u),\qquad u\in U_D,
\]

so that

\[
A_D(x)=\sum_{u\in U_D}c_D(u)e_D(ux),
\qquad
E_D=\sum_{u\in U_D}|c_D(u)|^2.
\tag{1052.8}
\]

Zero-pad the physical second-prime family to one common finite set `\mathcal P_2`. Define `V_D` by (1052.1). Then

\[
\|V_Dc_D\|_2^2
=
\sum_{p\in\mathcal P_2}|b_{2,D}(p)|^2|A_D(\bar p)|^2,
\tag{1052.9}
\]

which is exactly the weighted same-level restricted sample moment.

For two levels,

\[
\langle V_{D_1}c_{D_1},V_{D_2}c_{D_2}\rangle
=
\mathcal K(D_1,D_2)
\tag{1052.10}
\]

with the G991 cross kernel, including its physical `b_{2,D_1}\overline{b_{2,D_2}}` weight.

Finally, with

\[
z_D:=\mu(D)\rho_D,
\]

G991's exact global energy is (1052.4). This is the requested common-space identification.

**Classification:** exact algebra.

---

## 3. One exact nonzero-frame block formula for every pair of levels

Fix `D_1,D_2`, let

\[
M=[D_1,D_2],
\qquad
\iota_i(u):=\frac{M}{D_i}u\pmod M.
\tag{1052.11}
\]

For every physical second prime `p`, the two phases pull to

\[
e_M(\iota_1(u)\bar p),
\qquad
e_M(\iota_2(v)\bar p).
\]

Define the cross sample weight

\[
w_{12}(p):=b_{2,D_1}(p)\overline{b_{2,D_2}(p)},
\qquad
n_{12}:=\sum_p w_{12}(p).
\tag{1052.12}
\]

The weighted sampler on `\mathbb Z/M\mathbb Z` is

\[
\sigma_{12}(x)
:=
\sum_p w_{12}(p)
1_{x\equiv\bar p\,(M)}.
\tag{1052.13}
\]

Since every physical inverse is nonzero, define its exact nonzero-frame centered version

\[
\nu_{12}^{\ne0}(x)
:=
\begin{cases}
\sigma_{12}(x)-n_{12}/(M-1),&x\ne0,\\
0,&x=0.
\end{cases}
\tag{1052.14}
\]

Let `\mathbf K_{12}` be the matrix on `\ell^2(U_{D_2})\to\ell^2(U_{D_1})` with entries

\[
\mathbf K_{12}(u,v)
=
\sum_{x\ne0}\nu_{12}^{\ne0}(x)
 e_M((\iota_1(u)-\iota_2(v))x).
\tag{1052.15}
\]

Also define the complete nonzero-frame matrix

\[
\mathbf B_{12}(u,v)
:=
\sum_{x\ne0}
 e_M((\iota_1(u)-\iota_2(v))x).
\tag{1052.16}
\]

Then exactly

\[
\boxed{
G_{12}
=
\frac{n_{12}}{M-1}\mathbf B_{12}
+\mathbf K_{12}.
}
\tag{1052.17}
\]

Frozen G991's common-lcm resonance theorem determines `\mathbf B_{12}` completely.

### Diagonal block

If `D_1=D_2=D`, G867 injectivity gives equality of lifted frequencies only for `u=v`. Therefore

\[
\boxed{
\mathbf B_{DD}=DI-J,
}
\tag{1052.18}
\]

where `J` is the all-ones matrix on `U_D`. Hence

\[
\boxed{
G_{DD}
=
\frac{n_D}{D-1}(DI-J)+\mathbf K_{DD}.
}
\tag{1052.19}
\]

For indicator second-prime weights this is exactly G989's matrix decomposition (989.6).

### Distinct-level block

If `D_1\ne D_2`, G991 proves that no lifted frequency collision is possible. Thus every difference is nonzero modulo `M`, and

\[
\boxed{
\mathbf B_{12}=-J_{12}.
}
\tag{1052.20}
\]

Consequently

\[
\boxed{
G_{12}
=
\mathbf K_{12}
-
\frac{n_{12}}{M-1}J_{12},
\qquad D_1\ne D_2.
}
\tag{1052.21}
\]

This is the exact bridge between G989-style nonzero-frame centering and G991's cross-level kernel.

**Classification:** new proved exact block identity.

---

## 4. Exact relation to G991 all-residue centering

G991 centered the cross sampler against the uniform measure on **all** `M` additive residues. Write its centered block as `\mathbf D^{(0)}_{12}`.

For `D_1\ne D_2`, complete cross-Parseval is exactly zero:

\[
\sum_{x\bmod M}
 e_M((\iota_1(u)-\iota_2(v))x)=0.
\]

Therefore subtracting the all-residue constant mode changes nothing, and

\[
\boxed{
\mathbf D^{(0)}_{12}=G_{12}
\qquad(D_1\ne D_2).
}
\tag{1052.22}
\]

Combining (1052.21) and (1052.22),

\[
\boxed{
\mathbf D^{(0)}_{12}
=
\mathbf K_{12}
-
\frac{n_{12}}{M-1}J_{12}.
}
\tag{1052.23}
\]

Thus G991 and G989 centering conventions are **not literally identical** on a cross block. The discrepancy is exactly rank one.

On coefficient vectors define

\[
S_D:=\sum_{u\in U_D}c_D(u)=A_D(0).
\]

Then

\[
\boxed{
\langle c_{D_1},\mathbf D^{(0)}_{12}c_{D_2}\rangle
=
\langle c_{D_1},\mathbf K_{12}c_{D_2}\rangle
-
\frac{n_{12}}{M-1}S_{D_1}\overline{S_{D_2}}.
}
\tag{1052.24}
\]

This is the cross-level analogue of the G933-to-G989 rank shift.

---

## 5. The cross-level rank-one shift is power-small on the G991 hard region

On the hard survivor

\[
D_1\ne D_2,
\qquad
M=[D_1,D_2]>P^2L^C.
\tag{1052.25}
\]

Let

\[
n_*\ll \frac{P}{\log P}L^{O(1)},
\qquad
m_*:=\max_D|U_D|
\ll \frac{HP}{\log P}L^{O(1)}.
\tag{1052.26}
\]

The physical packet satisfies

\[
|S_D|^2\le m_*E_D.
\tag{1052.27}
\]

Also `|n_{12}|\le n_*L^{O(1)}`. Hence the total signed rank-one correction over the hard pair family is bounded absolutely by

\[
\begin{aligned}
|\mathcal R_{hard}|
&\ll
\frac{n_*}{P^2L^C}
\left(\sum_{D\asymp X}|\rho_D||S_D|\right)^2\\
&\ll
\frac{n_*}{P^2L^C}
X L^{O(1)}m_*\sum_D E_D.
\end{aligned}
\tag{1052.28}
\]

The G991 critical energy is

\[
\mathcal E_{crit}
\asymp
X\sum_DDE_D
\asymp
X^2\sum_DE_D.
\tag{1052.29}
\]

Therefore

\[
\frac{|\mathcal R_{hard}|}{\mathcal E_{crit}}
\ll
\frac{n_*m_*}{P^2X}L^{-C+O(1)}
\ll
\frac{H}{X(\log P)^2}L^{-C+O(1)}.
\tag{1052.30}
\]

Since

\[
H=Q^\eta,
\qquad
\eta=2\beta-1\in(1/7,1/6),
\qquad
X=Q L^{O(1)},
\]

this ratio is

\[
\boxed{
Q^{\eta-1}L^{O(1)-C}
=
Q^{-6/7+o(1)}\text{ to }Q^{-5/6+o(1)}.
}
\tag{1052.31}
\]

Thus the all-residue G991 cross covariance and the nonzero-frame centered cross covariance are equivalent for every fixed logarithmic target, after inserting the explicit rank-one correction (1052.24).

**Classification:** new proved scale consequence.

---

## 6. Exact G933 versus G989 implication audit

For one diagonal level with indicator sample weights, G933 uses the all-residue centered matrix

\[
\mathbf D_{933}:=G_{DD}-n_DI.
\tag{1052.32}
\]

while G989 uses the nonzero-frame centered matrix `\mathbf K_{DD}` from (1052.19). Subtracting gives

\[
\boxed{
\mathbf K_{DD}
=
\mathbf D_{933}
+
\frac{n_D}{D-1}(J-I).
}
\tag{1052.33}
\]

Hence for the physical vector `c_D`,

\[
\boxed{
\langle c_D,\mathbf K_{DD}c_D\rangle
=
\langle c_D,\mathbf D_{933}c_D\rangle
+n_Dq_D,
}
\tag{1052.34}
\]

where

\[
q_D=\frac{|S_D|^2-E_D}{D-1}.
\]

This is exactly G989 (989.11).

On the difference side, if

\[
C_D(k)=\sum_{u-v\equiv k(D)}c_D(u)\overline{c_D(v)},
\]

then

\[
\boxed{
\sum_{k\ne0}|C_D(k)|^2
=
\frac{(|S_D|^2-E_D)^2}{D-1}
+
\sum_{k\ne0}|C_D(k)-q_D|^2.
}
\tag{1052.35}
\]

Therefore:

\[
\boxed{
\text{G933 raw energy criterion }\Longrightarrow\text{ G989 balanced energy criterion.}
}
\tag{1052.36}
\]

The converse fails: the deterministic first term in (1052.35) may be large while the balanced fluctuation is small. G989's coherent flat model gives exactly this failure across the M2 strip.

So G989 is a strict correction/weakening of G933's proposed sufficient energy condition, not merely a change of notation.

---

## 7. At logarithmic scale, centered diagonal control and raw sampled control are equivalent

From (1052.19), the deterministic diagonal baseline is

\[
\mathbf B_D^{dens}
:=
\frac{n_D}{D-1}(DI-J).
\]

Since `m_D=|U_D|<D` on the large branch, `DI-J` is positive semidefinite and

\[
\|DI-J\|\le D.
\]

Thus

\[
\|\mathbf B_D^{dens}\|
\ll n_D
\ll \frac P{\log P}L^{O(1)}.
\tag{1052.37}
\]

But `D\asymp X\asymp QL^{O(1)}` and `P=Q^\beta` with `\beta<1`, so for every fixed `R>0`,

\[
\boxed{
n_D\ll_R D L^{-R}.}
\tag{1052.38}
\]

Therefore for any fixed desired logarithmic gain,

\[
\boxed{
\|\mathbf K_{DD}\|\ll D L^{-B}
\quad\Longleftrightarrow_{\text{up to power-small baseline}}\quad
\|G_{DD}\|\ll D L^{-B}.
}
\tag{1052.39}
\]

The same equivalence holds for the physical quadratic form. This is why a G989 centered theorem immediately gives the raw same-level sampled moment needed for the global common-space argument.

---

## 8. G989-type same-level control implies G991

Assume the physical-vector theorem (1052.PHYS) uniformly for every legal level/cell. By Section 7,

\[
\|V_Dc_D\|_2^2
=\langle c_D,G_{DD}c_D\rangle
\ll DE_D L^{-2A-C_*}.
\tag{1052.40}
\]

Now return to the exact global Hilbert-space identity (1052.4). Ordinary Cauchy in the **level index only** gives

\[
\begin{aligned}
\mathcal E_{s,v}
&=
\left\|\sum_D z_DV_Dc_D\right\|_2^2\\
&\le
\#\mathcal I
\sum_D|z_D|^2\|V_Dc_D\|_2^2\\
&\ll
X\sum_DDE_D\,L^{-2A-C_*+O(1)}.
\end{aligned}
\tag{1052.41}
\]

Choose `C_*` larger than the fixed coefficient/tensor/restoration budget. Then

\[
\boxed{
\mathcal E_{s,v}
\ll
X\sum_DDE_D\,L^{-2A}.
}
\tag{1052.42}
\]

This is the exact G991 energy target. Combining with G991's one physical `p_2` Cauchy gives the linear `L^{-A}` saving.

Thus

\[
\boxed{
\text{uniform G989 physical centered bound }\Longrightarrow\text{ G991 closure.}
}
\tag{1052.43}
\]

The operator theorem (1052.OP) is a coefficient-uniform sufficient version of the same implication.

This implication does **not** use `\mu(D)` cancellation. It is therefore stronger than the signed G991 strategy: solving every diagonal restricted-sampling packet strongly enough already makes the cross-level family harmless by Hilbert-space Cauchy.

---

## 9. G991 does not imply G989

G991's successor estimate concerns only

\[
\sum_{\substack{D_1\ne D_2\\[D_1,D_2]>P^2L^C}}
\mu(D_1)\mu(D_2)
\rho_{D_1}\overline{\rho_{D_2}}
\langle c_{D_1},\mathbf D^{(0)}_{12}c_{D_2}\rangle.
\tag{1052.44}
\]

It has three pieces of information that G989 does not assume:

1. it excludes the diagonal `D_1=D_2` entirely;
2. it uses one specific physical signed coefficient family `\mu(D)\rho_D`;
3. it only needs aggregate cancellation over the hard cross-level region.

G989, by contrast, asks for control of a same-level centered block, and its operator form is uniform over every coefficient vector in `\ell^2(U_D)`.

Therefore the G991 estimate is logically silent about `\mathbf K_{DD}`. There is no implication

\[
\boxed{
\text{G991 hard signed covariance }\not\Longrightarrow\text{ G989 same-level operator/energy theorem.}
}
\tag{1052.45}
\]

This is not merely a scale mismatch. G991 was designed precisely to exploit the fact that the diagonal is globally `X^{-1}` below its own critical signed-family scale; hence G991 may succeed even if a fixed level remains difficult at the G989 scale.

**Classification:** exact non-implication from theorem scopes.

---

## 10. What is the single theorem that closes both?

There are two useful answers, depending on whether coefficient-uniformity is required.

### 10.1 Clean operator theorem

For every legal large level and every legal localizer/tensor cell, prove

\[
\boxed{
\|\mathbf K_{DD}\|
\ll
D L^{-2A-C_*}.
}
\tag{1052.46}
\]

This is the natural generalization of G989.OP. It gives the G989 branch immediately and the G991 branch by Section 8.

### 10.2 Weakest common physical theorem identified here

The full operator norm is unnecessary. It suffices to prove only

\[
\boxed{
|\langle c_D,\mathbf K_{DD}c_D\rangle|
\ll
DE_D L^{-2A-C_*}
}
\tag{1052.47}
\]

for the actual physical vector `c_D` inherited from `(h,p_1)` on each legal cell.

This is strictly weaker than the operator theorem and still closes both branches by the same argument. In raw-sampling language it is equivalent, up to the power-small density baseline, to

\[
\boxed{
\sum_{p_2}|b_{2,D}(p_2)A_D(\bar p_2)|^2
\ll
DE_D L^{-2A-C_*}.
}
\tag{1052.48}
\]

So the true common frontier can be stated without a cross-level theorem at all:

> **prove a logarithmically improved restricted-sampling second moment for each actual physical large-`D` packet, with enough fixed log margin to pay restoration.**

G991's signed covariance route remains valuable because it asks for less: it may bypass this stronger per-level theorem by obtaining cancellation only after levels are coupled.

---

## 11. Precise implication table

| Statement | Implies | Does not imply / comment |
|---|---|---|
| G933 raw energy (933.21) | G989 balanced energy (989.BE) | converse false because deterministic nonzero-difference mean may dominate |
| G989 balanced scalar theorem on physical `c_D` | same-level centered covariance target | coefficient-uniform operator norm not automatic |
| G989.OP / (1052.OP) | raw same-level sampled operator bound | density baseline is power-small |
| uniform physical (1052.PHYS) | G989 physical branch **and** G991 energy closure | strictly weaker than operator norm |
| G989.OP uniformly in `D` | G991 closure, indeed without using `mu(D)` | stronger than G991 needs |
| G991 hard signed covariance | G991 signed branch | gives no diagonal G989 information |
| G991 all-residue cross centering | nonzero-frame cross centering plus explicit rank-one term | exact identity (1052.24); correction power-small globally on hard region |
| nonzero-frame cross covariance bound | G991 cross covariance bound after rank correction | same fixed-log scale |

---

## 12. Diagnostic checker

`outputs/G1052/CHECKER.py` is stdlib-only. It verifies finite versions of:

1. distinct-level complete cross frame equals zero and the punctured/nonzero frame equals `-J`;
2. same-level punctured frame equals `DI-J`;
3. exact decomposition `G=n/(M-1)B+K`;
4. exact G933-to-G989 matrix rank shift;
5. exact scalar shift by `nq`;
6. the G989 Pythagorean decomposition of raw versus balanced difference energy.

Recorded run:

```text
CROSS M=1001 full=1.470e-13 nonzero_frame=1.464e-13 decomp=0.000e+00
DIAG D=77 frame=5.371e-15 matrix_shift=4.441e-16 scalar_shift=4.190e-15
PYTHAGORAS err=2.487e-14 raw=29.875000 floor=0.266447 balanced=29.608553
G1052_COMMON_SPACE_CHECK_PASS
```

The finite computation is diagnostic only. The promoted statements above have direct algebraic proofs.

---

## 13. Claim ledger

| Claim | G1052 status |
|---|---|
| G991/G933/G989 currently frozen/hash-valid | **YES** |
| one common Hilbert space contains both branches | **NEW PROVED EXACT REDUCTION** |
| G991 cross kernel is block `V_{D_1}^*V_{D_2}` | **NEW explicit common-space identification** |
| G989 matrix is the diagonal centered block | **YES / exact** |
| nonzero-frame complete block is `DI-J` on diagonal | **PROVED** |
| nonzero-frame complete block is `-J` for distinct levels | **NEW exact consequence of G991 resonance theorem** |
| G991 all-residue cross centering equals G989-style cross centering | **NOT LITERALLY; differs by rank one** |
| cross rank-one difference matters at logarithmic scale | **NO; fixed-power small on hard region** |
| G933 raw criterion implies G989 balanced criterion | **YES** |
| G989 balanced criterion implies G933 raw criterion | **NO** |
| uniform G989 physical same-level bound closes G991 | **NEW PROVED IMPLICATION** |
| G991 hard signed covariance implies G989 same-level theorem | **NO** |
| one centered operator theorem can close both | **YES: (1052.OP)** |
| full operator norm is necessary | **NO; physical-vector (1052.PHYS) suffices** |
| (1052.PHYS) or (1052.OP) currently proved | **NO / OPEN** |
| M2 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

G1052 gives the exact common-space answer requested by the task.

The G991 signed cross-level strategy and the G933/G989 restricted-sampling strategy are two block views of the same physical second-prime evaluation Gram operator. G989 controls a centered diagonal block; G991 couples the off-diagonal blocks with the still-live outer `\mu(D)\rho_D` coefficients.

There is one subtle but exact frame correction. G989 centers against all nonzero additive residues, while G991 centered its distinct-level sampler against all residues. On a distinct-level common-lcm block, G991's complete frame vanishes, whereas the nonzero frame is `-J`. Hence the two centered blocks differ by one explicit rank-one term. On the G991 hard region `M>P^2L^C`, that term is smaller than the critical energy by `Q^{\eta-1}L^{O(1)}`, so it is irrelevant to every fixed logarithmic target but should not be called algebraically zero.

The implication direction is asymmetric. A uniform G989-type same-level logarithmic restricted-sampling estimate is strong enough to close G991 automatically by Cauchy over the level index. The reverse implication fails because G991 deliberately discards the diagonal and may win only through signed cross-level cancellation.

Therefore a single coefficient-uniform centered operator theorem of G989.OP type would close both branches, but it is stronger than necessary. The weakest common physical successor identified here is the per-level centered quadratic bound (1052.PHYS) on the actual `(h,p_1)` coefficient vector. No current frozen input proves it.

\[
\boxed{\textbf{The frontier is unified, not solved. M2 and Goldbach remain OPEN.}}
\]
